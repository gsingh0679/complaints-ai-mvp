from pydantic import BaseModel
from typing import Optional, Any, Dict, List
from datetime import datetime

class ComplaintCreate(BaseModel):
    customer_id: str
    channel: str = "WEB_FORM"
    raw_description: str
    amount: float = 0.00
    account_number: Optional[str] = None

class ComplaintResponse(BaseModel):
    complaint_id: str
    customer_id: str
    account_number: Optional[str] = None
    channel: str
    raw_description: str
    amount: float
    submission_date: Optional[datetime] = None
    status: str
    
    # AGN1
    complaint_type: Optional[str] = None
    priority: Optional[str] = None
    is_vulnerable: Optional[bool] = False
    triage_confidence: Optional[float] = None
    is_escalation_required: Optional[bool] = False
    escalation_reason: Optional[str] = None
    extracted_entities: Optional[Dict[str, Any]] = None

    # AGN2
    evidence_package: Optional[Dict[str, Any]] = None
    case_summary: Optional[str] = None

    # AGN3
    matched_policy_id: Optional[str] = None
    recommended_outcome: Optional[str] = None
    calculated_redress: Optional[float] = 0.00
    goodwill_amount: Optional[float] = 0.00
    policy_rationale: Optional[str] = None

    # AGN4
    draft_response_letter: Optional[str] = None
    compliance_check_passed: Optional[bool] = False
    compliance_check_details: Optional[Dict[str, Any]] = None

    # Governance
    autonomy_zone: Optional[str] = "GREEN"
    reviewer_decision: Optional[str] = None
    reviewer_notes: Optional[str] = None
    reviewed_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class AuditTraceResponse(BaseModel):
    trace_id: int
    complaint_id: str
    step_name: str
    agent_name: str
    input_payload: Dict[str, Any]
    output_payload: Dict[str, Any]
    confidence_score: Optional[float] = None
    execution_time_ms: Optional[int] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class ComplaintDetailResponse(ComplaintResponse):
    customer_name: Optional[str] = None
    customer_age: Optional[int] = None
    audit_traces: List[AuditTraceResponse] = []
