from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, get_jwt_identity
from app.middleware import token_required, get_current_user
from app.services import AuthService
from app.utils import error_response, success_response

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        if not data or not all(k in data for k in ['username', 'email', 'password']):
            return error_response('Missing required fields', 400)
        
        user = AuthService.register_user(
            username=data['username'],
            email=data['email'],
            password=data['password'],
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            role=data.get('role', 'employee')
        )
        
        access_token = create_access_token(identity=user.id)
        
        return success_response({
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': user.role.value
            },
            'access_token': access_token
        }, 'User registered successfully', 201)
    
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(f'Registration failed: {str(e)}', 500)

@bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data or not all(k in data for k in ['username', 'password']):
            return error_response('Missing username or password', 400)
        
        user = AuthService.authenticate_user(data['username'], data['password'])
        
        if not user:
            return error_response('Invalid credentials', 401)
        
        access_token = create_access_token(identity=user.id)
        
        return success_response({
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': user.role.value,
                'department': user.department
            },
            'access_token': access_token
        }, 'Login successful')
    
    except Exception as e:
        return error_response(f'Login failed: {str(e)}', 500)

@bp.route('/profile', methods=['GET'])
@token_required
def get_profile():
    """Get current user profile"""
    try:
        user = get_current_user()
        
        if not user:
            return error_response('User not found', 404)
        
        return success_response({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'role': user.role.value,
            'department': user.department,
            'created_at': user.created_at.isoformat()
        })
    
    except Exception as e:
        return error_response(f'Error fetching profile: {str(e)}', 500)

@bp.route('/change-password', methods=['POST'])
@token_required
def change_password():
    """Change user password"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        if not data or not all(k in data for k in ['old_password', 'new_password']):
            return error_response('Missing required fields', 400)
        
        AuthService.change_password(user_id, data['old_password'], data['new_password'])
        
        return success_response(message='Password changed successfully')
    
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(f'Error changing password: {str(e)}', 500)
