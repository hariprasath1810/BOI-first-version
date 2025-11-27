from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime

class Customer(BaseModel):
    customer_id: str
    name: str
    age: int
    nationality: str
    occupation: str
    address: str
    customer_type: str
    onboarding_date: str
    last_kyc_date: str
    pep_status: str

class KYCCase(BaseModel):
    customer_id: str
    name: str
    age: int
    nationality: str
    occupation: str
    address: str
    customer_type: str
    onboarding_date: str
    last_kyc_date: str
    pep_status: str
    risk_score: int
    risk_level: str
    transaction_flags: List[str]
    alerts_history: List[str]
    missing_documents: List[str]
    recommended_documents: List[str]
    previous_case_notes: str
    id_proof: str
    address_proof: str
    business_docs: str
    last_email_sent: str
    customer_responses: str
    account_balance: int
    monthly_transactions: int
    case_status: str
    assigned_analyst: str
    case_priority: str
    due_date: str
    ai_summary: Optional[str] = None
    ai_risk_assessment: Optional[str] = None
    ai_customer_email: Optional[str] = None  # Changed from letter to email
    analyst_notes: Optional[str] = None
    auto_generated_notes: Optional[str] = None  # New field

class CaseSummaryRequest(BaseModel):
    customer_id: str

class CaseSummaryResponse(BaseModel):
    customer_id: str
    summary: str
    key_points: List[str]
    risk_heatmap: Optional[Dict] = None  # New field
    policy_clarifications: Optional[List[Dict]] = None  # New field

class RiskRatingRequest(BaseModel):
    customer_id: str

class RiskRatingResponse(BaseModel):
    customer_id: str
    suggested_risk_level: str
    risk_score: int
    reasoning: str
    key_factors: List[str]
    consistency_check: Optional[Dict] = None  # New field

class CustomerEmailRequest(BaseModel):  # Renamed from CustomerLetterRequest
    customer_id: str
    missing_documents: List[str]

class CustomerEmailResponse(BaseModel):  # Renamed from CustomerLetterResponse
    customer_id: str
    email: str  # Changed from letter to email
    missing_data_detected: Optional[Dict] = None  # New field

class CompleteCaseRequest(BaseModel):
    customer_id: str
    analyst_notes: str
    final_risk_level: str
    approved: bool

class CompleteCaseResponse(BaseModel):
    customer_id: str
    status: str
    completed_at: str
    message: str

class AuditLog(BaseModel):
    timestamp: str
    customer_id: str
    action: str
    analyst: str
    details: str
