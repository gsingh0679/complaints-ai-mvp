import { Complaint, DashboardData } from './types';

const API_BASE = '/api';

export async function fetchDashboard(): Promise<DashboardData> {
  const res = await fetch(`${API_BASE}/dashboard/metrics`, { cache: 'no-store' });
  if (!res.ok) throw new Error('Failed to fetch dashboard metrics');
  return res.json();
}

export async function fetchComplaints(params?: { status?: string; category?: string; zone?: string }): Promise<Complaint[]> {
  const query = new URLSearchParams(params as any).toString();
  const url = `${API_BASE}/complaints${query ? `?${query}` : ''}`;
  const res = await fetch(url, { cache: 'no-store' });
  if (!res.ok) throw new Error('Failed to fetch complaints');
  return res.json();
}

export async function fetchComplaintDetail(id: string): Promise<Complaint> {
  const res = await fetch(`${API_BASE}/complaints/${id}`, { cache: 'no-store' });
  if (!res.ok) throw new Error(`Failed to fetch complaint ${id}`);
  return res.json();
}

export async function submitComplaintIntake(payload: {
  customer_id: string;
  channel: string;
  raw_description: string;
  amount: number;
  account_number?: string;
}): Promise<Complaint> {
  const res = await fetch(`${API_BASE}/complaints/intake`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || 'Failed to submit complaint');
  }
  return res.json();
}

export async function fetchPendingReviews(): Promise<Complaint[]> {
  const res = await fetch(`${API_BASE}/reviews/pending`, { cache: 'no-store' });
  if (!res.ok) throw new Error('Failed to fetch pending reviews');
  return res.json();
}

export async function submitReviewDecision(
  complaintId: string,
  payload: {
    decision: 'APPROVED' | 'MODIFIED' | 'REJECTED';
    redress_amount?: number;
    goodwill_amount?: number;
    custom_letter?: string;
    reviewer_notes: string;
  }
): Promise<Complaint> {
  const res = await fetch(`${API_BASE}/reviews/${complaintId}/decision`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || 'Failed to submit review decision');
  }
  return res.json();
}
