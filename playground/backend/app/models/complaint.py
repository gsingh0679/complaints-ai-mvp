from sqlalchemy import Column, String, Numeric, Boolean, Text, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from app.database import Base

class Complaint(Base):
    __tablename__ = "complaints"

    complaint_id = Column(String(50), primary_key=True, index=True)
    customer_id = Column(String(50), ForeignKey("customers.customer_id", ondelete="RESTRICT"), nullable=False)
    account_number = Column(String(50), ForeignKey("accounts.account_number", ondelete="SET NULL"), nullable=True)
    
    channel = Column(String(30), default="WEB_FORM")
    raw_description = Column(Text, nullable=False)
    amount = Column(Numeric(10, 2), default=0.00)
    submission_date = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String(50), default="OPEN") # 'OPEN', 'PENDING_HUMAN_REVIEW', 'RESOLVED', 'REJECTED'

    # AGN1 Triage
    complaint_type = Column(String(100), nullable=True)
    priority = Column(String(20), default="Medium")
    is_vulnerable = Column(Boolean, default=False)
    triage_confidence = Column(Numeric(5, 2), nullable=True)
    is_escalation_required = Column(Boolean, default=False)
    escalation_reason = Column(Text, nullable=True)
    extracted_entities = Column(JSONB, nullable=True)

    # AGN2 Evidence
    evidence_package = Column(JSONB, nullable=True)
    case_summary = Column(Text, nullable=True)

    # AGN3 Policy
    matched_policy_id = Column(String(50), ForeignKey("policies.policy_id", ondelete="SET NULL"), nullable=True)
    recommended_outcome = Column(String(50), nullable=True)
    calculated_redress = Column(Numeric(10, 2), default=0.00)
    goodwill_amount = Column(Numeric(10, 2), default=0.00)
    policy_rationale = Column(Text, nullable=True)

    # AGN4 Draft
    draft_response_letter = Column(Text, nullable=True)
    compliance_check_passed = Column(Boolean, default=False)
    compliance_check_details = Column(JSONB, nullable=True)

    # Governance
    autonomy_zone = Column(String(10), default="GREEN") # 'GREEN', 'AMBER'
    reviewer_decision = Column(String(50), nullable=True)
    reviewer_notes = Column(Text, nullable=True)
    reviewed_at = Column(DateTime(timezone=True), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    resolved_at = Column(DateTime(timezone=True), nullable=True)

    customer = relationship("Customer", back_populates="complaints")
    account = relationship("Account", back_populates="complaints")
    policy = relationship("Policy", back_populates="complaints")
    audit_traces = relationship("AuditTrace", back_populates="complaint", cascade="all, delete-orphan")
