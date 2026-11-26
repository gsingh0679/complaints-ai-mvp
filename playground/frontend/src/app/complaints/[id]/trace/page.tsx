'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { useParams } from 'next/navigation';
import { fetchComplaintDetail } from '@/lib/api';
import { Complaint, AuditTrace } from '@/lib/types';

export default function AuditTracePage() {
  const params = useParams();
  const id = params.id as string;
  const [complaint, setComplaint] = useState<Complaint | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (id) {
      fetchComplaintDetail(id)
        .then(setComplaint)
        .catch((err) => setError(err.message))
        .finally(() => setLoading(false));
    }
  }, [id]);

  if (loading) return <div className="p-8 text-center text-slate-400">Loading audit trail...</div>;
  if (error || !complaint) return <div className="p-8 text-center text-rose-600">Error: {error || 'Case not found'}</div>;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between border-b border-slate-200 pb-4">
        <div>
          <div className="flex items-center space-x-2">
            <Link href={`/complaints/${complaint.complaint_id}`} className="text-xs text-sky-600 hover:underline">
              &larr; Back to Case Details
            </Link>
          </div>
          <h1 className="text-2xl font-bold text-slate-900 mt-1">Audit Trail & Governance Trace</h1>
          <p className="text-sm text-slate-500">
            Immutable log of prompt payloads, reasoning steps, confidence telemetry, and human interventions.
          </p>
        </div>

        <div className="text-right">
          <div className="text-xs text-slate-400 uppercase font-mono">Case Identifier</div>
          <div className="text-lg font-bold font-mono text-slate-800">{complaint.complaint_id}</div>
        </div>
      </div>

      {/* Traces List */}
      <div className="space-y-4">
        {complaint.audit_traces && complaint.audit_traces.length > 0 ? (
          complaint.audit_traces.map((trace: AuditTrace, idx: number) => (
            <div key={trace.trace_id || idx} className="bg-white rounded-xl border border-slate-200 shadow-sm overflow-hidden">
              <div className="bg-slate-50 p-4 border-b border-slate-200 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
                <div className="flex items-center space-x-3">
                  <span className="w-6 h-6 rounded-full bg-slate-900 text-white text-xs font-bold flex items-center justify-center">
                    {idx + 1}
                  </span>
                  <div>
                    <span className="font-bold text-sm text-slate-900">{trace.agent_name}</span>
                    <span className="ml-2 text-xs text-slate-500 font-mono">({trace.step_name})</span>
                  </div>
                </div>

                <div className="flex items-center space-x-4 text-xs">
                  {trace.confidence_score !== null && (
                    <span className="bg-emerald-50 text-emerald-700 px-2.5 py-1 rounded font-semibold border border-emerald-200">
                      Confidence: {trace.confidence_score}%
                    </span>
                  )}
                  {trace.execution_time_ms !== null && (
                    <span className="bg-slate-100 text-slate-700 px-2 py-1 rounded font-mono">
                      {trace.execution_time_ms}ms
                    </span>
                  )}
                  <span className="text-slate-400">{new Date(trace.created_at).toLocaleTimeString()}</span>
                </div>
              </div>

              <div className="p-4 grid grid-cols-1 md:grid-cols-2 gap-4 text-xs font-mono">
                <div>
                  <div className="font-bold text-slate-500 uppercase mb-1">Input Context Payload</div>
                  <pre className="bg-slate-900 text-slate-100 p-3 rounded-lg overflow-x-auto text-[11px] leading-tight max-h-60">
                    {JSON.stringify(trace.input_payload, null, 2)}
                  </pre>
                </div>

                <div>
                  <div className="font-bold text-slate-500 uppercase mb-1">Agent Output & Verdict</div>
                  <pre className="bg-slate-900 text-emerald-400 p-3 rounded-lg overflow-x-auto text-[11px] leading-tight max-h-60">
                    {JSON.stringify(trace.output_payload, null, 2)}
                  </pre>
                </div>
              </div>
            </div>
          ))
        ) : (
          <div className="bg-white p-8 text-center rounded-xl border border-slate-200 text-slate-400 text-sm">
            No audit traces logged for this record.
          </div>
        )}
      </div>
    </div>
  );
}
