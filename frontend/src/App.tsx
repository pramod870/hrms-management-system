import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import { LoginPage } from './pages/LoginPage';
import { EmployeeDashboard } from './pages/EmployeeDashboard';
import { ManagerDashboard } from './pages/ManagerDashboard';
import { AdminDashboard } from './pages/AdminDashboard';

const ProtectedRoute: React.FC<{ element: React.ReactElement; requiredRole?: string }> = ({
  element,
  requiredRole,
}) => {
  const user = localStorage.getItem('user');
  const token = localStorage.getItem('access_token');

  if (!token || !user) {
    return <Navigate to="/login" />;
  }

  if (requiredRole) {
    const userData = JSON.parse(user);
    if (userData.role !== requiredRole && requiredRole !== 'any') {
      return <Navigate to="/" />;
    }
  }

  return element;
};

const App: React.FC = () => {
  return (
    <Router>
      <Toaster position="top-right" />
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/" element={<Navigate to="/login" />} />

        {/* Employee Routes */}
        <Route
          path="/employee/dashboard"
          element={<ProtectedRoute element={<EmployeeDashboard />} requiredRole="employee" />}
        />

        {/* Manager Routes */}
        <Route
          path="/manager/dashboard"
          element={<ProtectedRoute element={<ManagerDashboard />} requiredRole="manager" />}
        />

        {/* Admin Routes */}
        <Route
          path="/admin/dashboard"
          element={<ProtectedRoute element={<AdminDashboard />} requiredRole="admin" />}
        />

        {/* Catch-all */}
        <Route path="*" element={<Navigate to="/login" />} />
      </Routes>
    </Router>
  );
};

export default App;
