# Setup Guide

## Prerequisites
- Python 3.8+
- Node.js 16+
- PostgreSQL 12+ (or SQLite for development)
- FastMail account (or SMTP server)

## Backend Setup

### 1. Virtual Environment
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Configuration
```bash
cp .env.example .env
```

Edit `.env` with your configuration:
```
DATABASE_URL=postgresql://user:password@localhost:5432/hrms_db
JWT_SECRET_KEY=your-secret-key
MAIL_SERVER=smtp.fastmail.com
MAIL_PORT=465
MAIL_USERNAME=your-email@fastmail.com
MAIL_PASSWORD=your-app-password
```

### 4. Database Setup
```bash
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
```

### 5. Seed Initial Data (Optional)
```bash
# Create default leave types
# From Python shell:
>>> from app.models import LeaveType, db
>>> db.session.add_all([
...     LeaveType(name='Casual Leave', max_days_per_year=12),
...     LeaveType(name='Sick Leave', max_days_per_year=8, requires_document=True),
...     LeaveType(name='Vacation', max_days_per_year=20),
... ])
>>> db.session.commit()
```

### 6. Run Backend Server
```bash
python run.py
```

Server will run on `http://localhost:5000`

## Frontend Setup

### 1. Install Dependencies
```bash
cd frontend
npm install
```

### 2. Environment Configuration
```bash
# Create .env file
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env
```

### 3. Run Frontend Server
```bash
npm start
```

Application will open on `http://localhost:3000`

## Email Configuration (FastMail)

1. Go to https://www.fastmail.com
2. Login to your account
3. Settings → Security → App Passwords
4. Generate a new app password for HRMS
5. Use the generated password in `.env` as `MAIL_PASSWORD`

## API Testing

### Using cURL
```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "email": "john@example.com",
    "password": "pass123"
  }'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "password": "pass123"
  }'
```

### Using Postman
1. Import the API collection
2. Set up authentication with the JWT token from login response
3. Test endpoints

## Production Deployment

### Backend
```bash
# Use Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app

# Or with environment
export ENVIRONMENT=production
export DEBUG=False
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Frontend
```bash
npm run build
# Serve the build folder with a static server
```

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Verify DATABASE_URL in .env
- Check database credentials

### Email Not Sending
- Verify MAIL_SERVER and credentials in .env
- Enable "Less Secure App Access" if needed
- Check email logs in Flask app

### CORS Issues
- Ensure FLASK_CORS is configured
- Check frontend API URL in .env
- Verify backend origin settings

## Default Roles

- **Admin**: Full system access, manage users and leave types
- **Manager**: Approve/reject team leave requests, view team calendar
- **Employee**: Apply for leave, view own requests and balance

## Security Notes

- Always use HTTPS in production
- Keep JWT_SECRET_KEY secure
- Use strong database passwords
- Enable HTTPS for SMTP connections
- Implement rate limiting for API endpoints
- Keep dependencies updated
