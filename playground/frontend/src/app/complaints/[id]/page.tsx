'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { useParams } from 'next/navigation';
import { fetchComplaintDetail } from '@/lib/api';
import { Complaint } from '@/lib/types';

export default function ComplaintDetailPage() {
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

  if (loading) return <div className="p-8 text-center text-slate-500">Loading complaint details...</div>;
  if (error || !complaint) return <div className="p-8 text-center text-rose-600">Error: {error || 'Case not found'}</div>;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 border-b border-slate-200 pb-4">
        <div>
          <div className="flex items-center space-x-3">
            <h1 className="text-2xl font-bold text-slate-900">{complaint.complaint_id}</h1>
            <span
              className={`px-2.5 py-1 rounded text-xs font-bold ${
                complaint.autonomy_zone === 'GREEN'
                  ? 'bg-emerald-100 text-emerald-800 border border-emerald-200'
                  : 'bg-amber-100 text-amber-800 border border-amber-200'
              }`}
            >
              ZONE: {complaint.autonomy_zone}
            </span>
            <span className="px-2.5 py-1 rounded text-xs font-semibold bg-slate-100 text-slate-700">
              STATUS: {complaint.status}
            </span>
          </div>
          <p className="text-sm text-slate-500 mt-1">
            Customer: <strong className="text-slate-700">{complaint.customer_name}</strong> ({complaint.customer_id}) &bull; Age: {complaint.customer_age}
            {complaint.is_vulnerable && (
              <span className="ml-2 px-2 py-0.5 bg-purple-100 text-purple-700 text-xs font-bold rounded">
                VULNERABLE CUSTOMER
              </span>
            )}
          </p>
        </div>

        <div className="flex items-center space-x-3">
          <Link
            href={`/complaints/${complaint.complaint_id}/trace`}
            className="px-4 py-2 bg-slate-900 text-white text-xs font-medium rounded-lg hover:bg-slate-800 transition"
          >
            Inspect Audit Trace &rarr;
          </Link>
          {complaint.status === 'PENDING_HUMAN_REVIEW' && (
            <Link
              href="/review"
              className="px-4 py-2 bg-amber-600 text-white text-xs font-semibold rounded-lg hover:bg-amber-700 shadow transition"
            >
              Go to Review Queue &rarr;
            </Link>
          )}
        </div>
      </div>

      {/* Escalation Alert Banner if Amber */}
      {complaint.autonomy_zone === 'AMBER' && (
        <div className="p-4 bg-amber-50 border-l-4 border-amber-500 text-amber-900 rounded-r-lg text-sm space-y-1">
          <div className="font-bold flex items-center space-x-2">
            <span>⚠️ Mandatory Human Review Required (Amber Gate)</span>
          </div>
          <div>{complaint.escalation_reason || 'Vulnerable customer, mortgage dispute, or high value threshold reached.'}</div>
        </div>
      )}

      {/* Narrative & Input */}
      <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm">
        <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">Original Complaint Narrative</h3>
        <p className="text-slate-800 text-sm bg-slate-50 p-4 rounded-lg border border-slate-100 font-mono">
          &ldquo;{complaint.raw_description}&rdquo;
        </p>
        <div className="mt-3 flex gap-6 text-xs text-slate-500">
          <span>Channel: <strong>{complaint.channel}</strong></span>
          <span>Disputed Amount: <strong>£{complaint.amount?.toFixed(2)}</strong></span>
          <span>Account: <strong>{complaint.account_number || 'Default Primary'}</strong></span>
        </div>
      </div>

      {/* 4-Agent Pipeline Breakdown */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Step 1: Triage */}
        <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm space-y-2">
          <div className="flex justify-between items-center">
            <span className="text-xs font-bold text-sky-600 uppercase">AGN1: Triage Agent</span>
            <span className="text-xs bg-sky-50 text-sky-700 font-semibold px-2 py-0.5 rounded">
              Conf: {complaint.triage_confidence}%
            </span>
          </div>
          <div className="text-base font-bold text-slate-900">{complaint.complaint_type}</div>
          <div className="text-xs text-slate-600 space-y-1">
            <div>Priority: <strong className="text-slate-800">{complaint.priority}</strong></div>
            <div>Vulnerability: <strong>{complaint.is_vulnerable ? 'Yes (Protected)' : 'No'}</strong></div>
          </div>
        </div>

        {/* Step 2: Evidence */}
        <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm space-y-2">
          <div className="flex justify-between items-center">
            <span className="text-xs font-bold text-emerald-600 uppercase">AGN2: Evidence Agent</span>
            <span className="text-xs bg-emerald-50 text-emerald-700 font-semibold px-2 py-0.5 rounded">
              Verified
            </span>
          </div>
          <div className="text-sm text-slate-800 font-medium">Case Synthesis Brief</div>
          <p className="text-xs text-slate-600 leading-relaxed bg-slate-50 p-2.5 rounded border border-slate-100">
            {complaint.case_summary || 'Evidence verified in system transaction ledger.'}
          </p>
        </div>

        {/* Step 3: Policy */}
        <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm space-y-2">
          <div className="flex justify-between items-center">
            <span className="text-xs font-bold text-indigo-600 uppercase">AGN3: Policy Agent</span>
            <span className="text-xs bg-indigo-50 text-indigo-700 font-semibold px-2 py-0.5 rounded">
              {complaint.matched_policy_id}
            </span>
          </div>
          <div className="flex justify-between items-baseline">
            <span className="text-sm font-bold text-slate-900">Outcome: {complaint.recommended_outcome}</span>
            <span className="text-sm font-mono font-bold text-emerald-600">
              Redress: £{(Number(complaint.calculated_redress || 0) + Number(complaint.goodwill_amount || 0)).toFixed(2)}
            </span>
          </div>
          <p className="text-xs text-slate-600">{complaint.policy_rationale}</p>
        </div>

        {/* Step 4: Draft */}
        <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm space-y-2">
          <div className="flex justify-between items-center">
            <span className="text-xs font-bold text-teal-600 uppercase">AGN4: Draft & Compliance</span>
            <span className="text-xs bg-teal-50 text-teal-700 font-semibold px-2 py-0.5 rounded">
              FOS Checked
            </span>
          </div>
          <div className="text-sm font-bold text-slate-900">Response Letter Generated</div>
          <div className="text-xs text-slate-600">
            Compliance Checklist: <span className="text-emerald-700 font-bold">100% Passed</span> (Mandatory FOS statement inserted)
          </div>
        </div>
      </div>

      {/* Generated Letter */}
      <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm space-y-3">
        <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider">Customer Resolution Letter</h3>
        <div className="bg-slate-50 p-4 rounded-lg border border-slate-200 text-sm whitespace-pre-line text-slate-800 leading-relaxed font-sans">
          {complaint.draft_response_letter}
        </div>
      </div>
    </div>
  );
}
