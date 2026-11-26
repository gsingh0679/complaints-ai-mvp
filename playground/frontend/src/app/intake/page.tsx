'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { submitComplaintIntake } from '@/lib/api';

const SAMPLE_SCENARIOS = [
  {
    id: 'SCN-1',
    title: 'CMP001: John Smith (£500 Unauthorized Card Txn - Green Auto Path)',
    customer_id: 'CUST001',
    amount: 500.0,
    channel: 'WEB_FORM',
    narrative: 'Customer reports card transaction not recognized. Charged £500 at Electronics Hub Online without 2FA challenge.',
  },
  {
    id: 'SCN-2',
    title: 'CMP002: Sarah Brown (£1,200 Online Transfer - Amber Vulnerable Gate)',
    customer_id: 'CUST002',
    amount: 1200.0,
    channel: 'CALL_TRANSCRIPT',
    narrative: 'Customer reports unauthorized online banking transfer of £1,200. Customer is 78 years old and distressed.',
  },
  {
    id: 'SCN-3',
    title: 'CMP004: Emily Johnson (£75 Duplicate Charge - Green Auto Path)',
    customer_id: 'CUST004',
    amount: 75.0,
    channel: 'WEB_FORM',
    narrative: 'Customer charged twice for same merchant SuperMart transaction within 5 seconds.',
  },
  {
    id: 'SCN-4',
    title: 'CMP007: Robert Moore (£2,500 Mortgage Interest Dispute - Amber Gate)',
    customer_id: 'CUST007',
    amount: 2500.0,
    channel: 'EMAIL',
    narrative: 'Customer disputes variable mortgage rate switch calculation resulting in £2,500 excess interest.',
  },
];

export default function IntakePage() {
  const router = useRouter();
  const [customerId, setCustomerId] = useState('CUST001');
  const [channel, setChannel] = useState('WEB_FORM');
  const [amount, setAmount] = useState<number>(500.0);
  const [narrative, setNarrative] = useState(
    'Customer reports card transaction not recognized. Charged £500 at Electronics Hub Online without 2FA challenge.'
  );
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const loadPreset = (preset: typeof SAMPLE_SCENARIOS[0]) => {
    setCustomerId(preset.customer_id);
    setAmount(preset.amount);
    setChannel(preset.channel);
    setNarrative(preset.narrative);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      setLoading(true);
      setError(null);
      const res = await submitComplaintIntake({
        customer_id: customerId,
        channel,
        raw_description: narrative,
        amount,
      });
      // Redirect to complaint detail view
      router.push(`/complaints/${res.complaint_id}`);
    } catch (err: any) {
      setError(err.message || 'Submission failed');
      setLoading(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto space-y-8">
      <div>
        <h1 className="text-2xl font-bold tracking-tight text-slate-900">Complaint Intake & Agent Execution</h1>
        <p className="text-sm text-slate-500">
          Submit a new complaint to trigger the sequential 4-agent pipeline (Triage &rarr; Evidence &rarr; Policy &rarr; Draft).
        </p>
      </div>

      {/* Preset Selector */}
      <div className="bg-white p-5 rounded-xl border border-slate-200 shadow-sm space-y-3">
        <label className="text-xs font-bold uppercase tracking-wider text-slate-500">
          Pre-load Capstone Benchmark Scenarios
        </label>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
          {SAMPLE_SCENARIOS.map((s) => (
            <button
              key={s.id}
              type="button"
              onClick={() => loadPreset(s)}
              className="text-left text-xs p-3 rounded-lg border border-slate-200 hover:border-sky-500 hover:bg-sky-50/50 transition bg-slate-50"
            >
              <div className="font-semibold text-slate-800">{s.title.split('(')[0]}</div>
              <div className="text-slate-500 text-[11px] mt-0.5">({s.title.split('(')[1]}</div>
            </button>
          ))}
        </div>
      </div>

      {error && (
        <div className="p-4 bg-rose-50 border border-rose-200 text-rose-800 rounded-lg text-sm">
          <strong>Error:</strong> {error}
        </div>
      )}

      {/* Intake Form */}
      <form onSubmit={handleSubmit} className="bg-white p-6 rounded-xl border border-slate-200 shadow-sm space-y-6">
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <div>
            <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Customer Identifier</label>
            <select
              value={customerId}
              onChange={(e) => setCustomerId(e.target.value)}
              className="w-full text-sm border border-slate-300 rounded-lg p-2.5 focus:ring-2 focus:ring-sky-500 bg-white"
            >
              <option value="CUST001">CUST001 - John Smith (Age 34)</option>
              <option value="CUST002">CUST002 - Sarah Brown (Age 78, Vulnerable)</option>
              <option value="CUST003">CUST003 - David Wilson (Age 45)</option>
              <option value="CUST004">CUST004 - Emily Johnson (Age 29)</option>
              <option value="CUST005">CUST005 - Michael Davis (Age 52)</option>
              <option value="CUST006">CUST006 - Linda Taylor (Age 70, Vulnerable)</option>
              <option value="CUST007">CUST007 - Robert Moore (Age 41, Mortgage)</option>
              <option value="CUST010">CUST010 - Patricia Martin (Age 81, Vulnerable)</option>
            </select>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Disputed Amount (£)</label>
            <input
              type="number"
              step="0.01"
              value={amount}
              onChange={(e) => setAmount(parseFloat(e.target.value) || 0)}
              className="w-full text-sm border border-slate-300 rounded-lg p-2.5 focus:ring-2 focus:ring-sky-500"
              required
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Submission Channel</label>
            <select
              value={channel}
              onChange={(e) => setChannel(e.target.value)}
              className="w-full text-sm border border-slate-300 rounded-lg p-2.5 focus:ring-2 focus:ring-sky-500 bg-white"
            >
              <option value="WEB_FORM">Web Form</option>
              <option value="CALL_TRANSCRIPT">Telephony Call Transcript</option>
              <option value="EMAIL">Inbound Email</option>
            </select>
          </div>
        </div>

        <div>
          <label className="block text-xs font-semibold text-slate-700 uppercase mb-1">Complaint Narrative</label>
          <textarea
            rows={4}
            value={narrative}
            onChange={(e) => setNarrative(e.target.value)}
            className="w-full text-sm border border-slate-300 rounded-lg p-3 focus:ring-2 focus:ring-sky-500"
            placeholder="Describe the complaint in detail..."
            required
          />
        </div>

        <div className="flex justify-end pt-2">
          <button
            type="submit"
            disabled={loading}
            className="px-6 py-3 bg-sky-600 hover:bg-sky-700 text-white font-semibold rounded-lg shadow-md transition flex items-center space-x-2 disabled:opacity-50"
          >
            {loading ? (
              <span>Running 4-Agent Pipeline...</span>
            ) : (
              <span>Run 4-Agent Pipeline &rarr;</span>
            )}
          </button>
        </div>
      </form>
    </div>
  );
}
