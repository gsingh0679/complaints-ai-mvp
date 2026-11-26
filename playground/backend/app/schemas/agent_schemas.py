from pydantic import BaseModel
from typing import Optional, List, Dict, Any

# AGN1 Triage Output
class TriageResult(BaseModel):
    complaint_type: str
    priority: str
    is_vulnerable: bool
    is_mortgage_dispute: bool
    confidence_score: float
    escalation_required: bool
    escalation_reason: Optional[str] = None
    extracted_entities: Dict[str, Any] = {}

# AGN2 Evidence Output
class EvidenceItem(BaseModel):
    source: str
    record_id: str
    amount: Optional[float] = None
    details: str

class EvidenceResult(BaseModel):
    evidence_collected: List[Dict[str, Any]] = []
    missing_evidence: List[str] = []
    evidence_summary: str
    confidence_score: float

# AGN3 Policy Output
class RedressBreakdown(BaseModel):
    refund_amount: float = 0.00
    fee_refund: float = 0.00
    interest_compensation: float = 0.00
    goodwill_payment: float = 0.00
    total_redress: float = 0.00

class PolicyResult(BaseModel):
    policy_applied_id: str
    policy_name: str
    recommended_outcome: str # 'Upheld', 'Partially Upheld', 'Rejected', 'Escalated'
    redress_breakdown: RedressBreakdown
    rationale: str
    confidence_score: float
    escalation_required: bool
    escalation_reason: Optional[str] = None

# AGN4 Draft Output
class DraftResult(BaseModel):
    response_letter: str
    case_summary_note: str
    compliance_checklist: Dict[str, bool]
    compliance_check_passed: bool
    confidence_score: float
