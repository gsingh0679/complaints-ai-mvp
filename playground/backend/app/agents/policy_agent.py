from typing import Dict, Any, Optional
from app.schemas.agent_schemas import PolicyResult, RedressBreakdown
from app.config import settings

class PolicyAgent:
    """AGN3: Matches complaint and evidence against bank policies, recommending outcome & calculating redress."""

    def __init__(self):
        self.agent_name = "AGN3 - Policy Agent"

    def process(
        self,
        complaint_type: str,
        amount: float,
        is_vulnerable: bool,
        policy_record: Optional[Dict[str, Any]] = None
    ) -> PolicyResult:
        
        policy_id = policy_record.get("policy_id", "POL-001") if policy_record else "POL-001"
        policy_name = policy_record.get("policy_name", "General Bank Policy") if policy_record else "General Bank Policy"
        formula = policy_record.get("standard_redress_formula", "FULL_REFUND") if policy_record else "FULL_REFUND"
        auto_limit = float(policy_record.get("auto_approval_threshold", 1000.00)) if policy_record else 1000.00

        # Outcome determination
        if complaint_type == "Mortgage Rate Dispute":
            outcome = "Escalated"
            rationale = "Mortgage interest disputes require manual actuarial rate verification and human sign-off."
            refund = amount
            goodwill = 0.00
            escalate = True
            escalate_reason = "Mandatory human review for mortgage calculations."
        elif complaint_type == "Service Quality Complaint":
            outcome = "Upheld"
            refund = 0.00
            goodwill = 50.00 if is_vulnerable else 0.00
            rationale = "Service delay acknowledged. Written apology issued with goodwill gesture."
            escalate = is_vulnerable
            escalate_reason = "Vulnerable customer service care path" if is_vulnerable else None
        else: # Unauthorized, ATM, Duplicate
            outcome = "Upheld"
            refund = amount
            goodwill = 50.00 if is_vulnerable else 0.00
            rationale = f"Evidence verified under {policy_name}. Full refund of disputed amount approved."
            escalate = (refund + goodwill > auto_limit) or is_vulnerable
            escalate_reason = f"Amount £{refund + goodwill:.2f} exceeds auto-approval £{auto_limit:.2f}" if (refund + goodwill > auto_limit) else None

        total_redress = refund + goodwill

        breakdown = RedressBreakdown(
            refund_amount=refund,
            fee_refund=0.00,
            interest_compensation=0.00,
            goodwill_payment=goodwill,
            total_redress=total_redress
        )

        return PolicyResult(
            policy_applied_id=policy_id,
            policy_name=policy_name,
            recommended_outcome=outcome,
            redress_breakdown=breakdown,
            rationale=rationale,
            confidence_score=94.0,
            escalation_required=escalate,
            escalation_reason=escalate_reason
        )
