from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.database import get_db
from app.models.complaint import Complaint
from app.models.customer import Customer
from app.models.audit import AuditTrace
from app.schemas.complaint_schema import ComplaintResponse, ComplaintDetailResponse
from app.schemas.review_schema import ReviewDecisionRequest

router = APIRouter(prefix="/api/reviews", tags=["Human Review Workflow"])

@router.get("/pending", response_model=List[ComplaintResponse])
def get_pending_reviews(db: Session = Depends(get_db)):
    """Returns all complaints awaiting human review (Amber Zone)."""
    return db.query(Complaint).filter(Complaint.status == "PENDING_HUMAN_REVIEW").order_by(desc(Complaint.created_at)).all()

@router.post("/{complaint_id}/decision", response_model=ComplaintDetailResponse)
def submit_review_decision(complaint_id: str, payload: ReviewDecisionRequest, db: Session = Depends(get_db)):
    """Processes a Human Reviewer decision (Approve / Modify / Reject) and resolves the case."""
    complaint = db.query(Complaint).filter(Complaint.complaint_id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    
    complaint.reviewer_decision = payload.decision
    complaint.reviewer_notes = payload.reviewer_notes
    complaint.reviewed_at = datetime.utcnow()
    complaint.resolved_at = datetime.utcnow()

    if payload.decision == "APPROVED":
        complaint.status = "RESOLVED"
    elif payload.decision == "MODIFIED":
        if payload.redress_amount is not None:
            complaint.calculated_redress = payload.redress_amount
        if payload.goodwill_amount is not None:
            complaint.goodwill_amount = payload.goodwill_amount
        if payload.custom_letter:
            complaint.draft_response_letter = payload.custom_letter
        complaint.status = "RESOLVED"
    elif payload.decision == "REJECTED":
        complaint.status = "REJECTED"
        complaint.recommended_outcome = "Rejected"
        complaint.calculated_redress = 0.00
        complaint.goodwill_amount = 0.00
        if payload.custom_letter:
            complaint.draft_response_letter = payload.custom_letter
    else:
        raise HTTPException(status_code=400, detail="Invalid decision. Must be APPROVED, MODIFIED, or REJECTED.")

    # Record Human Decision in Audit Trace
    trace = AuditTrace(
        complaint_id=complaint_id,
        step_name="HUMAN_REVIEW",
        agent_name="Complaints Case Handler (HITL)",
        input_payload={"decision": payload.decision, "notes": payload.reviewer_notes},
        output_payload={
            "final_status": complaint.status,
            "final_redress": float(complaint.calculated_redress or 0.0),
            "final_goodwill": float(complaint.goodwill_amount or 0.0)
        },
        confidence_score=100.0,
        execution_time_ms=0
    )
    db.add(trace)
    db.commit()
    db.refresh(complaint)

    customer = db.query(Customer).filter(Customer.customer_id == complaint.customer_id).first()
    traces = db.query(AuditTrace).filter(AuditTrace.complaint_id == complaint_id).order_by(AuditTrace.trace_id).all()

    resp = ComplaintDetailResponse.from_orm(complaint)
    resp.customer_name = customer.customer_name if customer else "Unknown"
    resp.customer_age = customer.age if customer else None
    resp.audit_traces = traces
    return resp
