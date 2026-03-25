from app import db
from app.models import User, LeaveRequest, LeaveType, LeaveBalance, LeaveStatus, AuditLog, Role
from app.utils import hash_password, verify_password, get_business_days
from datetime import datetime
from sqlalchemy import and_, or_

class AuthService:
    """Authentication service"""
    
    @staticmethod
    def register_user(username, email, password, first_name=None, last_name=None, role='employee'):
        """Register a new user"""
        if User.query.filter_by(username=username).first():
            raise ValueError(f"Username '{username}' already exists")
        
        if User.query.filter_by(email=email).first():
            raise ValueError(f"Email '{email}' already registered")
        
        # Convert role string to enum
        role_enum = Role[role.upper()] if isinstance(role, str) else role
        
        user = User(
            username=username,
            email=email,
            password_hash=hash_password(password),
            first_name=first_name,
            last_name=last_name,
            role=role_enum
        )
        
        db.session.add(user)
        db.session.commit()
        return user
    
    @staticmethod
    def authenticate_user(username, password):
        """Authenticate user with username and password"""
        user = User.query.filter_by(username=username).first()
        
        if not user or not user.is_active:
            return None
        
        if not verify_password(user.password_hash, password):
            return None
        
        return user
    
    @staticmethod
    def change_password(user_id, old_password, new_password):
        """Change user password"""
        user = User.query.get(user_id)
        
        if not user:
            raise ValueError("User not found")
        
        if not verify_password(user.password_hash, old_password):
            raise ValueError("Current password is incorrect")
        
        user.password_hash = hash_password(new_password)
        db.session.commit()
        return user

class LeaveService:
    """Leave management service"""
    
    @staticmethod
    def create_leave_request(employee_id, leave_type_id, start_date, end_date, reason):
        """Create a new leave request"""
        employee = User.query.get(employee_id)
        if not employee:
            raise ValueError("Employee not found")
        
        leave_type = LeaveType.query.get(leave_type_id)
        if not leave_type:
            raise ValueError("Leave type not found")
        
        # Check if leave balance is available
        balance = LeaveBalance.query.filter_by(
            employee_id=employee_id,
            leave_type_id=leave_type_id,
            year=datetime.now().year
        ).first()
        
        if not balance or balance.remaining <= 0:
            raise ValueError("Insufficient leave balance")
        
        business_days = get_business_days(start_date, end_date)
        if business_days > balance.remaining:
            raise ValueError(f"Requested days ({business_days}) exceeds available balance ({balance.remaining})")
        
        leave_request = LeaveRequest(
            employee_id=employee_id,
            leave_type_id=leave_type_id,
            start_date=start_date,
            end_date=end_date,
            reason=reason,
            status=LeaveStatus.PENDING
        )
        
        db.session.add(leave_request)
        db.session.commit()
        return leave_request
    
    @staticmethod
    def approve_leave(leave_id, manager_id, comments=None):
        """Approve a leave request"""
        leave = LeaveRequest.query.get(leave_id)
        if not leave:
            raise ValueError("Leave request not found")
        
        if leave.status != LeaveStatus.PENDING:
            raise ValueError("Only pending leave requests can be approved")
        
        leave.status = LeaveStatus.APPROVED
        leave.approved_by = manager_id
        leave.approval_comments = comments
        leave.approval_date = datetime.utcnow()
        
        # Update leave balance
        business_days = get_business_days(leave.start_date, leave.end_date)
        balance = LeaveBalance.query.filter_by(
            employee_id=leave.employee_id,
            leave_type_id=leave.leave_type_id,
            year=datetime.now().year
        ).first()
        
        if balance:
            balance.used += business_days
            balance.remaining = balance.total_available - balance.used
        
        db.session.commit()
        return leave
    
    @staticmethod
    def reject_leave(leave_id, manager_id, comments=None):
        """Reject a leave request"""
        leave = LeaveRequest.query.get(leave_id)
        if not leave:
            raise ValueError("Leave request not found")
        
        if leave.status != LeaveStatus.PENDING:
            raise ValueError("Only pending leave requests can be rejected")
        
        leave.status = LeaveStatus.REJECTED
        leave.approved_by = manager_id
        leave.approval_comments = comments
        leave.approval_date = datetime.utcnow()
        
        db.session.commit()
        return leave
    
    @staticmethod
    def cancel_leave(leave_id):
        """Cancel an approved leave request"""
        leave = LeaveRequest.query.get(leave_id)
        if not leave:
            raise ValueError("Leave request not found")
        
        if leave.status not in [LeaveStatus.APPROVED, LeaveStatus.PENDING]:
            raise ValueError("Only approved or pending leaves can be cancelled")
        
        if leave.status == LeaveStatus.APPROVED:
            # Refund leave balance
            business_days = get_business_days(leave.start_date, leave.end_date)
            balance = LeaveBalance.query.filter_by(
                employee_id=leave.employee_id,
                leave_type_id=leave.leave_type_id,
                year=datetime.now().year
            ).first()
            
            if balance:
                balance.used -= business_days
                balance.remaining = balance.total_available - balance.used
        
        leave.status = LeaveStatus.CANCELLED
        db.session.commit()
        return leave
    
    @staticmethod
    def get_employee_leave_requests(employee_id, status=None):
        """Get all leave requests for an employee"""
        query = LeaveRequest.query.filter_by(employee_id=employee_id)
        
        if status:
            query = query.filter_by(status=LeaveStatus[status.upper()])
        
        return query.order_by(LeaveRequest.created_at.desc()).all()
    
    @staticmethod
    def get_pending_approvals(manager_id):
        """Get pending leave requests for a manager's team"""
        # Get all employees managed by this manager
        subordinates = User.query.filter_by(manager_id=manager_id).all()
        subordinate_ids = [sub.id for sub in subordinates]
        
        return LeaveRequest.query.filter(
            and_(
                LeaveRequest.employee_id.in_(subordinate_ids),
                LeaveRequest.status == LeaveStatus.PENDING
            )
        ).order_by(LeaveRequest.created_at.asc()).all()
    
    @staticmethod
    def get_leave_balance(employee_id, year=None):
        """Get leave balance for an employee"""
        if not year:
            year = datetime.now().year
        
        balances = LeaveBalance.query.filter_by(
            employee_id=employee_id,
            year=year
        ).all()
        
        return balances

class ReportService:
    """Reporting service"""
    
    @staticmethod
    def get_team_leave_calendar(manager_id, year=None):
        """Get leave calendar for manager's team"""
        if not year:
            year = datetime.now().year
        
        subordinates = User.query.filter_by(manager_id=manager_id).all()
        subordinate_ids = [sub.id for sub in subordinates]
        
        leaves = LeaveRequest.query.filter(
            and_(
                LeaveRequest.employee_id.in_(subordinate_ids),
                LeaveRequest.status == LeaveStatus.APPROVED
            )
        ).all()
        
        return leaves
    
    @staticmethod
    def get_leave_statistics(year=None):
        """Get leave statistics for all employees"""
        if not year:
            year = datetime.now().year
        
        balances = LeaveBalance.query.filter_by(year=year).all()
        
        stats = {
            'total_employees': len(set(b.employee_id for b in balances)),
            'total_available': sum(b.total_available for b in balances),
            'total_used': sum(b.used for b in balances),
            'total_remaining': sum(b.remaining for b in balances),
            'leave_types': {}
        }
        
        for balance in balances:
            leave_type_name = balance.leave_type.name
            if leave_type_name not in stats['leave_types']:
                stats['leave_types'][leave_type_name] = {
                    'available': 0,
                    'used': 0,
                    'remaining': 0
                }
            
            stats['leave_types'][leave_type_name]['available'] += balance.total_available
            stats['leave_types'][leave_type_name]['used'] += balance.used
            stats['leave_types'][leave_type_name]['remaining'] += balance.remaining
        
        return stats
