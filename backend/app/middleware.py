from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import request, jsonify
from functools import wraps
from app.models import User, Role, AuditLog
from app import db

def token_required(fn):
    """Verify JWT token is present"""
    @wraps(fn)
    def decorated(*args, **kwargs):
        try:
            verify_jwt_in_request()
            return fn(*args, **kwargs)
        except Exception as e:
            return jsonify({'error': 'Unauthorized'}), 401
    return decorated

def role_required(*roles):
    """Check if user has required role"""
    def decorator(fn):
        @wraps(fn)
        def decorated(*args, **kwargs):
            try:
                verify_jwt_in_request()
                user_id = get_jwt_identity()
                user = User.query.get(user_id)
                
                if not user or not user.is_active:
                    return jsonify({'error': 'User not found or inactive'}), 404
                
                if user.role.value not in roles:
                    return jsonify({'error': 'Insufficient permissions'}), 403
                
                return fn(*args, **kwargs)
            except Exception as e:
                return jsonify({'error': 'Unauthorized'}), 401
        return decorated
    return decorator

def admin_required(fn):
    """Require admin role"""
    return role_required('admin')(fn)

def manager_required(fn):
    """Require manager or admin role"""
    return role_required('manager', 'admin')(fn)

def get_current_user():
    """Get current authenticated user"""
    try:
        verify_jwt_in_request()
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        return user
    except:
        return None

def audit_log(action, entity_type, entity_id, details=None):
    """Create an audit log entry"""
    try:
        user_id = get_jwt_identity()
        ip_address = request.remote_addr
        
        log = AuditLog(
            user_id=user_id,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            details=details or {},
            ip_address=ip_address
        )
        db.session.add(log)
        db.session.commit()
    except:
        pass  # Silently fail if unable to create audit log
