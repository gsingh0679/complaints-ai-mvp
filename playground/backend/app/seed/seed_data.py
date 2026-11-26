import os
import sys
from datetime import datetime
from sqlalchemy.orm import Session

# Add backend directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.database import SessionLocal, engine, Base
from app.models.customer import Customer
from app.models.account import Account
from app.models.transaction import Transaction
from app.models.policy import Policy
from app.models.complaint import Complaint
from app.models.audit import AuditTrace

def seed_database():
    print("Recreating database tables...")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db: Session = SessionLocal()
    try:
        print("Seeding Policies...")
        policies = [
            Policy(
                policy_id="POL-001",
                complaint_type="Unauthorized Transaction",
                policy_name="Unauthorized Transaction & Fraud Policy",
                rule_description="If unauthorized transfer or POS payment is verified with no customer negligence, refund full disputed amount.",
                standard_redress_formula="FULL_REFUND",
                auto_approval_threshold=1000.00
            ),
            Policy(
                policy_id="POL-002",
                complaint_type="ATM Cash Withdrawal Issue",
                policy_name="ATM Dispense Dispute Policy",
                rule_description="When ATM logs confirm machine dispense shortfall or cash uncollected, reimburse full debited amount.",
                standard_redress_formula="FULL_REFUND",
                auto_approval_threshold=1000.00
            ),
            Policy(
                policy_id="POL-003",
                complaint_type="Duplicate Charge",
                policy_name="Merchant Billing & Duplicate Charge Policy",
                rule_description="If transaction timestamp and merchant token indicate duplicate processing of identical amounts, refund second charge.",
                standard_redress_formula="FULL_REFUND",
                auto_approval_threshold=500.00
            ),
            Policy(
                policy_id="POL-004",
                complaint_type="Mortgage Rate Dispute",
                policy_name="Mortgage Interest & Rate Switch Policy",
                rule_description="Requires full recalculation against signed mortgage offer. Mandatory human review for rate corrections.",
                standard_redress_formula="INTEREST_RECALCULATION",
                auto_approval_threshold=0.00
            ),
            Policy(
                policy_id="POL-005",
                complaint_type="Service Quality Complaint",
                policy_name="Customer Service & Delay Policy",
                rule_description="Issues relating to wait times receive a formal written apology with discretionary goodwill up to £50.",
                standard_redress_formula="APOLOGY_AND_GOODWILL",
                auto_approval_threshold=100.00
            ),
        ]
        db.add_all(policies)

        print("Seeding 20 Customers & Accounts...")
        customer_data = [
            ("CUST001", "John Smith", 34, False, None, "ACC-1001", "CURRENT_ACCOUNT", 3450.00),
            ("CUST002", "Sarah Brown", 78, True, "Elderly customer (Age 78); requires clear telephone follow-up assistance.", "ACC-1002", "CURRENT_ACCOUNT", 12500.00),
            ("CUST003", "David Wilson", 45, False, None, "ACC-1003", "CURRENT_ACCOUNT", 890.50),
            ("CUST004", "Emily Johnson", 29, False, None, "ACC-1004", "CURRENT_ACCOUNT", 2100.00),
            ("CUST005", "Michael Davis", 52, False, None, "ACC-1005", "SAVINGS", 45000.00),
            ("CUST006", "Linda Taylor", 70, True, "Elderly pensioner with physical accessibility needs.", "ACC-1006", "CURRENT_ACCOUNT", 1420.00),
            ("CUST007", "Robert Moore", 41, False, None, "ACC-1007", "MORTGAGE", -245000.00),
            ("CUST008", "Jennifer White", 38, False, None, "ACC-1008", "CREDIT_CARD", -1850.00),
            ("CUST009", "William Harris", 66, False, None, "ACC-1009", "CURRENT_ACCOUNT", 3200.00),
            ("CUST010", "Patricia Martin", 81, True, "Elderly customer (Age 81); bereavement and financial vulnerability.", "ACC-1010", "CURRENT_ACCOUNT", 9500.00),
            ("CUST011", "James Thompson", 55, False, None, "ACC-1011", "CURRENT_ACCOUNT", 4120.00),
            ("CUST012", "Barbara Garcia", 62, False, None, "ACC-1012", "CURRENT_ACCOUNT", 1890.00),
            ("CUST013", "Richard Martinez", 37, False, None, "ACC-1013", "SAVINGS", 15600.00),
            ("CUST014", "Susan Robinson", 74, True, "Senior citizen (Age 74); requested support on complex financial documents.", "ACC-1014", "MORTGAGE", -185000.00),
            ("CUST015", "Joseph Clark", 48, False, None, "ACC-1015", "CREDIT_CARD", -3400.00),
            ("CUST016", "Karen Rodriguez", 68, False, None, "ACC-1016", "CURRENT_ACCOUNT", 2780.00),
            ("CUST017", "Charles Lewis", 83, True, "Digital exclusion; struggles with mobile and online banking interfaces.", "ACC-1017", "CURRENT_ACCOUNT", 5300.00),
            ("CUST018", "Nancy Lee", 33, False, None, "ACC-1018", "CURRENT_ACCOUNT", 1150.00),
            ("CUST019", "Daniel Walker", 58, False, None, "ACC-1019", "MORTGAGE", -310000.00),
            ("CUST020", "Margaret Hall", 79, True, "Elderly customer (Age 79); heightened fraud monitoring required.", "ACC-1020", "CURRENT_ACCOUNT", 8400.00),
        ]

        for cid, name, age, vuln, vnotes, acc_no, acc_type, bal in customer_data:
            cust = Customer(customer_id=cid, customer_name=name, age=age, vulnerable_customer=vuln, vulnerability_notes=vnotes)
            acc = Account(account_number=acc_no, customer_id=cid, account_type=acc_type, balance=bal)
            db.add(cust)
            db.add(acc)

        db.commit()

        print("Seeding Transactions...")
        txns = [
            Transaction(transaction_id="TXN-001", account_number="ACC-1001", transaction_date=datetime(2026, 11, 10, 14, 22), amount=500.00, fee_applied=0.00, transaction_type="POS_PAYMENT", description="Unrecognized POS payment at Electronics Hub Online"),
            Transaction(transaction_id="TXN-002", account_number="ACC-1002", transaction_date=datetime(2026, 11, 12, 9, 15), amount=1200.00, fee_applied=0.00, transaction_type="ONLINE_TRANSFER", description="External faster payment to unknown beneficiary ACC-998811"),
            Transaction(transaction_id="TXN-003", account_number="ACC-1003", transaction_date=datetime(2026, 11, 14, 11, 45), amount=300.00, fee_applied=0.00, transaction_type="ATM_WITHDRAWAL", description="ATM cash withdrawal at High St Branch #04 - Cash uncollected"),
            Transaction(transaction_id="TXN-004", account_number="ACC-1004", transaction_date=datetime(2026, 11, 15, 16, 30), amount=75.00, fee_applied=0.00, transaction_type="POS_PAYMENT", description="Merchant SuperMart POS payment 1/2"),
            Transaction(transaction_id="TXN-004B", account_number="ACC-1004", transaction_date=datetime(2026, 11, 15, 16, 30, 5), amount=75.00, fee_applied=0.00, transaction_type="POS_PAYMENT", description="Merchant SuperMart POS payment 2/2 (Duplicate)"),
            Transaction(transaction_id="TXN-007", account_number="ACC-1007", transaction_date=datetime(2026, 11, 1), amount=2500.00, fee_applied=0.00, transaction_type="MORTGAGE_INTEREST", description="Monthly variable mortgage interest debit"),
        ]
        db.add_all(txns)
        db.commit()

        print("Seeding Complaints & Initial Scenarios...")
        complaint_records = [
            ("CMP001", "CUST001", "ACC-1001", "Customer reports card transaction not recognized.", 500.00, "RESOLVED", "Unauthorized Transaction", "High", False, 95.0, False, "POL-001", "GREEN"),
            ("CMP002", "CUST002", "ACC-1002", "Customer reports unauthorized online banking transfer.", 1200.00, "PENDING_HUMAN_REVIEW", "Unauthorized Transaction", "Critical", True, 96.0, True, "POL-001", "AMBER"),
            ("CMP003", "CUST003", "ACC-1003", "ATM debited account but did not dispense cash.", 300.00, "RESOLVED", "ATM Cash Withdrawal Issue", "High", False, 94.0, False, "POL-002", "GREEN"),
            ("CMP004", "CUST004", "ACC-1004", "Customer charged twice for same merchant transaction.", 75.00, "RESOLVED", "Duplicate Charge", "Medium", False, 98.0, False, "POL-003", "GREEN"),
            ("CMP005", "CUST005", "ACC-1005", "Long waiting time from customer support.", 0.00, "RESOLVED", "Service Quality Complaint", "Low", False, 92.0, False, "POL-005", "GREEN"),
            ("CMP006", "CUST006", "ACC-1006", "ATM cash withdrawal dispute reported.", 400.00, "PENDING_HUMAN_REVIEW", "ATM Cash Withdrawal Issue", "High", True, 93.0, True, "POL-002", "AMBER"),
            ("CMP007", "CUST007", "ACC-1007", "Customer disputes mortgage interest calculation.", 2500.00, "PENDING_HUMAN_REVIEW", "Mortgage Rate Dispute", "Medium", False, 91.0, True, "POL-004", "AMBER"),
        ]

        for cid, cust_id, acc_no, desc, amt, st, ctype, prio, vuln, conf, esc, pol_id, zone in complaint_records:
            comp = Complaint(
                complaint_id=cid,
                customer_id=cust_id,
                account_number=acc_no,
                channel="WEB_FORM",
                raw_description=desc,
                amount=amt,
                status=st,
                complaint_type=ctype,
                priority=prio,
                is_vulnerable=vuln,
                triage_confidence=conf,
                is_escalation_required=esc,
                escalation_reason="Vulnerable Customer or High Value / Mortgage Dispute" if esc else None,
                matched_policy_id=pol_id,
                autonomy_zone=zone,
                calculated_redress=amt if st == "RESOLVED" else 0.0,
                draft_response_letter=f"Dear Customer,\n\nWe have reviewed your complaint regarding {ctype}. Your case has been processed with full regulatory compliance.\n\nFinancial Ombudsman Service (FOS) referral rights apply."
            )
            db.add(comp)

        db.commit()
        print("Database seeded successfully with all 20 benchmark scenarios!")
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
