from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os
from functools import wraps
import secrets

# Password utilities
def hash_password(password):
    """Hash a password"""
    return generate_password_hash(password)

def verify_password(password_hash, password):
    """Verify a password against hash"""
    return check_password_hash(password_hash, password)

# File utilities
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'jpg', 'jpeg', 'png', 'txt', 'xls', 'xlsx'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def generate_secure_filename(original_filename):
    """Generate a secure filename"""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_suffix = secrets.token_hex(4)
    ext = original_filename.rsplit('.', 1)[1].lower() if '.' in original_filename else ''
    return f"{timestamp}_{random_suffix}.{ext}" if ext else f"{timestamp}_{random_suffix}"

# Date utilities
def get_business_days(start_date, end_date):
    """Calculate number of business days between two dates"""
    current = start_date
    business_days = 0
    
    while current <= end_date:
        # Monday = 0, Sunday = 6
        if current.weekday() < 5:  # Monday to Friday
            business_days += 1
        current += timedelta(days=1)
    
    return business_days

def is_business_day(date):
    """Check if a date is a business day"""
    return date.weekday() < 5  # Monday to Friday

# Email utilities
def is_valid_email(email):
    """Simple email validation"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Pagination utilities
def paginate(query, page=1, per_page=10):
    """Paginate a SQLAlchemy query"""
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return {
        'items': pagination.items,
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page,
        'per_page': per_page
    }

# Response utilities
def success_response(data=None, message='Success', status_code=200):
    """Format a successful response"""
    return {
        'success': True,
        'message': message,
        'data': data
    }, status_code

def error_response(message='Error', status_code=400, errors=None):
    """Format an error response"""
    return {
        'success': False,
        'message': message,
        'errors': errors or []
    }, status_code
