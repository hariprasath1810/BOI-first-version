# System Workflow - KYC Copilot

## 🔄 Complete Workflow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         SYSTEM INITIALIZATION                        │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
                    ┌───────────────────────────┐
                    │  Generate Synthetic Data  │
                    │  (60 KYC Cases)          │
                    └───────────────────────────┘
                                    │
                                    ▼
                    ┌───────────────────────────┐
                    │   Start Backend Server    │
                    │   (FastAPI + LangChain)   │
                    └───────────────────────────┘
                                    │
                                    ▼
                    ┌───────────────────────────┐
                    │  Start Frontend Server    │
                    │  (Next.js)                │
                    └───────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         ANALYST WORKFLOW                             │
└─────────────────────────────────────────────────────────────────────┘

Step 1: VIEW DASHBOARD
│
├─► Dashboard displays:
│   ├─ Total cases: 60
│   ├─ Pending: 55
│   ├─ Completed: 5
│   ├─ Risk distribution chart
│   └─ Customer type breakdown
│
└─► Click "View All Cases"

Step 2: BROWSE CASES
│
├─► Cases list page shows:
│   ├─ Grid of case cards
│   ├─ Filters (Risk, Type, Status)
│   └─ Search functionality
│
├─► Apply filters:
│   ├─ Risk Level: High
│   ├─ Customer Type: Corporate
│   └─ Status: Pending Review
│
└─► Select a case to review

Step 3: REVIEW CASE DETAILS
│
├─► Case details page displays:
│   ├─ Customer Profile
│   │   ├─ Name, Age, Nationality
│   │   ├─ Occupation, Address
│   │   └─ PEP Status
│   │
│   ├─ Risk Information
│   │   ├─ Risk Score: 75/100
│   │   ├─ Risk Level: High
│   │   ├─ Alerts: [AML screening hit]
│   │   └─ Transaction Flags: [Large cash deposits]
│   │
│   └─ Missing Documents
│       ├─ Updated ID proof
│       ├─ Address proof
│       └─ Source of funds declaration
│
└─► Proceed to AI analysis

Step 4: AI-POWERED ANALYSIS
│
├─► Generate AI Summary
│   │
│   ├─► Click "Generate Summary"
│   │
│   ├─► Backend calls Gemini 2.5 Flash
│   │   ├─ Analyzes customer profile
│   │   ├─ Reviews risk indicators
│   │   └─ Examines transaction patterns
│   │
│   └─► AI returns:
│       ├─ Executive summary (2-3 sentences)
│       ├─ Key risk points (bullet list)
│       └─ Recommended next steps
│
├─► Generate Risk Assessment
│   │
│   ├─► Click "Analyze Risk"
│   │
│   ├─► Backend calls Gemini 2.5 Flash
│   │   ├─ Evaluates all risk factors
│   │   ├─ Considers PEP status
│   │   ├─ Analyzes alerts and flags
│   │   └─ Reviews account activity
│   │
│   └─► AI returns:
│       ├─ Suggested risk level
│       ├─ Risk score (0-100)
│       ├─ Detailed reasoning
│       └─ Key risk factors
│
└─► Generate Customer Letter
    │
    ├─► Click "Generate Letter"
    │
    ├─► Backend calls Gemini 2.5 Flash
    │   ├─ Personalizes greeting
    │   ├─ Explains KYC requirement
    │   ├─ Lists missing documents
    │   └─ Provides deadline and contact
    │
    └─► AI returns:
        └─ Professional, friendly letter

Step 5: ANALYST REVIEW
│
├─► Review AI suggestions:
│   ├─ Read AI summary
│   ├─ Evaluate risk assessment
│   └─ Review customer letter
│
├─► Make decisions:
│   ├─ Agree with AI risk level? (Yes/No)
│   ├─ Need to adjust? (Override)
│   └─ Additional concerns? (Add notes)
│
└─► Fill analyst review form:
    ├─ Final Risk Level: [Dropdown]
    └─ Analyst Notes: [Text area]

Step 6: COMPLETE CASE
│
├─► Option A: APPROVE
│   │
│   ├─► Click "Approve Case"
│   │
│   ├─► System validates:
│   │   ├─ Analyst notes present?
│   │   └─ Risk level selected?
│   │
│   ├─► Backend updates:
│   │   ├─ Case status → "Completed"
│   │   ├─ Save analyst notes
│   │   ├─ Save final risk level
│   │   └─ Record completion timestamp
│   │
│   └─► Audit log entry:
│       ├─ Action: COMPLETE_CASE
│       ├─ Analyst: [Name]
│       ├─ Details: "Case approved. Final risk: [Level]"
│       └─ Timestamp: [ISO 8601]
│
└─► Option B: REJECT
    │
    ├─► Click "Reject Case"
    │
    ├─► System validates:
    │   ├─ Analyst notes present?
    │   └─ Rejection reason documented?
    │
    ├─► Backend updates:
    │   ├─ Case status → "Rejected"
    │   ├─ Save analyst notes
    │   └─ Record completion timestamp
    │
    └─► Audit log entry:
        ├─ Action: COMPLETE_CASE
        ├─ Analyst: [Name]
        ├─ Details: "Case rejected. Reason: [Notes]"
        └─ Timestamp: [ISO 8601]

Step 7: AUDIT TRAIL
│
├─► Navigate to Audit Logs page
│
├─► View all activities:
│   ├─ LOAD_CASES
│   ├─ GENERATE_SUMMARY
│   ├─ ASSESS_RISK
│   ├─ GENERATE_LETTER
│   └─ COMPLETE_CASE
│
└─► Filter by customer ID or action type

┌─────────────────────────────────────────────────────────────────────┐
│                         END OF WORKFLOW                              │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🔍 Detailed Process Flows

### 1. AI Summary Generation Flow

```
Analyst clicks "Generate Summary"
        │
        ▼
Frontend sends POST /generate_summary
        │
        ▼
Backend receives request
        │
        ▼
Validate customer_id exists
        │
        ▼
Retrieve case data from database
        │
        ▼
Build LangChain prompt with:
  ├─ Customer name
  ├─ Customer type
  ├─ Risk score & level
  ├─ PEP status
  ├─ Alerts
  ├─ Transaction flags
  ├─ Missing documents
  └─ Previous notes
        │
        ▼
Call Gemini 2.5 Flash API
        │
        ▼
Parse AI response:
  ├─ Extract summary text
  ├─ Extract key points
  └─ Extract next steps
        │
        ▼
Update case with ai_summary
        │
        ▼
Create audit log entry
        │
        ▼
Return response to frontend
        │
        ▼
Frontend displays summary in UI
```

### 2. Risk Assessment Flow

```
Analyst clicks "Analyze Risk"
        │
        ▼
Frontend sends POST /suggest_risk_rating
        │
        ▼
Backend receives request
        │
        ▼
Validate customer_id exists
        │
        ▼
Retrieve case data
        │
        ▼
Build LangChain prompt with:
  ├─ Customer profile
  ├─ Occupation
  ├─ PEP status
  ├─ Account balance
  ├─ Monthly transactions
  ├─ Alerts
  └─ Transaction flags
        │
        ▼
Call Gemini 2.5 Flash API
        │
        ▼
Parse AI response:
  ├─ Extract suggested risk level
  ├─ Extract risk score
  ├─ Extract reasoning
  └─ Extract key factors
        │
        ▼
Update case with ai_risk_assessment
        │
        ▼
Auto-populate final_risk_level in UI
        │
        ▼
Create audit log entry
        │
        ▼
Return response to frontend
        │
        ▼
Frontend displays risk assessment
```

### 3. Customer Letter Generation Flow

```
Analyst clicks "Generate Letter"
        │
        ▼
Frontend sends POST /generate_customer_letter
  with missing_documents array
        │
        ▼
Backend receives request
        │
        ▼
Validate customer_id exists
        │
        ▼
Retrieve case data
        │
        ▼
Build LangChain prompt with:
  ├─ Customer name
  ├─ Missing documents list
  └─ Due date
        │
        ▼
Call Gemini 2.5 Flash API
        │
        ▼
Parse AI response:
  └─ Extract formatted letter
        │
        ▼
Update case with ai_customer_letter
        │
        ▼
Create audit log entry
        │
        ▼
Return response to frontend
        │
        ▼
Frontend displays letter in text box
        │
        ▼
Analyst can copy/edit letter
```

### 4. Case Completion Flow

```
Analyst fills review form:
  ├─ Final Risk Level: [Selected]
  └─ Analyst Notes: [Written]
        │
        ▼
Analyst clicks "Approve" or "Reject"
        │
        ▼
Frontend validates:
  ├─ Notes not empty?
  └─ Risk level selected?
        │
        ▼
Frontend sends POST /complete_case
  with:
    ├─ customer_id
    ├─ analyst_notes
    ├─ final_risk_level
    └─ approved: true/false
        │
        ▼
Backend receives request
        │
        ▼
Validate customer_id exists
        │
        ▼
Update case in database:
  ├─ analyst_notes
  ├─ risk_level (final)
  └─ case_status: "Completed" or "Rejected"
        │
        ▼
Create audit log entry:
  ├─ Action: COMPLETE_CASE
  ├─ Analyst: [From case]
  ├─ Details: Approval/rejection info
  └─ Timestamp: [Current time]
        │
        ▼
Return success response
        │
        ▼
Frontend shows success message
        │
        ▼
Frontend redirects to cases list
        │
        ▼
Case no longer shows in "Pending" filter
```

---

## 📊 Data Flow Diagram

```
┌──────────────┐
│   Browser    │
│  (Frontend)  │
└──────┬───────┘
       │
       │ HTTP REST API
       │
       ▼
┌──────────────┐
│   FastAPI    │
│  (Backend)   │
└──────┬───────┘
       │
       ├─────────────────┐
       │                 │
       ▼                 ▼
┌──────────────┐  ┌──────────────┐
│  In-Memory   │  │  LangChain   │
│   Database   │  │   Agents     │
│  (cases_db)  │  └──────┬───────┘
└──────────────┘         │
                         │
                         ▼
                  ┌──────────────┐
                  │   Gemini     │
                  │ 2.5 Flash    │
                  │  (Google)    │
                  └──────────────┘
```

---

## ⏱️ Typical Timing

| Operation | Duration |
|-----------|----------|
| Load cases | < 1 second |
| Get cases list | < 100ms |
| Get case details | < 50ms |
| Generate AI summary | 2-4 seconds |
| Generate risk assessment | 2-4 seconds |
| Generate customer letter | 2-5 seconds |
| Complete case | < 100ms |
| Get audit logs | < 100ms |

---

## 🔐 Security Considerations

### Current Implementation (Development)
- ✅ CORS enabled for localhost
- ✅ Input validation with Pydantic
- ✅ Audit logging
- ❌ No authentication
- ❌ No authorization
- ❌ No rate limiting

### Production Requirements
- 🔒 JWT authentication
- 🔒 Role-based access control
- 🔒 API rate limiting
- 🔒 HTTPS only
- 🔒 Database encryption
- 🔒 Audit log protection
- 🔒 PII data masking
- 🔒 Gemini API key rotation

---

## 📈 Scalability Path

### Current (Development)
- In-memory storage
- Single server
- No caching
- Synchronous processing

### Production Path
1. **Database**: PostgreSQL with connection pooling
2. **Caching**: Redis for frequently accessed cases
3. **Queue**: Celery for async AI operations
4. **Load Balancer**: Nginx for multiple backend instances
5. **CDN**: CloudFront for frontend assets
6. **Monitoring**: Prometheus + Grafana
7. **Logging**: ELK stack

---

## 🎯 Success Metrics

| Metric | Target |
|--------|--------|
| Case review time | < 5 minutes |
| AI response time | < 5 seconds |
| Analyst satisfaction | > 4/5 |
| Accuracy of AI suggestions | > 85% |
| Cases processed per day | 50+ |
| System uptime | > 99% |

---

**End of Workflow Documentation**
