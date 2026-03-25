import api from './api';

export interface LeaveType {
  id: number;
  name: string;
  description: string;
  max_days_per_year: number;
  requires_document: boolean;
}

export interface LeaveBalance {
  id: number;
  leave_type: string;
  total_available: number;
  used: number;
  remaining: number;
  year: number;
}

export interface LeaveRequest {
  id: number;
  leave_type: string;
  start_date: string;
  end_date: string;
  days: number;
  reason: string;
  status: 'pending' | 'approved' | 'rejected' | 'cancelled';
  approval_comments: string | null;
  approval_date: string | null;
  created_at: string;
}

export const leaveService = {
  getLeaveTypes: () => api.get<LeaveType[]>('/leave/types'),

  getBalance: (year?: number) => {
    const params = year ? { year } : {};
    return api.get<LeaveBalance[]>('/leave/balance', { params });
  },

  applyLeave: (data: {
    leave_type_id: number;
    start_date: string;
    end_date: string;
    reason: string;
  }) => api.post<LeaveRequest>('/leave/apply', data),

  getRequests: (status?: string) => {
    const params = status ? { status } : {};
    return api.get<LeaveRequest[]>('/leave/requests', { params });
  },

  cancelLeave: (leaveId: number) =>
    api.post(`/leave/cancel/${leaveId}`),

  getPendingApprovals: () =>
    api.get('/leave/pending'),

  approveLeave: (leaveId: number, comments?: string) =>
    api.post(`/leave/approve/${leaveId}`, { comments }),

  rejectLeave: (leaveId: number, comments?: string) =>
    api.post(`/leave/reject/${leaveId}`, { comments }),
};
