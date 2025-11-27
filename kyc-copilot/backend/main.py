from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict
import json
from datetime import datetime
from models import (
    KYCCase, CaseSummaryRequest, CaseSummaryResponse,
    RiskRatingRequest, RiskRatingResponse,
    CustomerEmailRequest, CustomerEmailResponse,  # Changed from Letter to Email
    CompleteCaseRequest, CompleteCaseResponse,
    AuditLog
)
from agents import kyc_agents

app = FastAPI(
    title="KYC Refresh & Remediation Copilot",
    description="AI-powered KYC case management system using Gemini 2.5 Flash",
    version="1.0.0"
)

# CORS configuration for localhost frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage
cases_db: Dict[str, KYCCase] = {}
audit_logs: List[AuditLog] = []

def add_audit_log(customer_id: str, action: str, analyst: str, details: str):
    """Add entry to audit log"""
    log = AuditLog(
        timestamp=datetime.now().isoformat(),
        customer_id=customer_id,
        action=action,
        analyst=analyst,
        details=details
    )
    audit_logs.append(log)

@app.get("/")
async def root():
    return {
        "message": "KYC Refresh & Remediation Copilot API",
        "version": "1.0.0",
        "status": "running"
    }

@app.post("/load_cases")
async def load_cases():
    """Load KYC cases from JSON file"""
    try:
        with open("../data/kyc_cases.json", "r") as f:
            cases_data = json.load(f)
        
        for case_data in cases_data:
            case = KYCCase(**case_data)
            cases_db[case.customer_id] = case
        
        add_audit_log(
            customer_id="SYSTEM",
            action="LOAD_CASES",
            analyst="System",
            details=f"Loaded {len(cases_data)} cases into system"
        )
        
        return {
            "status": "success",
            "message": f"Loaded {len(cases_data)} cases",
            "count": len(cases_data)
        }
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Cases file not found. Please generate synthetic data first.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading cases: {str(e)}")

@app.get("/cases", response_model=List[KYCCase])
async def get_cases(
    risk_level: str = None,
    customer_type: str = None,
    case_status: str = None
):
    """Get all cases with optional filters"""
    filtered_cases = list(cases_db.values())
    
    if risk_level:
        filtered_cases = [c for c in filtered_cases if c.risk_level == risk_level]
    
    if customer_type:
        filtered_cases = [c for c in filtered_cases if c.customer_type == customer_type]
    
    if case_status:
        filtered_cases = [c for c in filtered_cases if c.case_status == case_status]
    
    return filtered_cases

@app.get("/cases/{customer_id}", response_model=KYCCase)
async def get_case(customer_id: str):
    """Get specific case by customer ID"""
    if customer_id not in cases_db:
        raise HTTPException(status_code=404, detail="Case not found")
    
    return cases_db[customer_id]

@app.post("/generate_summary", response_model=CaseSummaryResponse)
async def generate_summary(request: CaseSummaryRequest):
    """Generate AI summary for a case with risk heatmap and policy clarifications"""
    if request.customer_id not in cases_db:
        raise HTTPException(status_code=404, detail="Case not found")
    
    case = cases_db[request.customer_id]
    
    try:
        # Use AI agent to generate summary with heatmap and policies
        result = kyc_agents.summarize_case(case.dict())
        
        # Update case with AI summary
        case.ai_summary = result["summary"]
        
        # Generate auto-generated analyst notes
        missing_data = kyc_agents.detect_missing_data(case.dict())
        auto_notes = kyc_agents.generate_analyst_notes(
            case.dict(),
            result["summary"],
            None,  # Risk assessment not done yet
            missing_data
        )
        case.auto_generated_notes = auto_notes
        
        add_audit_log(
            customer_id=request.customer_id,
            action="GENERATE_SUMMARY",
            analyst="AI Agent",
            details="Generated case summary with risk heatmap using Gemini 2.5 Flash"
        )
        
        return CaseSummaryResponse(
            customer_id=request.customer_id,
            summary=result["summary"],
            key_points=result["key_points"],
            risk_heatmap=result.get("risk_heatmap"),
            policy_clarifications=result.get("policy_clarifications")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating summary: {str(e)}")

@app.post("/suggest_risk_rating", response_model=RiskRatingResponse)
async def suggest_risk_rating(request: RiskRatingRequest):
    """Generate AI-based risk rating suggestion with consistency check"""
    if request.customer_id not in cases_db:
        raise HTTPException(status_code=404, detail="Case not found")
    
    case = cases_db[request.customer_id]
    
    try:
        # Use AI agent to assess risk
        result = kyc_agents.assess_risk(case.dict())
        
        # Update case with AI risk assessment
        case.ai_risk_assessment = result["reasoning"]
        
        # Update auto-generated analyst notes with risk info
        missing_data = kyc_agents.detect_missing_data(case.dict())
        auto_notes = kyc_agents.generate_analyst_notes(
            case.dict(),
            case.ai_summary or "",
            result,
            missing_data
        )
        case.auto_generated_notes = auto_notes
        
        add_audit_log(
            customer_id=request.customer_id,
            action="ASSESS_RISK",
            analyst="AI Agent",
            details=f"Suggested risk level: {result['suggested_risk_level']} with consistency check"
        )
        
        return RiskRatingResponse(
            customer_id=request.customer_id,
            suggested_risk_level=result["suggested_risk_level"],
            risk_score=result["risk_score"],
            reasoning=result["reasoning"],
            key_factors=result["key_factors"],
            consistency_check=result.get("consistency_check")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error assessing risk: {str(e)}")

@app.post("/generate_customer_email", response_model=CustomerEmailResponse)
async def generate_customer_email(request: CustomerEmailRequest):
    """Generate customer communication email with document checklist"""
    if request.customer_id not in cases_db:
        raise HTTPException(status_code=404, detail="Case not found")
    
    case = cases_db[request.customer_id]
    
    try:
        # Detect missing data
        missing_data = kyc_agents.detect_missing_data(case.dict())
        
        # Use AI agent to generate email
        email = kyc_agents.generate_customer_email(
            case.dict(),
            request.missing_documents
        )
        
        # Update case with AI email
        case.ai_customer_email = email
        
        add_audit_log(
            customer_id=request.customer_id,
            action="GENERATE_EMAIL",
            analyst="AI Agent",
            details=f"Generated customer email with {missing_data['missing_count']} document requirements"
        )
        
        return CustomerEmailResponse(
            customer_id=request.customer_id,
            email=email,
            missing_data_detected=missing_data
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating email: {str(e)}")

@app.post("/complete_case", response_model=CompleteCaseResponse)
async def complete_case(request: CompleteCaseRequest):
    """Complete a KYC case with analyst approval"""
    if request.customer_id not in cases_db:
        raise HTTPException(status_code=404, detail="Case not found")
    
    case = cases_db[request.customer_id]
    
    # Update case
    case.analyst_notes = request.analyst_notes
    case.risk_level = request.final_risk_level
    case.case_status = "Completed" if request.approved else "Rejected"
    
    completed_at = datetime.now().isoformat()
    
    add_audit_log(
        customer_id=request.customer_id,
        action="COMPLETE_CASE",
        analyst=case.assigned_analyst,
        details=f"Case {'approved' if request.approved else 'rejected'}. Final risk: {request.final_risk_level}"
    )
    
    return CompleteCaseResponse(
        customer_id=request.customer_id,
        status=case.case_status,
        completed_at=completed_at,
        message=f"Case successfully {'completed' if request.approved else 'rejected'}"
    )

@app.get("/audit_logs", response_model=List[AuditLog])
async def get_audit_logs(customer_id: str = None):
    """Get audit logs, optionally filtered by customer ID"""
    if customer_id:
        return [log for log in audit_logs if log.customer_id == customer_id]
    return audit_logs

@app.get("/stats")
async def get_stats():
    """Get dashboard statistics"""
    total_cases = len(cases_db)
    
    if total_cases == 0:
        return {
            "total_cases": 0,
            "pending": 0,
            "completed": 0,
            "by_risk_level": {},
            "by_customer_type": {},
            "high_priority": 0
        }
    
    cases_list = list(cases_db.values())
    
    return {
        "total_cases": total_cases,
        "pending": sum(1 for c in cases_list if c.case_status == "Pending Review"),
        "completed": sum(1 for c in cases_list if c.case_status == "Completed"),
        "by_risk_level": {
            "Low": sum(1 for c in cases_list if c.risk_level == "Low"),
            "Medium": sum(1 for c in cases_list if c.risk_level == "Medium"),
            "High": sum(1 for c in cases_list if c.risk_level == "High"),
            "Critical": sum(1 for c in cases_list if c.risk_level == "Critical"),
        },
        "by_customer_type": {
            "Retail": sum(1 for c in cases_list if c.customer_type == "Retail"),
            "SME": sum(1 for c in cases_list if c.customer_type == "SME"),
            "Corporate": sum(1 for c in cases_list if c.customer_type == "Corporate"),
        },
        "high_priority": sum(1 for c in cases_list if c.case_priority == "High")
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
