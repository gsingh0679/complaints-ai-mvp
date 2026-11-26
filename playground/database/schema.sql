-- =============================================================================
-- Clearview Retail Bank - Complaints Management MVP Database Schema
-- Tables: customers, accounts, transactions, policies, complaints, audit_traces
-- =============================================================================

DROP TABLE IF EXISTS audit_traces CASCADE;
DROP TABLE IF EXISTS complaints CASCADE;
DROP TABLE IF EXISTS policies CASCADE;
DROP TABLE IF EXISTS transactions CASCADE;
DROP TABLE IF EXISTS accounts CASCADE;
DROP TABLE IF EXISTS customers CASCADE;

-- 1. Customers Table
CREATE TABLE customers (
    customer_id VARCHAR(50) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    vulnerable_customer BOOLEAN DEFAULT FALSE,
    vulnerability_notes TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. Accounts Table
CREATE TABLE accounts (
    account_number VARCHAR(50) PRIMARY KEY,
    customer_id VARCHAR(50) NOT NULL REFERENCES customers(customer_id) ON DELETE CASCADE,
    account_type VARCHAR(50) NOT NULL, -- 'CURRENT_ACCOUNT', 'SAVINGS', 'MORTGAGE', 'CREDIT_CARD'
    balance NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    opened_date DATE NOT NULL DEFAULT CURRENT_DATE
);

-- 3. Transactions Table (Evidence Ledger)
CREATE TABLE transactions (
    transaction_id VARCHAR(50) PRIMARY KEY,
    account_number VARCHAR(50) NOT NULL REFERENCES accounts(account_number) ON DELETE CASCADE,
    transaction_date TIMESTAMP WITH TIME ZONE NOT NULL,
    amount NUMERIC(10, 2) NOT NULL,
    fee_applied NUMERIC(10, 2) DEFAULT 0.00,
    transaction_type VARCHAR(50) NOT NULL, -- 'ATM_WITHDRAWAL', 'POS_PAYMENT', 'ONLINE_TRANSFER', 'MORTGAGE_INTEREST', 'SUBSCRIPTION'
    description TEXT NOT NULL
);

-- 4. Policies Table (Rules Knowledge Base)
CREATE TABLE policies (
    policy_id VARCHAR(50) PRIMARY KEY,
    complaint_type VARCHAR(100) NOT NULL,
    policy_name VARCHAR(150) NOT NULL,
    rule_description TEXT NOT NULL,
    standard_redress_formula VARCHAR(100) NOT NULL, -- 'FULL_REFUND', 'FULL_REFUND_PLUS_FEE', 'INTEREST_RECALCULATION', 'APOLOGY_AND_GOODWILL'
    auto_approval_threshold NUMERIC(10, 2) DEFAULT 1000.00
);

-- 5. Complaints Table (Main State & Lifecycle Record)
CREATE TABLE complaints (
    complaint_id VARCHAR(50) PRIMARY KEY,
    customer_id VARCHAR(50) NOT NULL REFERENCES customers(customer_id) ON DELETE RESTRICT,
    account_number VARCHAR(50) REFERENCES accounts(account_number) ON DELETE SET NULL,
    channel VARCHAR(30) DEFAULT 'WEB_FORM',
    raw_description TEXT NOT NULL,
    amount NUMERIC(10, 2) DEFAULT 0.00,
    submission_date TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50) DEFAULT 'OPEN', -- 'OPEN', 'TRIAGED', 'EVIDENCE_GATHERED', 'PENDING_HUMAN_REVIEW', 'RESOLVED', 'REJECTED'
    
    -- Triage Agent Outputs (AGN1)
    complaint_type VARCHAR(100),
    priority VARCHAR(20) DEFAULT 'Medium', -- 'Low', 'Medium', 'High', 'Critical'
    is_vulnerable BOOLEAN DEFAULT FALSE,
    triage_confidence NUMERIC(5, 2),
    is_escalation_required BOOLEAN DEFAULT FALSE,
    escalation_reason TEXT,
    extracted_entities JSONB,
    
    -- Evidence Agent Outputs (AGN2)
    evidence_package JSONB,
    case_summary TEXT,
    
    -- Policy Agent Outputs (AGN3)
    matched_policy_id VARCHAR(50) REFERENCES policies(policy_id) ON DELETE SET NULL,
    recommended_outcome VARCHAR(50), -- 'Upheld', 'Partially Upheld', 'Rejected', 'Escalated'
    calculated_redress NUMERIC(10, 2) DEFAULT 0.00,
    goodwill_amount NUMERIC(10, 2) DEFAULT 0.00,
    policy_rationale TEXT,
    
    -- Draft Agent Outputs (AGN4)
    draft_response_letter TEXT,
    compliance_check_passed BOOLEAN DEFAULT FALSE,
    compliance_check_details JSONB,
    
    -- Human Review & Governance
    autonomy_zone VARCHAR(10) DEFAULT 'GREEN', -- 'GREEN', 'AMBER'
    reviewer_decision VARCHAR(50), -- 'APPROVED', 'MODIFIED', 'REJECTED'
    reviewer_notes TEXT,
    reviewed_at TIMESTAMP WITH TIME ZONE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP WITH TIME ZONE
);

-- 6. Audit Traces Table (Explainability Store)
CREATE TABLE audit_traces (
    trace_id SERIAL PRIMARY KEY,
    complaint_id VARCHAR(50) NOT NULL REFERENCES complaints(complaint_id) ON DELETE CASCADE,
    step_name VARCHAR(50) NOT NULL, -- 'TRIAGE_AGENT', 'EVIDENCE_AGENT', 'POLICY_AGENT', 'DRAFT_AGENT', 'HUMAN_REVIEW'
    agent_name VARCHAR(100) NOT NULL,
    input_payload JSONB NOT NULL,
    output_payload JSONB NOT NULL,
    confidence_score NUMERIC(5, 2),
    execution_time_ms INT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_complaints_customer ON complaints(customer_id);
CREATE INDEX idx_complaints_status ON complaints(status);
CREATE INDEX idx_complaints_autonomy ON complaints(autonomy_zone);
CREATE INDEX idx_audit_complaint ON audit_traces(complaint_id);
