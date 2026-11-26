from sqlalchemy import Column, String, Numeric, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Policy(Base):
    __tablename__ = "policies"

    policy_id = Column(String(50), primary_key=True, index=True)
    complaint_type = Column(String(100), nullable=False)
    policy_name = Column(String(150), nullable=False)
    rule_description = Column(Text, nullable=False)
    standard_redress_formula = Column(String(100), nullable=False)
    auto_approval_threshold = Column(Numeric(10, 2), default=1000.00)

    complaints = relationship("Complaint", back_populates="policy")
