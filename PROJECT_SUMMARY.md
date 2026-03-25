# HR Leave Management System - Complete Project Summary

## Overview
This is a full-stack HR Leave Management System (HRMS) built with Python Flask backend and React TypeScript frontend. The system handles employee leave requests, manager approvals, and administrative oversight with role-based access control.

## Project Location
```
/home/pramod/Documents/Pramod Resume/15 days/HRMS
```

## Phase 3 Coverage (Days 7-10)

### Day 7: Leave Module - Backend Design
**Status: ✅ COMPLETE**

Components implemented:
- 6 database models (User, LeaveRequest, LeaveType, LeaveBalance, Document, AuditLog)
- Role-based access control (Admin, Manager, Employee)
- Leave approval workflow logic
- Business logic for leave balance calculation
- 10+ API endpoints for leave management

**Key Files:**
- `backend/app/models.py` - Complete database schema
- `backend/app/services.py` - Business logic (LeaveService, AuthService, ReportService)
- `backend/app/middleware.py` - RBAC decorators
- `backend/app/routes/leave_routes.py` - Leave management endpoints
- `backend/app/routes/admin_routes.py` - Admin endpoints

### Day 8: Email Notifications + File Uploads
**Status: ✅ COMPLETE**

Features implemented:
- Email service with FastMail/SMTP integration
- 4 email templates (approval, rejection, pending, cancellation)
- File upload with validation and size limits
- Document management system
- Access control for file downloads
- Audit trail for file operations

**Key Files:**
- `backend/app/email_service.py` - Email templates and sending logic
- `backend/app/routes/file_routes.py` - File upload/download endpoints
- `backend/requirements.txt` - Flask-Mail dependency

### Day 9: React Frontend - Multi-Role Dashboard
**Status: ✅ COMPLETE**

Dashboard components implemented:
- **LoginPage**: Authentication with role-based redirect
- **EmployeeDashboard**: Apply leave, view requests, cancel pending leaves
- **ManagerDashboard**: Approve/reject queue, add comments, view team leaves
- **AdminDashboard**: Leave statistics, leave type management, reports

**Key Files:**
- `frontend/src/pages/LoginPage.tsx` - Authentication
- `frontend/src/pages/EmployeeDashboard.tsx` - Employee portal
- `frontend/src/pages/ManagerDashboard.tsx` - Manager approval queue
- `frontend/src/pages/AdminDashboard.tsx` - Admin reports and statistics
- `frontend/src/services/` - API service layer (auth, leave, file, admin)
- `frontend/src/App.tsx` - Routing and protected routes

## Complete Feature List

### Authentication & Authorization
- User registration and login
- JWT token-based authentication
- Role-based access control (RBAC)
- Protected API endpoints
- Token refresh and expiration
- Password hashing with Werkzeug

### Leave Management (Employee)
- Apply for leave with type, dates, and reason
- View all personal leave requests
- Filter requests by status (pending, approved, rejected)
- Cancel pending leave requests
- View leave balance
- Upload supporting documents
- Track leave usage

### Leave Management (Manager)
- View pending approval queue
- Approve/reject leave requests
- Add comments during approval/rejection
- View team member information
- View team calendar with approved leaves
- Automatic email notifications

### Leave Management (Admin)
- Create and manage leave types
- Set employee leave balance
- View organization-wide statistics
- Generate leave reports by type
- Track used vs. remaining days
- Deactivate inactive users
- Audit trail access

### File Management
- Upload supporting documents for leaves
- Download documents
- Delete documents
- Access control (only employee and approver)
- File type validation
- File size limits (5MB)
- Document metadata tracking

### Email Notifications
- Approval notifications
- Rejection notifications
- Pending leave notifications for managers
- Cancellation notifications
- HTML and plain text templates
- Configurable sender address

### Data Validation
- Marshmallow schemas for request validation
- Date validation (start ≤ end, future dates)
- File type and size validation
- User input sanitization
- Error messages and validation feedback

### Audit & Logging
- Complete audit trail for all actions
- User IP address tracking
- Action logging with details
- Timestamp tracking
- Entity tracking (leave type, user, etc.)

## Technology Stack

### Backend
- **Framework**: Flask 2.3.2
- **Database**: SQLAlchemy ORM with PostgreSQL/SQLite
- **Authentication**: Flask-JWT-Extended
- **Email**: Flask-Mail
- **Validation**: Marshmallow
- **Security**: Werkzeug password hashing
- **CORS**: Flask-CORS

### Frontend
- **Framework**: React 18.2.0 with TypeScript
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **State Management**: Zustand
- **Styling**: Tailwind CSS
- **Notifications**: React Hot Toast
- **UI**: React Icons

### Database
- PostgreSQL 12+ (production)
- SQLite (development)
- Relationships: 1-to-Many, Foreign Keys

## API Documentation

### Base URL: `http://localhost:5000/api`

**Authentication Endpoints:**
- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `GET /auth/profile` - Get user profile
- `POST /auth/change-password` - Change password

**Leave Endpoints:**
- `GET /leave/types` - Get leave types
- `GET /leave/balance` - Get leave balance
- `POST /leave/apply` - Apply for leave
- `GET /leave/requests` - Get requests with filter
- `POST /leave/cancel/<id>` - Cancel leave
- `GET /leave/pending` - Manager: pending approvals
- `POST /leave/approve/<id>` - Manager: approve leave
- `POST /leave/reject/<id>` - Manager: reject leave

**File Endpoints:**
- `POST /files/upload` - Upload document
- `GET /files/download/<id>` - Download document
- `DELETE /files/delete/<id>` - Delete document
- `GET /files/leave-documents/<id>` - Get leave documents

**Admin Endpoints:**
- `GET /admin/users` - Get all users
- `GET /admin/leave-types` - Get leave types
- `POST /admin/leave-types` - Create leave type
- `POST /admin/leave-balance/<user_id>` - Set leave balance
- `GET /admin/reports/leave-statistics` - Get statistics
- `POST /admin/deactivate-user/<user_id>` - Deactivate user

## Database Schema

### Tables
1. **users** - User accounts with roles
2. **leave_types** - Leave type definitions
3. **leave_requests** - Leave applications
4. **leave_balances** - Employee leave balance tracking
5. **documents** - Supporting document uploads
6. **audit_logs** - Action audit trail

### Relationships
- Users → LeaveRequests (1-Many)
- Users → Documents (1-Many)
- LeaveTypes → LeaveRequests (1-Many)
- LeaveRequests → Documents (1-Many)

## Project File Structure

```
HRMS/
├── README.md                          # Project overview
├── IMPLEMENTATION_GUIDE.md            # Day 7-9 implementation details
├── backend/
│   ├── app/
│   │   ├── __init__.py               # App factory
│   │   ├── config.py                 # Configuration
│   │   ├── models.py                 # Database models
│   │   ├── schemas.py                # Marshmallow schemas
│   │   ├── middleware.py             # Auth decorators
│   │   ├── utils.py                  # Utility functions
│   │   ├── services.py               # Business logic
│   │   ├── email_service.py          # Email templates
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── auth_routes.py        # Authentication
│   │   │   ├── leave_routes.py       # Leave management
│   │   │   ├── admin_routes.py       # Admin functions
│   │   │   └── file_routes.py        # File uploads
│   ├── requirements.txt               # Python dependencies
│   ├── .env.example                  # Environment template
│   └── run.py                         # Application entry point
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── LoginPage.tsx
│   │   │   ├── EmployeeDashboard.tsx
│   │   │   ├── ManagerDashboard.tsx
│   │   │   └── AdminDashboard.tsx
│   │   ├── services/
│   │   │   ├── api.ts
│   │   │   ├── auth.ts
│   │   │   ├── leave.ts
│   │   │   ├── file.ts
│   │   │   └── admin.ts
│   │   ├── App.tsx                   # Main app component
│   │   └── index.tsx
│   ├── package.json                  # Dependencies
│   └── tsconfig.json                 # TypeScript config
└── docs/
    ├── API_DOCUMENTATION.md          # API reference
    ├── DATABASE_SCHEMA.md            # Schema documentation
    └── SETUP_GUIDE.md                # Installation and setup
```

## Installation & Setup

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with configuration
python run.py
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

### Access the Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000/api

## User Roles & Permissions

### Admin
- ✅ All system access
- ✅ Create/manage leave types
- ✅ Set employee leave balances
- ✅ View all leave statistics
- ✅ Deactivate users
- ✅ View audit logs

### Manager
- ✅ Approve/reject team leave requests
- ✅ View team leave calendar
- ✅ Add comments during approval
- ✅ View team leave statistics
- ✅ All employee permissions

### Employee
- ✅ Apply for leave
- ✅ View own leave requests
- ✅ Check leave balance
- ✅ Upload supporting documents
- ✅ Cancel pending leaves
- ✅ View personal statistics

## Security Features

- ✅ JWT token authentication
- ✅ Password hashing (Werkzeug)
- ✅ Role-based access control
- ✅ Request validation (Marshmallow)
- ✅ CORS protection
- ✅ Input sanitization
- ✅ File upload validation
- ✅ Audit logging
- ✅ IP address tracking
- ✅ Secure file naming

## Testing Workflows

### Employee Workflow
1. Register/Login
2. View leave balance
3. Check available leave types
4. Apply for leave
5. Upload supporting document
6. Monitor status
7. Cancel if needed

### Manager Workflow
1. Login as manager
2. View pending approvals
3. Review employee details
4. Add approval comments
5. Approve/reject
6. View team calendar

### Admin Workflow
1. Login as admin
2. Create new leave types
3. Set employee balances
4. View statistics
5. Generate reports
6. Manage users

## Performance Considerations

- Pagination support for large datasets
- Database indexing on frequently queried fields
- JWT token caching
- File upload size limits
- Query optimization with relationships

## Scalability Features

- Stateless API design
- JWT-based authentication
- Database relationship management
- File upload directory structure
- Audit logging for tracking

## Error Handling

- Comprehensive error messages
- HTTP status codes
- Validation error details
- Toast notifications (frontend)
- Audit trail (backend)

## Future Enhancements

- Calendar view for leaves
- Holiday management
- Leave carry-over rules
- Multi-level approval workflows
- Mobile application
- Advanced analytics
- Integration with payroll system
- Email reminder automation
- Bulk operations
- Export reports (PDF/CSV)

## Support & Documentation

- **API Docs**: `docs/API_DOCUMENTATION.md`
- **Database Schema**: `docs/DATABASE_SCHEMA.md`
- **Setup Guide**: `docs/SETUP_GUIDE.md`
- **Implementation Details**: `IMPLEMENTATION_GUIDE.md`

## Completion Status

✅ **Phase 3 (Days 7-10): COMPLETE**

### Day 7: Backend Leave Module
- ✅ Database schema design
- ✅ Role-based access control
- ✅ Leave approval workflow
- ✅ Business logic implementation

### Day 8: Email & File Management
- ✅ Email service integration
- ✅ Email templates
- ✅ File upload system
- ✅ Document management

### Day 9: React Frontend Dashboards
- ✅ Employee dashboard
- ✅ Manager dashboard
- ✅ Admin dashboard
- ✅ Authentication and routing

---

**Project Status**: Ready for development and testing
**Last Updated**: 23 March 2026
**Version**: 1.0.0
