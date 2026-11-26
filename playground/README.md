# Clearview Retail Bank - Complaints Management AI (MVP)

> **Agentic AI Capstone Demonstration**  
> An autonomous multi-agent pipeline for complaint triage, evidence synthesis, policy evaluation, response drafting, and risk-based human oversight.

---

## 🏛️ System Architecture

- **AGN1: Triage Agent** – Entity extraction, classification into 5 banking categories, priority assignment, and vulnerability detection.
- **AGN2: Evidence Agent** – Mock transaction ledger query, correlation, and cited evidence briefing.
- **AGN3: Policy Agent** – Policy rule matching, redress calculation, and auto-approval threshold gating.
- **AGN4: Draft Agent** – Response letter generation and deterministic compliance verification (FOS clause).
- **Human Review (HITL)** – Mandatory escalation gate for vulnerable customers, mortgage disputes, high-value claims (> £1,000), or low confidence.
- **Monitoring Workbench** – Real-time operational dashboard with STP rates and audit logs.

---

## 📂 Project Structure

```
.
├── database/
│   ├── schema.sql           # PostgreSQL table definitions
│   └── seed_data.sql        # 20 benchmark scenarios & seed data
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI app & routing
│   │   ├── config.py        # Environment settings
│   │   ├── database.py      # SQLAlchemy session
│   │   ├── models/          # 6 DB entities (customers, accounts, transactions, policies, complaints, audit)
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── agents/          # AGN1-AGN4 agent definitions
│   │   ├── services/        # Orchestration & Amber/Green gating
│   │   ├── routers/         # /api/complaints, /api/reviews, /api/dashboard
│   │   └── seed/seed_data.py# Python database seeder
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/app/
│   │   ├── page.tsx         # Screen 1: Monitoring Dashboard
│   │   ├── intake/page.tsx  # Screen 2: Intake & Preset Scenarios
│   │   ├── complaints/[id]/ # Screen 3: Case Details & Timeline
│   │   ├── complaints/[id]/trace/ # Screen 5: Audit Trace Inspector
│   │   └── review/page.tsx  # Screen 4: Human Review Queue & Workbench
│   ├── package.json
│   └── Dockerfile
└── docker-compose.yml
```

---

## 🚀 Quick Start Instructions

### 1. Run Everything via Docker Compose

```bash
docker-compose up --build
```

- **Frontend:** [http://localhost:3000](http://localhost:3000)
- **Backend API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **PostgreSQL Database:** `localhost:5432` (`postgres:postgres`)

---

### 2. Manual Local Setup

#### A. PostgreSQL
```bash
psql -U postgres -d complaints_db -f database/schema.sql
psql -U postgres -d complaints_db -f database/seed_data.sql
```

#### B. FastAPI Backend
```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

#### C. Next.js Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## 🎯 Capstone Demonstration Scenarios

1. **SCN-01: Green Auto-Pass Path (`CMP001`)**
   - *Customer:* John Smith (Age 34)
   - *Dispute:* £500.00 Unauthorized Card Transaction
   - *Result:* Auto-triaged $\rightarrow$ Evidence verified $\rightarrow$ Redress approved $\rightarrow$ Letter auto-dispatched.

2. **SCN-02: Amber Vulnerability Gate (`CMP002`)**
   - *Customer:* Sarah Brown (Age 78, Vulnerable)
   - *Dispute:* £1,200.00 Unauthorized Transfer
   - *Result:* Flagged for Vulnerable Customer Review & high-value gate $\rightarrow$ Routed to Review Queue for human handler sign-off.

3. **SCN-03: Amber Mortgage Dispute Gate (`CMP007`)**
   - *Customer:* Robert Moore
   - *Dispute:* £2,500.00 Mortgage Interest Calculation
   - *Result:* Mortgage policy triggers mandatory review $\rightarrow$ Held in queue until manual verification.
