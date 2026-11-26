import time
import json
from datetime import datetime
from sqlalchemy.orm import Session

from app.models.complaint import Complaint
from app.models.customer import Customer
from app.models.account import Account
from app.models.transaction import Transaction
from app.models.policy import Policy
from app.models.audit import AuditTrace

from app.agents.triage_agent import TriageAgent
from app.agents.evidence_agent import EvidenceAgent
from app.agents.policy_agent import PolicyAgent
from app.agents.draft_agent import DraftAgent
from app.config import settings

class ComplaintOrchestrator:
    """Supervises the 4-agent pipeline execution and enforces Amber/Green gating."""

    def __init__(self, db: Session):
        self.db = db
        self.triage_agent = TriageAgent()
        self.evidence_agent = EvidenceAgent()
        self.policy_agent = PolicyAgent()
        self.draft_agent = DraftAgent()

    def run_pipeline(self, complaint: Complaint) -> Complaint:
        # Load customer
        customer = self.db.query(Customer).filter(Customer.customer_id == complaint.customer_id).first()
        customer_dict = {
            "customer_id": customer.customer_id if customer else complaint.customer_id,
            "name": customer.customer_name if customer else "Valued Customer",
            "age": customer.age if customer else 35,
            "vulnerable_customer": customer.vulnerable_customer if customer else False,
            "vulnerability_notes": customer.vulnerability_notes if customer else ""
        }

        # ----------------------------------------------------------------------
        # STEP 1: AGN1 - Triage Agent
        # ----------------------------------------------------------------------
        t0 = time.time()
        triage_res = self.triage_agent.process(
            narrative=complaint.raw_description,
            amount=float(complaint.amount),
            customer=customer_dict
        )
        t1 = time.time()

        complaint.complaint_type = triage_res.complaint_type
        complaint.priority = triage_res.priority
        complaint.is_vulnerable = triage_res.is_vulnerable
        complaint.triage_confidence = triage_res.confidence_score
        complaint.is_escalation_required = triage_res.escalation_required
        complaint.escalation_reason = triage_res.escalation_reason
        complaint.extracted_entities = triage_res.extracted_entities

        # Log Trace 1
        self._log_trace(
            complaint_id=complaint.complaint_id,
            step_name="TRIAGE_AGENT",
            agent_name="AGN1 - Triage Agent",
            input_payload={"narrative": complaint.raw_description, "amount": float(complaint.amount), "customer": customer_dict},
            output_payload=triage_res.dict(),
            confidence=triage_res.confidence_score,
            execution_time_ms=int((t1 - t0) * 1000)
        )

        # ----------------------------------------------------------------------
        # STEP 2: AGN2 - Evidence Agent
        # ----------------------------------------------------------------------
        # Retrieve account transactions
        txns = []
        if complaint.account_number:
            txn_records = self.db.query(Transaction).filter(Transaction.account_number == complaint.account_number).all()
            txns = [
                {
                    "transaction_id": t.transaction_id,
                    "amount": float(t.amount),
                    "transaction_type": t.transaction_type,
                    "description": t.description,
                    "date": str(t.transaction_date)
                }
                for t in txn_records
            ]

        t0 = time.time()
        evidence_res = self.evidence_agent.process(
            complaint_id=complaint.complaint_id,
            complaint_type=complaint.complaint_type,
            transactions=txns,
            amount=float(complaint.amount)
        )
        t1 = time.time()

        complaint.evidence_package = {
            "evidence_collected": evidence_res.evidence_collected,
            "missing_evidence": evidence_res.missing_evidence
        }
        complaint.case_summary = evidence_res.evidence_summary

        # Log Trace 2
        self._log_trace(
            complaint_id=complaint.complaint_id,
            step_name="EVIDENCE_AGENT",
            agent_name="AGN2 - Evidence Agent",
            input_payload={"account_number": complaint.account_number, "complaint_type": complaint.complaint_type, "txn_count": len(txns)},
            output_payload=evidence_res.dict(),
            confidence=evidence_res.confidence_score,
            execution_time_ms=int((t1 - t0) * 1000)
        )

        # ----------------------------------------------------------------------
        # STEP 3: AGN3 - Policy Agent
        # ----------------------------------------------------------------------
        policy = self.db.query(Policy).filter(Policy.complaint_type == complaint.complaint_type).first()
        policy_dict = {
            "policy_id": policy.policy_id if policy else "POL-001",
            "policy_name": policy.policy_name if policy else "General Policy",
            "standard_redress_formula": policy.standard_redress_formula if policy else "FULL_REFUND",
            "auto_approval_threshold": float(policy.auto_approval_threshold) if policy else 1000.00
        }

        t0 = time.time()
        policy_res = self.policy_agent.process(
            complaint_type=complaint.complaint_type,
            amount=float(complaint.amount),
            is_vulnerable=complaint.is_vulnerable,
            policy_record=policy_dict
        )
        t1 = time.time()

        complaint.matched_policy_id = policy_res.policy_applied_id
        complaint.recommended_outcome = policy_res.recommended_outcome
        complaint.calculated_redress = policy_res.redress_breakdown.refund_amount
        complaint.goodwill_amount = policy_res.redress_breakdown.goodwill_payment
        complaint.policy_rationale = policy_res.rationale

        if policy_res.escalation_required:
            complaint.is_escalation_required = True
            complaint.escalation_reason = (complaint.escalation_reason or "") + (f"; {policy_res.escalation_reason}" if policy_res.escalation_reason else "")

        # Log Trace 3
        self._log_trace(
            complaint_id=complaint.complaint_id,
            step_name="POLICY_AGENT",
            agent_name="AGN3 - Policy Agent",
            input_payload={"complaint_type": complaint.complaint_type, "policy_id": policy_dict["policy_id"], "amount": float(complaint.amount)},
            output_payload=policy_res.dict(),
            confidence=policy_res.confidence_score,
            execution_time_ms=int((t1 - t0) * 1000)
        )

        # ----------------------------------------------------------------------
        # STEP 4: AGN4 - Draft Agent
        # ----------------------------------------------------------------------
        total_payout = float(complaint.calculated_redress or 0.0) + float(complaint.goodwill_amount or 0.0)
        t0 = time.time()
        draft_res = self.draft_agent.process(
            customer_name=customer_dict["name"],
            complaint_type=complaint.complaint_type,
            outcome=complaint.recommended_outcome,
            total_redress=total_payout,
            rationale=complaint.policy_rationale or "",
            is_vulnerable=complaint.is_vulnerable
        )
        t1 = time.time()

        complaint.draft_response_letter = draft_res.response_letter
        complaint.compliance_check_passed = draft_res.compliance_check_passed
        complaint.compliance_check_details = draft_res.compliance_checklist

        if not draft_res.compliance_check_passed:
            complaint.is_escalation_required = True
            complaint.escalation_reason = (complaint.escalation_reason or "") + "; Compliance check failed"

        # Log Trace 4
        self._log_trace(
            complaint_id=complaint.complaint_id,
            step_name="DRAFT_AGENT",
            agent_name="AGN4 - Draft Agent",
            input_payload={"customer_name": customer_dict["name"], "outcome": complaint.recommended_outcome, "total_payout": total_payout},
            output_payload=draft_res.dict(),
            confidence=draft_res.confidence_score,
            execution_time_ms=int((t1 - t0) * 1000)
        )

        # ----------------------------------------------------------------------
        # SUPERVISOR ROUTING GATE (Green vs Amber)
        # ----------------------------------------------------------------------
        if complaint.is_escalation_required:
            complaint.autonomy_zone = "AMBER"
            complaint.status = "PENDING_HUMAN_REVIEW"
        else:
            complaint.autonomy_zone = "GREEN"
            complaint.status = "RESOLVED"
            complaint.resolved_at = datetime.utcnow()

        self.db.commit()
        self.db.refresh(complaint)
        return complaint

    def _log_trace(self, complaint_id: str, step_name: str, agent_name: str, input_payload: dict, output_payload: dict, confidence: float, execution_time_ms: int):
        trace = AuditTrace(
            complaint_id=complaint_id,
            step_name=step_name,
            agent_name=agent_name,
            input_payload=input_payload,
            output_payload=output_payload,
            confidence_score=confidence,
            execution_time_ms=execution_time_ms
        )
        self.db.add(trace)
        self.db.commit()
