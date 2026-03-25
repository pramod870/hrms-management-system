import api from './api';

export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  role: 'employee' | 'manager' | 'admin';
  department: string;
}

export interface AuthResponse {
  user: User;
  access_token: string;
}

export const authService = {
  register: (data: {
    username: string;
    email: string;
    password: string;
    first_name?: string;
    last_name?: string;
  }) => api.post<AuthResponse>('/auth/register', data),

  login: (username: string, password: string) =>
    api.post<AuthResponse>('/auth/login', { username, password }),

  getProfile: () => api.get<User>('/auth/profile'),

  changePassword: (oldPassword: string, newPassword: string) =>
    api.post('/auth/change-password', { old_password: oldPassword, new_password: newPassword }),
};
