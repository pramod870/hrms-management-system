# 📊 HRMS Project - Visual Overview

## 🏗️ Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                       USER INTERFACE (React)                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │  LoginPage   │  │  Employee    │  │  Manager Dashboard   │  │
│  │              │→ │  Dashboard   │→ │  ┌─────────────────┐ │  │
│  └──────────────┘  └──────────────┘  │  │ Pending Queue   │ │  │
│                                        │  │ Approve/Reject │ │  │
│                        ┌──────────────→│  │ Add Comments   │ │  │
│                        │              │  └─────────────────┘ │  │
│                        │              └──────────────────────┘  │
│                        │                                        │
│                        │          ┌────────────────────┐        │
│                        └─→        │ Admin Dashboard    │        │
│                                   │ • Statistics       │        │
│                                   │ • Leave Types      │        │
│                                   │ • Set Balance      │        │
│                                   └────────────────────┘        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
         │                               │
         │  AXIOS HTTP CLIENT           │
         │  (JWT Token in Header)       │
         ↓                               ↓
┌─────────────────────────────────────────────────────────────────┐
│                    REST API (Flask) - 23 Endpoints              │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────┐  │
│  │ Auth Routes (4)  │  │ Leave Routes(8)  │  │File Routes(5)│  │
│  │ • Register       │  │ • Apply          │  │ • Upload     │  │
│  │ • Login          │  │ • Get Requests   │  │ • Download   │  │
│  │ • Profile        │  │ • Approve        │  │ • Delete     │  │
│  │ • Change Pass    │  │ • Reject         │  │              │  │
│  └──────────────────┘  └──────────────────┘  └──────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │           Admin Routes (6)                              │   │
│  │ • User Management • Leave Types • Statistics • Balance   │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
         │                               │
         │  SQLALCHEMY ORM              │
         │  (Query Builder)             │
         ↓                               ↓
┌─────────────────────────────────────────────────────────────────┐
│                    DATABASE (PostgreSQL)                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ TABLE: users                                            │    │
│  │ ├─ id, username, email, password_hash                  │    │
│  │ ├─ role: admin, manager, employee                      │    │
│  │ └─ relationships → leave_requests, documents           │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐      │
│  │leave_requests│  │leave_balance │  │documents         │      │
│  │              │  │              │  │                  │      │
│  │id            │  │employee_id   │  │id                │      │
│  │employee_id   │  │leave_type_id │  │employee_id       │      │
│  │start_date    │  │total_available  │file_name         │      │
│  │end_date      │  │used          │  │file_path         │      │
│  │status        │  │remaining     │  │uploaded_at       │      │
│  │approved_by   │  └──────────────┘  └──────────────────┘      │
│  └──────────────┘                                               │
│                                                                  │
│  ┌──────────────────┐  ┌──────────────────────────────────┐     │
│  │leave_types       │  │audit_logs                        │     │
│  │                  │  │                                  │     │
│  │id                │  │user_id, action, entity_type     │     │
│  │name              │  │entity_id, timestamp, ip_address │     │
│  │max_days_per_year │  └──────────────────────────────────┘     │
│  └──────────────────┘                                           │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                    │
                    │ SMTP Connection
                    ↓
            ┌──────────────┐
            │ FastMail/SMTP │ → Email Notifications
            └──────────────┘
```

## 🔄 Data Flow: Leave Request Process

```
┌─────────────────────────────────────────────────────────────┐
│ EMPLOYEE APPLIES FOR LEAVE                                  │
└─────────────────────────────────────────────────────────────┘
           │
           ↓
    Employee Dashboard
    • Select leave type
    • Choose dates
    • Add reason
    • Upload document
           │
           ↓
    POST /api/leave/apply
           │
           ↓
    Backend Validation
    • Check leave balance
    • Validate dates
    • Check conflicts
           │
           ↓
    Create LeaveRequest (Status: PENDING)
    Update AuditLog
    Return response
           │
           ↓
┌─────────────────────────────────────────────────────────────┐
│ MANAGER REVIEWS & APPROVES                                  │
└─────────────────────────────────────────────────────────────┘
           │
           ↓
    Manager Dashboard
    • View pending queue
    • Review employee details
    • Check dates and reason
    • Review documents
           │
           ↓ Approve
    POST /api/leave/approve/{id}
           │
           ↓
    Update LeaveRequest (Status: APPROVED)
    Update LeaveBalance (Deduct days)
    Create AuditLog entry
    Send Email Notification
    Return response
           │
           ↓
┌─────────────────────────────────────────────────────────────┐
│ EMPLOYEE RECEIVES CONFIRMATION                              │
└─────────────────────────────────────────────────────────────┘
           │
           ↓
    Email: "Leave Request Approved"
    • Leave dates
    • Total days approved
    • Manager comments (if any)
           │
           ↓
    Employee Dashboard
    • View request status: APPROVED
    • See approval date
    • See remaining balance
```

## 🔐 Authentication & Authorization Flow

```
┌──────────────────────────────┐
│  1. USER SUBMITS CREDENTIALS │
│     username, password       │
└──────────────────────────────┘
           │
           ↓ POST /api/auth/login
┌──────────────────────────────┐
│  2. BACKEND VALIDATES        │
│  • Hash password             │
│  • Check against DB          │
│  • Verify user active        │
└──────────────────────────────┘
           │
           ↓ Success
┌──────────────────────────────┐
│  3. GENERATE JWT TOKEN       │
│  • User ID payload           │
│  • Sign with secret key      │
│  • Set expiration            │
└──────────────────────────────┘
           │
           ↓ Return
┌──────────────────────────────┐
│  4. FRONTEND STORES TOKEN    │
│  • localStorage              │
│  • Set in axios headers      │
└──────────────────────────────┘
           │
           ↓ Next Request
┌──────────────────────────────┐
│  5. SEND WITH AUTH HEADER    │
│  Authorization: Bearer token │
└──────────────────────────────┘
           │
           ↓ Backend receives
┌──────────────────────────────┐
│  6. VERIFY TOKEN             │
│  • Extract from header       │
│  • Verify signature          │
│  • Check expiration          │
│  • Get user from payload     │
└──────────────────────────────┘
           │
           ├─ Invalid/Expired
           │  ↓ Redirect to login
           │
           └─ Valid
              ↓
┌──────────────────────────────┐
│  7. CHECK ROLE PERMISSIONS   │
│  @role_required('manager')   │
│  @admin_required             │
└──────────────────────────────┘
           │
           ├─ Insufficient
           │  ↓ 403 Forbidden
           │
           └─ Sufficient
              ↓
┌──────────────────────────────┐
│  8. EXECUTE ENDPOINT         │
│  Process request             │
│  Return response             │
└──────────────────────────────┘
```

## 📊 File Organization Tree

```
HRMS/
│
├── 📄 Documentation (9 files)
│   ├── README.md                     (Project overview)
│   ├── INDEX.md                      (Navigation hub)
│   ├── PROJECT_SUMMARY.md            (2000+ lines)
│   ├── IMPLEMENTATION_GUIDE.md       (Day 7-9 details)
│   ├── QUICK_REFERENCE.md            (Quick lookup)
│   ├── FILE_INVENTORY.md             (File listing)
│   ├── COMPLETION_CHECKLIST.md       (Verification)
│   ├── DELIVERY_SUMMARY.md           (This summary)
│   └── docs/
│       ├── API_DOCUMENTATION.md      (API reference)
│       ├── DATABASE_SCHEMA.md        (Schema details)
│       └── SETUP_GUIDE.md            (Installation)
│
├── 🔧 Backend/ (Python)
│   ├── run.py                        (Entry point)
│   ├── requirements.txt              (Dependencies)
│   ├── .env.example                  (Config template)
│   └── app/
│       ├── __init__.py               (App factory)
│       ├── config.py                 (Configuration)
│       ├── models.py                 (6 database models)
│       ├── schemas.py                (10 validation schemas)
│       ├── services.py               (Business logic)
│       ├── middleware.py             (RBAC decorators)
│       ├── utils.py                  (Helper functions)
│       ├── email_service.py          (4 email templates)
│       └── routes/                   (API endpoints)
│           ├── auth_routes.py        (4 endpoints)
│           ├── leave_routes.py       (8 endpoints)
│           ├── admin_routes.py       (6 endpoints)
│           └── file_routes.py        (5 endpoints)
│
└── ⚛️  Frontend/ (React/TypeScript)
    ├── package.json                  (NPM config)
    ├── tsconfig.json                 (TypeScript config)
    └── src/
        ├── App.tsx                   (Main app with routing)
        ├── index.tsx                 (Entry point)
        ├── pages/                    (4 page components)
        │   ├── LoginPage.tsx         (Authentication)
        │   ├── EmployeeDashboard.tsx (Employee portal)
        │   ├── ManagerDashboard.tsx  (Manager queue)
        │   └── AdminDashboard.tsx    (Admin stats)
        └── services/                 (5 API services)
            ├── api.ts                (Axios setup)
            ├── auth.ts               (Auth API)
            ├── leave.ts              (Leave API)
            ├── file.ts               (File API)
            └── admin.ts              (Admin API)
```

## 🔄 Component Hierarchy

```
App.tsx
│
├─ <Router>
│  │
│  ├─ Routes
│  │  │
│  │  ├─ Route: /login
│  │  │  └─ <LoginPage/>
│  │  │
│  │  ├─ Route: /employee/dashboard
│  │  │  └─ <ProtectedRoute role="employee">
│  │  │     └─ <EmployeeDashboard/>
│  │  │        ├─ Status Filter Buttons
│  │  │        ├─ Leave Table
│  │  │        ├─ Action Buttons
│  │  │        └─ Cancel Modal
│  │  │
│  │  ├─ Route: /manager/dashboard
│  │  │  └─ <ProtectedRoute role="manager">
│  │  │     └─ <ManagerDashboard/>
│  │  │        ├─ Pending Queue Cards
│  │  │        ├─ Employee Info
│  │  │        ├─ Leave Details
│  │  │        ├─ Action Buttons
│  │  │        └─ Action Modal
│  │  │
│  │  └─ Route: /admin/dashboard
│  │     └─ <ProtectedRoute role="admin">
│  │        └─ <AdminDashboard/>
│  │           ├─ Statistics Cards
│  │           ├─ Year Filter
│  │           ├─ Leave Type Table
│  │           └─ Actions
│  │
│  └─ <Toaster/> (Notifications)
```

## 🎯 User Journey Maps

### Employee Journey
```
START
  ↓
[Login Page]
  ↓ (Correct credentials)
[Employee Dashboard] ← Default view
  │
  ├─→ View Leave Balance
  │   ↓
  │   [Leave Balance Card]
  │
  ├─→ View History
  │   ↓
  │   Filter by Status (All/Pending/Approved/Rejected)
  │   ↓
  │   [Leave Requests Table]
  │
  ├─→ Apply for Leave
  │   ↓
  │   [Apply Form Page]
  │   ├─ Select Leave Type
  │   ├─ Choose Start Date
  │   ├─ Choose End Date
  │   ├─ Enter Reason
  │   ├─ Upload Document
  │   └─ Submit
  │   ↓
  │   [Confirmation: PENDING]
  │
  ├─→ Monitor Status
  │   ↓
  │   [Real-time Status Updates]
  │   ├─ PENDING → Waiting for approval
  │   ├─ APPROVED → Ready for leave
  │   └─ REJECTED → Try again
  │
  └─→ Cancel Leave
      ↓
      [If status is PENDING]
      ↓
      [Confirmation Modal]
      ↓
      [Cancelled]
```

### Manager Journey
```
START
  ↓
[Login Page]
  ↓ (Manager credentials)
[Manager Dashboard] ← Default view
  │
  ├─→ View Pending Queue
  │   ↓
  │   [Pending Leaves Grid]
  │   ├─ Employee Name
  │   ├─ Email
  │   ├─ Leave Type
  │   ├─ Dates
  │   └─ Reason
  │
  ├─→ Approve Leave
  │   ↓
  │   [Click Approve Button]
  │   ↓
  │   [Action Modal Opens]
  │   ├─ Add Comments (Optional)
  │   ├─ Confirm Approve
  │   ↓
  │   [Status: APPROVED]
  │   └─ Employee Receives Email
  │
  ├─→ Reject Leave
  │   ↓
  │   [Click Reject Button]
  │   ↓
  │   [Action Modal Opens]
  │   ├─ Add Reason (Optional)
  │   ├─ Confirm Reject
  │   ↓
  │   [Status: REJECTED]
  │   └─ Employee Receives Email
  │
  └─→ View Team Calendar
      ↓
      [Team Leave Calendar]
      └─ All approved leaves
```

### Admin Journey
```
START
  ↓
[Login Page]
  ↓ (Admin credentials)
[Admin Dashboard] ← Default view
  │
  ├─→ View Statistics
  │   ↓
  │   [Stats Cards]
  │   ├─ Total Employees
  │   ├─ Total Available Days
  │   ├─ Used Days
  │   └─ Remaining Days
  │   ↓
  │   [Leave Type Breakdown Table]
  │
  ├─→ Manage Leave Types
  │   ├─ View All Types
  │   └─ Create New Type
  │       ↓
  │       [Form with:
  │        - Name
  │        - Description
  │        - Max Days/Year
  │        - Requires Document?]
  │
  ├─→ Set Employee Balance
  │   ↓
  │   [Select Employee]
  │   ↓
  │   [Select Leave Type]
  │   ↓
  │   [Enter Total Days]
  │   ↓
  │   [Save]
  │
  └─→ View Reports
      ↓
      [Statistics by Year]
      └─ Breakdown by Leave Type
```

## 📈 System Scalability

```
SINGLE USER
├─ 1 employee
├─ 1 leave request
└─ Instant response

SMALL TEAM (10-50 users)
├─ Multiple employees
├─ Multiple managers
├─ Daily leave requests
├─ Response: ~100ms

MEDIUM ORGANIZATION (50-500 users)
├─ Multiple departments
├─ Multiple managers
├─ Frequent requests
├─ Pagination needed
├─ Caching recommended
└─ Response: ~200-300ms

LARGE ORGANIZATION (500+ users)
├─ Complex hierarchy
├─ Bulk operations
├─ Advanced filtering
├─ Database optimization
├─ Load balancing
└─ Response: ~300-500ms
```

---

## 🎓 Quick Feature Matrix

| Feature | Employee | Manager | Admin |
|---------|----------|---------|-------|
| **Leave Management** | | | |
| Apply for Leave | ✅ | ✅ | ✅ |
| View Own Requests | ✅ | ✅ | ✅ |
| Cancel Pending | ✅ | ✅ | ✅ |
| Check Balance | ✅ | ✅ | ✅ |
| **Approval Workflow** | | | |
| View Pending | ❌ | ✅ | ✅ |
| Approve Leave | ❌ | ✅ | ✅ |
| Reject Leave | ❌ | ✅ | ✅ |
| Add Comments | ❌ | ✅ | ✅ |
| **Management** | | | |
| Manage Leave Types | ❌ | ❌ | ✅ |
| Set Balances | ❌ | ❌ | ✅ |
| View Statistics | ❌ | ❌ | ✅ |
| Manage Users | ❌ | ❌ | ✅ |
| **Files** | | | |
| Upload Files | ✅ | ✅ | ✅ |
| Download Files | ✅ | ✅ | ✅ |
| Delete Files | ✅ | ✅ | ✅ |

---

**Status**: ✅ Complete & Ready
**Last Updated**: 23 March 2026
