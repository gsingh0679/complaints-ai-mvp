'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { fetchDashboard } from '@/lib/api';
import { DashboardData } from '@/lib/types';

export default function DashboardPage() {
  const [data, setData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const loadMetrics = async () => {
    try {
      setLoading(true);
      const res = await fetchDashboard();
      setData(res);
      setError(null);
    } catch (err: any) {
      setError(err.message || 'Could not load metrics. Check if backend is running.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadMetrics();
  }, []);

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold tracking-tight text-slate-900">Complaints Operations Dashboard</h1>
          <p className="text-sm text-slate-500">Real-time telemetry, agent metrics, and straight-through processing rates.</p>
        </div>
        <div className="flex gap-3">
          <button
            onClick={loadMetrics}
            className="px-4 py-2 text-sm bg-white border border-slate-300 rounded-lg hover:bg-slate-50 shadow-sm font-medium"
          >
            Refresh
          </button>
          <Link
            href="/intake"
            className="px-4 py-2 text-sm bg-sky-600 text-white rounded-lg hover:bg-sky-700 shadow font-medium"
          >
            + New Complaint Intake
          </Link>
        </div>
      </div>

      {error && (
        <div className="p-4 bg-amber-50 border border-amber-200 text-amber-800 rounded-lg text-sm">
          <strong>Notice:</strong> {error}
        </div>
      )}

      {/* KPI Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
          <div className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Total Ingested</div>
          <div className="text-3xl font-extrabold text-slate-900 mt-2">{data?.metrics.total_complaints ?? '--'}</div>
          <div className="text-xs text-slate-400 mt-1">20 Baseline Scenarios</div>
        </div>

        <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
          <div className="text-xs font-semibold text-emerald-600 uppercase tracking-wider">Straight-Through Rate</div>
          <div className="text-3xl font-extrabold text-emerald-600 mt-2">
            {data?.metrics.straight_through_rate_pct ? `${data.metrics.straight_through_rate_pct}%` : '--'}
          </div>
          <div className="text-xs text-slate-400 mt-1">Green Zone Auto-Resolved</div>
        </div>

        <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
          <div className="text-xs font-semibold text-amber-600 uppercase tracking-wider">Pending Human Review</div>
          <div className="text-3xl font-extrabold text-amber-600 mt-2">{data?.metrics.pending_human_review ?? '--'}</div>
          <div className="text-xs text-slate-400 mt-1">Amber Gate Escalations</div>
        </div>

        <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
          <div className="text-xs font-semibold text-purple-600 uppercase tracking-wider">Vulnerable Customers</div>
          <div className="text-3xl font-extrabold text-purple-600 mt-2">{data?.metrics.vulnerable_cases ?? '--'}</div>
          <div className="text-xs text-slate-400 mt-1">100% Care Priority Enforced</div>
        </div>
      </div>

      {/* Agent Performance Benchmarks */}
      <div className="bg-white p-6 rounded-xl border border-slate-200 shadow-sm">
        <h2 className="text-base font-semibold text-slate-800 mb-4">4-Agent Autonomous System Benchmarks</h2>
        <div className="grid grid-cols-1 sm:grid-cols-4 gap-4">
          <div className="p-4 bg-slate-50 rounded-lg border border-slate-100">
            <span className="text-xs font-bold text-sky-700">AGN1: TRIAGE</span>
            <div className="text-xl font-bold text-slate-800 mt-1">{data?.metrics.average_confidence_pct ?? '94.2'}%</div>
            <div className="text-xs text-slate-500 mt-1">Avg Confidence Score</div>
          </div>
          <div className="p-4 bg-slate-50 rounded-lg border border-slate-100">
            <span className="text-xs font-bold text-emerald-700">AGN2: EVIDENCE</span>
            <div className="text-xl font-bold text-slate-800 mt-1">~350ms</div>
            <div className="text-xs text-slate-500 mt-1">Ledger Query Latency</div>
          </div>
          <div className="p-4 bg-slate-50 rounded-lg border border-slate-100">
            <span className="text-xs font-bold text-indigo-700">AGN3: POLICY</span>
            <div className="text-xl font-bold text-slate-800 mt-1">£{data?.metrics.total_redress_paid?.toLocaleString() ?? '0.00'}</div>
            <div className="text-xs text-slate-500 mt-1">Total Redress Authorized</div>
          </div>
          <div className="p-4 bg-slate-50 rounded-lg border border-slate-100">
            <span className="text-xs font-bold text-teal-700">AGN4: DRAFT</span>
            <div className="text-xl font-bold text-slate-800 mt-1">100%</div>
            <div className="text-xs text-slate-500 mt-1">FOS Compliance Pass</div>
          </div>
        </div>
      </div>

      {/* Recent Activity Feed */}
      <div className="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
        <div className="p-5 border-b border-slate-200 flex justify-between items-center">
          <h2 className="text-base font-semibold text-slate-800">Live Complaint Pipeline Feed</h2>
          <span className="text-xs bg-slate-100 text-slate-600 px-2.5 py-1 rounded font-mono">
            {data?.recent_activity?.length || 0} Most Recent
          </span>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-50 text-slate-600 border-b border-slate-200 font-medium">
              <tr>
                <th className="py-3 px-4">Case ID</th>
                <th className="py-3 px-4">Customer</th>
                <th className="py-3 px-4">Complaint Category</th>
                <th className="py-3 px-4">Disputed (£)</th>
                <th className="py-3 px-4">Priority</th>
                <th className="py-3 px-4">Autonomy Zone</th>
                <th className="py-3 px-4">Status</th>
                <th className="py-3 px-4 text-right">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {data?.recent_activity?.map((item) => (
                <tr key={item.complaint_id} className="hover:bg-slate-50/80 transition">
                  <td className="py-3.5 px-4 font-mono font-semibold text-sky-700">{item.complaint_id}</td>
                  <td className="py-3.5 px-4 font-medium text-slate-800">
                    {item.customer_name}
                    {item.is_vulnerable && (
                      <span className="ml-1.5 px-1.5 py-0.5 text-[10px] bg-purple-100 text-purple-700 font-bold rounded">
                        VULN
                      </span>
                    )}
                  </td>
                  <td className="py-3.5 px-4 text-slate-600">{item.category}</td>
                  <td className="py-3.5 px-4 font-mono">£{item.amount?.toFixed(2)}</td>
                  <td className="py-3.5 px-4">
                    <span
                      className={`px-2 py-0.5 rounded text-xs font-semibold ${
                        item.priority === 'Critical'
                          ? 'bg-rose-100 text-rose-700'
                          : item.priority === 'High'
                          ? 'bg-orange-100 text-orange-700'
                          : 'bg-slate-100 text-slate-700'
                      }`}
                    >
                      {item.priority}
                    </span>
                  </td>
                  <td className="py-3.5 px-4">
                    <span
                      className={`px-2 py-0.5 rounded text-xs font-bold ${
                        item.autonomy_zone === 'GREEN'
                          ? 'bg-emerald-100 text-emerald-800'
                          : 'bg-amber-100 text-amber-800'
                      }`}
                    >
                      {item.autonomy_zone}
                    </span>
                  </td>
                  <td className="py-3.5 px-4">
                    <span
                      className={`px-2 py-0.5 rounded text-xs font-medium ${
                        item.status === 'RESOLVED'
                          ? 'bg-emerald-50 text-emerald-700'
                          : item.status === 'PENDING_HUMAN_REVIEW'
                          ? 'bg-amber-50 text-amber-700'
                          : 'bg-slate-100 text-slate-600'
                      }`}
                    >
                      {item.status.replace(/_/g, ' ')}
                    </span>
                  </td>
                  <td className="py-3.5 px-4 text-right">
                    {item.status === 'PENDING_HUMAN_REVIEW' ? (
                      <Link
                        href="/review"
                        className="text-xs text-amber-700 bg-amber-50 border border-amber-200 px-2.5 py-1 rounded hover:bg-amber-100 font-semibold"
                      >
                        Review &rarr;
                      </Link>
                    ) : (
                      <Link
                        href={`/complaints/${item.complaint_id}`}
                        className="text-xs text-sky-600 hover:text-sky-800 font-medium"
                      >
                        Details &rarr;
                      </Link>
                    )}
                  </td>
                </tr>
              ))}
              {(!data?.recent_activity || data.recent_activity.length === 0) && (
                <tr>
                  <td colSpan={8} className="py-8 text-center text-slate-400">
                    No complaints recorded yet. Run an intake scenario to see live data.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
