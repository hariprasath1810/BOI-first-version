# 📊 KYC Copilot - Quick Reference Flow

## 🎯 One-Page System Overview

### **System Components**

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│  Frontend   │ ───▶ │   Backend   │ ───▶ │   Gemini    │ ───▶ │    Data     │
│  Next.js    │ ◀─── │   FastAPI   │ ◀─── │  2.5 Flash  │      │  60 Cases   │
│  Port 3000  │      │  Port 8000  │      │  Google AI  │      │    JSON     │
└─────────────┘      └─────────────┘      └─────────────┘      └─────────────┘
```

### **User Journey (5 Steps)**

```
1. VIEW DASHBOARD          2. BROWSE CASES           3. SELECT CASE
   ↓                          ↓                         ↓
   Stats & Charts             Filter & Search           View Details
   
4. AI ANALYSIS             5. COMPLETE CASE
   ↓                          ↓
   • Generate Summary         • Add Notes
   • Assess Risk              • Approve/Reject
   • Create Letter            • Audit Log
```

### **AI Features (Gemini 2.5 Flash)**

| Feature | Input | Output | Time |
|---------|-------|--------|------|
| **Summary** | Case data | Executive summary + key points | 2-5s |
| **Risk** | Profile + transactions | Risk level + score + reasoning | 2-5s |
| **Letter** | Customer + missing docs | Professional communication | 2-5s |

### **API Endpoints (11 Total)**

```
Cases Management:
  POST /load_cases              → Load 60 synthetic cases
  GET  /cases                   → List all cases (with filters)
  GET  /cases/{id}              → Get specific case details

AI Operations:
  POST /generate_summary        → AI case summary
  POST /suggest_risk_rating     → AI risk assessment
  POST /generate_customer_letter → AI letter generation

Workflow:
  POST /complete_case           → Approve/reject case

Monitoring:
  GET  /stats                   → Dashboard statistics
  GET  /audit_logs              → Activity tracking
```

### **Data Model**

```javascript
KYCCase {
  // Customer Info
  customer_id, name, age, nationality, occupation, address
  
  // Risk Data
  risk_score (0-100), risk_level, pep_status
  transaction_flags[], alerts_history[]
  
  // Documents
  missing_documents[], recommended_documents[]
  
  // AI Generated
  ai_summary, ai_risk_assessment, ai_customer_letter
  
  // Analyst
  analyst_notes, case_status, assigned_analyst
}
```

### **Tech Stack**

| Layer | Technology | Purpose |
|-------|------------|---------|
| **Frontend** | Next.js 14 + TypeScript | UI & User interaction |
| **Styling** | Tailwind CSS | Modern, responsive design |
| **API Client** | Axios | HTTP requests |
| **Backend** | FastAPI (Python) | REST API server |
| **Validation** | Pydantic | Data models |
| **AI** | Google Generative AI SDK | Gemini integration |
| **Model** | Gemini 2.5 Flash | LLM operations |
| **Data** | In-memory Dict/List | Case & audit storage |

### **File Locations**

```
Backend:
  d:\BOI\kyc-copilot\backend\main.py       → API routes
  d:\BOI\kyc-copilot\backend\agents.py     → AI agents
  d:\BOI\kyc-copilot\backend\models.py     → Data models

Frontend:
  d:\BOI\kyc-copilot\frontend\app\page.tsx              → Dashboard
  d:\BOI\kyc-copilot\frontend\app\cases\page.tsx        → Cases list
  d:\BOI\kyc-copilot\frontend\app\cases\[id]\page.tsx   → Case details
  d:\BOI\kyc-copilot\frontend\lib\api.ts                → API client

Data:
  d:\BOI\kyc-copilot\data\kyc_cases.json   → 60 synthetic cases
```

### **Quick Commands**

```bash
# Start Backend
cd d:\BOI\kyc-copilot\backend
uvicorn main:app --reload --port 8000

# Start Frontend
cd d:\BOI\kyc-copilot\frontend
npm run dev

# Access
Frontend: http://localhost:3000
Backend:  http://localhost:8000
API Docs: http://localhost:8000/docs
```

### **Current Status**

✅ Backend Running (Port 8000)
✅ Frontend Running (Port 3000)
✅ Gemini 2.5 Flash Configured
✅ 60 Cases Loaded
✅ All Features Operational

---

**For detailed flow, see**: `SYSTEM_FLOW.md`
**For API details, see**: `API.md`
**For workflow, see**: `WORKFLOW.md`
