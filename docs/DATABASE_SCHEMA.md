# Database Schema

## Tables

### Users
```sql
CREATE TABLE users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username VARCHAR(80) UNIQUE NOT NULL,
  email VARCHAR(120) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  first_name VARCHAR(100),
  last_name VARCHAR(100),
  role ENUM('admin', 'manager', 'employee') DEFAULT 'employee',
  department VARCHAR(100),
  manager_id INTEGER FOREIGN KEY,
  is_active BOOLEAN DEFAULT TRUE,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Leave Types
```sql
CREATE TABLE leave_types (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name VARCHAR(50) UNIQUE NOT NULL,
  description TEXT,
  max_days_per_year INTEGER DEFAULT 10,
  requires_document BOOLEAN DEFAULT FALSE,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Leave Requests
```sql
CREATE TABLE leave_requests (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  employee_id INTEGER NOT NULL FOREIGN KEY,
  leave_type_id INTEGER NOT NULL FOREIGN KEY,
  start_date DATE NOT NULL,
  end_date DATE NOT NULL,
  reason TEXT NOT NULL,
  status ENUM('pending', 'approved', 'rejected', 'cancelled') DEFAULT 'pending',
  approved_by INTEGER FOREIGN KEY,
  approval_comments TEXT,
  approval_date DATETIME,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Documents
```sql
CREATE TABLE documents (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  employee_id INTEGER NOT NULL FOREIGN KEY,
  leave_request_id INTEGER FOREIGN KEY,
  file_name VARCHAR(255) NOT NULL,
  file_path VARCHAR(500) NOT NULL,
  file_size INTEGER,
  file_type VARCHAR(50),
  uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Leave Balances
```sql
CREATE TABLE leave_balances (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  employee_id INTEGER NOT NULL UNIQUE FOREIGN KEY,
  leave_type_id INTEGER NOT NULL FOREIGN KEY,
  total_available INTEGER DEFAULT 0,
  used INTEGER DEFAULT 0,
  remaining INTEGER DEFAULT 0,
  year INTEGER NOT NULL,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Audit Logs
```sql
CREATE TABLE audit_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL FOREIGN KEY,
  action VARCHAR(100) NOT NULL,
  entity_type VARCHAR(50) NOT NULL,
  entity_id INTEGER NOT NULL,
  details JSON,
  ip_address VARCHAR(50),
  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Relationships

- Users → LeaveRequests (1-to-Many)
- Users → Documents (1-to-Many)
- LeaveTypes → LeaveRequests (1-to-Many)
- LeaveRequests → Documents (1-to-Many)
- Users → LeaveBalances (1-to-Many)

## Indexes

- users(username, email)
- leave_requests(employee_id, status)
- leave_requests(created_at)
- documents(leave_request_id)
- leave_balances(employee_id, year)
- audit_logs(timestamp)
