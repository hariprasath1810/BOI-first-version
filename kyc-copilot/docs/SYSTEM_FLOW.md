# 🔄 KYC Copilot - Complete System Flow

## 📊 System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         USER (KYC Analyst)                               │
│                         Browser Interface                                │
└────────────────────────────┬─────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    FRONTEND - Next.js 14                                 │
│                   http://localhost:3000                                  │
│                                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐ │
│  │  Dashboard   │  │  Cases List  │  │Case Details  │  │ Audit Logs  │ │
│  │              │  │              │  │              │  │             │ │
│  │ • Stats      │  │ • Grid View  │  │ • Profile    │  │ • Activity  │ │
│  │ • Charts     │  │ • Filters    │  │ • AI Panel   │  │ • Search    │ │
│  │ • Quick      │  │ • Search     │  │ • Review     │  │ • Timeline  │ │
│  │   Actions    │  │ • Sort       │  │ • Approve    │  │             │ │
│  └──────────────┘  └──────────────┘  └──────────────┘  └─────────────┘ │
│                                                                          │
│  Components:                                                             │
│  • Sidebar.tsx (Navigation)                                              │
│  • CaseCard.tsx (Case Display)                                           │
│  • API Client (lib/api.ts)                                               │
└────────────────────────────┬─────────────────────────────────────────────┘
                             │
                             │ REST API (Axios)
                             │ JSON over HTTP
                             ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    BACKEND - FastAPI                                     │
│                   http://localhost:8000                                  │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │                      API ENDPOINTS                                  │ │
│  │                                                                     │ │
│  │  POST /load_cases          - Load synthetic data                   │ │
│  │  GET  /cases               - Get all cases (with filters)          │ │
│  │  GET  /cases/{id}          - Get specific case                     │ │
│  │  POST /generate_summary    - AI case summary                       │ │
│  │  POST /suggest_risk_rating - AI risk assessment                    │ │
│  │  POST /generate_customer_letter - AI letter generation             │ │
│  │  POST /complete_case       - Approve/reject case                   │ │
│  │  GET  /stats               - Dashboard statistics                  │ │
│  │  GET  /audit_logs          - Activity logs                         │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │                      CORE COMPONENTS                                │ │
│  │                                                                     │ │
│  │  main.py       - FastAPI application & routes                      │ │
│  │  agents.py     - AI agents (Gemini 2.5 Flash)                      │ │
│  │  models.py     - Pydantic data models                              │ │
│  │  cases_db      - In-memory case storage (Dict)                     │ │
│  │  audit_logs    - Activity tracking (List)                          │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │                      AI AGENTS (agents.py)                          │ │
│  │                                                                     │ │
│  │  KYCAgents Class:                                                   │ │
│  │  ├─ summarize_case()        - Generate case summary                │ │
│  │  ├─ assess_risk()           - Analyze risk level                   │ │
│  │  └─ generate_customer_letter() - Create communication              │ │
│  └────────────────────────────┬───────────────────────────────────────┘ │
└─────────────────────────────────┼───────────────────────────────────────┘
                                  │
                                  │ Google AI SDK
                                  │ API Calls
                                  ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    GEMINI 2.5 FLASH (Google AI)                          │
│                                                                          │
│  Model: gemini-2.5-flash                                                 │
│  Provider: Google Generative AI                                          │
│                                                                          │
│  Capabilities:                                                           │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐      │
│  │ Case Summary     │  │ Risk Assessment  │  │ Letter Generation│      │
│  │                  │  │                  │  │                  │      │
│  │ • Key points     │  │ • Risk level     │  │ • Professional   │      │
│  │ • Executive      │  │ • Risk score     │  │   tone           │      │
│  │   summary        │  │ • Reasoning      │  │ • Document list  │      │
│  │ • Next steps     │  │ • Key factors    │  │ • Deadline       │      │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘      │
└─────────────────────────────────────────────────────────────────────────┘
                                  │
                                  │ Reads from
                                  ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                    SYNTHETIC DATA                                        │
│                    data/kyc_cases.json                                   │
│                                                                          │
│  60 KYC Cases with:                                                      │
│  • Customer profiles (Name, Age, Nationality, Occupation)                │
│  • Risk information (Score, Level, Alerts, Flags)                        │
│  • Missing documents                                                     │
│  • Account details (Balance, Transactions)                               │
│  • Case metadata (Status, Priority, Due date)                            │
│                                                                          │
│  Distribution:                                                           │
│  • Retail: 18 | SME: 19 | Corporate: 23                                  │
│  • Low: 8 | Medium: 33 | High: 17 | Critical: 2                          │
│  • PEP Cases: 3                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Complete User Workflow

### **Phase 1: System Initialization**

```
START
  │
  ├─► Generate Synthetic Data
  │   └─► python generate_synthetic_data.py
  │       └─► Creates 60 cases in JSON/CSV
  │
  ├─► Start Backend Server
  │   └─► uvicorn main:app --reload --port 8000
  │       └─► FastAPI server running
  │
  └─► Start Frontend Server
      └─► npm run dev
          └─► Next.js running on port 3000
```

### **Phase 2: Analyst Workflow**

```
┌─────────────────────────────────────────────────────────────┐
│ STEP 1: VIEW DASHBOARD                                      │
├─────────────────────────────────────────────────────────────┤
│ User opens: http://localhost:3000                           │
│                                                              │
│ Frontend calls:                                              │
│   GET /stats                                                 │
│                                                              │
│ Backend returns:                                             │
│   • Total cases: 60                                          │
│   • Pending: 60                                              │
│   • Completed: 0                                             │
│   • Risk distribution                                        │
│   • Customer type breakdown                                  │
│                                                              │
│ Dashboard displays:                                          │
│   ✓ Statistics cards                                         │
│   ✓ Risk level chart                                         │
│   ✓ Customer type chart                                      │
│   ✓ Quick action button                                      │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: BROWSE CASES                                        │
├─────────────────────────────────────────────────────────────┤
│ User clicks: "Cases" in sidebar                             │
│                                                              │
│ Frontend calls:                                              │
│   GET /cases                                                 │
│                                                              │
│ Backend returns:                                             │
│   Array of 60 KYCCase objects                                │
│                                                              │
│ User can:                                                    │
│   • Filter by risk level                                     │
│   • Filter by customer type                                  │
│   • Filter by status                                         │
│   • Search by name/ID                                        │
│                                                              │
│ Frontend calls (with filters):                               │
│   GET /cases?risk_level=High&customer_type=Corporate        │
│                                                              │
│ Display:                                                     │
│   ✓ Grid of case cards                                       │
│   ✓ Risk badges (color-coded)                                │
│   ✓ Missing documents count                                  │
│   ✓ Due dates                                                │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: VIEW CASE DETAILS                                   │
├─────────────────────────────────────────────────────────────┤
│ User clicks: Case card                                       │
│                                                              │
│ Frontend calls:                                              │
│   GET /cases/CUS123456                                       │
│                                                              │
│ Backend returns:                                             │
│   Complete KYCCase object with all details                   │
│                                                              │
│ Page displays:                                               │
│   ┌─────────────────────────────────────┐                   │
│   │ LEFT COLUMN                          │                   │
│   │ • Customer Profile                   │                   │
│   │ • Risk Information                   │                   │
│   │ • Missing Documents                  │                   │
│   │ • AI Summary Panel (empty)           │                   │
│   │ • AI Risk Assessment Panel (empty)   │                   │
│   │ • AI Letter Panel (empty)            │                   │
│   └─────────────────────────────────────┘                   │
│   ┌─────────────────────────────────────┐                   │
│   │ RIGHT COLUMN                         │                   │
│   │ • Analyst Review Form                │                   │
│   │   - Final Risk Level (dropdown)      │                   │
│   │   - Analyst Notes (textarea)         │                   │
│   │   - Approve Button                   │                   │
│   │   - Reject Button                    │                   │
│   │ • Case Information                   │                   │
│   └─────────────────────────────────────┘                   │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4A: GENERATE AI SUMMARY                                │
├─────────────────────────────────────────────────────────────┤
│ User clicks: "Generate Summary" button                      │
│                                                              │
│ Frontend calls:                                              │
│   POST /generate_summary                                     │
│   Body: { customer_id: "CUS123456" }                         │
│                                                              │
│ Backend flow:                                                │
│   1. Retrieve case from cases_db                             │
│   2. Call kyc_agents.summarize_case(case_data)               │
│   3. Agent builds prompt with case details                   │
│   4. Calls Gemini 2.5 Flash API                              │
│   5. Parses AI response                                      │
│   6. Updates case.ai_summary                                 │
│   7. Creates audit log entry                                 │
│   8. Returns summary + key_points                            │
│                                                              │
│ Gemini 2.5 Flash generates:                                  │
│   • Executive summary (2-3 sentences)                        │
│   • Key risk points (bullet list)                            │
│   • Recommended next steps                                   │
│                                                              │
│ Frontend displays:                                           │
│   ✓ Summary text in blue panel                               │
│   ✓ Key points as bullet list                                │
│   ✓ Smooth fade-in animation                                 │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4B: GENERATE RISK ASSESSMENT                           │
├─────────────────────────────────────────────────────────────┤
│ User clicks: "Analyze Risk" button                          │
│                                                              │
│ Frontend calls:                                              │
│   POST /suggest_risk_rating                                  │
│   Body: { customer_id: "CUS123456" }                         │
│                                                              │
│ Backend flow:                                                │
│   1. Retrieve case from cases_db                             │
│   2. Call kyc_agents.assess_risk(case_data)                  │
│   3. Agent builds prompt with:                               │
│      - Customer profile                                      │
│      - Account balance                                       │
│      - Transaction count                                     │
│      - Alerts & flags                                        │
│   4. Calls Gemini 2.5 Flash API                              │
│   5. Parses AI response                                      │
│   6. Updates case.ai_risk_assessment                         │
│   7. Auto-populates final_risk_level in UI                   │
│   8. Creates audit log entry                                 │
│   9. Returns risk assessment                                 │
│                                                              │
│ Gemini 2.5 Flash generates:                                  │
│   • Suggested risk level (Low/Medium/High/Critical)          │
│   • Risk score (0-100)                                       │
│   • Detailed reasoning                                       │
│   • Key risk factors (bullet list)                           │
│                                                              │
│ Frontend displays:                                           │
│   ✓ Risk level badge (color-coded)                           │
│   ✓ Risk score with progress bar                             │
│   ✓ Reasoning paragraph                                      │
│   ✓ Key factors list                                         │
│   ✓ Auto-fills "Final Risk Level" dropdown                   │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4C: GENERATE CUSTOMER LETTER                           │
├─────────────────────────────────────────────────────────────┤
│ User clicks: "Generate Letter" button                       │
│                                                              │
│ Frontend calls:                                              │
│   POST /generate_customer_letter                             │
│   Body: {                                                    │
│     customer_id: "CUS123456",                                │
│     missing_documents: ["ID proof", "Address proof"]         │
│   }                                                          │
│                                                              │
│ Backend flow:                                                │
│   1. Retrieve case from cases_db                             │
│   2. Call kyc_agents.generate_customer_letter()              │
│   3. Agent builds prompt with:                               │
│      - Customer name                                         │
│      - Missing documents list                                │
│      - Due date                                              │
│   4. Calls Gemini 2.5 Flash API                              │
│   5. Returns formatted letter                                │
│   6. Updates case.ai_customer_letter                         │
│   7. Creates audit log entry                                 │
│                                                              │
│ Gemini 2.5 Flash generates:                                  │
│   • Professional greeting                                    │
│   • KYC refresh explanation                                  │
│   • Document list                                            │
│   • Clear deadline                                           │
│   • Contact information                                      │
│   • Professional closing                                     │
│                                                              │
│ Frontend displays:                                           │
│   ✓ Full letter in text box                                  │
│   ✓ Editable format                                          │
│   ✓ Copy button                                              │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 5: ANALYST REVIEW                                      │
├─────────────────────────────────────────────────────────────┤
│ Analyst reviews:                                             │
│   • AI-generated summary                                     │
│   • AI risk assessment                                       │
│   • AI customer letter                                       │
│   • Customer profile                                         │
│   • Transaction history                                      │
│   • Alerts and flags                                         │
│                                                              │
│ Analyst actions:                                             │
│   1. Review AI suggestions                                   │
│   2. Adjust final risk level if needed                       │
│   3. Add analyst notes (required)                            │
│   4. Decide: Approve or Reject                               │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 6: COMPLETE CASE                                       │
├─────────────────────────────────────────────────────────────┤
│ User clicks: "Approve Case" or "Reject Case"                │
│                                                              │
│ Frontend validates:                                          │
│   • Analyst notes not empty                                  │
│   • Risk level selected                                      │
│                                                              │
│ Frontend calls:                                              │
│   POST /complete_case                                        │
│   Body: {                                                    │
│     customer_id: "CUS123456",                                │
│     analyst_notes: "Reviewed all documents...",              │
│     final_risk_level: "Medium",                              │
│     approved: true                                           │
│   }                                                          │
│                                                              │
│ Backend flow:                                                │
│   1. Retrieve case from cases_db                             │
│   2. Update case fields:                                     │
│      - analyst_notes                                         │
│      - risk_level (final)                                    │
│      - case_status: "Completed" or "Rejected"                │
│   3. Create audit log entry:                                 │
│      - Action: COMPLETE_CASE                                 │
│      - Analyst: [from case]                                  │
│      - Details: Approval/rejection info                      │
│      - Timestamp: [current time]                             │
│   4. Return success response                                 │
│                                                              │
│ Frontend actions:                                            │
│   1. Show success message                                    │
│   2. Redirect to /cases                                      │
│   3. Case removed from "Pending" filter                      │
└─────────────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 7: AUDIT TRAIL                                         │
├─────────────────────────────────────────────────────────────┤
│ User clicks: "Audit Logs" in sidebar                        │
│                                                              │
│ Frontend calls:                                              │
│   GET /audit_logs                                            │
│   or                                                         │
│   GET /audit_logs?customer_id=CUS123456                      │
│                                                              │
│ Backend returns:                                             │
│   Array of AuditLog objects with:                            │
│   • Timestamp                                                │
│   • Customer ID                                              │
│   • Action type                                              │
│   • Analyst name                                             │
│   • Details                                                  │
│                                                              │
│ Frontend displays:                                           │
│   ✓ Searchable table                                         │
│   ✓ Action badges (color-coded)                              │
│   ✓ Timestamps                                               │
│   ✓ Filter by customer                                       │
│                                                              │
│ Audit log entries include:                                   │
│   • LOAD_CASES                                               │
│   • GENERATE_SUMMARY                                         │
│   • ASSESS_RISK                                              │
│   • GENERATE_LETTER                                          │
│   • COMPLETE_CASE                                            │
└─────────────────────────────────────────────────────────────┘

END
```

---

## 🔌 API Data Flow Examples

### Example 1: Generate Summary

```
REQUEST:
POST http://localhost:8000/generate_summary
Content-Type: application/json

{
  "customer_id": "CUS123456"
}

BACKEND PROCESSING:
1. Validate customer_id exists
2. Retrieve case: cases_db["CUS123456"]
3. Build prompt with case data
4. Call Gemini 2.5 Flash:
   genai.GenerativeModel('gemini-2.5-flash')
   model.generate_content(prompt)
5. Parse AI response
6. Update case.ai_summary
7. Log to audit_logs

RESPONSE:
{
  "customer_id": "CUS123456",
  "summary": "This is a High risk Corporate customer...",
  "key_points": [
    "High risk score of 78/100",
    "AML screening hit requires investigation",
    "Missing 3 critical documents"
  ]
}
```

### Example 2: Complete Case

```
REQUEST:
POST http://localhost:8000/complete_case
Content-Type: application/json

{
  "customer_id": "CUS123456",
  "analyst_notes": "All documents verified. Risk confirmed.",
  "final_risk_level": "Medium",
  "approved": true
}

BACKEND PROCESSING:
1. Validate customer_id exists
2. Update case:
   - analyst_notes = "All documents verified..."
   - risk_level = "Medium"
   - case_status = "Completed"
3. Create audit log:
   - action = "COMPLETE_CASE"
   - details = "Case approved. Final risk: Medium"
   - timestamp = "2025-11-27T19:24:25"

RESPONSE:
{
  "customer_id": "CUS123456",
  "status": "Completed",
  "completed_at": "2025-11-27T19:24:25.123456",
  "message": "Case successfully completed"
}
```

---

## 📁 File Structure & Responsibilities

```
kyc-copilot/
│
├── backend/
│   ├── main.py              → FastAPI app, routes, endpoints
│   ├── agents.py            → AI agents with Gemini 2.5 Flash
│   ├── models.py            → Pydantic models for validation
│   ├── requirements.txt     → Python dependencies
│   └── .env                 → GEMINI_API_KEY configuration
│
├── frontend/
│   ├── app/
│   │   ├── page.tsx         → Dashboard (stats, charts)
│   │   ├── cases/
│   │   │   ├── page.tsx     → Cases list (grid, filters)
│   │   │   └── [id]/
│   │   │       └── page.tsx → Case details (AI features)
│   │   └── audit/
│   │       └── page.tsx     → Audit logs (table)
│   ├── components/
│   │   ├── Sidebar.tsx      → Navigation menu
│   │   └── CaseCard.tsx     → Case display card
│   ├── lib/
│   │   └── api.ts           → API client, TypeScript interfaces
│   └── package.json         → Node dependencies
│
└── data/
    ├── generate_synthetic_data.py  → Data generator
    ├── kyc_cases.json              → 60 cases (loaded by backend)
    └── kyc_cases.csv               → 60 cases (reference)
```

---

## 🎯 Technology Stack Flow

```
USER INTERACTION
      ↓
Next.js 14 (React)
      ↓
TypeScript + Tailwind CSS
      ↓
Axios HTTP Client
      ↓
REST API (JSON)
      ↓
FastAPI (Python)
      ↓
Pydantic Validation
      ↓
AI Agents (agents.py)
      ↓
Google Generative AI SDK
      ↓
Gemini 2.5 Flash API
      ↓
AI Response
      ↓
Parse & Format
      ↓
Update Database
      ↓
Audit Logging
      ↓
Return to Frontend
      ↓
Display to User
```

---

## ⚡ Performance & Timing

| Operation | Duration | Notes |
|-----------|----------|-------|
| Load Dashboard | < 1s | Stats calculation |
| Get Cases List | < 100ms | In-memory retrieval |
| Get Case Details | < 50ms | Direct lookup |
| **AI Summary** | **2-5s** | Gemini API call |
| **AI Risk Assessment** | **2-5s** | Gemini API call |
| **AI Letter** | **2-5s** | Gemini API call |
| Complete Case | < 100ms | Update + log |
| Get Audit Logs | < 100ms | Array filter |

---

**Last Updated**: 2025-11-27
**Model**: Gemini 2.5 Flash ✅
**Status**: Fully Operational 🚀
