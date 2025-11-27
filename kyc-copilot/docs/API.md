# API Documentation - KYC Copilot

Base URL: `http://localhost:8000`

---

## 📋 Table of Contents

1. [System Endpoints](#system-endpoints)
2. [Case Management](#case-management)
3. [AI Operations](#ai-operations)
4. [Workflow](#workflow)
5. [Monitoring](#monitoring)
6. [Data Models](#data-models)
7. [Example Requests](#example-requests)

---

## System Endpoints

### Get API Status
```http
GET /
```

**Response:**
```json
{
  "message": "KYC Refresh & Remediation Copilot API",
  "version": "1.0.0",
  "status": "running"
}
```

---

## Case Management

### Load Cases
Load KYC cases from JSON file into the system.

```http
POST /load_cases
```

**Response:**
```json
{
  "status": "success",
  "message": "Loaded 60 cases",
  "count": 60
}
```

**Errors:**
- `404`: Cases file not found
- `500`: Error loading cases

---

### Get All Cases
Retrieve all cases with optional filters.

```http
GET /cases?risk_level={level}&customer_type={type}&case_status={status}
```

**Query Parameters:**
- `risk_level` (optional): Filter by risk level (Low, Medium, High, Critical)
- `customer_type` (optional): Filter by customer type (Retail, SME, Corporate)
- `case_status` (optional): Filter by status (Pending Review, Completed, Rejected)

**Response:**
```json
[
  {
    "customer_id": "CUS123456",
    "name": "John Doe",
    "age": 35,
    "nationality": "Indian",
    "occupation": "Software Engineer",
    "customer_type": "Retail",
    "risk_score": 45,
    "risk_level": "Medium",
    "pep_status": "No",
    "case_status": "Pending Review",
    // ... more fields
  }
]
```

---

### Get Single Case
Retrieve detailed information for a specific case.

```http
GET /cases/{customer_id}
```

**Path Parameters:**
- `customer_id`: Customer ID (e.g., CUS123456)

**Response:**
```json
{
  "customer_id": "CUS123456",
  "name": "John Doe",
  "age": 35,
  "nationality": "Indian",
  "occupation": "Software Engineer",
  "address": "123 Main St, Mumbai",
  "customer_type": "Retail",
  "onboarding_date": "2018-05-15",
  "last_kyc_date": "2022-03-20",
  "pep_status": "No",
  "risk_score": 45,
  "risk_level": "Medium",
  "transaction_flags": ["Large cash deposits"],
  "alerts_history": ["AML screening hit"],
  "missing_documents": ["Updated ID proof", "Address proof"],
  "recommended_documents": ["Updated ID proof", "Address proof"],
  "previous_case_notes": "Last reviewed on 2022-03-20. No issues found.",
  "id_proof": "Passport_1234567",
  "address_proof": "Utility Bill",
  "business_docs": "N/A",
  "last_email_sent": "2024-10-15",
  "customer_responses": "Responded with requested documents",
  "account_balance": 150000,
  "monthly_transactions": 45,
  "case_status": "Pending Review",
  "assigned_analyst": "Jane Smith",
  "case_priority": "Medium",
  "due_date": "2024-12-15",
  "ai_summary": null,
  "ai_risk_assessment": null,
  "ai_customer_letter": null,
  "analyst_notes": null
}
```

**Errors:**
- `404`: Case not found

---

## AI Operations

### Generate Case Summary
Generate AI-powered summary of a KYC case.

```http
POST /generate_summary
Content-Type: application/json

{
  "customer_id": "CUS123456"
}
```

**Response:**
```json
{
  "customer_id": "CUS123456",
  "summary": "This is a Medium risk Retail customer requiring KYC refresh. Customer has 1 alert and 2 missing documents. Immediate attention needed for document collection.",
  "key_points": [
    "Medium risk profile with score 45/100",
    "AML screening hit requires review",
    "Missing updated ID and address proof",
    "Customer responsive to previous requests",
    "No PEP connections identified"
  ]
}
```

**Errors:**
- `404`: Case not found
- `500`: Error generating summary

---

### Suggest Risk Rating
Get AI-powered risk assessment and rating suggestion.

```http
POST /suggest_risk_rating
Content-Type: application/json

{
  "customer_id": "CUS123456"
}
```

**Response:**
```json
{
  "customer_id": "CUS123456",
  "suggested_risk_level": "Medium",
  "risk_score": 48,
  "reasoning": "Customer profile indicates moderate risk due to AML screening hit and large cash deposits. However, no PEP status and responsive behavior mitigate concerns.",
  "key_factors": [
    "AML screening alert requires investigation",
    "Large cash deposit patterns detected",
    "No PEP connections",
    "Stable employment in IT sector",
    "Good customer response history"
  ]
}
```

**Errors:**
- `404`: Case not found
- `500`: Error assessing risk

---

### Generate Customer Letter
Generate professional customer communication letter.

```http
POST /generate_customer_letter
Content-Type: application/json

{
  "customer_id": "CUS123456",
  "missing_documents": [
    "Updated ID proof",
    "Address proof"
  ]
}
```

**Response:**
```json
{
  "customer_id": "CUS123456",
  "letter": "Dear John Doe,\n\nWe hope this message finds you well...\n\nSincerely,\nKYC Department"
}
```

**Errors:**
- `404`: Case not found
- `500`: Error generating letter

---

## Workflow

### Complete Case
Complete a KYC case with analyst approval or rejection.

```http
POST /complete_case
Content-Type: application/json

{
  "customer_id": "CUS123456",
  "analyst_notes": "Reviewed all documents. Customer profile updated. Risk level confirmed.",
  "final_risk_level": "Medium",
  "approved": true
}
```

**Request Body:**
- `customer_id`: Customer ID
- `analyst_notes`: Analyst's review notes (required)
- `final_risk_level`: Final risk level (Low, Medium, High, Critical)
- `approved`: Boolean - true for approval, false for rejection

**Response:**
```json
{
  "customer_id": "CUS123456",
  "status": "Completed",
  "completed_at": "2024-11-27T12:30:45.123456",
  "message": "Case successfully completed"
}
```

**Errors:**
- `404`: Case not found

---

## Monitoring

### Get Statistics
Get dashboard statistics and metrics.

```http
GET /stats
```

**Response:**
```json
{
  "total_cases": 60,
  "pending": 55,
  "completed": 5,
  "by_risk_level": {
    "Low": 8,
    "Medium": 33,
    "High": 17,
    "Critical": 2
  },
  "by_customer_type": {
    "Retail": 18,
    "SME": 19,
    "Corporate": 23
  },
  "high_priority": 19
}
```

---

### Get Audit Logs
Retrieve audit logs with optional filtering.

```http
GET /audit_logs?customer_id={id}
```

**Query Parameters:**
- `customer_id` (optional): Filter logs by customer ID

**Response:**
```json
[
  {
    "timestamp": "2024-11-27T12:30:45.123456",
    "customer_id": "CUS123456",
    "action": "GENERATE_SUMMARY",
    "analyst": "AI Agent",
    "details": "Generated case summary using Gemini 2.5 Flash"
  },
  {
    "timestamp": "2024-11-27T12:35:20.654321",
    "customer_id": "CUS123456",
    "action": "COMPLETE_CASE",
    "analyst": "Jane Smith",
    "details": "Case approved. Final risk: Medium"
  }
]
```

---

## Data Models

### KYCCase
```typescript
{
  customer_id: string;
  name: string;
  age: number;
  nationality: string;
  occupation: string;
  address: string;
  customer_type: "Retail" | "SME" | "Corporate";
  onboarding_date: string;  // YYYY-MM-DD
  last_kyc_date: string;     // YYYY-MM-DD
  pep_status: "Yes" | "No";
  risk_score: number;        // 0-100
  risk_level: "Low" | "Medium" | "High" | "Critical";
  transaction_flags: string[];
  alerts_history: string[];
  missing_documents: string[];
  recommended_documents: string[];
  previous_case_notes: string;
  id_proof: string;
  address_proof: string;
  business_docs: string;
  last_email_sent: string;   // YYYY-MM-DD
  customer_responses: string;
  account_balance: number;
  monthly_transactions: number;
  case_status: "Pending Review" | "Completed" | "Rejected";
  assigned_analyst: string;
  case_priority: "Low" | "Medium" | "High";
  due_date: string;          // YYYY-MM-DD
  ai_summary?: string;
  ai_risk_assessment?: string;
  ai_customer_letter?: string;
  analyst_notes?: string;
}
```

---

## Example Requests

### Using cURL

**Load Cases:**
```bash
curl -X POST http://localhost:8000/load_cases
```

**Get All Cases:**
```bash
curl http://localhost:8000/cases
```

**Get High Risk Cases:**
```bash
curl "http://localhost:8000/cases?risk_level=High"
```

**Get Specific Case:**
```bash
curl http://localhost:8000/cases/CUS123456
```

**Generate Summary:**
```bash
curl -X POST http://localhost:8000/generate_summary \
  -H "Content-Type: application/json" \
  -d '{"customer_id": "CUS123456"}'
```

**Suggest Risk Rating:**
```bash
curl -X POST http://localhost:8000/suggest_risk_rating \
  -H "Content-Type: application/json" \
  -d '{"customer_id": "CUS123456"}'
```

**Generate Customer Letter:**
```bash
curl -X POST http://localhost:8000/generate_customer_letter \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUS123456",
    "missing_documents": ["Updated ID proof", "Address proof"]
  }'
```

**Complete Case:**
```bash
curl -X POST http://localhost:8000/complete_case \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "CUS123456",
    "analyst_notes": "All documents verified",
    "final_risk_level": "Medium",
    "approved": true
  }'
```

**Get Statistics:**
```bash
curl http://localhost:8000/stats
```

**Get Audit Logs:**
```bash
curl http://localhost:8000/audit_logs
```

**Get Audit Logs for Specific Customer:**
```bash
curl "http://localhost:8000/audit_logs?customer_id=CUS123456"
```

---

### Using Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Load cases
response = requests.post(f"{BASE_URL}/load_cases")
print(response.json())

# Get all cases
response = requests.get(f"{BASE_URL}/cases")
cases = response.json()
print(f"Total cases: {len(cases)}")

# Get specific case
customer_id = cases[0]["customer_id"]
response = requests.get(f"{BASE_URL}/cases/{customer_id}")
case = response.json()
print(f"Case: {case['name']}")

# Generate summary
response = requests.post(
    f"{BASE_URL}/generate_summary",
    json={"customer_id": customer_id}
)
summary = response.json()
print(f"Summary: {summary['summary']}")

# Suggest risk rating
response = requests.post(
    f"{BASE_URL}/suggest_risk_rating",
    json={"customer_id": customer_id}
)
risk = response.json()
print(f"Suggested risk: {risk['suggested_risk_level']}")

# Complete case
response = requests.post(
    f"{BASE_URL}/complete_case",
    json={
        "customer_id": customer_id,
        "analyst_notes": "Reviewed and approved",
        "final_risk_level": "Medium",
        "approved": True
    }
)
result = response.json()
print(f"Status: {result['status']}")
```

---

### Using JavaScript/Axios

```javascript
import axios from 'axios';

const BASE_URL = 'http://localhost:8000';

// Load cases
const loadCases = async () => {
  const response = await axios.post(`${BASE_URL}/load_cases`);
  console.log(response.data);
};

// Get all cases
const getCases = async () => {
  const response = await axios.get(`${BASE_URL}/cases`);
  console.log(`Total cases: ${response.data.length}`);
  return response.data;
};

// Generate summary
const generateSummary = async (customerId) => {
  const response = await axios.post(`${BASE_URL}/generate_summary`, {
    customer_id: customerId
  });
  console.log(response.data.summary);
};

// Complete case
const completeCase = async (customerId) => {
  const response = await axios.post(`${BASE_URL}/complete_case`, {
    customer_id: customerId,
    analyst_notes: 'Reviewed and approved',
    final_risk_level: 'Medium',
    approved: true
  });
  console.log(response.data);
};
```

---

## Interactive API Documentation

Visit **http://localhost:8000/docs** for:
- Interactive API testing
- Automatic request/response examples
- Schema validation
- Try-it-out functionality

---

## Rate Limits & Performance

- **No rate limits** on localhost
- **AI operations** may take 2-5 seconds depending on network
- **Gemini 2.5 Flash** is optimized for speed
- **Concurrent requests** supported

---

## Error Handling

All endpoints return standard HTTP status codes:

- `200`: Success
- `404`: Resource not found
- `422`: Validation error
- `500`: Server error

Error response format:
```json
{
  "detail": "Error message here"
}
```

---

## Authentication

**Current version**: No authentication (localhost only)

**Production**: Add authentication middleware:
- JWT tokens
- API keys
- OAuth 2.0

---

**Built with FastAPI + Gemini 2.5 Flash** 🚀
