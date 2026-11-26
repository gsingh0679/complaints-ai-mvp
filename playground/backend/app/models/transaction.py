from sqlalchemy import Column, String, Numeric, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    transaction_id = Column(String(50), primary_key=True, index=True)
    account_number = Column(String(50), ForeignKey("accounts.account_number", ondelete="CASCADE"), nullable=False)
    transaction_date = Column(DateTime(timezone=True), nullable=False)
    amount = Column(Numeric(10, 2), nullable=False)
    fee_applied = Column(Numeric(10, 2), default=0.00)
    transaction_type = Column(String(50), nullable=False)
    description = Column(Text, nullable=False)

    account = relationship("Account", back_populates="transactions")
