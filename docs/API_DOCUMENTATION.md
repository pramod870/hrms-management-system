# API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication
All endpoints except `/auth/register` and `/auth/login` require a JWT token in the Authorization header:
```
Authorization: Bearer <access_token>
```

## Endpoints

### Authentication

#### Register User
**POST** `/auth/register`
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123",
  "first_name": "John",
  "last_name": "Doe"
}
```

#### Login
**POST** `/auth/login`
```json
{
  "username": "john_doe",
  "password": "securepass123"
}
```

#### Get Profile
**GET** `/auth/profile`

#### Change Password
**POST** `/auth/change-password`
```json
{
  "old_password": "currentpass",
  "new_password": "newpass123"
}
```

### Leave Management

#### Get Leave Types
**GET** `/leave/types`

#### Get Leave Balance
**GET** `/leave/balance?year=2026`

#### Apply for Leave
**POST** `/leave/apply`
```json
{
  "leave_type_id": 1,
  "start_date": "2026-04-15",
  "end_date": "2026-04-17",
  "reason": "Personal leave"
}
```

#### Get Leave Requests
**GET** `/leave/requests?status=approved`

#### Cancel Leave
**POST** `/leave/cancel/<leave_id>`

#### Get Pending Approvals (Manager)
**GET** `/leave/pending`

#### Approve Leave (Manager)
**POST** `/leave/approve/<leave_id>`
```json
{
  "comments": "Approved"
}
```

#### Reject Leave (Manager)
**POST** `/leave/reject/<leave_id>`
```json
{
  "comments": "Need to cover shift"
}
```

### File Management

#### Upload Document
**POST** `/files/upload`
Content-Type: multipart/form-data
- file: (binary)
- leave_request_id: (optional)

#### Download Document
**GET** `/files/download/<document_id>`

#### Delete Document
**DELETE** `/files/delete/<document_id>`

#### Get Leave Documents
**GET** `/files/leave-documents/<leave_id>`

### Admin

#### Get Users
**GET** `/admin/users?page=1&per_page=10&role=employee`

#### Get Leave Types
**GET** `/admin/leave-types`

#### Create Leave Type
**POST** `/admin/leave-types`
```json
{
  "name": "Sick Leave",
  "description": "For medical emergencies",
  "max_days_per_year": 10,
  "requires_document": true
}
```

#### Set Leave Balance
**POST** `/admin/leave-balance/<user_id>`
```json
{
  "leave_type_id": 1,
  "total_available": 20,
  "year": 2026
}
```

#### Get Leave Statistics
**GET** `/admin/reports/leave-statistics?year=2026`

#### Deactivate User
**POST** `/admin/deactivate-user/<user_id>`

## Error Responses
All errors follow this format:
```json
{
  "success": false,
  "message": "Error message",
  "errors": []
}
```

## Status Codes
- 200: Success
- 201: Created
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Internal Server Error
