# HRMS - Quick Reference Guide

## Project Locations
```
Backend: /home/pramod/Documents/Pramod Resume/15 days/HRMS/backend
Frontend: /home/pramod/Documents/Pramod Resume/15 days/HRMS/frontend
Docs: /home/pramod/Documents/Pramod Resume/15 days/HRMS/docs
```

## Quick Start Commands

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run.py  # Runs on http://localhost:5000
```

### Frontend
```bash
cd frontend
npm install
npm start  # Runs on http://localhost:3000
```

## Key Files Overview

### Backend Core
| File | Purpose |
|------|---------|
| `app/__init__.py` | Flask app factory, extensions setup |
| `app/models.py` | Database models (6 models) |
| `app/services.py` | Business logic classes |
| `app/middleware.py` | Authentication & RBAC decorators |
| `app/email_service.py` | Email templates & sending |
| `app/routes/auth_routes.py` | Authentication endpoints |
| `app/routes/leave_routes.py` | Leave management endpoints |
| `app/routes/admin_routes.py` | Admin endpoints |
| `app/routes/file_routes.py` | File upload/download endpoints |

### Frontend Core
| File | Purpose |
|------|---------|
| `src/App.tsx` | Main routing & protected routes |
| `src/pages/LoginPage.tsx` | Authentication page |
| `src/pages/EmployeeDashboard.tsx` | Employee portal |
| `src/pages/ManagerDashboard.tsx` | Manager approval queue |
| `src/pages/AdminDashboard.tsx` | Admin statistics & reports |
| `src/services/api.ts` | Axios instance with interceptors |
| `src/services/auth.ts` | Authentication API calls |
| `src/services/leave.ts` | Leave management API calls |
| `src/services/file.ts` | File upload API calls |
| `src/services/admin.ts` | Admin API calls |

## Database Models

### Users
```
id, username, email, password_hash, first_name, last_name
role, department, manager_id, is_active, created_at, updated_at
```

### LeaveTypes
```
id, name, description, max_days_per_year, requires_document, created_at
```

### LeaveRequests
```
id, employee_id, leave_type_id, start_date, end_date, reason
status, approved_by, approval_comments, approval_date, created_at, updated_at
```

### LeaveBalances
```
id, employee_id, leave_type_id, total_available
used, remaining, year, updated_at
```

### Documents
```
id, employee_id, leave_request_id, file_name, file_path
file_size, file_type, uploaded_at
```

### AuditLogs
```
id, user_id, action, entity_type, entity_id, details, ip_address, timestamp
```

## API Endpoints Summary

### Authentication (No Auth Required)
```
POST   /auth/register
POST   /auth/login
```

### User (Auth Required)
```
GET    /auth/profile
POST   /auth/change-password
```

### Leave (Auth Required)
```
GET    /leave/types
GET    /leave/balance
POST   /leave/apply
GET    /leave/requests
POST   /leave/cancel/{id}
GET    /leave/pending              (Manager/Admin)
POST   /leave/approve/{id}         (Manager/Admin)
POST   /leave/reject/{id}          (Manager/Admin)
```

### Files (Auth Required)
```
POST   /files/upload
GET    /files/download/{id}
DELETE /files/delete/{id}
GET    /files/leave-documents/{id}
```

### Admin (Admin Only)
```
GET    /admin/users
GET    /admin/leave-types
POST   /admin/leave-types
POST   /admin/leave-balance/{user_id}
GET    /admin/reports/leave-statistics
POST   /admin/deactivate-user/{user_id}
```

## Roles & Permissions Matrix

| Feature | Employee | Manager | Admin |
|---------|----------|---------|-------|
| Apply Leave | ✅ | ✅ | ✅ |
| View Own Requests | ✅ | ✅ | ✅ |
| Cancel Own Leave | ✅ | ✅ | ✅ |
| View Team Leave | ❌ | ✅ | ✅ |
| Approve Leave | ❌ | ✅ | ✅ |
| Reject Leave | ❌ | ✅ | ✅ |
| Create Leave Type | ❌ | ❌ | ✅ |
| Set Leave Balance | ❌ | ❌ | ✅ |
| View All Users | ❌ | ❌ | ✅ |
| View Statistics | ❌ | ❌ | ✅ |
| Deactivate User | ❌ | ❌ | ✅ |

## Environment Configuration

### Backend .env
```
DATABASE_URL=postgresql://user:password@localhost:5432/hrms_db
JWT_SECRET_KEY=your-secret-key
MAIL_SERVER=smtp.fastmail.com
MAIL_PORT=465
MAIL_USE_SSL=True
MAIL_USERNAME=your-email@fastmail.com
MAIL_PASSWORD=your-app-password
UPLOAD_FOLDER=uploads
MAX_CONTENT_LENGTH=5242880
DEBUG=True
```

### Frontend .env
```
REACT_APP_API_URL=http://localhost:5000/api
```

## Common API Request Examples

### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"john","password":"pass123"}'
```

### Apply Leave
```bash
curl -X POST http://localhost:5000/api/leave/apply \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "leave_type_id":1,
    "start_date":"2026-04-15",
    "end_date":"2026-04-17",
    "reason":"Personal leave"
  }'
```

### Upload Document
```bash
curl -X POST http://localhost:5000/api/files/upload \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@document.pdf" \
  -F "leave_request_id=1"
```

## Frontend Routes

| Route | Component | Auth Required | Role |
|-------|-----------|---|---|
| `/login` | LoginPage | No | - |
| `/employee/dashboard` | EmployeeDashboard | Yes | Employee |
| `/manager/dashboard` | ManagerDashboard | Yes | Manager |
| `/admin/dashboard` | AdminDashboard | Yes | Admin |

## Database Indexes

- `users(username, email)`
- `leave_requests(employee_id, status)`
- `leave_requests(created_at)`
- `documents(leave_request_id)`
- `leave_balances(employee_id, year)`
- `audit_logs(timestamp)`

## Email Templates

1. **Approval Email**
   - Subject: Leave Request Approved - {leave_type}
   - Recipients: Employee
   - Contains: Leave dates, total days, approver comments

2. **Rejection Email**
   - Subject: Leave Request Rejected - {leave_type}
   - Recipients: Employee
   - Contains: Reason for rejection

3. **Pending Notification**
   - Subject: New Leave Request - {employee_name}
   - Recipients: Manager
   - Contains: Employee details, leave dates, action link

4. **Cancellation Email**
   - Subject: Leave Cancelled - {leave_type}
   - Recipients: Employee
   - Contains: Original leave dates, cancellation notice

## File Upload Constraints

- **Allowed Types**: PDF, DOC, DOCX, JPG, JPEG, PNG, TXT, XLS, XLSX
- **Max Size**: 5MB
- **Storage**: `/uploads` directory
- **Naming**: Timestamp + random hex + extension

## Data Validation Rules

- Username: 3-80 characters
- Email: Valid email format
- Password: Minimum 6 characters
- Leave reason: 10-500 characters
- Start date: Cannot be in past
- End date: Must be >= start date
- File size: Maximum 5MB

## Troubleshooting

### Connection Errors
- Check database URL in .env
- Ensure PostgreSQL is running
- Verify network connectivity

### Email Errors
- Verify SMTP credentials
- Check email account permissions
- Enable "Less Secure App" if needed

### CORS Errors
- Ensure frontend URL matches backend CORS config
- Check Authorization header format

### File Upload Errors
- Verify file type is allowed
- Check file size is under 5MB
- Ensure upload folder exists

## Performance Tips

- Use filters to reduce query size
- Implement pagination for large lists
- Cache leave types and balance
- Batch process approval emails
- Monitor database query performance

## Security Reminders

- Keep JWT_SECRET_KEY secure
- Use HTTPS in production
- Enable HTTPS for SMTP
- Validate all user inputs
- Implement rate limiting
- Keep dependencies updated
- Use strong database passwords
- Implement CSRF protection
- Sanitize file uploads

## Dependencies Summary

### Backend (15 packages)
- Flask ecosystem (Flask, Flask-SQLAlchemy, Flask-JWT, Flask-CORS, Flask-Mail)
- Database (SQLAlchemy, psycopg2)
- Utilities (python-dotenv, Werkzeug, marshmallow, Pillow)

### Frontend (11 packages)
- React ecosystem (react, react-dom, react-router-dom)
- HTTP (axios)
- Utilities (date-fns, zustand)
- UI (tailwindcss, react-icons, react-hot-toast)
- Validation (zod)

## Documentation Files

1. **README.md** - Project overview
2. **PROJECT_SUMMARY.md** - Complete project details
3. **IMPLEMENTATION_GUIDE.md** - Day 7-9 implementation
4. **docs/API_DOCUMENTATION.md** - API reference
5. **docs/DATABASE_SCHEMA.md** - Schema details
6. **docs/SETUP_GUIDE.md** - Installation guide
7. **QUICK_REFERENCE.md** - This file

---

For detailed information, refer to respective documentation files.
