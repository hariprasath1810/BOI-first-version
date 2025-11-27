# KYC Refresh & Remediation Copilot

## 🎯 Overview

A complete **AI-powered KYC case management system** built with:
- **Gemini 2.5 Flash** for all LLM operations
- **FastAPI** backend with direct Google AI SDK integration
- **Next.js** frontend with modern, clean UI
- **60 synthetic KYC cases** for demonstration

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (Next.js)                      │
│                    http://localhost:3000                     │
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │Dashboard │  │  Cases   │  │  Details │  │  Audit   │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└────────────────────────┬─────────────────────────────────────┘
                         │ REST API
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                         │
│                   http://localhost:8000                      │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              LangChain Agents                         │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐     │  │
│  │  │Summarizer  │  │Risk Rater  │  │Letter Gen  │     │  │
│  │  └────────────┘  └────────────┘  └────────────┘     │  │
│  └──────────────────────┬───────────────────────────────┘  │
│                         │                                   │
│                         ▼                                   │
│              ┌──────────────────────┐                       │
│              │  Gemini 2.5 Flash    │                       │
│              │  (Google AI)         │                       │
│              └──────────────────────┘                       │
└─────────────────────────────────────────────────────────────┘
                         │
                         ▼
              ┌──────────────────────┐
              │  Synthetic KYC Data  │
              │  (60 cases)          │
              └──────────────────────┘
```

---

## 📁 Project Structure

```
kyc-copilot/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── agents.py            # LangChain AI agents
│   ├── models.py            # Pydantic models
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment template
│
├── frontend/
│   ├── app/
│   │   ├── page.tsx         # Dashboard
│   │   ├── cases/
│   │   │   ├── page.tsx     # Cases list
│   │   │   └── [id]/
│   │   │       └── page.tsx # Case details
│   │   ├── audit/
│   │   │   └── page.tsx     # Audit logs
│   │   ├── layout.tsx       # Root layout
│   │   └── globals.css      # Global styles
│   ├── components/
│   │   ├── Sidebar.tsx      # Navigation
│   │   └── CaseCard.tsx     # Case card component
│   ├── lib/
│   │   └── api.ts           # API client
│   ├── package.json
│   └── tsconfig.json
│
├── data/
│   ├── generate_synthetic_data.py
│   ├── kyc_cases.json       # Generated data
│   └── kyc_cases.csv        # Generated data
│
└── docs/
    ├── README.md            # This file
    ├── SETUP.md             # Setup instructions
    └── API.md               # API documentation
```

---

## ✨ Features

### Backend Features
- ✅ **Case Management**: Load, retrieve, filter KYC cases
- ✅ **AI Summarization**: Generate case summaries using Gemini
- ✅ **Risk Assessment**: AI-powered risk rating with reasoning
- ✅ **Letter Generation**: Auto-generate customer communications
- ✅ **Audit Logging**: Track all system activities
- ✅ **RESTful API**: Clean, documented endpoints
- ✅ **CORS Enabled**: Ready for frontend integration

### Frontend Features
- ✅ **Dashboard**: Statistics and visualizations
- ✅ **Cases List**: Filterable, searchable case grid
- ✅ **Case Details**: Comprehensive case view with AI insights
- ✅ **AI Integration**: One-click AI summary, risk, and letter generation
- ✅ **Analyst Workflow**: Review, edit, approve/reject cases
- ✅ **Audit Logs**: Searchable activity history
- ✅ **Responsive Design**: Clean, modern UI with Tailwind CSS

### AI Capabilities (Gemini 2.5 Flash)
- 📝 **Case Summarization**: Extract key points and next steps
- 🎯 **Risk Rating**: Analyze customer profile and suggest risk level
- ✉️ **Customer Letters**: Generate professional communications
- 🔍 **Reasoning**: Provide explanations for all AI decisions

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- Gemini API Key

### 1. Generate Synthetic Data
```bash
cd data
pip install faker
python generate_synthetic_data.py
```

### 2. Setup Backend
```bash
cd backend
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# Run server
uvicorn main:app --reload --port 8000
```

Backend will be available at: http://localhost:8000
API docs: http://localhost:8000/docs

### 3. Setup Frontend
```bash
cd frontend
npm install

# Run dev server
npm run dev
```

Frontend will be available at: http://localhost:3000

---

## 🔑 Environment Variables

Create `backend/.env`:
```
GEMINI_API_KEY=your_gemini_api_key_here
PORT=8000
HOST=0.0.0.0
```

---

## 📊 Synthetic Data

The system includes **60 synthetic KYC cases** with:
- Customer profiles (Retail, SME, Corporate)
- Risk scores and levels
- Transaction flags
- Alerts history
- Missing documents
- PEP status
- Account information

---

## 🛠️ Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **LangChain**: LLM orchestration
- **Gemini 2.5 Flash**: Google's latest LLM
- **Pydantic**: Data validation
- **Uvicorn**: ASGI server

### Frontend
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first styling
- **Axios**: HTTP client

---

## 📡 API Endpoints

### Cases
- `POST /load_cases` - Load cases from JSON
- `GET /cases` - Get all cases (with filters)
- `GET /cases/{id}` - Get specific case

### AI Operations
- `POST /generate_summary` - Generate AI summary
- `POST /suggest_risk_rating` - Get AI risk assessment
- `POST /generate_customer_letter` - Generate customer letter

### Workflow
- `POST /complete_case` - Complete case with approval

### Monitoring
- `GET /stats` - Get dashboard statistics
- `GET /audit_logs` - Get audit logs

Full API documentation: http://localhost:8000/docs

---

## 🎨 UI Screenshots

### Dashboard
- Statistics cards (Total, Pending, Completed, High Priority)
- Risk level distribution chart
- Customer type distribution chart
- Quick actions

### Cases List
- Grid layout with case cards
- Filters (Risk, Type, Status, Search)
- Risk badges and priority indicators

### Case Details
- Customer profile
- Risk information with visual indicators
- Missing documents list
- AI-generated summary
- AI risk assessment
- AI customer letter
- Analyst review panel
- Approve/Reject actions

### Audit Logs
- Searchable table
- Action badges
- Timestamp tracking

---

## 🔄 Workflow

1. **Load Cases**: System loads synthetic KYC cases
2. **Review Dashboard**: Analyst views statistics
3. **Select Case**: Navigate to case details
4. **AI Analysis**:
   - Generate case summary
   - Get risk assessment
   - Create customer letter
5. **Analyst Review**:
   - Review AI suggestions
   - Add notes
   - Adjust risk level if needed
6. **Complete Case**: Approve or reject
7. **Audit Trail**: All actions logged

---

## 🧪 Testing

### Backend
```bash
# Test API
curl http://localhost:8000/
curl http://localhost:8000/stats

# Load cases
curl -X POST http://localhost:8000/load_cases

# Get cases
curl http://localhost:8000/cases
```

### Frontend
1. Open http://localhost:3000
2. View dashboard statistics
3. Navigate to Cases
4. Click on a case
5. Test AI features
6. Complete a case
7. Check audit logs

---

## 📈 Future Enhancements

- [ ] Document upload and OCR
- [ ] Real-time collaboration
- [ ] Advanced analytics dashboard
- [ ] Email integration
- [ ] Batch processing
- [ ] Export reports (PDF/Excel)
- [ ] Role-based access control
- [ ] Multi-language support

---

## 🤝 Contributing

This is a demonstration project. For production use:
1. Add authentication
2. Use proper database (PostgreSQL)
3. Add file storage (S3)
4. Implement caching (Redis)
5. Add monitoring (Prometheus)
6. Set up CI/CD

---

## 📄 License

MIT License - Feel free to use for learning and demonstration

---

## 🆘 Support

For issues or questions:
1. Check API documentation: http://localhost:8000/docs
2. Review logs in terminal
3. Verify environment variables
4. Ensure Gemini API key is valid

---

**Built with ❤️ using Gemini 2.5 Flash**
