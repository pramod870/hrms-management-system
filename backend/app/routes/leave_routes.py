from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity
from datetime import datetime
from app.middleware import token_required, role_required, audit_log
from app.services import LeaveService
from app.utils import error_response, success_response, get_business_days
from app.models import LeaveRequest, LeaveStatus

bp = Blueprint('leave', __name__, url_prefix='/api/leave')

@bp.route('/types', methods=['GET'])
@token_required
def get_leave_types():
    """Get all leave types"""
    try:
        from app.models import LeaveType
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

@bp.route('/balance', methods=['GET'])
@token_required
def get_balance():
    """Get leave balance for current employee"""
    try:
        user_id = get_jwt_identity()
        year = request.args.get('year', datetime.now().year, type=int)
        
        balances = LeaveService.get_leave_balance(user_id, year)
        
        data = [{
            'id': b.id,
            'leave_type': b.leave_type.name,
            'total_available': b.total_available,
            'used': b.used,
            'remaining': b.remaining,
            'year': b.year
        } for b in balances]
        
        return success_response(data)
    
    except Exception as e:
        return error_response(f'Error fetching balance: {str(e)}', 500)

@bp.route('/apply', methods=['POST'])
@token_required
def apply_leave():
    """Apply for leave"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        required_fields = ['leave_type_id', 'start_date', 'end_date', 'reason']
        if not data or not all(k in data for k in required_fields):
            return error_response('Missing required fields', 400)
        
        try:
            start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
            end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date()
        except ValueError:
            return error_response('Invalid date format. Use YYYY-MM-DD', 400)
        
        leave_request = LeaveService.create_leave_request(
            employee_id=user_id,
            leave_type_id=data['leave_type_id'],
            start_date=start_date,
            end_date=end_date,
            reason=data['reason']
        )
        
        audit_log('LEAVE_APPLIED', 'LeaveRequest', leave_request.id, {
            'leave_type_id': data['leave_type_id'],
            'days': get_business_days(start_date, end_date)
        })
        
        return success_response({
            'id': leave_request.id,
            'status': leave_request.status.value,
            'created_at': leave_request.created_at.isoformat()
        }, 'Leave application submitted', 201)
    
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(f'Error applying for leave: {str(e)}', 500)

@bp.route('/requests', methods=['GET'])
@token_required
def get_requests():
    """Get leave requests for current user"""
    try:
        user_id = get_jwt_identity()
        status = request.args.get('status')
        
        requests = LeaveService.get_employee_leave_requests(user_id, status)
        
        data = [{
            'id': r.id,
            'leave_type': r.leave_type.name,
            'start_date': r.start_date.isoformat(),
            'end_date': r.end_date.isoformat(),
            'days': get_business_days(r.start_date, r.end_date),
            'reason': r.reason,
            'status': r.status.value,
            'approval_comments': r.approval_comments,
            'approval_date': r.approval_date.isoformat() if r.approval_date else None,
            'created_at': r.created_at.isoformat()
        } for r in requests]
        
        return success_response(data)
    
    except Exception as e:
        return error_response(f'Error fetching requests: {str(e)}', 500)

@bp.route('/cancel/<int:leave_id>', methods=['POST'])
@token_required
def cancel_leave(leave_id):
    """Cancel a leave request"""
    try:
        user_id = get_jwt_identity()
        leave = LeaveRequest.query.get(leave_id)
        
        if not leave:
            return error_response('Leave request not found', 404)
        
        if leave.employee_id != user_id:
            return error_response('You can only cancel your own leave', 403)
        
        cancelled_leave = LeaveService.cancel_leave(leave_id)
        
        audit_log('LEAVE_CANCELLED', 'LeaveRequest', leave_id)
        
        return success_response({
            'id': cancelled_leave.id,
            'status': cancelled_leave.status.value
        }, 'Leave cancelled successfully')
    
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(f'Error cancelling leave: {str(e)}', 500)

@bp.route('/pending', methods=['GET'])
@role_required('manager', 'admin')
def get_pending_approvals():
    """Get pending leave approvals for manager"""
    try:
        user_id = get_jwt_identity()
        requests = LeaveService.get_pending_approvals(user_id)
        
        data = [{
            'id': r.id,
            'employee': {
                'id': r.employee.id,
                'name': f"{r.employee.first_name} {r.employee.last_name}",
                'email': r.employee.email
            },
            'leave_type': r.leave_type.name,
            'start_date': r.start_date.isoformat(),
            'end_date': r.end_date.isoformat(),
            'days': get_business_days(r.start_date, r.end_date),
            'reason': r.reason,
            'created_at': r.created_at.isoformat()
        } for r in requests]
        
        return success_response(data)
    
    except Exception as e:
        return error_response(f'Error fetching pending approvals: {str(e)}', 500)

@bp.route('/approve/<int:leave_id>', methods=['POST'])
@role_required('manager', 'admin')
def approve_leave(leave_id):
    """Approve a leave request"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json() or {}
        
        approved_leave = LeaveService.approve_leave(
            leave_id,
            user_id,
            data.get('comments')
        )
        
        audit_log('LEAVE_APPROVED', 'LeaveRequest', leave_id, {
            'approved_by': user_id,
            'comments': data.get('comments')
        })
        
        return success_response({
            'id': approved_leave.id,
            'status': approved_leave.status.value,
            'approval_date': approved_leave.approval_date.isoformat()
        }, 'Leave approved successfully')
    
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(f'Error approving leave: {str(e)}', 500)

@bp.route('/reject/<int:leave_id>', methods=['POST'])
@role_required('manager', 'admin')
def reject_leave(leave_id):
    """Reject a leave request"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json() or {}
        
        rejected_leave = LeaveService.reject_leave(
            leave_id,
            user_id,
            data.get('comments')
        )
        
        audit_log('LEAVE_REJECTED', 'LeaveRequest', leave_id, {
            'rejected_by': user_id,
            'comments': data.get('comments')
        })
        
        return success_response({
            'id': rejected_leave.id,
            'status': rejected_leave.status.value,
            'approval_date': rejected_leave.approval_date.isoformat()
        }, 'Leave rejected successfully')
    
    except ValueError as e:
        return error_response(str(e), 400)
    except Exception as e:
        return error_response(f'Error rejecting leave: {str(e)}', 500)
