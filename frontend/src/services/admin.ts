import api from './api';

export interface LeaveStatistics {
  total_employees: number;
  total_available: number;
  total_used: number;
  total_remaining: number;
  leave_types: Record<string, {
    available: number;
    used: number;
    remaining: number;
  }>;
}

export const adminService = {
  getUsers: (page = 1, perPage = 10, role?: string) => {
    const params: any = { page, per_page: perPage };
    if (role) params.role = role;
    return api.get('/admin/users', { params });
  },

  getLeaveTypes: () =>
    api.get('/admin/leave-types'),

  createLeaveType: (data: {
    name: string;
    description?: string;
    max_days_per_year?: number;
    requires_document?: boolean;
  }) => api.post('/admin/leave-types', data),

  setLeaveBalance: (userId: number, data: {
    leave_type_id: number;
    total_available: number;
    year?: number;
  }) => api.post(`/admin/leave-balance/${userId}`, data),

  getLeaveStatistics: (year?: number) => {
    const params = year ? { year } : {};
    return api.get<LeaveStatistics>('/admin/reports/leave-statistics', { params });
  },

  deactivateUser: (userId: number) =>
    api.post(`/admin/deactivate-user/${userId}`),
};
