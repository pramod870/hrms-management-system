from flask import Blueprint, request, jsonify, current_app, send_file
from werkzeug.utils import secure_filename
import os
from datetime import datetime
from app.middleware import token_required, get_current_user
from app.utils import error_response, success_response, allowed_file, generate_secure_filename
from app.models import Document, LeaveRequest
from app import db

bp = Blueprint('file', __name__, url_prefix='/api/files')

@bp.route('/upload', methods=['POST'])
@token_required
def upload_file():
    """Upload a supporting document"""
    try:
        user_id = current_user.id if (current_user := get_current_user()) else None
        
        if not user_id:
            return error_response('User not authenticated', 401)
        
        if 'file' not in request.files:
            return error_response('No file provided', 400)
        
        file = request.files['file']
        
        if file.filename == '':
            return error_response('No file selected', 400)
        
        if not allowed_file(file.filename):
            return error_response('File type not allowed', 400)
        
        # Check file size
        file.seek(0, os.SEEK_END)
        file_size = file.tell()
        file.seek(0)
        
        if file_size > current_app.config['MAX_CONTENT_LENGTH']:
            return error_response('File size exceeds maximum allowed', 400)
        
        # Generate secure filename
        secure_name = generate_secure_filename(file.filename)
        upload_folder = current_app.config['UPLOAD_FOLDER']
        
        # Create upload folder if not exists
        os.makedirs(upload_folder, exist_ok=True)
        
        file_path = os.path.join(upload_folder, secure_name)
        file.save(file_path)
        
        # Store file info in database
        leave_request_id = request.form.get('leave_request_id', type=int)
        
        document = Document(
            employee_id=user_id,
            leave_request_id=leave_request_id,
            file_name=file.filename,
            file_path=secure_name,
            file_size=file_size,
            file_type=file.filename.rsplit('.', 1)[1].lower() if '.' in file.filename else ''
        )
        
        db.session.add(document)
        db.session.commit()
        
        return success_response({
            'id': document.id,
            'file_name': document.file_name,
            'file_size': document.file_size,
            'uploaded_at': document.uploaded_at.isoformat()
        }, 'File uploaded successfully', 201)
    
    except Exception as e:
        return error_response(f'Error uploading file: {str(e)}', 500)

@bp.route('/download/<int:document_id>', methods=['GET'])
@token_required
def download_file(document_id):
    """Download a document"""
    try:
        document = Document.query.get(document_id)
        
        if not document:
            return error_response('Document not found', 404)
        
        user_id = current_user.id if (current_user := get_current_user()) else None
        
        # Check access permissions
        if user_id != document.employee_id:
            # Only employees can download their own documents
            leave_request = document.leave_request
            if leave_request and leave_request.approved_by != user_id:
                return error_response('Access denied', 403)
        
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], document.file_path)
        
        if not os.path.exists(file_path):
            return error_response('File not found', 404)
        
        return send_file(
            file_path,
            download_name=document.file_name,
            as_attachment=True
        )
    
    except Exception as e:
        return error_response(f'Error downloading file: {str(e)}', 500)

@bp.route('/delete/<int:document_id>', methods=['DELETE'])
@token_required
def delete_file(document_id):
    """Delete a document"""
    try:
        document = Document.query.get(document_id)
        
        if not document:
            return error_response('Document not found', 404)
        
        user_id = current_user.id if (current_user := get_current_user()) else None
        
        if user_id != document.employee_id:
            return error_response('You can only delete your own documents', 403)
        
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], document.file_path)
        
        if os.path.exists(file_path):
            os.remove(file_path)
        
        db.session.delete(document)
        db.session.commit()
        
        return success_response(message='Document deleted successfully')
    
    except Exception as e:
        return error_response(f'Error deleting file: {str(e)}', 500)

@bp.route('/leave-documents/<int:leave_id>', methods=['GET'])
@token_required
def get_leave_documents(leave_id):
    """Get all documents for a leave request"""
    try:
        leave_request = LeaveRequest.query.get(leave_id)
        
        if not leave_request:
            return error_response('Leave request not found', 404)
        
        user_id = current_user.id if (current_user := get_current_user()) else None
        
        # Check access
        if user_id != leave_request.employee_id and user_id != leave_request.approved_by:
            return error_response('Access denied', 403)
        
        documents = Document.query.filter_by(leave_request_id=leave_id).all()
        
        data = [{
            'id': d.id,
            'file_name': d.file_name,
            'file_size': d.file_size,
            'file_type': d.file_type,
            'uploaded_at': d.uploaded_at.isoformat()
        } for d in documents]
        
        return success_response(data)
    
    except Exception as e:
        return error_response(f'Error fetching documents: {str(e)}', 500)
