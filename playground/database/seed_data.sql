-- =============================================================================
-- Clearview Retail Bank - Seed Data
-- =============================================================================

-- 1. Policies
INSERT INTO policies (policy_id, complaint_type, policy_name, rule_description, standard_redress_formula, auto_approval_threshold) VALUES
('POL-001', 'Unauthorized Transaction', 'Unauthorized Transaction & Fraud Policy', 
 'If unauthorized transfer or POS payment is verified with no customer negligence, refund full disputed amount plus any accrued charges.', 
 'FULL_REFUND', 1000.00),

('POL-002', 'ATM Cash Withdrawal Issue', 'ATM Dispense Dispute Policy', 
 'When ATM logs confirm machine dispense shortfall or cash uncollected, reimburse full debited amount to customer account immediately.', 
 'FULL_REFUND', 1000.00),

('POL-003', 'Duplicate Charge', 'Merchant Billing & Duplicate Charge Policy', 
 'If transaction timestamp and merchant token indicate duplicate processing of identical amounts, refund second charge instantly.', 
 'FULL_REFUND', 500.00),

('POL-004', 'Mortgage Rate Dispute', 'Mortgage Interest & Rate Switch Policy', 
 'Requires full recalculation against signed mortgage offer and rate schedule. Mandatory human review for rate corrections and interest balance adjustment.', 
 'INTEREST_RECALCULATION', 0.00),

('POL-005', 'Service Quality Complaint', 'Customer Service & Delay Policy', 
 'Issues relating to wait times or staff interaction receive a formal written apology. Financial compensation is capped at discretionary £50 goodwill for high-impact delays.', 
 'APOLOGY_AND_GOODWILL', 100.00);


-- 2. Customers (All 20 from sample_complaints.csv)
INSERT INTO customers (customer_id, customer_name, age, vulnerable_customer, vulnerability_notes) VALUES
('CUST001', 'John Smith', 34, FALSE, NULL),
('CUST002', 'Sarah Brown', 78, TRUE, 'Elderly customer (Age 78); requires clear telephone follow-up assistance.'),
('CUST003', 'David Wilson', 45, FALSE, NULL),
('CUST004', 'Emily Johnson', 29, FALSE, NULL),
('CUST005', 'Michael Davis', 52, FALSE, NULL),
('CUST006', 'Linda Taylor', 70, TRUE, 'Elderly pensioner with physical accessibility needs.'),
('CUST007', 'Robert Moore', 41, FALSE, NULL),
('CUST008', 'Jennifer White', 38, FALSE, NULL),
('CUST009', 'William Harris', 66, FALSE, NULL),
('CUST010', 'Patricia Martin', 81, TRUE, 'Elderly customer (Age 81); flagged for bereavement and financial vulnerability.'),
('CUST011', 'James Thompson', 55, FALSE, NULL),
('CUST012', 'Barbara Garcia', 62, FALSE, NULL),
('CUST013', 'Richard Martinez', 37, FALSE, NULL),
('CUST014', 'Susan Robinson', 74, TRUE, 'Senior citizen (Age 74); requested support on complex financial documentation.'),
('CUST015', 'Joseph Clark', 48, FALSE, NULL),
('CUST016', 'Karen Rodriguez', 68, FALSE, NULL),
('CUST017', 'Charles Lewis', 83, TRUE, 'Digital exclusion; struggles with mobile and online banking interfaces.'),
('CUST018', 'Nancy Lee', 33, FALSE, NULL),
('CUST019', 'Daniel Walker', 58, FALSE, NULL),
('CUST020', 'Margaret Hall', 79, TRUE, 'Elderly customer (Age 79); heightened fraud monitoring required.');


-- 3. Accounts
INSERT INTO accounts (account_number, customer_id, account_type, balance, opened_date) VALUES
('ACC-1001', 'CUST001', 'CURRENT_ACCOUNT', 3450.00, '2020-03-15'),
('ACC-1002', 'CUST002', 'CURRENT_ACCOUNT', 12500.00, '2015-06-20'),
('ACC-1003', 'CUST003', 'CURRENT_ACCOUNT', 890.50, '2021-01-10'),
('ACC-1004', 'CUST004', 'CURRENT_ACCOUNT', 2100.00, '2022-08-05'),
('ACC-1005', 'CUST005', 'SAVINGS', 45000.00, '2018-11-12'),
('ACC-1006', 'CUST006', 'CURRENT_ACCOUNT', 1420.00, '2016-04-18'),
('ACC-1007', 'CUST007', 'MORTGAGE', -245000.00, '2019-09-01'),
('ACC-1008', 'CUST008', 'CREDIT_CARD', -1850.00, '2021-05-14'),
('ACC-1009', 'CUST009', 'CURRENT_ACCOUNT', 3200.00, '2017-02-28'),
('ACC-1010', 'CUST010', 'CURRENT_ACCOUNT', 9500.00, '2012-10-04'),
('ACC-1011', 'CUST011', 'CURRENT_ACCOUNT', 4120.00, '2019-07-22'),
('ACC-1012', 'CUST012', 'CURRENT_ACCOUNT', 1890.00, '2020-12-03'),
('ACC-1013', 'CUST013', 'SAVINGS', 15600.00, '2021-04-19'),
('ACC-1014', 'CUST014', 'MORTGAGE', -185000.00, '2018-05-30'),
('ACC-1015', 'CUST015', 'CREDIT_CARD', -3400.00, '2022-01-15'),
('ACC-1016', 'CUST016', 'CURRENT_ACCOUNT', 2780.00, '2017-09-10'),
('ACC-1017', 'CUST017', 'CURRENT_ACCOUNT', 5300.00, '2014-03-25'),
('ACC-1018', 'CUST018', 'CURRENT_ACCOUNT', 1150.00, '2023-02-11'),
('ACC-1019', 'CUST019', 'MORTGAGE', -310000.00, '2020-06-17'),
('ACC-1020', 'CUST020', 'CURRENT_ACCOUNT', 8400.00, '2013-08-09');


-- 4. Transactions (Mock Evidence Ledger)
INSERT INTO transactions (transaction_id, account_number, transaction_date, amount, fee_applied, transaction_type, description) VALUES
('TXN-001', 'ACC-1001', '2026-11-10 14:22:00', 500.00, 0.00, 'POS_PAYMENT', 'Unrecognized POS payment at Electronics Hub Online'),
('TXN-002', 'ACC-1002', '2026-11-12 09:15:00', 1200.00, 0.00, 'ONLINE_TRANSFER', 'External faster payment to unknown beneficiary ACC-998811'),
('TXN-003', 'ACC-1003', '2026-11-14 11:45:00', 300.00, 0.00, 'ATM_WITHDRAWAL', 'ATM cash withdrawal at High St Branch #04 - Cash uncollected'),
('TXN-004', 'ACC-1004', '2026-11-15 16:30:00', 75.00, 0.00, 'POS_PAYMENT', 'Merchant SuperMart POS payment 1/2'),
('TXN-004B', 'ACC-1004', '2026-11-15 16:30:05', 75.00, 0.00, 'POS_PAYMENT', 'Merchant SuperMart POS payment 2/2 (Duplicate)'),
('TXN-006', 'ACC-1006', '2026-11-16 10:10:00', 400.00, 0.00, 'ATM_WITHDRAWAL', 'ATM cash withdrawal at Metro Station ATM #12 - Dispense error'),
('TXN-007', 'ACC-1007', '2026-11-01 00:00:00', 2500.00, 0.00, 'MORTGAGE_INTEREST', 'Monthly variable mortgage interest debit'),
('TXN-008', 'ACC-1008', '2026-11-17 03:40:00', 650.00, 15.00, 'POS_PAYMENT', 'Foreign currency transaction at Overseas Retailer EUR 720'),
('TXN-010', 'ACC-1010', '2026-11-18 22:12:00', 900.00, 0.00, 'ONLINE_TRANSFER', 'Suspicious late-night mobile transfer to third party'),
('TXN-011', 'ACC-1011', '2026-11-19 08:00:00', 120.00, 0.00, 'SUBSCRIPTION', 'CloudStream Media Subscription Charge 1'),
('TXN-011B', 'ACC-1011', '2026-11-19 08:00:02', 120.00, 0.00, 'SUBSCRIPTION', 'CloudStream Media Subscription Charge 2 (Duplicate)'),
('TXN-012', 'ACC-1012', '2026-11-19 13:25:00', 250.00, 0.00, 'ATM_WITHDRAWAL', 'ATM cash withdrawal at Central Station ATM #01'),
('TXN-014', 'ACC-1014', '2026-11-01 00:00:00', 3000.00, 0.00, 'MORTGAGE_INTEREST', 'Monthly mortgage interest adjustment debit'),
('TXN-015', 'ACC-1015', '2026-11-20 18:50:00', 1500.00, 25.00, 'POS_PAYMENT', 'Large luxury goods transaction at LuxuryOutlet Online'),
('TXN-016', 'ACC-1016', '2026-11-21 12:15:00', 80.00, 0.00, 'POS_PAYMENT', 'Retail Store Purchase Charge A'),
('TXN-016B', 'ACC-1016', '2026-11-21 12:15:03', 80.00, 0.00, 'POS_PAYMENT', 'Retail Store Purchase Charge B (Duplicate)'),
('TXN-018', 'ACC-1018', '2026-11-22 15:30:00', 500.00, 0.00, 'ATM_WITHDRAWAL', 'ATM cash withdrawal at Shopping Mall ATM #08'),
('TXN-019', 'ACC-1019', '2026-11-01 00:00:00', 4500.00, 0.00, 'MORTGAGE_INTEREST', 'Quarterly mortgage interest recalculation debit'),
('TXN-020', 'ACC-1020', '2026-11-23 04:10:00', 2000.00, 30.00, 'ONLINE_TRANSFER', 'International wire transfer to foreign bank IBAN-DE89370');


-- 5. Seed Complaints (Initial State)
INSERT INTO complaints (
    complaint_id, customer_id, account_number, channel, raw_description, amount, 
    status, complaint_type, priority, is_vulnerable, triage_confidence, 
    is_escalation_required, escalation_reason, matched_policy_id, autonomy_zone
) VALUES
('CMP001', 'CUST001', 'ACC-1001', 'WEB_FORM', 'Customer reports card transaction not recognized.', 500.00, 
 'RESOLVED', 'Unauthorized Transaction', 'High', FALSE, 95.00, FALSE, NULL, 'POL-001', 'GREEN'),

('CMP002', 'CUST002', 'ACC-1002', 'CALL_TRANSCRIPT', 'Customer reports unauthorized online banking transfer.', 1200.00, 
 'PENDING_HUMAN_REVIEW', 'Unauthorized Transaction', 'Critical', TRUE, 96.00, TRUE, 'Vulnerable customer (Age 78) and amount > £1,000.', 'POL-001', 'AMBER'),

('CMP003', 'CUST003', 'ACC-1003', 'WEB_FORM', 'ATM debited account but did not dispense cash.', 300.00, 
 'RESOLVED', 'ATM Cash Withdrawal Issue', 'High', FALSE, 94.00, FALSE, NULL, 'POL-002', 'GREEN'),

('CMP004', 'CUST004', 'ACC-1004', 'WEB_FORM', 'Customer charged twice for same merchant transaction.', 75.00, 
 'RESOLVED', 'Duplicate Charge', 'Medium', FALSE, 98.00, FALSE, NULL, 'POL-003', 'GREEN'),

('CMP005', 'CUST005', 'ACC-1005', 'EMAIL', 'Long waiting time from customer support.', 0.00, 
 'RESOLVED', 'Service Quality Complaint', 'Low', FALSE, 92.00, FALSE, NULL, 'POL-005', 'GREEN'),

('CMP006', 'CUST006', 'ACC-1006', 'CALL_TRANSCRIPT', 'ATM cash withdrawal dispute reported.', 400.00, 
 'PENDING_HUMAN_REVIEW', 'ATM Cash Withdrawal Issue', 'High', TRUE, 93.00, TRUE, 'Vulnerable customer (Age 70).', 'POL-002', 'AMBER'),

('CMP007', 'CUST007', 'ACC-1007', 'EMAIL', 'Customer disputes mortgage interest calculation.', 2500.00, 
 'PENDING_HUMAN_REVIEW', 'Mortgage Rate Dispute', 'Medium', FALSE, 91.00, TRUE, 'Mortgage rate dispute requires policy recalculation review.', 'POL-004', 'AMBER'),

('CMP008', 'CUST008', 'ACC-1008', 'WEB_FORM', 'Unknown international transaction detected.', 650.00, 
 'RESOLVED', 'Unauthorized Transaction', 'High', FALSE, 95.00, FALSE, NULL, 'POL-001', 'GREEN'),

('CMP009', 'CUST009', 'ACC-1009', 'WEB_FORM', 'Complaint regarding branch service.', 0.00, 
 'RESOLVED', 'Service Quality Complaint', 'Low', FALSE, 90.00, FALSE, NULL, 'POL-005', 'GREEN'),

('CMP010', 'CUST010', 'ACC-1010', 'CALL_TRANSCRIPT', 'Customer reports suspicious card usage.', 900.00, 
 'PENDING_HUMAN_REVIEW', 'Unauthorized Transaction', 'Critical', TRUE, 96.00, TRUE, 'Vulnerable customer (Age 81, Critical Priority).', 'POL-001', 'AMBER'),

('CMP011', 'CUST011', 'ACC-1011', 'EMAIL', 'Duplicate subscription charge reported.', 120.00, 
 'RESOLVED', 'Duplicate Charge', 'Medium', FALSE, 97.00, FALSE, NULL, 'POL-003', 'GREEN'),

('CMP012', 'CUST012', 'ACC-1012', 'WEB_FORM', 'Cash not dispensed from ATM.', 250.00, 
 'RESOLVED', 'ATM Cash Withdrawal Issue', 'High', FALSE, 94.00, FALSE, NULL, 'POL-002', 'GREEN'),

('CMP013', 'CUST013', 'ACC-1013', 'EMAIL', 'Delayed response from complaints department.', 0.00, 
 'RESOLVED', 'Service Quality Complaint', 'Low', FALSE, 92.00, FALSE, NULL, 'POL-005', 'GREEN'),

('CMP014', 'CUST014', 'ACC-1014', 'CALL_TRANSCRIPT', 'Customer unsure about mortgage interest calculations.', 3000.00, 
 'PENDING_HUMAN_REVIEW', 'Mortgage Rate Dispute', 'High', TRUE, 93.00, TRUE, 'Vulnerable customer & Mortgage dispute > £1,000.', 'POL-004', 'AMBER'),

('CMP015', 'CUST015', 'ACC-1015', 'WEB_FORM', 'Large unauthorised card transaction.', 1500.00, 
 'PENDING_HUMAN_REVIEW', 'Unauthorized Transaction', 'High', FALSE, 97.00, TRUE, 'High-value transaction exceeds £1,000.', 'POL-001', 'AMBER'),

('CMP016', 'CUST016', 'ACC-1016', 'WEB_FORM', 'Retail merchant charged customer twice.', 80.00, 
 'RESOLVED', 'Duplicate Charge', 'Medium', FALSE, 98.00, FALSE, NULL, 'POL-003', 'GREEN'),

('CMP017', 'CUST017', 'ACC-1017', 'CALL_TRANSCRIPT', 'Difficulty understanding digital banking process.', 0.00, 
 'PENDING_HUMAN_REVIEW', 'Service Quality Complaint', 'Medium', TRUE, 90.00, TRUE, 'Vulnerable elderly customer (Age 83) needing digital support.', 'POL-005', 'AMBER'),

('CMP018', 'CUST018', 'ACC-1018', 'WEB_FORM', 'ATM withdrew funds without cash being delivered.', 500.00, 
 'RESOLVED', 'ATM Cash Withdrawal Issue', 'High', FALSE, 95.00, FALSE, NULL, 'POL-002', 'GREEN'),

('CMP019', 'CUST019', 'ACC-1019', 'EMAIL', 'Interest calculations disputed.', 4500.00, 
 'PENDING_HUMAN_REVIEW', 'Mortgage Rate Dispute', 'Medium', FALSE, 92.00, TRUE, 'Mortgage calculation dispute & high amount £4,500.', 'POL-004', 'AMBER'),

('CMP020', 'CUST020', 'ACC-1020', 'CALL_TRANSCRIPT', 'Customer reports suspicious international transfers.', 2000.00, 
 'PENDING_HUMAN_REVIEW', 'Unauthorized Transaction', 'Critical', TRUE, 97.00, TRUE, 'Critical priority, Vulnerable (Age 79), and Amount > £1,000.', 'POL-001', 'AMBER');


-- 6. Seed Resolved Details for CMP001 & CMP004
UPDATE complaints SET
    case_summary = 'Verified unauthenticated POS transaction TXN-001 for £500.00 on 2026-11-10.',
    evidence_package = '{"evidenceCollected": ["TXN-001 (£500.00)", "No 2FA challenge triggered"]}',
    recommended_outcome = 'Upheld',
    calculated_redress = 500.00,
    policy_rationale = 'Customer reported unauthorized card transaction promptly. Evidence confirms no 3DS challenge.',
    draft_response_letter = 'Dear John Smith,\n\nWe have completed our review of your complaint regarding the unrecognized card transaction of £500.00.\n\nBased on our investigation, we have upheld your complaint. A full refund of £500.00 has been credited to your account.\n\nIf you remain dissatisfied with this resolution, you have the right to refer your complaint to the Financial Ombudsman Service (FOS) within six months of this letter.\n\nYours sincerely,\nComplaints Resolution Team\nClearview Retail Bank',
    compliance_check_passed = TRUE,
    resolved_at = CURRENT_TIMESTAMP
WHERE complaint_id = 'CMP001';

UPDATE complaints SET
    case_summary = 'Verified duplicate POS transaction TXN-004 and TXN-004B for £75.00 within 5 seconds at SuperMart.',
    evidence_package = '{"evidenceCollected": ["TXN-004 (£75.00)", "TXN-004B (£75.00) Duplicate token verified"]}',
    recommended_outcome = 'Upheld',
    calculated_redress = 75.00,
    policy_rationale = 'Dual charge processed for single transaction. Second charge refunded.',
    draft_response_letter = 'Dear Emily Johnson,\n\nWe have investigated your dispute regarding the duplicate charge of £75.00 at SuperMart. We have upheld your complaint and processed a refund of £75.00.\n\nIf you remain dissatisfied with this resolution, you have the right to refer your complaint to the Financial Ombudsman Service (FOS) within six months of this letter.\n\nYours sincerely,\nComplaints Resolution Team\nClearview Retail Bank',
    compliance_check_passed = TRUE,
    resolved_at = CURRENT_TIMESTAMP
WHERE complaint_id = 'CMP004';

-- 7. Seed Sample Audit Traces for CMP001
INSERT INTO audit_traces (complaint_id, step_name, agent_name, input_payload, output_payload, confidence_score, execution_time_ms) VALUES
('CMP001', 'TRIAGE_AGENT', 'AGN1 - Triage Agent', 
 '{"raw_text": "Customer reports card transaction not recognized.", "amount": 500, "customer_id": "CUST001"}',
 '{"complaintType": "Unauthorized Transaction", "priority": "High", "vulnerableCustomer": false, "escalationRequired": false}',
 95.00, 420),

('CMP001', 'EVIDENCE_AGENT', 'AGN2 - Evidence Agent',
 '{"complaint_id": "CMP001", "account_number": "ACC-1001", "transaction_type": "POS_PAYMENT"}',
 '{"evidenceCollected": ["TXN-001 (POS_PAYMENT, £500.00)", "Authentication Logs (No 2FA prompted)"], "summary": "Unrecognized POS transaction verified in ledger."}',
 96.50, 380),

('CMP001', 'POLICY_AGENT', 'AGN3 - Policy Agent',
 '{"complaint_type": "Unauthorized Transaction", "evidence": "No 2FA prompted", "amount": 500}',
 '{"policyApplied": "POL-001 (Unauthorized Transaction & Fraud Policy)", "outcome": "Upheld", "redressAmount": 500.00, "rationale": "Transaction lacked verified 2FA; customer entitled to full refund."}',
 94.00, 510),

('CMP001', 'DRAFT_AGENT', 'AGN4 - Draft Agent',
 '{"customer_name": "John Smith", "outcome": "Upheld", "redress": 500.00}',
 '{"draftLetter": "Dear John Smith, We have completed our review of your disputed transaction of £500.00. Based on our evidence, a full refund of £500.00 has been credited to your account.", "compliancePassed": true}',
 98.00, 650);
