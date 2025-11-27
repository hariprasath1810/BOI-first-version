import json
import csv
import random
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

# Configuration
NUM_CASES = 60

# Helper data
CUSTOMER_TYPES = ["Retail", "SME", "Corporate"]
OCCUPATIONS = [
    "Software Engineer", "Doctor", "Teacher", "Business Owner", "Accountant",
    "Lawyer", "Consultant", "Manager", "Trader", "Entrepreneur",
    "Real Estate Developer", "Import/Export Business", "Retail Shop Owner",
    "Manufacturing Business", "IT Services", "Healthcare Provider"
]
NATIONALITIES = ["Indian", "American", "British", "Canadian", "Australian", "Singaporean"]
RISK_LEVELS = ["Low", "Medium", "High", "Critical"]
TRANSACTION_FLAGS = [
    "Large cash deposits",
    "Frequent international transfers",
    "Unusual transaction patterns",
    "High-value transactions",
    "Multiple small deposits",
    "Transactions to high-risk countries",
    "Structuring patterns detected",
    "Round-number transactions"
]
MISSING_DOCS = [
    "Updated ID proof",
    "Address proof",
    "Income proof",
    "Business registration",
    "Tax returns",
    "Bank statements",
    "Source of funds declaration",
    "Beneficial ownership details"
]
ALERT_TYPES = [
    "AML screening hit",
    "Sanctions list match",
    "Adverse media",
    "PEP connection",
    "High-risk jurisdiction",
    "Unusual activity pattern"
]

def generate_customer_id():
    return f"CUS{random.randint(100000, 999999)}"

def random_date(start_year, end_year):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    random_days = random.randint(0, delta.days)
    return (start + timedelta(days=random_days)).strftime("%Y-%m-%d")

def generate_case():
    customer_type = random.choice(CUSTOMER_TYPES)
    is_pep = random.choice([True, False]) if random.random() < 0.15 else False
    
    # Generate risk score based on various factors
    base_risk = random.randint(20, 80)
    if is_pep:
        base_risk += 15
    if customer_type == "Corporate":
        base_risk += 10
    
    risk_score = min(100, base_risk)
    
    # Determine risk level
    if risk_score < 30:
        risk_level = "Low"
    elif risk_score < 60:
        risk_level = "Medium"
    elif risk_score < 85:
        risk_level = "High"
    else:
        risk_level = "Critical"
    
    # Generate alerts based on risk
    num_alerts = 0
    if risk_level == "Medium":
        num_alerts = random.randint(0, 2)
    elif risk_level == "High":
        num_alerts = random.randint(1, 3)
    elif risk_level == "Critical":
        num_alerts = random.randint(2, 4)
    
    alerts = random.sample(ALERT_TYPES, min(num_alerts, len(ALERT_TYPES))) if num_alerts > 0 else []
    
    # Generate transaction flags
    num_flags = random.randint(0, 3) if risk_score > 40 else random.randint(0, 1)
    flags = random.sample(TRANSACTION_FLAGS, min(num_flags, len(TRANSACTION_FLAGS)))
    
    # Generate missing documents
    num_missing = random.randint(1, 4) if risk_score > 50 else random.randint(0, 2)
    missing_docs = random.sample(MISSING_DOCS, min(num_missing, len(MISSING_DOCS)))
    
    onboarding_date = random_date(2015, 2020)
    last_kyc_date = random_date(2021, 2023)
    
    case = {
        "customer_id": generate_customer_id(),
        "name": fake.name(),
        "age": random.randint(25, 70),
        "nationality": random.choice(NATIONALITIES),
        "occupation": random.choice(OCCUPATIONS),
        "address": fake.address().replace("\n", ", "),
        "customer_type": customer_type,
        "onboarding_date": onboarding_date,
        "last_kyc_date": last_kyc_date,
        "pep_status": "Yes" if is_pep else "No",
        "risk_score": risk_score,
        "risk_level": risk_level,
        "transaction_flags": flags,
        "alerts_history": alerts,
        "missing_documents": missing_docs,
        "recommended_documents": missing_docs + (["Enhanced due diligence report"] if risk_score > 70 else []),
        "previous_case_notes": f"Last reviewed on {last_kyc_date}. " + random.choice([
            "No issues found.",
            "Minor discrepancies resolved.",
            "Customer provided additional documentation.",
            "Enhanced monitoring recommended.",
            "Pending document verification."
        ]),
        "id_proof": f"Passport_{random.randint(1000000, 9999999)}",
        "address_proof": random.choice(["Utility Bill", "Bank Statement", "Rental Agreement"]),
        "business_docs": f"Business_Reg_{random.randint(10000, 99999)}" if customer_type in ["SME", "Corporate"] else "N/A",
        "last_email_sent": random_date(2024, 2024),
        "customer_responses": random.choice([
            "Responded with requested documents",
            "No response yet",
            "Requested extension",
            "Partially responded",
            "Confirmed receipt of request"
        ]),
        "account_balance": random.randint(10000, 10000000),
        "monthly_transactions": random.randint(5, 200),
        "case_status": "Pending Review",
        "assigned_analyst": fake.name(),
        "case_priority": "High" if risk_score > 70 else "Medium" if risk_score > 40 else "Low",
        "due_date": (datetime.now() + timedelta(days=random.randint(5, 30))).strftime("%Y-%m-%d")
    }
    
    return case

def main():
    print("Generating synthetic KYC cases...")
    
    cases = [generate_case() for _ in range(NUM_CASES)]
    
    # Save as JSON
    with open('d:/BOI/kyc-copilot/data/kyc_cases.json', 'w') as f:
        json.dump(cases, f, indent=2)
    
    print(f"✅ Generated {NUM_CASES} cases in kyc_cases.json")
    
    # Save as CSV
    if cases:
        keys = cases[0].keys()
        with open('d:/BOI/kyc-copilot/data/kyc_cases.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            for case in cases:
                # Convert lists to strings for CSV
                row = case.copy()
                for key, value in row.items():
                    if isinstance(value, list):
                        row[key] = "; ".join(value)
                writer.writerow(row)
        
        print(f"✅ Generated {NUM_CASES} cases in kyc_cases.csv")
    
    # Print summary
    print("\n📊 Summary:")
    print(f"Total cases: {len(cases)}")
    print(f"Retail: {sum(1 for c in cases if c['customer_type'] == 'Retail')}")
    print(f"SME: {sum(1 for c in cases if c['customer_type'] == 'SME')}")
    print(f"Corporate: {sum(1 for c in cases if c['customer_type'] == 'Corporate')}")
    print(f"PEP cases: {sum(1 for c in cases if c['pep_status'] == 'Yes')}")
    print(f"Low risk: {sum(1 for c in cases if c['risk_level'] == 'Low')}")
    print(f"Medium risk: {sum(1 for c in cases if c['risk_level'] == 'Medium')}")
    print(f"High risk: {sum(1 for c in cases if c['risk_level'] == 'High')}")
    print(f"Critical risk: {sum(1 for c in cases if c['risk_level'] == 'Critical')}")

if __name__ == "__main__":
    main()
