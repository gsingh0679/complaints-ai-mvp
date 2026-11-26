from pydantic import BaseModel
from typing import Dict, Any, List

class MetricSummary(BaseModel):
    total_complaints: int
    open_complaints: int
    resolved_complaints: int
    pending_human_review: int
    vulnerable_cases: int
    straight_through_rate_pct: float
    total_redress_paid: float
    average_confidence_pct: float

class CategoryBreakdown(BaseModel):
    category: str
    count: int

class DashboardResponse(BaseModel):
    metrics: MetricSummary
    category_distribution: List[CategoryBreakdown]
    recent_activity: List[Dict[str, Any]]
