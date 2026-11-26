from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from app.database import Base

class AuditTrace(Base):
    __tablename__ = "audit_traces"

    trace_id = Column(Integer, primary_key=True, autoincrement=True)
    complaint_id = Column(String(50), ForeignKey("complaints.complaint_id", ondelete="CASCADE"), nullable=False)
    step_name = Column(String(50), nullable=False) # 'TRIAGE_AGENT', 'EVIDENCE_AGENT', 'POLICY_AGENT', 'DRAFT_AGENT', 'HUMAN_REVIEW'
    agent_name = Column(String(100), nullable=False)
    input_payload = Column(JSONB, nullable=False)
    output_payload = Column(JSONB, nullable=False)
    confidence_score = Column(Numeric(5, 2), nullable=True)
    execution_time_ms = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    complaint = relationship("Complaint", back_populates="audit_traces")
