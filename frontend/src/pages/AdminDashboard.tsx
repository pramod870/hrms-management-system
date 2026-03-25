import React, { useEffect, useState } from 'react';
import { adminService } from '../services/admin';
import toast from 'react-hot-toast';

export const AdminDashboard: React.FC = () => {
  const [statistics, setStatistics] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [year, setYear] = useState(new Date().getFullYear());

  useEffect(() => {
    fetchStatistics();
  }, [year]);

  const fetchStatistics = async () => {
    try {
      setLoading(true);
      const response = await adminService.getLeaveStatistics(year);
      setStatistics(response.data);
    } catch (error: any) {
      toast.error('Failed to fetch statistics');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6 max-w-6xl mx-auto">
      <h1 className="text-3xl font-bold mb-6">Admin Dashboard</h1>

      <div className="mb-6 flex gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">Year</label>
          <input
            type="number"
            value={year}
            onChange={(e) => setYear(parseInt(e.target.value))}
            className="px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none"
          />
        </div>
        <div className="flex items-end">
          <a
            href="/admin/leave-types"
            className="bg-blue-500 hover:bg-blue-600 text-white font-semibold py-2 px-4 rounded"
          >
            Manage Leave Types
          </a>
        </div>
      </div>

      {loading ? (
        <div className="text-center py-8">Loading statistics...</div>
      ) : statistics ? (
        <div>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
            <div className="bg-white rounded-lg shadow p-6">
              <p className="text-gray-600 text-sm mb-1">Total Employees</p>
              <p className="text-3xl font-bold text-blue-600">{statistics.total_employees}</p>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <p className="text-gray-600 text-sm mb-1">Total Available Days</p>
              <p className="text-3xl font-bold text-green-600">{statistics.total_available}</p>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <p className="text-gray-600 text-sm mb-1">Total Used Days</p>
              <p className="text-3xl font-bold text-red-600">{statistics.total_used}</p>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <p className="text-gray-600 text-sm mb-1">Total Remaining Days</p>
              <p className="text-3xl font-bold text-orange-600">{statistics.total_remaining}</p>
            </div>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-xl font-semibold mb-4">Leave Type Breakdown</h2>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50 border-b">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                      Leave Type
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                      Available
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                      Used
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                      Remaining
                    </th>
                  </tr>
                </thead>
                <tbody className="divide-y">
                  {Object.entries(statistics.leave_types).map(([type, data]: any) => (
                    <tr key={type}>
                      <td className="px-6 py-4 text-sm font-medium text-gray-900">{type}</td>
                      <td className="px-6 py-4 text-sm text-gray-900">{data.available}</td>
                      <td className="px-6 py-4 text-sm text-gray-900">{data.used}</td>
                      <td className="px-6 py-4 text-sm text-gray-900">{data.remaining}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      ) : null}
    </div>
  );
};
