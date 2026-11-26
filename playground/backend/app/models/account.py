from sqlalchemy import Column, String, Numeric, Date, ForeignKey, func
from sqlalchemy.orm import relationship
from app.database import Base

class Account(Base):
    __tablename__ = "accounts"

    account_number = Column(String(50), primary_key=True, index=True)
    customer_id = Column(String(50), ForeignKey("customers.customer_id", ondelete="CASCADE"), nullable=False)
    account_type = Column(String(50), nullable=False)
    balance = Column(Numeric(12, 2), default=0.00, nullable=False)
    opened_date = Column(Date, default=func.current_date(), nullable=False)

    customer = relationship("Customer", back_populates="accounts")
    transactions = relationship("Transaction", back_populates="account", cascade="all, delete-orphan")
    complaints = relationship("Complaint", back_populates="account")
