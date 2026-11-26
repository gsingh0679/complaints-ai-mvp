from pydantic import BaseModel
from typing import Optional

class ReviewDecisionRequest(BaseModel):
    decision: str # 'APPROVED', 'MODIFIED', 'REJECTED'
    redress_amount: Optional[float] = None
    goodwill_amount: Optional[float] = None
    custom_letter: Optional[str] = None
    reviewer_notes: str
