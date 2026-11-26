import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.database import get_db
from app.models.complaint import Complaint
from app.models.customer import Customer
from app.models.account import Account
from app.models.audit import AuditTrace
from app.schemas.complaint_schema import ComplaintCreate, ComplaintResponse, ComplaintDetailResponse
from app.services.orchestrator import ComplaintOrchestrator

router = APIRouter(prefix="/api/complaints", tags=["Complaints"])

@router.post("/intake", response_model=ComplaintDetailResponse)
def intake_complaint(payload: ComplaintCreate, db: Session = Depends(get_db)):
    """Ingests a new complaint and executes the 4-agent pipeline immediately."""
    
    # 1. Verify Customer
    customer = db.query(Customer).filter(Customer.customer_id == payload.customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail=f"Customer ID {payload.customer_id} not found.")

    # 2. Match or fallback Account
    account_number = payload.account_number
    if not account_number:
        acc = db.query(Account).filter(Account.customer_id == payload.customer_id).first()
        if acc:
            account_number = acc.account_number

    complaint_id = f"CMP-{uuid.uuid4().hex[:6].upper()}"

    # 3. Create Complaint in DB
    new_complaint = Complaint(
        complaint_id=complaint_id,
        customer_id=customer.customer_id,
        account_number=account_number,
        channel=payload.channel,
        raw_description=payload.raw_description,
        amount=payload.amount,
        status="OPEN"
    )
    db.add(new_complaint)
    db.commit()
    db.refresh(new_complaint)

    # 4. Trigger 4-Agent Orchestrator Pipeline
    orchestrator = ComplaintOrchestrator(db)
    processed_complaint = orchestrator.run_pipeline(new_complaint)

    # 5. Fetch audit traces
    traces = db.query(AuditTrace).filter(AuditTrace.complaint_id == complaint_id).order_by(AuditTrace.trace_id).all()

    resp = ComplaintDetailResponse.from_orm(processed_complaint)
    resp.customer_name = customer.customer_name
    resp.customer_age = customer.age
    resp.audit_traces = traces
    return resp

@router.get("", response_model=List[ComplaintResponse])
def get_complaints(
    status: Optional[str] = None,
    category: Optional[str] = None,
    zone: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Lists all complaints with optional filtering."""
    query = db.query(Complaint)
    if status:
        query = query.filter(Complaint.status == status)
    if category:
        query = query.filter(Complaint.complaint_type == category)
    if zone:
        query = query.filter(Complaint.autonomy_zone == zone)
    
    return query.order_by(desc(Complaint.created_at)).all()

@router.get("/{complaint_id}", response_model=ComplaintDetailResponse)
def get_complaint_detail(complaint_id: str, db: Session = Depends(get_db)):
    """Retrieves single complaint details and all associated agent audit traces."""
    complaint = db.query(Complaint).filter(Complaint.complaint_id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    
    customer = db.query(Customer).filter(Customer.customer_id == complaint.customer_id).first()
    traces = db.query(AuditTrace).filter(AuditTrace.complaint_id == complaint_id).order_by(AuditTrace.trace_id).all()

    resp = ComplaintDetailResponse.from_orm(complaint)
    resp.customer_name = customer.customer_name if customer else "Unknown"
    resp.customer_age = customer.age if customer else None
    resp.audit_traces = traces
    return resp
