# HRMS Implementation Guide - Phase 3 (Days 7-10)

## Day 7: Leave Module - Backend (Roles + Permissions Design)

### Objectives
1. Design and implement leave schema
2. Implement role-based access control (RBAC)
3. Build approval workflow API

### Tasks Completed

#### 1. Database Schema Design
- **LeaveRequest Model**: Stores leave applications with employee, dates, reason, and status
- **LeaveType Model**: Defines types (Casual, Sick, Vacation, etc.)
- **LeaveBalance Model**: Tracks available/used/remaining leave for each employee
- **User Model**: Includes role field for RBAC (admin, manager, employee)
- **Document Model**: Stores supporting documents for leave requests
- **AuditLog Model**: Records all leave-related actions

#### 2. Role-Based Access Control
```python
# Three roles implemented:
- ADMIN: Full system access
  * Create/manage leave types
  * Set employee leave balances
  * View all leave reports
  * Deactivate users

- MANAGER: Team management
  * Approve/reject team member leaves
  * View team leave calendar
  * View leave statistics for team

- EMPLOYEE: Personal leave management
  * Apply for leave
  * View own leave requests
  * Check leave balance
  * Upload supporting documents
  * Cancel pending leaves
```

#### 3. API Endpoints (Leave Module)

**Employee Endpoints:**
- `GET /api/leave/types` - Get available leave types
- `GET /api/leave/balance` - Get personal leave balance
- `POST /api/leave/apply` - Apply for leave
- `GET /api/leave/requests` - Get own leave requests
- `POST /api/leave/cancel/<id>` - Cancel pending leave

**Manager Endpoints:**
- `GET /api/leave/pending` - Get pending approvals
- `POST /api/leave/approve/<id>` - Approve leave
- `POST /api/leave/reject/<id>` - Reject leave

**Admin Endpoints:**
- All employee and manager endpoints
- `POST /admin/leave-types` - Create leave type
- `POST /admin/leave-balance/<user_id>` - Set leave balance
- `GET /admin/reports/leave-statistics` - Get statistics

#### 4. Middleware Implementation
- `@token_required`: Verify JWT token
- `@role_required(*roles)`: Check user role
- `@admin_required`: Admin-only access
- `@manager_required`: Manager or admin access
- Audit logging for all actions

---

## Day 8: Email Notifications + File Uploads

### Objectives
1. Integrate email via FastMail/SMTP
2. Send approval/rejection emails
3. Implement document upload functionality

### Tasks Completed

#### 1. Email Service Integration
**Configuration:**
- SMTP server: smtp.fastmail.com
- Secure SSL connection
- Support for HTML and plain text emails

**Email Templates:**
```python
send_leave_approval_email()      # When leave is approved
send_leave_rejection_email()     # When leave is rejected
send_leave_pending_notification() # Notify manager of pending leave
send_leave_cancelled_email()     # When approved leave is cancelled
```

**Features:**
- Professional HTML emails
- Dynamic content (employee name, dates, leave type)
- Approval comments in email
- Configurable sender address

#### 2. File Upload Service
**Endpoints:**
- `POST /api/files/upload` - Upload supporting document
- `GET /api/files/download/<id>` - Download document
- `DELETE /api/files/delete/<id>` - Delete document
- `GET /api/files/leave-documents/<id>` - Get all documents for leave

**Features:**
- File type validation (PDF, DOC, DOCX, JPG, PNG)
- File size limit: 5MB
- Secure filename generation
- Document metadata storage
- Access control (only employee and approver can view)

**Document Storage:**
- Files stored in `uploads/` directory
- Secure naming with timestamps
- Database tracking of all uploads
- Audit trail for file operations

---

## Day 9: React Frontend - Multi-Role Dashboard

### Objectives
1. Build Employee portal (apply leave, view status)
2. Build Manager dashboard (approve/reject queue)
3. Build Admin panel (leave reports, team calendar)

### Components Created

#### 1. Authentication
**LoginPage.tsx:**
- Username/password login
- JWT token storage
- Role-based redirect
- Error handling with toast notifications

#### 2. Employee Dashboard
**EmployeeDashboard.tsx:**
- View all leave requests with filters
- Filter by status (pending, approved, rejected)
- Apply for new leave button
- Cancel pending leaves
- Status badges (pending: yellow, approved: green, rejected: red)
- Leave details: dates, leave type, days, reason

#### 3. Manager Dashboard
**ManagerDashboard.tsx:**
- View pending leave requests from team
- Employee information display
- Leave details in card format
- Approve/Reject with modal
- Add comments during approval/rejection
- Real-time updates after action

#### 4. Admin Dashboard
**AdminDashboard.tsx:**
- Leave statistics by year
- Total employees, available, used, and remaining days
- Leave type breakdown
- Manage leave types button
- Year filter for statistics
- View all statistics in organized cards

### Services Created

**API Services:**
- `auth.ts` - Authentication service
- `leave.ts` - Leave management service
- `file.ts` - File upload/download service
- `admin.ts` - Admin operations service
- `api.ts` - Axios instance with JWT interceptors

**Features:**
- JWT token management
- Automatic token refresh
- Error handling and toast notifications
- Request/response interceptors
- Type-safe API calls with TypeScript

### UI Components
- Responsive design with Tailwind CSS
- Status badges with color coding
- Loading states
- Error handling
- Modal dialogs for actions
- Table layouts for data display
- Filter buttons and controls

---

## Project Structure

```
HRMS/
├── backend/
│   ├── app/
│   │   ├── __init__.py           # App factory, extensions
│   │   ├── config.py             # Configuration classes
│   │   ├── models.py             # Database models
│   │   ├── schemas.py            # Marshmallow schemas
│   │   ├── middleware.py         # Auth decorators, RBAC
│   │   ├── utils.py              # Utility functions
│   │   ├── services.py           # Business logic
│   │   ├── email_service.py      # Email templates
│   │   └── routes/
│   │       ├── auth_routes.py    # /api/auth/*
│   │       ├── leave_routes.py   # /api/leave/*
│   │       ├── admin_routes.py   # /api/admin/*
│   │       └── file_routes.py    # /api/files/*
│   ├── requirements.txt
│   ├── .env.example
│   └── run.py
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
│   │   ├── App.tsx
│   │   └── index.tsx
│   ├── package.json
│   └── tsconfig.json
└── docs/
    ├── API_DOCUMENTATION.md
    ├── DATABASE_SCHEMA.md
    └── SETUP_GUIDE.md
```

---

## Key Features Implemented

### Backend
✅ User authentication with JWT
✅ Role-based access control (3 roles)
✅ Leave request management
✅ Leave balance tracking
✅ Email notifications (approval, rejection, cancellation)
✅ File upload with document management
✅ Audit logging for all actions
✅ Business logic for leave approval workflow
✅ Data validation with Marshmallow
✅ Error handling and responses

### Frontend
✅ React with TypeScript
✅ React Router for navigation
✅ Protected routes based on roles
✅ Employee dashboard with leave management
✅ Manager dashboard with approval queue
✅ Admin dashboard with statistics
✅ API service layer
✅ JWT token management
✅ Toast notifications for user feedback
✅ Responsive UI with Tailwind CSS

---

## Quick Start

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your configuration
python run.py
```

### Frontend
```bash
cd frontend
npm install
npm start
```

### Access
- Login: http://localhost:3000/login
- Backend API: http://localhost:5000/api

---

## Testing Scenarios

### Scenario 1: Employee Applies for Leave
1. Employee logs in
2. Navigate to "Apply for Leave"
3. Fill leave details
4. Upload supporting document
5. Submit
6. Manager receives notification email
7. View in "Pending" status

### Scenario 2: Manager Approves Leave
1. Manager logs in
2. View pending approvals
3. Click approve/reject
4. Add comments
5. Submit
6. Employee receives approval email
7. Leave status updates to approved
8. Leave balance automatically updated

### Scenario 3: Admin Manages System
1. Admin logs in
2. View leave statistics
3. Create new leave type
4. Set employee leave balance
5. View audit logs
6. Deactivate inactive users

---

## Next Steps (Days 11+)

Possible enhancements:
- Calendar view for leave requests
- Team calendar with all approved leaves
- Leave policy management
- Holiday calendar integration
- Mobile app
- Advanced reporting and analytics
- Email reminders for pending approvals
- Leave request workflow with multiple approvers
- Leave types with custom configurations
- Employee self-service portal enhancements

---

## Notes
- All timestamps are in UTC
- Business days exclude weekends (Monday-Friday)
- Role-based access is enforced at all levels
- All operations are logged for audit trail
- Email notifications are sent asynchronously
- File uploads are validated for security
