from sqlalchemy import Column, String, Integer, Boolean, Text, DateTime, func
from sqlalchemy.orm import relationship
from app.database import Base

class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(String(50), primary_key=True, index=True)
    customer_name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    vulnerable_customer = Column(Boolean, default=False)
    vulnerability_notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    accounts = relationship("Account", back_populates="customer", cascade="all, delete-orphan")
    complaints = relationship("Complaint", back_populates="customer")
