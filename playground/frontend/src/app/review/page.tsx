'use client';

import { useEffect, useState } from 'react';
import { fetchPendingReviews, submitReviewDecision } from '@/lib/api';
import { Complaint } from '@/lib/types';

export default function ReviewQueuePage() {
  const [queue, setQueue] = useState<Complaint[]>([]);
  const [selectedCase, setSelectedCase] = useState<Complaint | null>(null);
  const [decision, setDecision] = useState<'APPROVED' | 'MODIFIED' | 'REJECTED'>('APPROVED');
  const [redressAmount, setRedressAmount] = useState<number>(0);
  const [goodwillAmount, setGoodwillAmount] = useState<number>(0);
  const [customLetter, setCustomLetter] = useState<string>('');
  const [notes, setNotes] = useState<string>('');
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [message, setMessage] = useState<string | null>(null);

  const loadQueue = async () => {
    try {
      setLoading(true);
      const res = await fetchPendingReviews();
      setQueue(res);
      if (res.length > 0) {
        selectComplaint(res[0]);
      } else {
        setSelectedCase(null);
      }
    } catch (err: any) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const selectComplaint = (comp: Complaint) => {
    setSelectedCase(comp);
    setRedressAmount(comp.calculated_redress || comp.amount || 0);
    setGoodwillAmount(comp.goodwill_amount || 0);
    setCustomLetter(comp.draft_response_letter || '');
    setNotes(comp.is_vulnerable ? 'Approved with vulnerable customer priority handling.' : 'Approved after verification.');
    setDecision('APPROVED');
    setMessage(null);
  };

  useEffect(() => {
    loadQueue();
  }, []);

  const handleDecisionSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedCase) return;

    try {
      setSubmitting(true);
      await submitReviewDecision(selectedCase.complaint_id, {
        decision,
        redress_amount: redressAmount,
        goodwill_amount: goodwillAmount,
        custom_letter: customLetter,
        reviewer_notes: notes,
      });

      setMessage(`Case ${selectedCase.complaint_id} successfully ${decision.toLowerCase()} and resolved!`);
      // Reload queue
      await loadQueue();
    } catch (err: any) {
      alert(err.message || 'Error submitting review decision');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight text-slate-900">Human Review (HITL) Queue</h1>
        <p className="text-sm text-slate-500">
          Supervisory workbench for review and sign-off on Amber-flagged complaints (Vulnerability, High Value &gt; £1,000, Mortgage Disputes).
        </p>
      </div>

      {message && (
        <div className="p-4 bg-emerald-50 border border-emerald-200 text-emerald-800 rounded-lg text-sm font-medium">
          {message}
        </div>
      )}

      {loading ? (
        <div className="p-8 text-center text-slate-400">Loading pending review queue...</div>
      ) : queue.length === 0 ? (
        <div className="bg-white p-12 text-center rounded-xl border border-slate-200 text-slate-500">
          <div className="text-3xl mb-2">🎉</div>
          <div className="font-semibold text-slate-700">All caught up! No cases pending review.</div>
          <div className="text-xs text-slate-400 mt-1">Submit a high-value or vulnerable customer scenario to test the Amber gate.</div>
        </div>
      ) : (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column: Queue List */}
          <div className="bg-white p-4 rounded-xl border border-slate-200 shadow-sm space-y-3">
            <div className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">
              Pending Cases ({queue.length})
            </div>
            <div className="space-y-2">
              {queue.map((item) => (
                <button
                  key={item.complaint_id}
                  onClick={() => selectComplaint(item)}
                  className={`w-full text-left p-3 rounded-lg border transition ${
                    selectedCase?.complaint_id === item.complaint_id
                      ? 'border-amber-500 bg-amber-50/50 shadow-sm'
                      : 'border-slate-200 hover:border-slate-300 bg-white'
                  }`}
                >
                  <div className="flex justify-between items-baseline">
                    <span className="font-mono font-bold text-xs text-sky-700">{item.complaint_id}</span>
                    <span className="text-xs font-bold text-slate-900">£{item.amount?.toFixed(2)}</span>
                  </div>
                  <div className="text-xs font-medium text-slate-800 mt-1 truncate">{item.complaint_type}</div>
                  <div className="flex items-center space-x-1.5 mt-2">
                    {item.is_vulnerable && (
                      <span className="px-1.5 py-0.5 bg-purple-100 text-purple-700 text-[10px] font-bold rounded">
                        VULNERABLE
                      </span>
                    )}
                    <span className="px-1.5 py-0.5 bg-amber-100 text-amber-800 text-[10px] font-bold rounded">
                      AMBER GATE
                    </span>
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* Right Column: Case Review Workbench */}
          {selectedCase && (
            <form
              onSubmit={handleDecisionSubmit}
              className="lg:col-span-2 bg-white p-6 rounded-xl border border-slate-200 shadow-sm space-y-6"
            >
              {/* Escalation Context Banner */}
              <div className="p-4 bg-amber-50 border border-amber-200 text-amber-900 rounded-lg text-xs space-y-1">
                <div className="font-bold flex items-center space-x-1">
                  <span>⚠️ Escalation Reason:</span>
                </div>
                <div>{selectedCase.escalation_reason || 'Requires supervisor sign-off.'}</div>
              </div>

              {/* Case Facts Summary */}
              <div className="grid grid-cols-2 gap-4 text-xs bg-slate-50 p-4 rounded-lg border border-slate-100">
                <div>
                  <span className="text-slate-400 block font-semibold uppercase">Customer ID</span>
                  <span className="font-bold text-slate-800">{selectedCase.customer_id}</span>
                </div>
                <div>
                  <span className="text-slate-400 block font-semibold uppercase">Category</span>
                  <span className="font-bold text-slate-800">{selectedCase.complaint_type}</span>
                </div>
                <div>
                  <span className="text-slate-400 block font-semibold uppercase">Disputed Amount</span>
                  <span className="font-bold text-slate-800">£{selectedCase.amount?.toFixed(2)}</span>
                </div>
                <div>
                  <span className="text-slate-400 block font-semibold uppercase">AI Recommended Outcome</span>
                  <span className="font-bold text-emerald-700">{selectedCase.recommended_outcome || 'Upheld'}</span>
                </div>
              </div>

              {/* Narrative */}
              <div>
                <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Customer Narrative</label>
                <div className="text-xs text-slate-700 bg-slate-50 p-3 rounded-lg border border-slate-200 font-mono">
                  &ldquo;{selectedCase.raw_description}&rdquo;
                </div>
              </div>

              {/* Reviewer Action Form */}
              <div className="space-y-4 pt-2 border-t border-slate-200">
                <h3 className="text-sm font-bold text-slate-900">Reviewer Decision & Overrides</h3>

                <div className="flex gap-4">
                  <label className="flex items-center space-x-2 text-xs font-semibold text-slate-700 cursor-pointer">
                    <input
                      type="radio"
                      name="decision"
                      value="APPROVED"
                      checked={decision === 'APPROVED'}
                      onChange={() => setDecision('APPROVED')}
                    />
                    <span>Approve AI Recommendation</span>
                  </label>
                  <label className="flex items-center space-x-2 text-xs font-semibold text-slate-700 cursor-pointer">
                    <input
                      type="radio"
                      name="decision"
                      value="MODIFIED"
                      checked={decision === 'MODIFIED'}
                      onChange={() => setDecision('MODIFIED')}
                    />
                    <span>Modify Redress / Letter</span>
                  </label>
                  <label className="flex items-center space-x-2 text-xs font-semibold text-slate-700 cursor-pointer">
                    <input
                      type="radio"
                      name="decision"
                      value="REJECTED"
                      checked={decision === 'REJECTED'}
                      onChange={() => setDecision('REJECTED')}
                    />
                    <span>Reject Complaint</span>
                  </label>
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Refund / Redress (£)</label>
                    <input
                      type="number"
                      step="0.01"
                      value={redressAmount}
                      onChange={(e) => setRedressAmount(parseFloat(e.target.value) || 0)}
                      className="w-full text-sm border border-slate-300 rounded-lg p-2.5 focus:ring-2 focus:ring-amber-500"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Goodwill Payment (£)</label>
                    <input
                      type="number"
                      step="0.01"
                      value={goodwillAmount}
                      onChange={(e) => setGoodwillAmount(parseFloat(e.target.value) || 0)}
                      className="w-full text-sm border border-slate-300 rounded-lg p-2.5 focus:ring-2 focus:ring-amber-500"
                    />
                  </div>
                </div>

                <div>
                  <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Response Letter Draft</label>
                  <textarea
                    rows={6}
                    value={customLetter}
                    onChange={(e) => setCustomLetter(e.target.value)}
                    className="w-full text-xs border border-slate-300 rounded-lg p-3 font-sans focus:ring-2 focus:ring-amber-500"
                  />
                </div>

                <div>
                  <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Reviewer Sign-off Notes</label>
                  <input
                    type="text"
                    value={notes}
                    onChange={(e) => setNotes(e.target.value)}
                    placeholder="Enter audit rationale..."
                    className="w-full text-xs border border-slate-300 rounded-lg p-2.5 focus:ring-2 focus:ring-amber-500"
                    required
                  />
                </div>

                <div className="flex justify-end pt-2">
                  <button
                    type="submit"
                    disabled={submitting}
                    className="px-6 py-2.5 bg-amber-600 hover:bg-amber-700 text-white font-semibold rounded-lg shadow transition text-sm disabled:opacity-50"
                  >
                    {submitting ? 'Dispatching...' : 'Confirm Decision & Resolve Case \u2192'}
                  </button>
                </div>
              </div>
            </form>
          )}
        </div>
      )}
    </div>
  );
}
