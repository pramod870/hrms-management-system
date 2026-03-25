import React, { useEffect, useState } from 'react';
import { leaveService } from '../services/leave';
import toast from 'react-hot-toast';

export const ManagerDashboard: React.FC = () => {
  const [pendingRequests, setPendingRequests] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedLeave, setSelectedLeave] = useState<any>(null);
  const [actionComments, setActionComments] = useState('');

  useEffect(() => {
    fetchPendingRequests();
  }, []);

  const fetchPendingRequests = async () => {
    try {
      setLoading(true);
      const response = await leaveService.getPendingApprovals();
      setPendingRequests(response.data);
    } catch (error: any) {
      toast.error('Failed to fetch pending requests');
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async (leaveId: number) => {
    try {
      await leaveService.approveLeave(leaveId, actionComments);
      toast.success('Leave approved successfully');
      setSelectedLeave(null);
      setActionComments('');
      fetchPendingRequests();
    } catch (error: any) {
      toast.error(error.response?.data?.message || 'Failed to approve leave');
    }
  };

  const handleReject = async (leaveId: number) => {
    try {
      await leaveService.rejectLeave(leaveId, actionComments);
      toast.success('Leave rejected successfully');
      setSelectedLeave(null);
      setActionComments('');
      fetchPendingRequests();
    } catch (error: any) {
      toast.error(error.response?.data?.message || 'Failed to reject leave');
    }
  };

  return (
    <div className="p-6 max-w-6xl mx-auto">
      <h1 className="text-3xl font-bold mb-6">Manager Dashboard</h1>

      <div className="mb-4">
        <p className="text-gray-600">Pending Leave Approvals: {pendingRequests.length}</p>
      </div>

      {loading ? (
        <div className="text-center py-8">Loading...</div>
      ) : (
        <div className="grid grid-cols-1 gap-4">
          {pendingRequests.length === 0 ? (
            <div className="bg-white rounded-lg shadow p-8 text-center text-gray-500">
              No pending leave requests
            </div>
          ) : (
            pendingRequests.map((request: any) => (
              <div key={request.id} className="bg-white rounded-lg shadow p-6 hover:shadow-lg transition">
                <div className="flex justify-between items-start mb-4">
                  <div>
                    <h3 className="text-lg font-semibold text-gray-900">{request.employee.name}</h3>
                    <p className="text-sm text-gray-600">{request.employee.email}</p>
                  </div>
                  <span className="text-sm font-medium text-blue-600">{request.leave_type}</span>
                </div>

                <div className="grid grid-cols-2 gap-4 mb-4 text-sm">
                  <div>
                    <p className="text-gray-600">Start Date</p>
                    <p className="font-medium text-gray-900">{request.start_date}</p>
                  </div>
                  <div>
                    <p className="text-gray-600">End Date</p>
                    <p className="font-medium text-gray-900">{request.end_date}</p>
                  </div>
                  <div>
                    <p className="text-gray-600">Total Days</p>
                    <p className="font-medium text-gray-900">{request.days}</p>
                  </div>
                </div>

                <div className="mb-4">
                  <p className="text-sm text-gray-600 mb-1">Reason:</p>
                  <p className="text-gray-900">{request.reason}</p>
                </div>

                <div className="flex gap-2">
                  <button
                    onClick={() => setSelectedLeave(request)}
                    className="bg-green-500 hover:bg-green-600 text-white font-semibold py-2 px-4 rounded"
                  >
                    Approve
                  </button>
                  <button
                    onClick={() => setSelectedLeave({ ...request, isRejecting: true })}
                    className="bg-red-500 hover:bg-red-600 text-white font-semibold py-2 px-4 rounded"
                  >
                    Reject
                  </button>
                </div>
              </div>
            ))
          )}
        </div>
      )}

      {/* Action Modal */}
      {selectedLeave && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg p-6 w-full max-w-md">
            <h3 className="text-lg font-semibold mb-4">
              {selectedLeave.isRejecting ? 'Reject' : 'Approve'} Leave Request
            </h3>

            <textarea
              value={actionComments}
              onChange={(e) => setActionComments(e.target.value)}
              placeholder="Add comments (optional)"
              className="w-full px-3 py-2 border border-gray-300 rounded-lg mb-4 focus:ring-2 focus:ring-blue-500 outline-none"
              rows={4}
            />

            <div className="flex gap-2">
              <button
                onClick={() => {
                  if (selectedLeave.isRejecting) {
                    handleReject(selectedLeave.id);
                  } else {
                    handleApprove(selectedLeave.id);
                  }
                }}
                className={`flex-1 font-semibold py-2 rounded text-white ${
                  selectedLeave.isRejecting
                    ? 'bg-red-500 hover:bg-red-600'
                    : 'bg-green-500 hover:bg-green-600'
                }`}
              >
                {selectedLeave.isRejecting ? 'Reject' : 'Approve'}
              </button>
              <button
                onClick={() => setSelectedLeave(null)}
                className="flex-1 bg-gray-300 hover:bg-gray-400 text-gray-800 font-semibold py-2 rounded"
              >
                Cancel
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
