from flask import Blueprint, request, jsonify
from app.middleware import token_required, admin_required, role_required
from app.utils import error_response, success_response
from app.models import User, LeaveType, LeaveBalance
from app import db
from datetime import datetime

bp = Blueprint('admin', __name__, url_prefix='/api/admin')

@bp.route('/users', methods=['GET'])
@admin_required
def get_users():
    """Get all users"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        role = request.args.get('role')
        
        query = User.query
        if role:
            query = query.filter_by(role=role)
        
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        
        data = {
            'users': [{
                'id': u.id,
                'username': u.username,
                'email': u.email,
                'first_name': u.first_name,
                'last_name': u.last_name,
                'role': u.role.value,
                'department': u.department,
                'is_active': u.is_active
            } for u in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
        
        return success_response(data)
    
    except Exception as e:
        return error_response(f'Error fetching users: {str(e)}', 500)

@bp.route('/leave-types', methods=['GET'])
@admin_required
def get_leave_types():
    """Get all leave types"""
    try:
        leave_types = LeaveType.query.all()
        
        data = [{
            'id': lt.id,
            'name': lt.name,
            'description': lt.description,
            'max_days_per_year': lt.max_days_per_year,
            'requires_document': lt.requires_document
        } for lt in leave_types]
        
        return success_response(data)
    
    except Exception as e:
        return error_response(f'Error fetching leave types: {str(e)}', 500)

@bp.route('/leave-types', methods=['POST'])
@admin_required
def create_leave_type():
    """Create a new leave type"""
    try:
        data = request.get_json()
        
        if not data or 'name' not in data:
            return error_response('Missing leave type name', 400)
        
        if LeaveType.query.filter_by(name=data['name']).first():
            return error_response('Leave type already exists', 400)
        
        leave_type = LeaveType(
            name=data['name'],
            description=data.get('description'),
            max_days_per_year=data.get('max_days_per_year', 10),
            requires_document=data.get('requires_document', False)
        )
        
        db.session.add(leave_type)
        db.session.commit()
        
        return success_response({
            'id': leave_type.id,
            'name': leave_type.name
        }, 'Leave type created successfully', 201)
    
    except Exception as e:
        return error_response(f'Error creating leave type: {str(e)}', 500)

@bp.route('/leave-balance/<int:user_id>', methods=['POST'])
@admin_required
def set_leave_balance(user_id):
    """Set leave balance for a user"""
    try:
        data = request.get_json()
        
        if not data or 'leave_type_id' not in data or 'total_available' not in data:
            return error_response('Missing required fields', 400)
        
        year = data.get('year', datetime.now().year)
        
        # Check if balance already exists
        balance = LeaveBalance.query.filter_by(
            employee_id=user_id,
            leave_type_id=data['leave_type_id'],
            year=year
        ).first()
        
        if balance:
            balance.total_available = data['total_available']
            balance.remaining = data['total_available'] - balance.used
        else:
            balance = LeaveBalance(
                employee_id=user_id,
                leave_type_id=data['leave_type_id'],
                total_available=data['total_available'],
                year=year,
                remaining=data['total_available']
            )
            db.session.add(balance)
        
        db.session.commit()
        
        return success_response({
            'employee_id': user_id,
            'total_available': balance.total_available,
            'remaining': balance.remaining
        }, 'Leave balance updated successfully')
    
    except Exception as e:
        return error_response(f'Error setting leave balance: {str(e)}', 500)

@bp.route('/reports/leave-statistics', methods=['GET'])
@admin_required
def get_leave_statistics():
    """Get leave statistics"""
    try:
        from app.services import ReportService
        year = request.args.get('year', datetime.now().year, type=int)
        
        stats = ReportService.get_leave_statistics(year)
        
        return success_response(stats)
    
    except Exception as e:
        return error_response(f'Error fetching statistics: {str(e)}', 500)

@bp.route('/deactivate-user/<int:user_id>', methods=['POST'])
@admin_required
def deactivate_user(user_id):
    """Deactivate a user"""
    try:
        user = User.query.get(user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        user.is_active = False
        db.session.commit()
        
        return success_response(message='User deactivated successfully')
    
    except Exception as e:
        return error_response(f'Error deactivating user: {str(e)}', 500)
