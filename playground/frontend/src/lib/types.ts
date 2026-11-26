export interface AuditTrace {
  trace_id: number;
  complaint_id: string;
  step_name: string;
  agent_name: string;
  input_payload: any;
  output_payload: any;
  confidence_score: number | null;
  execution_time_ms: number | null;
  created_at: string;
}

export interface Complaint {
  complaint_id: string;
  customer_id: string;
  customer_name?: string;
  customer_age?: number;
  account_number?: string;
  channel: string;
  raw_description: string;
  amount: number;
  submission_date?: string;
  status: 'OPEN' | 'TRIAGED' | 'EVIDENCE_GATHERED' | 'PENDING_HUMAN_REVIEW' | 'RESOLVED' | 'REJECTED';
  
  // AGN1
  complaint_type?: string;
  priority?: string;
  is_vulnerable?: boolean;
  triage_confidence?: number;
  is_escalation_required?: boolean;
  escalation_reason?: string;
  extracted_entities?: any;

  // AGN2
  evidence_package?: any;
  case_summary?: string;

  // AGN3
  matched_policy_id?: string;
  recommended_outcome?: string;
  calculated_redress?: number;
  goodwill_amount?: number;
  policy_rationale?: string;

  // AGN4
  draft_response_letter?: string;
  compliance_check_passed?: boolean;
  compliance_check_details?: any;

  // Governance
  autonomy_zone?: 'GREEN' | 'AMBER';
  reviewer_decision?: string;
  reviewer_notes?: string;
  reviewed_at?: string;
  created_at?: string;
  resolved_at?: string;

  audit_traces?: AuditTrace[];
}

export interface DashboardMetrics {
  total_complaints: number;
  open_complaints: number;
  resolved_complaints: number;
  pending_human_review: number;
  vulnerable_cases: number;
  straight_through_rate_pct: number;
  total_redress_paid: number;
  average_confidence_pct: number;
}

export interface DashboardData {
  metrics: DashboardMetrics;
  category_distribution: { category: string; count: number }[];
  recent_activity: any[];
}
