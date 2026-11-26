import json
import re
from typing import Dict, Any, Optional
from app.schemas.agent_schemas import TriageResult
from app.config import settings

class TriageAgent:
    """AGN1: Analyzes incoming complaint, extracts entities, assesses priority & vulnerability."""

    def __init__(self):
        self.agent_name = "AGN1 - Triage Agent"

    def process(self, narrative: str, amount: float, customer: Dict[str, Any]) -> TriageResult:
        customer_age = customer.get("age", 35)
        is_known_vulnerable = customer.get("vulnerable_customer", False)
        vulnerability_notes = customer.get("vulnerability_notes", "")

        # Fallback/heuristic classification matching standard scenario taxonomy
        narrative_lower = narrative.lower()
        
        # 1. Classification & Category Identification
        if any(w in narrative_lower for w in ["unauthorized", "unauthorised", "fraud", "stolen", "card usage", "international transfer"]):
            category = "Unauthorized Transaction"
            priority = "High" if amount < 1000 else "Critical"
        elif any(w in narrative_lower for w in ["atm", "dispense", "cash withdrawal", "machine"]):
            category = "ATM Cash Withdrawal Issue"
            priority = "High"
        elif any(w in narrative_lower for w in ["duplicate", "twice", "charged 2x", "subscription charge"]):
            category = "Duplicate Charge"
            priority = "Medium"
        elif any(w in narrative_lower for w in ["mortgage", "interest calculation", "rate switch", "variable rate"]):
            category = "Mortgage Rate Dispute"
            priority = "High" if amount > 2000 else "Medium"
        elif any(w in narrative_lower for w in ["waiting", "support", "service", "delay", "branch", "understanding"]):
            category = "Service Quality Complaint"
            priority = "Low" if amount == 0 else "Medium"
        else:
            category = "Service Quality Complaint"
            priority = "Medium"

        # 2. Vulnerability Detection
        is_vulnerable = is_known_vulnerable or customer_age >= settings.VULNERABLE_AGE_THRESHOLD
        if any(w in narrative_lower for w in ["bereavement", "passed away", "deceased", "hospital", "pensioner", "hardship", "struggles"]):
            is_vulnerable = True

        if is_vulnerable:
            priority = "Critical" if priority in ["High", "Critical"] else "High"

        # 3. Mortgage Dispute Flag
        is_mortgage = (category == "Mortgage Rate Dispute")

        # 4. Mandatory Escalation Evaluation
        escalation_reasons = []
        if is_vulnerable:
            escalation_reasons.append(f"Vulnerable Customer Detected (Age: {customer_age})")
        if is_mortgage:
            escalation_reasons.append("Mortgage Dispute requires specialist review")
        if amount > settings.HIGH_VALUE_THRESHOLD:
            escalation_reasons.append(f"High-Value Amount (£{amount:.2f} > £{settings.HIGH_VALUE_THRESHOLD:.2f})")
        
        confidence = 95.0 if category != "Service Quality Complaint" else 91.0
        if confidence < settings.AUTO_CONFIDENCE_THRESHOLD:
            escalation_reasons.append("Low Agent Confidence (<80%)")

        escalation_required = len(escalation_reasons) > 0
        escalation_text = "; ".join(escalation_reasons) if escalation_required else None

        extracted_entities = {
            "disputed_amount": amount,
            "detected_category": category,
            "customer_age": customer_age,
            "channel_hint": "Card/POS" if "card" in narrative_lower else "Digital Banking"
        }

        return TriageResult(
            complaint_type=category,
            priority=priority,
            is_vulnerable=is_vulnerable,
            is_mortgage_dispute=is_mortgage,
            confidence_score=confidence,
            escalation_required=escalation_required,
            escalation_reason=escalation_text,
            extracted_entities=extracted_entities
        )
