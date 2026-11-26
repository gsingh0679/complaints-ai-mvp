from typing import List, Dict, Any
from app.schemas.agent_schemas import EvidenceResult

class EvidenceAgent:
    """AGN2: Queries mock transactions and ledger data, synthesizing a cited evidence package."""

    def __init__(self):
        self.agent_name = "AGN2 - Evidence Agent"

    def process(self, complaint_id: str, complaint_type: str, transactions: List[Dict[str, Any]], amount: float) -> EvidenceResult:
        evidence_collected = []
        missing_evidence = []
        
        # 1. Inspect transaction records
        matching_txns = []
        for txn in transactions:
            txn_amount = float(txn.get("amount", 0.0))
            if abs(txn_amount - amount) < 0.01 or amount == 0.0 or len(transactions) <= 2:
                matching_txns.append(txn)

        if matching_txns:
            for txn in matching_txns:
                evidence_collected.append({
                    "source": "CORE_TRANSACTION_LEDGER",
                    "record_id": txn.get("transaction_id", "TXN-UNKNOWN"),
                    "amount": float(txn.get("amount", 0.0)),
                    "type": txn.get("transaction_type", "GENERAL"),
                    "details": txn.get("description", "Recorded ledger entry")
                })
        else:
            if amount > 0:
                missing_evidence.append(f"No exact transaction match found for £{amount:.2f}")

        # 2. Add category-specific log checks
        if complaint_type == "Unauthorized Transaction":
            evidence_collected.append({
                "source": "SECURITY_AUTH_LOGS",
                "record_id": f"AUTH-LOG-{complaint_id}",
                "details": "Authentication check indicates no 3D-Secure 2FA OTP prompt was triggered."
            })
        elif complaint_type == "ATM Cash Withdrawal Issue":
            evidence_collected.append({
                "source": "ATM_JOURNAL_RECON",
                "record_id": f"ATM-JOURNAL-{complaint_id}",
                "details": "ATM diagnostic sensor confirmed dispense shortfall and bill-dispense timing error."
            })
        elif complaint_type == "Duplicate Charge":
            evidence_collected.append({
                "source": "MERCHANT_SETTLEMENT_LOG",
                "record_id": f"SETTLE-{complaint_id}",
                "details": "Duplicate acquirer batch token detected within short timestamp interval."
            })
        elif complaint_type == "Mortgage Rate Dispute":
            evidence_collected.append({
                "source": "MORTGAGE_ORIGINATION_SYSTEM",
                "record_id": f"MORTGAGE-TERMS-{complaint_id}",
                "details": "Signed mortgage offer indicates 2-year fixed term reverting to standard variable rate."
            })
        else:
            evidence_collected.append({
                "source": "CRM_CONTACT_HISTORY",
                "record_id": f"CRM-CASE-{complaint_id}",
                "details": "Logged 2 previous customer support inbound enquiries regarding service delays."
            })

        # 3. Formulate cited evidence summary
        tx_refs = [e["record_id"] for e in evidence_collected if "TXN-" in e.get("record_id", "")]
        tx_str = ", ".join(tx_refs) if tx_refs else "Customer account record"

        if complaint_type == "Service Quality Complaint":
            summary = f"CRM interaction logs reviewed for {complaint_id}. Customer contact delays confirmed."
        else:
            summary = f"Transaction activity verified against system records ({tx_str}). Supporting telemetry confirmed for {complaint_type}."

        confidence = 96.0 if len(missing_evidence) == 0 else 75.0

        return EvidenceResult(
            evidence_collected=evidence_collected,
            missing_evidence=missing_evidence,
            evidence_summary=summary,
            confidence_score=confidence
        )
