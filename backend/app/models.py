from app import db
from datetime import datetime
from enum import Enum

class Role(Enum):
    """User roles"""
    ADMIN = "admin"
    MANAGER = "manager"
    EMPLOYEE = "employee"

class LeaveStatus(Enum):
    """Leave request status"""
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    CANCELLED = "cancelled"

class User(db.Model):
    """User model with role-based access"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    role = db.Column(db.Enum(Role), default=Role.EMPLOYEE, nullable=False)
    department = db.Column(db.String(100))
    manager_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    leave_requests = db.relationship('LeaveRequest', back_populates='employee', foreign_keys='LeaveRequest.employee_id')
    approved_leaves = db.relationship('LeaveRequest', back_populates='approved_by_user', foreign_keys='LeaveRequest.approved_by')
    subordinates = db.relationship('User', remote_side=[id], backref=db.backref('manager_obj', remote_side='User.manager_id'))
    documents = db.relationship('Document', back_populates='employee')
    
    def __repr__(self):
        return f'<User {self.username}>'

class LeaveType(db.Model):
    """Leave types (Sick, Casual, Vacation, etc.)"""
    __tablename__ = 'leave_types'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.Text)
    max_days_per_year = db.Column(db.Integer, default=10)
    requires_document = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    leave_requests = db.relationship('LeaveRequest', back_populates='leave_type')
    
    def __repr__(self):
        return f'<LeaveType {self.name}>'

class LeaveRequest(db.Model):
    """Leave request model"""
    __tablename__ = 'leave_requests'
    
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    leave_type_id = db.Column(db.Integer, db.ForeignKey('leave_types.id'), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    reason = db.Column(db.Text, nullable=False)
    status = db.Column(db.Enum(LeaveStatus), default=LeaveStatus.PENDING, nullable=False, index=True)
    approved_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    approval_comments = db.Column(db.Text)
    approval_date = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    employee = db.relationship('User', back_populates='leave_requests', foreign_keys=[employee_id])
    approved_by_user = db.relationship('User', back_populates='approved_leaves', foreign_keys=[approved_by])
    leave_type = db.relationship('LeaveType', back_populates='leave_requests')
    documents = db.relationship('Document', back_populates='leave_request', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<LeaveRequest {self.id} - {self.status.value}>'

class Document(db.Model):
    """Supporting documents for leave requests"""
    __tablename__ = 'documents'
    
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    leave_request_id = db.Column(db.Integer, db.ForeignKey('leave_requests.id'), nullable=True, index=True)
    file_name = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_size = db.Column(db.Integer)
    file_type = db.Column(db.String(50))
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    # Relationships
    employee = db.relationship('User', back_populates='documents')
    leave_request = db.relationship('LeaveRequest', back_populates='documents')
    
    def __repr__(self):
        return f'<Document {self.file_name}>'

class LeaveBalance(db.Model):
    """Track leave balance for each employee"""
    __tablename__ = 'leave_balances'
    
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    leave_type_id = db.Column(db.Integer, db.ForeignKey('leave_types.id'), nullable=False)
    total_available = db.Column(db.Integer, default=0)
    used = db.Column(db.Integer, default=0)
    remaining = db.Column(db.Integer, default=0)
    year = db.Column(db.Integer, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    employee = db.relationship('User')
    leave_type = db.relationship('LeaveType')
    
    def __repr__(self):
        return f'<LeaveBalance {self.employee_id} - {self.leave_type_id}>'

class AuditLog(db.Model):
    """Audit trail for leave approvals and rejections"""
    __tablename__ = 'audit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    action = db.Column(db.String(100), nullable=False)
    entity_type = db.Column(db.String(50), nullable=False)
    entity_id = db.Column(db.Integer, nullable=False)
    details = db.Column(db.JSON)
    ip_address = db.Column(db.String(50))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f'<AuditLog {self.action} - {self.entity_type}>'
