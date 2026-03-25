# HR Leave Management System (HRMS)

A comprehensive leave management system with role-based access control, email notifications, file uploads, and multi-role dashboards.

## Phase 3: Project 2 (Days 7-10)

### Project Overview
- **Day 7**: Leave Module - Backend design with roles, permissions, and approval workflow
- **Day 8**: Email Notifications & File Uploads - FastMail/SMTP integration
- **Day 9**: React Frontend - Multi-role dashboards (Employee, Manager, Admin)

## Tech Stack
- **Backend**: Python (Flask/FastAPI)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Frontend**: React with TypeScript
- **Email**: FastMail/SMTP
- **File Storage**: Local/Cloud storage
- **Authentication**: JWT

## Project Structure
```
HRMS/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── schemas/
│   │   ├── middleware/
│   │   └── utils/
│   ├── requirements.txt
│   ├── .env.example
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.tsx
│   ├── package.json
│   └── tsconfig.json
├── docs/
│   ├── API_DOCUMENTATION.md
│   ├── DATABASE_SCHEMA.md
│   └── SETUP_GUIDE.md
└── README.md
```

## Getting Started
See [SETUP_GUIDE.md](docs/SETUP_GUIDE.md) for detailed setup instructions.
