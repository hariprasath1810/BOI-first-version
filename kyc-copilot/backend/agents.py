import os
from dotenv import load_dotenv
import google.generativeai as genai
from typing import Dict, List
from policy_store import get_policy_for_trigger, get_all_policies

load_dotenv()

class KYCAgents:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        # Configure Gemini 2.5 Flash
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')
    
    def detect_missing_data(self, case_data: Dict) -> Dict:
        """Detect missing or expired KYC documents"""
        missing_items = []
        
        # Check missing documents
        if case_data.get("missing_documents"):
            for doc in case_data["missing_documents"]:
                missing_items.append({
                    "item": doc,
                    "reason": "Required for KYC compliance",
                    "urgency": "High" if "ID" in doc or "Address" in doc else "Medium"
                })
        
        # Check for PEP-related documents
        if case_data.get("pep_status") == "Yes":
            missing_items.append({
                "item": "Source of Wealth Declaration",
                "reason": "Required for PEP customers per enhanced due diligence",
                "urgency": "Critical"
            })
            missing_items.append({
                "item": "Senior Management Approval",
                "reason": "PEP relationships require management sign-off",
                "urgency": "Critical"
            })
        
        # Check for high-risk customers
        if case_data.get("risk_score", 0) > 70:
            missing_items.append({
                "item": "Enhanced Due Diligence Report",
                "reason": "High-risk customers require additional verification",
                "urgency": "High"
            })
        
        # Check for business customers
        if case_data.get("customer_type") in ["SME", "Corporate"]:
            if not case_data.get("business_docs") or case_data.get("business_docs") == "N/A":
                missing_items.append({
                    "item": "Business Registration Certificate",
                    "reason": "Required for business entity verification",
                    "urgency": "High"
                })
                missing_items.append({
                    "item": "Beneficial Ownership Details",
                    "reason": "Required to identify ultimate beneficial owners",
                    "urgency": "High"
                })
        
        return {
            "missing_count": len(missing_items),
            "missing_items": missing_items
        }
    
    def generate_risk_heatmap(self, case_data: Dict) -> Dict:
        """Generate risk factor heatmap"""
        heatmap = {
            "Geography Risk": "Low",
            "Behavioral Risk": "Low",
            "Transaction Risk": "Low",
            "PEP/Sanctions Risk": "Low",
            "Documentation Risk": "Low",
            "Overall Risk": case_data.get("risk_level", "Medium")
        }
        
        risk_scores = {}
        
        # Geography Risk
        nationality = case_data.get("nationality", "")
        if nationality in ["American", "British", "Canadian", "Australian"]:
            heatmap["Geography Risk"] = "Low"
            risk_scores["Geography"] = 10
        else:
            heatmap["Geography Risk"] = "Medium"
            risk_scores["Geography"] = 40
        
        # Check for high-risk jurisdiction flags
        flags = case_data.get("transaction_flags", [])
        for flag in flags:
            if "high-risk" in flag.lower() or "jurisdiction" in flag.lower():
                heatmap["Geography Risk"] = "High"
                risk_scores["Geography"] = 75
        
        # PEP/Sanctions Risk
        if case_data.get("pep_status") == "Yes":
            heatmap["PEP/Sanctions Risk"] = "Critical"
            risk_scores["PEP/Sanctions"] = 90
        else:
            alerts = case_data.get("alerts_history", [])
            if any("sanctions" in alert.lower() or "aml" in alert.lower() for alert in alerts):
                heatmap["PEP/Sanctions Risk"] = "High"
                risk_scores["PEP/Sanctions"] = 70
            else:
                heatmap["PEP/Sanctions Risk"] = "Low"
                risk_scores["PEP/Sanctions"] = 10
        
        # Transaction Risk
        transaction_count = len(flags)
        if transaction_count >= 3:
            heatmap["Transaction Risk"] = "High"
            risk_scores["Transaction"] = 75
        elif transaction_count >= 1:
            heatmap["Transaction Risk"] = "Medium"
            risk_scores["Transaction"] = 45
        else:
            heatmap["Transaction Risk"] = "Low"
            risk_scores["Transaction"] = 15
        
        # Behavioral Risk
        alerts_count = len(case_data.get("alerts_history", []))
        if alerts_count >= 3:
            heatmap["Behavioral Risk"] = "High"
            risk_scores["Behavioral"] = 70
        elif alerts_count >= 1:
            heatmap["Behavioral Risk"] = "Medium"
            risk_scores["Behavioral"] = 40
        else:
            heatmap["Behavioral Risk"] = "Low"
            risk_scores["Behavioral"] = 15
        
        # Documentation Risk
        missing_docs = len(case_data.get("missing_documents", []))
        if missing_docs >= 3:
            heatmap["Documentation Risk"] = "High"
            risk_scores["Documentation"] = 65
        elif missing_docs >= 1:
            heatmap["Documentation Risk"] = "Medium"
            risk_scores["Documentation"] = 35
        else:
            heatmap["Documentation Risk"] = "Low"
            risk_scores["Documentation"] = 10
        
        return {
            "heatmap": heatmap,
            "risk_scores": risk_scores,
            "visual": self._create_heatmap_visual(heatmap)
        }
    
    def _create_heatmap_visual(self, heatmap: Dict) -> str:
        """Create textual heatmap visualization"""
        visual = "RISK HEATMAP:\n"
        visual += "=" * 50 + "\n"
        
        for category, level in heatmap.items():
            if category == "Overall Risk":
                continue
            
            # Create visual bar
            if level == "Low":
                bar = "🟢" * 2 + "⚪" * 3
                color = "LOW"
            elif level == "Medium":
                bar = "🟡" * 3 + "⚪" * 2
                color = "MEDIUM"
            elif level == "High":
                bar = "🟠" * 4 + "⚪" * 1
                color = "HIGH"
            else:  # Critical
                bar = "🔴" * 5
                color = "CRITICAL"
            
            visual += f"{category:.<25} {bar} {color}\n"
        
        visual += "=" * 50 + "\n"
        visual += f"OVERALL RISK: {heatmap['Overall Risk']}\n"
        
        return visual
    
    def get_policy_clarifications(self, case_data: Dict) -> List[Dict]:
        """Get policy clarifications for detected risk triggers"""
        clarifications = []
        
        # Get all triggers
        all_triggers = []
        all_triggers.extend(case_data.get("transaction_flags", []))
        all_triggers.extend(case_data.get("alerts_history", []))
        
        if case_data.get("pep_status") == "Yes":
            all_triggers.append("PEP status")
        
        # Get policies for each trigger
        seen_policies = set()
        for trigger in all_triggers:
            policy = get_policy_for_trigger(trigger)
            if policy and policy["title"] not in seen_policies:
                clarifications.append({
                    "trigger": trigger,
                    "policy_title": policy["title"],
                    "explain_like_5": policy["explain_like_5"],
                    "compliance_explanation": policy["compliance"],
                    "threshold": policy["threshold"]
                })
                seen_policies.add(policy["title"])
        
        return clarifications
    
    def check_case_consistency(self, case_data: Dict, suggested_risk: str) -> Dict:
        """Check consistency between risk rating and policy thresholds"""
        issues = []
        warnings = []
        
        risk_score = case_data.get("risk_score", 0)
        current_risk = case_data.get("risk_level", "Medium")
        
        # Check risk score alignment
        policies = get_all_policies()
        thresholds = policies["risk_rating_thresholds"]["threshold"]
        
        expected_risk = ""
        if risk_score <= 30:
            expected_risk = "Low"
        elif risk_score <= 60:
            expected_risk = "Medium"
        elif risk_score <= 85:
            expected_risk = "High"
        else:
            expected_risk = "Critical"
        
        if suggested_risk != expected_risk:
            warnings.append(f"Suggested risk '{suggested_risk}' differs from score-based expectation '{expected_risk}' (score: {risk_score})")
        
        # Check PEP requirements
        if case_data.get("pep_status") == "Yes":
            if suggested_risk == "Low":
                issues.append("PEP customers cannot be rated as Low risk per policy")
            
            missing_docs = case_data.get("missing_documents", [])
            if not any("source" in doc.lower() or "wealth" in doc.lower() for doc in missing_docs):
                warnings.append("PEP customer should have Source of Wealth documentation requirement")
        
        # Check high-risk customer requirements
        if risk_score > 70:
            if not any("enhanced" in doc.lower() or "due diligence" in doc.lower() for doc in case_data.get("missing_documents", [])):
                warnings.append("High-risk customer should require Enhanced Due Diligence report")
        
        # Check sanctions/AML hits
        alerts = case_data.get("alerts_history", [])
        if any("sanctions" in alert.lower() for alert in alerts):
            if suggested_risk != "Critical":
                issues.append("Sanctions list matches must be rated as Critical risk")
        
        return {
            "is_consistent": len(issues) == 0,
            "issues": issues,
            "warnings": warnings,
            "recommendation": "Review and adjust risk rating" if issues else "Risk rating appears consistent"
        }
    
    def generate_analyst_notes(self, case_data: Dict, ai_summary: str, ai_risk: Dict, missing_data: Dict) -> str:
        """Generate structured analyst notes"""
        notes = "=== ANALYST NOTES ===\n\n"
        
        # Case Summary
        notes += "CASE SUMMARY:\n"
        notes += f"Customer: {case_data.get('name')} ({case_data.get('customer_id')})\n"
        notes += f"Type: {case_data.get('customer_type')} | PEP: {case_data.get('pep_status')}\n"
        notes += f"Current Risk: {case_data.get('risk_level')} ({case_data.get('risk_score')}/100)\n\n"
        
        # Risk Drivers
        notes += "RISK DRIVERS:\n"
        if case_data.get("alerts_history"):
            notes += f"• Alerts: {', '.join(case_data['alerts_history'][:3])}\n"
        if case_data.get("transaction_flags"):
            notes += f"• Transaction Flags: {', '.join(case_data['transaction_flags'][:3])}\n"
        if case_data.get("pep_status") == "Yes":
            notes += "• PEP Status: Requires enhanced due diligence\n"
        notes += "\n"
        
        # Missing Documents
        notes += "MISSING DOCUMENTS:\n"
        if missing_data["missing_items"]:
            for item in missing_data["missing_items"][:5]:
                notes += f"• {item['item']} - {item['reason']} (Urgency: {item['urgency']})\n"
        else:
            notes += "• No critical documents missing\n"
        notes += "\n"
        
        # Customer Outreach
        notes += "CUSTOMER OUTREACH REQUIRED:\n"
        if missing_data["missing_count"] > 0:
            notes += f"• Email customer requesting {missing_data['missing_count']} document(s)\n"
            notes += f"• Follow up if no response within 7 days\n"
        else:
            notes += "• No immediate outreach required\n"
        notes += "\n"
        
        # Recommended Risk Rating
        notes += "RECOMMENDED RISK RATING:\n"
        if ai_risk:
            notes += f"• AI Suggested: {ai_risk.get('suggested_risk_level', 'N/A')}\n"
            notes += f"• AI Score: {ai_risk.get('risk_score', 0)}/100\n"
            notes += f"• Rationale: {ai_risk.get('reasoning', 'N/A')[:100]}...\n"
        notes += "\n"
        
        notes += "=== END NOTES ===\n"
        
        return notes
    
    def summarize_case(self, case_data: Dict) -> Dict:
        """Generate AI summary of KYC case with risk heatmap"""
        
        # Generate risk heatmap
        heatmap_data = self.generate_risk_heatmap(case_data)
        
        # Get policy clarifications
        policy_clarifications = self.get_policy_clarifications(case_data)
        
        prompt = f"""You are a KYC analyst assistant. Provide a concise, professional summary of this KYC refresh case.

Customer: {case_data.get("name", "Unknown")}
Type: {case_data.get("customer_type", "Unknown")}
Current Risk Score: {case_data.get("risk_score", 0)}/100 ({case_data.get("risk_level", "Unknown")})
PEP Status: {case_data.get("pep_status", "No")}
Alerts: {", ".join(case_data.get("alerts_history", [])) or "None"}
Transaction Flags: {", ".join(case_data.get("transaction_flags", [])) or "None"}
Missing Documents: {", ".join(case_data.get("missing_documents", [])) or "None"}
Previous Notes: {case_data.get("previous_case_notes", "No previous notes")}

RISK HEATMAP:
{heatmap_data['visual']}

Provide:
1. A brief executive summary (2-3 sentences)
2. Key risk indicators
3. Recommended next steps

Format your response as:

SUMMARY:
[Your summary here]

KEY POINTS:
- [Point 1]
- [Point 2]
- [Point 3]

NEXT STEPS:
- [Step 1]
- [Step 2]
"""
        
        try:
            response = self.model.generate_content(prompt)
            result = response.text
            
            # Parse the response
            lines = result.strip().split("\n")
            summary = ""
            key_points = []
            
            current_section = None
            for line in lines:
                line = line.strip()
                if line.startswith("SUMMARY:"):
                    current_section = "summary"
                elif line.startswith("KEY POINTS:"):
                    current_section = "key_points"
                elif line.startswith("NEXT STEPS:"):
                    current_section = "next_steps"
                elif line and current_section == "summary":
                    summary += line + " "
                elif line.startswith("-") and current_section in ["key_points", "next_steps"]:
                    key_points.append(line[1:].strip())
            
            return {
                "summary": summary.strip() or result[:200],
                "key_points": key_points or ["Review case details", "Verify documents", "Assess risk"],
                "risk_heatmap": heatmap_data,
                "policy_clarifications": policy_clarifications
            }
        except Exception as e:
            return {
                "summary": f"Error generating summary: {str(e)}",
                "key_points": ["Review case manually"],
                "risk_heatmap": heatmap_data,
                "policy_clarifications": policy_clarifications
            }
    
    def assess_risk(self, case_data: Dict) -> Dict:
        """Generate AI-based risk assessment with consistency check"""
        
        prompt = f"""You are a KYC risk assessment expert. Analyze this customer profile and provide a risk rating.

Customer: {case_data.get("name", "Unknown")}
Type: {case_data.get("customer_type", "Unknown")}
Occupation: {case_data.get("occupation", "Unknown")}
PEP Status: {case_data.get("pep_status", "No")}
Account Balance: ${case_data.get("account_balance", 0)}
Monthly Transactions: {case_data.get("monthly_transactions", 0)}
Alerts: {", ".join(case_data.get("alerts_history", [])) or "None"}
Transaction Flags: {", ".join(case_data.get("transaction_flags", [])) or "None"}

Provide:
1. Suggested Risk Level (Low/Medium/High/Critical)
2. Risk Score (0-100)
3. Detailed reasoning
4. Key risk factors

Format:
RISK_LEVEL: [Low/Medium/High/Critical]
RISK_SCORE: [0-100]
REASONING: [Your detailed reasoning]
KEY_FACTORS:
- [Factor 1]
- [Factor 2]
- [Factor 3]
"""
        
        try:
            response = self.model.generate_content(prompt)
            result = response.text
            
            # Parse response
            lines = result.strip().split("\n")
            risk_level = "Medium"
            risk_score = 50
            reasoning = ""
            key_factors = []
            
            for line in lines:
                line = line.strip()
                if line.startswith("RISK_LEVEL:"):
                    risk_level = line.split(":", 1)[1].strip()
                elif line.startswith("RISK_SCORE:"):
                    try:
                        risk_score = int(line.split(":", 1)[1].strip())
                    except:
                        risk_score = 50
                elif line.startswith("REASONING:"):
                    reasoning = line.split(":", 1)[1].strip()
                elif line.startswith("-"):
                    key_factors.append(line[1:].strip())
            
            # Check consistency
            consistency_check = self.check_case_consistency(case_data, risk_level)
            
            return {
                "suggested_risk_level": risk_level,
                "risk_score": risk_score,
                "reasoning": reasoning or result[:200],
                "key_factors": key_factors or ["Review required"],
                "consistency_check": consistency_check
            }
        except Exception as e:
            return {
                "suggested_risk_level": "Medium",
                "risk_score": 50,
                "reasoning": f"Error assessing risk: {str(e)}",
                "key_factors": ["Manual review required"],
                "consistency_check": {"is_consistent": False, "issues": ["Error in assessment"], "warnings": [], "recommendation": "Manual review required"}
            }
    
    def generate_customer_email(self, case_data: Dict, missing_docs: List[str]) -> str:
        """Generate customer email (not letter) with document checklist"""
        
        # Detect all missing data
        missing_data = self.detect_missing_data(case_data)
        
        # Combine provided missing docs with detected ones
        all_missing = list(set(missing_docs + [item["item"] for item in missing_data["missing_items"]]))
        
        # Create checklist
        checklist = "\n".join([
            f"☐ {item['item']}\n   Why needed: {item['reason']}\n   Urgency: {item['urgency']}"
            for item in missing_data["missing_items"]
        ])
        
        prompt = f"""You are a banking KYC officer. Write a clear, simple, and friendly EMAIL (not a formal letter) to the customer requesting updated KYC documents.

Customer Name: {case_data.get("name", "Valued Customer")}
Customer Type: {case_data.get("customer_type", "Retail")}
Due Date: {case_data.get("due_date", "within 15 days")}

DOCUMENT CHECKLIST:
{checklist}

Write an email that:
1. Uses a friendly, conversational tone (it's an email, not a formal letter)
2. Starts with "Hi {case_data.get('name', 'there').split()[0]}," (first name only)
3. Briefly explains why we need updated documents
4. Includes the document checklist with reasons
5. Provides a clear deadline
6. Offers help if they have questions
7. Ends with "Best regards," or "Thanks," (casual email closing)
8. Keep it simple and easy to understand
9. Use short paragraphs and bullet points

Make it feel like a helpful email from a real person, not a corporate form letter.
"""
        
        try:
            response = self.model.generate_content(prompt)
            email = response.text.strip()
            
            # Ensure it's an email format
            if not email.startswith("Hi ") and not email.startswith("Hello "):
                email = f"Hi {case_data.get('name', 'there').split()[0]},\n\n" + email
            
            return email
        except Exception as e:
            return f"Error generating email: {str(e)}"

# Initialize global instance
kyc_agents = KYCAgents()
