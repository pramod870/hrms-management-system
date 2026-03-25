from marshmallow import Schema, fields, validate, validates, ValidationError
from datetime import datetime, timedelta

class UserSchema(Schema):
    """User serialization schema"""
    id = fields.Int(dump_only=True)
    username = fields.Str(required=True, validate=validate.Length(min=3, max=80))
    email = fields.Email(required=True)
    first_name = fields.Str(validate=validate.Length(max=100))
    last_name = fields.Str(validate=validate.Length(max=100))
    role = fields.Str(validate=validate.OneOf(['admin', 'manager', 'employee']))
    department = fields.Str()
    manager_id = fields.Int()
    is_active = fields.Bool()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

class LeaveTypeSchema(Schema):
    """Leave type serialization schema"""
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=2, max=50))
    description = fields.Str()
    max_days_per_year = fields.Int(validate=validate.Range(min=1, max=365))
    requires_document = fields.Bool()
    created_at = fields.DateTime(dump_only=True)

class LeaveRequestSchema(Schema):
    """Leave request serialization schema"""
    id = fields.Int(dump_only=True)
    employee_id = fields.Int(dump_only=True)
    leave_type_id = fields.Int(required=True)
    start_date = fields.Date(required=True)
    end_date = fields.Date(required=True)
    reason = fields.Str(required=True, validate=validate.Length(min=10, max=500))
    status = fields.Str(dump_only=True)
    approved_by = fields.Int(dump_only=True)
    approval_comments = fields.Str()
    approval_date = fields.DateTime(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
    
    @validates('end_date')
    def validate_end_date(self, value):
        """Validate end date is not before start date"""
        if 'start_date' in self.context:
            start = self.context['start_date']
            if value < start:
                raise ValidationError('End date cannot be before start date')
    
    @validates('start_date')
    def validate_start_date(self, value):
        """Validate start date is not in the past"""
        if value < datetime.now().date():
            raise ValidationError('Start date cannot be in the past')

class LeaveApprovalSchema(Schema):
    """Schema for leave approval"""
    status = fields.Str(
        required=True,
        validate=validate.OneOf(['approved', 'rejected']),
        error_messages={'validator_failed': 'Status must be either approved or rejected'}
    )
    approval_comments = fields.Str(validate=validate.Length(max=500))

class DocumentSchema(Schema):
    """Document serialization schema"""
    id = fields.Int(dump_only=True)
    employee_id = fields.Int(dump_only=True)
    leave_request_id = fields.Int()
    file_name = fields.Str(dump_only=True)
    file_size = fields.Int(dump_only=True)
    file_type = fields.Str(dump_only=True)
    uploaded_at = fields.DateTime(dump_only=True)

class LeaveBalanceSchema(Schema):
    """Leave balance serialization schema"""
    id = fields.Int(dump_only=True)
    employee_id = fields.Int()
    leave_type_id = fields.Int()
    total_available = fields.Int()
    used = fields.Int()
    remaining = fields.Int()
    year = fields.Int()
    updated_at = fields.DateTime(dump_only=True)

class AuditLogSchema(Schema):
    """Audit log serialization schema"""
    id = fields.Int(dump_only=True)
    user_id = fields.Int()
    action = fields.Str()
    entity_type = fields.Str()
    entity_id = fields.Int()
    details = fields.Dict()
    ip_address = fields.Str()
    timestamp = fields.DateTime()

class LoginSchema(Schema):
    """Login schema"""
    username = fields.Str(required=True)
    password = fields.Str(required=True, validate=validate.Length(min=6))

class RegisterSchema(Schema):
    """Registration schema"""
    username = fields.Str(required=True, validate=validate.Length(min=3, max=80))
    email = fields.Email(required=True)
    password = fields.Str(required=True, validate=validate.Length(min=6))
    first_name = fields.Str()
    last_name = fields.Str()
