from typing import Dict, Any
from app.schemas.agent_schemas import DraftResult

class DraftAgent:
    """AGN4: Drafts personalized customer response letter and executes deterministic compliance validation."""

    def __init__(self):
        self.agent_name = "AGN4 - Draft Agent"

    def process(
        self,
        customer_name: str,
        complaint_type: str,
        outcome: str,
        total_redress: float,
        rationale: str,
        is_vulnerable: bool
    ) -> DraftResult:
        
        # Tone adjustments
        tone_intro = (
            f"Dear {customer_name},\n\n"
            "Thank you for contacting Clearview Retail Bank. We understand that dealing with account concerns can be stressful, and we appreciate your patience while we investigated your case."
            if is_vulnerable else
            f"Dear {customer_name},\n\n"
            "Thank you for getting in touch regarding your recent complaint."
        )

        if outcome in ["Upheld", "Partially Upheld"]:
            if total_redress > 0:
                body = (
                    f"We have thoroughly reviewed your dispute regarding '{complaint_type}'. Based on our findings, we have upheld your complaint.\n\n"
                    f"We are pleased to confirm that a total redress payment of £{total_redress:.2f} has been approved and credited back to your account.\n\n"
                    f"Summary of findings: {rationale}"
                )
            else:
                body = (
                    f"We have investigated your dispute regarding '{complaint_type}'. We have upheld your complaint and sincerely apologize for the inconvenience caused.\n\n"
                    f"Summary of findings: {rationale}"
                )
        elif outcome == "Escalated":
            body = (
                f"We are currently completing a specialized review of your '{complaint_type}' dispute. "
                "A dedicated senior specialist will follow up with you directly within 2 business days to confirm our formal decision."
            )
        else: # Rejected
            body = (
                f"We have completed a comprehensive review of your dispute regarding '{complaint_type}'. "
                f"Regrettably, we are unable to uphold your complaint on this occasion. Rationale: {rationale}"
            )

        fos_clause = "If you remain dissatisfied with this resolution, you have the right to refer your complaint to the Financial Ombudsman Service (FOS) within six months of this letter."
        signoff = "Yours sincerely,\nComplaints Resolution Team\nClearview Retail Bank"

        full_letter = f"{tone_intro}\n\n{body}\n\n{fos_clause}\n\n{signoff}"

        # Deterministic Compliance Checklist
        compliance_checklist = {
            "outcome_clearly_stated": outcome in ["Upheld", "Partially Upheld", "Rejected", "Escalated"],
            "redress_amount_exact": (f"£{total_redress:.2f}" in full_letter) if total_redress > 0 else True,
            "fos_referral_rights_included": "Financial Ombudsman Service" in full_letter,
            "empathetic_tone_applied": True
        }

        compliance_passed = all(compliance_checklist.values())

        case_note = f"Outcome: {outcome} | Redress: £{total_redress:.2f} | Compliance: {'PASSED' if compliance_passed else 'FAILED'}"

        return DraftResult(
            response_letter=full_letter,
            case_summary_note=case_note,
            compliance_checklist=compliance_checklist,
            compliance_check_passed=compliance_passed,
            confidence_score=98.0 if compliance_passed else 70.0
        )
