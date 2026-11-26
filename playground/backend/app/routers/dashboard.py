from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc

from app.database import get_db
from app.models.complaint import Complaint
from app.models.customer import Customer
from app.schemas.dashboard_schema import DashboardResponse, MetricSummary, CategoryBreakdown

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard & Metrics"])

@router.get("/metrics", response_model=DashboardResponse)
def get_dashboard_metrics(db: Session = Depends(get_db)):
    """Computes real-time operational aggregates and activity feeds."""
    
    total = db.query(func.count(Complaint.complaint_id)).scalar() or 0
    resolved = db.query(func.count(Complaint.complaint_id)).filter(Complaint.status.in_(["RESOLVED", "REJECTED"])).scalar() or 0
    pending_review = db.query(func.count(Complaint.complaint_id)).filter(Complaint.status == "PENDING_HUMAN_REVIEW").scalar() or 0
    open_cases = db.query(func.count(Complaint.complaint_id)).filter(Complaint.status == "OPEN").scalar() or 0
    vulnerable = db.query(func.count(Complaint.complaint_id)).filter(Complaint.is_vulnerable == True).scalar() or 0
    
    # Straight-Through Rate (Green Zone %)
    green_count = db.query(func.count(Complaint.complaint_id)).filter(Complaint.autonomy_zone == "GREEN").scalar() or 0
    stp_rate = (green_count / total * 100.0) if total > 0 else 0.0

    # Total Redress Paid
    redress_sum = db.query(func.sum(Complaint.calculated_redress + Complaint.goodwill_amount)).filter(Complaint.status == "RESOLVED").scalar() or 0.0

    # Average Confidence
    avg_conf = db.query(func.avg(Complaint.triage_confidence)).scalar() or 95.0

    metrics = MetricSummary(
        total_complaints=total,
        open_complaints=open_cases,
        resolved_complaints=resolved,
        pending_human_review=pending_review,
        vulnerable_cases=vulnerable,
        straight_through_rate_pct=round(float(stp_rate), 1),
        total_redress_paid=round(float(redress_sum), 2),
        average_confidence_pct=round(float(avg_conf), 1)
    )

    # Category breakdown
    cat_query = db.query(
        Complaint.complaint_type,
        func.count(Complaint.complaint_id)
    ).group_by(Complaint.complaint_type).all()

    category_dist = [
        CategoryBreakdown(category=cat or "Unclassified", count=cnt)
        for cat, cnt in cat_query
    ]

    # Recent activity list
    recent_complaints = db.query(Complaint).order_by(desc(Complaint.created_at)).limit(10).all()
    activity = []
    for c in recent_complaints:
        customer = db.query(Customer).filter(Customer.customer_id == c.customer_id).first()
        activity.append({
            "complaint_id": c.complaint_id,
            "customer_name": customer.customer_name if customer else "Unknown",
            "category": c.complaint_type or "Unclassified",
            "amount": float(c.amount or 0.0),
            "priority": c.priority or "Medium",
            "autonomy_zone": c.autonomy_zone or "GREEN",
            "status": c.status,
            "is_vulnerable": c.is_vulnerable,
            "created_at": c.created_at.isoformat() if c.created_at else None
        })

    return DashboardResponse(
        metrics=metrics,
        category_distribution=category_dist,
        recent_activity=activity
    )
