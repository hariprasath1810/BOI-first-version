"""
Synthetic KYC/AML Policy Store for RAG
This contains policy rules and thresholds for the KYC Copilot
"""

KYC_POLICIES = {
    "high_risk_geography": {
        "title": "High-Risk Geography Policy",
        "policy": "Customers from high-risk jurisdictions (as per FATF list) require enhanced due diligence including additional documentation and senior management approval.",
        "threshold": "Any transaction or relationship with high-risk countries triggers enhanced monitoring.",
        "explain_like_5": "Some countries have more money laundering problems, so we need to be extra careful and ask for more documents when customers are from those places.",
        "compliance": "Per AML regulations, customers with connections to FATF high-risk jurisdictions must undergo Enhanced Due Diligence (EDD) including verification of source of funds and beneficial ownership.",
        "triggers": ["High-risk jurisdiction", "Transactions to high-risk countries"]
    },
    
    "pep_status": {
        "title": "Politically Exposed Persons (PEP) Policy",
        "policy": "PEPs and their family members require enhanced due diligence, senior management approval, and ongoing enhanced monitoring.",
        "threshold": "Any PEP connection requires immediate escalation and enhanced verification.",
        "explain_like_5": "Important government people and their families need extra checking because they might be tempted to misuse their power for money.",
        "compliance": "PEP relationships require senior management approval, enhanced ongoing monitoring, and reasonable measures to establish source of wealth and source of funds per FATF Recommendation 12.",
        "triggers": ["PEP status", "PEP connection"]
    },
    
    "large_cash_deposits": {
        "title": "Large Cash Transaction Policy",
        "policy": "Cash deposits exceeding $10,000 in a single transaction or $25,000 in aggregate per month require additional scrutiny and source verification.",
        "threshold": "Single transaction: $10,000 | Monthly aggregate: $25,000",
        "explain_like_5": "When someone brings in lots of cash money, we need to know where it came from to make sure it's not from bad things.",
        "compliance": "Large cash transactions must be reported and source of funds verified to prevent money laundering per Bank Secrecy Act requirements.",
        "triggers": ["Large cash deposits", "Unusual cash patterns"]
    },
    
    "sanctions_screening": {
        "title": "Sanctions Screening Policy",
        "policy": "All customers must be screened against OFAC, UN, EU, and local sanctions lists. Any match requires immediate account freeze and regulatory reporting.",
        "threshold": "Zero tolerance - any sanctions match triggers immediate action.",
        "explain_like_5": "We check if customers are on the 'bad people list'. If they are, we can't work with them and must tell the authorities.",
        "compliance": "Sanctions screening is mandatory per OFAC regulations. Any match requires immediate cessation of business relationship and filing of Suspicious Activity Report (SAR).",
        "triggers": ["Sanctions list match", "AML screening hit"]
    },
    
    "unusual_transaction_patterns": {
        "title": "Unusual Transaction Pattern Policy",
        "policy": "Transactions inconsistent with customer profile, business type, or historical patterns require investigation and possible SAR filing.",
        "threshold": "Deviation >50% from historical patterns or profile expectations.",
        "explain_like_5": "If someone suddenly starts doing very different things with their money than usual, we need to check if something strange is happening.",
        "compliance": "Financial institutions must monitor for unusual patterns and file SARs for suspicious activity per FinCEN requirements.",
        "triggers": ["Unusual transaction patterns", "Unusual activity pattern", "Structuring patterns detected"]
    },
    
    "missing_documentation": {
        "title": "KYC Documentation Policy",
        "policy": "All customers must maintain current ID proof, address proof, and (for businesses) registration documents. Documents older than 12 months require refresh.",
        "threshold": "ID/Address proof: 12 months | Business docs: Annual update",
        "explain_like_5": "We need to know who our customers are and where they live. Old documents need to be updated every year to make sure the information is still correct.",
        "compliance": "Customer Due Diligence (CDD) requires valid identification and verification documents per KYC regulations. Periodic updates ensure ongoing compliance.",
        "triggers": ["Missing documents", "Expired documents", "Updated ID proof", "Address proof"]
    },
    
    "high_value_transactions": {
        "title": "High-Value Transaction Policy",
        "policy": "Transactions exceeding $50,000 require additional verification and senior approval. Transactions over $100,000 require enhanced documentation.",
        "threshold": "Standard review: $50,000 | Enhanced review: $100,000",
        "explain_like_5": "When people move very large amounts of money, we need extra permission from our bosses and more paperwork to make sure everything is okay.",
        "compliance": "High-value transactions require enhanced verification to ensure legitimacy and compliance with anti-money laundering regulations.",
        "triggers": ["High-value transactions", "Large international transfers"]
    },
    
    "frequent_international_transfers": {
        "title": "International Transfer Policy",
        "policy": "Frequent international transfers (>5 per month) or transfers to high-risk countries require enhanced monitoring and source verification.",
        "threshold": "Frequency: >5 per month | High-risk destination: Any occurrence",
        "explain_like_5": "When people send money to other countries a lot, especially to risky places, we need to watch carefully and ask questions.",
        "compliance": "Cross-border transactions require enhanced scrutiny per FATF recommendations to prevent international money laundering and terrorist financing.",
        "triggers": ["Frequent international transfers", "Multiple small deposits"]
    },
    
    "risk_rating_thresholds": {
        "title": "Risk Rating Policy",
        "policy": "Risk ratings are assigned based on cumulative risk factors. Low: 0-30, Medium: 31-60, High: 61-85, Critical: 86-100.",
        "threshold": "Low: 0-30 | Medium: 31-60 | High: 61-85 | Critical: 86-100",
        "explain_like_5": "We give each customer a score based on how risky they are. Higher scores mean we need to watch them more carefully.",
        "compliance": "Risk-based approach required per FATF guidelines. Higher risk customers require enhanced due diligence and monitoring.",
        "triggers": []
    }
}

def get_policy_for_trigger(trigger: str) -> dict:
    """Get relevant policy for a given risk trigger"""
    trigger_lower = trigger.lower()
    
    for policy_key, policy_data in KYC_POLICIES.items():
        for policy_trigger in policy_data["triggers"]:
            if policy_trigger.lower() in trigger_lower or trigger_lower in policy_trigger.lower():
                return policy_data
    
    return None

def get_all_policies() -> dict:
    """Get all policies"""
    return KYC_POLICIES
