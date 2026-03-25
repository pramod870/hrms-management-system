from flask import current_app
from flask_mail import Mail, Message
import os

mail = Mail()

def send_email(to, subject, body, html_body=None, attachments=None):
    """Send email"""
    try:
        msg = Message(
            subject=subject,
            recipients=[to] if isinstance(to, str) else to,
            body=body,
            html=html_body
        )
        
        if attachments:
            for filename, data in attachments.items():
                msg.attach(filename, "application/octet-stream", data)
        
        mail.send(msg)
        return True
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return False

def send_leave_approval_email(employee_email, employee_name, leave_type, start_date, end_date, days, comments=None):
    """Send leave approval email"""
    subject = f"Leave Request Approved - {leave_type}"
    
    body = f"""
Dear {employee_name},

Your leave request has been approved.

Leave Details:
- Leave Type: {leave_type}
- Start Date: {start_date}
- End Date: {end_date}
- Total Days: {days}

{f'Approver Comments: {comments}' if comments else ''}

Please ensure you have completed all pending tasks before your leave.

Best regards,
HR Management System
    """
    
    html_body = f"""
<html>
<body>
<h2>Leave Request Approved</h2>
<p>Dear {employee_name},</p>
<p>Your leave request has been <strong>approved</strong>.</p>

<h3>Leave Details:</h3>
<ul>
    <li><strong>Leave Type:</strong> {leave_type}</li>
    <li><strong>Start Date:</strong> {start_date}</li>
    <li><strong>End Date:</strong> {end_date}</li>
    <li><strong>Total Days:</strong> {days}</li>
</ul>

{f'<p><strong>Approver Comments:</strong> {comments}</p>' if comments else ''}

<p>Please ensure you have completed all pending tasks before your leave.</p>

<p>Best regards,<br>HR Management System</p>
</body>
</html>
    """
    
    return send_email(employee_email, subject, body, html_body)

def send_leave_rejection_email(employee_email, employee_name, leave_type, start_date, end_date, reason=None):
    """Send leave rejection email"""
    subject = f"Leave Request Rejected - {leave_type}"
    
    body = f"""
Dear {employee_name},

Unfortunately, your leave request has been rejected.

Leave Details:
- Leave Type: {leave_type}
- Requested Start Date: {start_date}
- Requested End Date: {end_date}

{f'Reason: {reason}' if reason else 'For more details, please contact your manager.'}

Please feel free to apply for alternative dates.

Best regards,
HR Management System
    """
    
    html_body = f"""
<html>
<body>
<h2>Leave Request Rejected</h2>
<p>Dear {employee_name},</p>
<p>Unfortunately, your leave request has been <strong>rejected</strong>.</p>

<h3>Leave Details:</h3>
<ul>
    <li><strong>Leave Type:</strong> {leave_type}</li>
    <li><strong>Requested Start Date:</strong> {start_date}</li>
    <li><strong>Requested End Date:</strong> {end_date}</li>
</ul>

{f'<p><strong>Reason:</strong> {reason}</p>' if reason else '<p>For more details, please contact your manager.</p>'}

<p>Please feel free to apply for alternative dates.</p>

<p>Best regards,<br>HR Management System</p>
</body>
</html>
    """
    
    return send_email(employee_email, subject, body, html_body)

def send_leave_pending_notification(manager_email, manager_name, employee_name, leave_type, start_date, end_date, days):
    """Send pending leave notification to manager"""
    subject = f"New Leave Request - {employee_name}"
    
    body = f"""
Dear {manager_name},

A new leave request has been submitted for your approval.

Employee: {employee_name}
Leave Type: {leave_type}
Start Date: {start_date}
End Date: {end_date}
Total Days: {days}

Please review and approve/reject the request in the system.

Best regards,
HR Management System
    """
    
    html_body = f"""
<html>
<body>
<h2>New Leave Request Pending Approval</h2>
<p>Dear {manager_name},</p>
<p>A new leave request has been submitted for your approval.</p>

<h3>Leave Details:</h3>
<ul>
    <li><strong>Employee:</strong> {employee_name}</li>
    <li><strong>Leave Type:</strong> {leave_type}</li>
    <li><strong>Start Date:</strong> {start_date}</li>
    <li><strong>End Date:</strong> {end_date}</li>
    <li><strong>Total Days:</strong> {days}</li>
</ul>

<p><a href="#">Click here to review the request</a></p>

<p>Best regards,<br>HR Management System</p>
</body>
</html>
    """
    
    return send_email(manager_email, subject, body, html_body)

def send_leave_cancelled_email(employee_email, employee_name, leave_type, start_date, end_date):
    """Send leave cancellation email"""
    subject = f"Leave Cancelled - {leave_type}"
    
    body = f"""
Dear {employee_name},

Your approved leave has been cancelled.

Leave Details:
- Leave Type: {leave_type}
- Start Date: {start_date}
- End Date: {end_date}

If you did not request this cancellation, please contact HR immediately.

Best regards,
HR Management System
    """
    
    html_body = f"""
<html>
<body>
<h2>Leave Cancelled</h2>
<p>Dear {employee_name},</p>
<p>Your approved leave has been <strong>cancelled</strong>.</p>

<h3>Leave Details:</h3>
<ul>
    <li><strong>Leave Type:</strong> {leave_type}</li>
    <li><strong>Start Date:</strong> {start_date}</li>
    <li><strong>End Date:</strong> {end_date}</li>
</ul>

<p>If you did not request this cancellation, please contact HR immediately.</p>

<p>Best regards,<br>HR Management System</p>
</body>
</html>
    """
    
    return send_email(employee_email, subject, body, html_body)
