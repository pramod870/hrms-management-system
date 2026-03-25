import api from './api';

export interface Document {
  id: number;
  file_name: string;
  file_size: number;
  file_type: string;
  uploaded_at: string;
}

export const fileService = {
  uploadFile: (file: File, leaveRequestId?: number) => {
    const formData = new FormData();
    formData.append('file', file);
    if (leaveRequestId) {
      formData.append('leave_request_id', leaveRequestId.toString());
    }
    return api.post<Document>('/files/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },

  downloadFile: (documentId: number) =>
    api.get(`/files/download/${documentId}`, { responseType: 'blob' }),

  deleteFile: (documentId: number) =>
    api.delete(`/files/delete/${documentId}`),

  getLeaveDocuments: (leaveId: number) =>
    api.get<Document[]>(`/files/leave-documents/${leaveId}`),
};
