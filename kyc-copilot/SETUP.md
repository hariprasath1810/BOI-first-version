# Setup Guide - KYC Refresh & Remediation Copilot

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.9 or higher** installed
- **Node.js 18 or higher** installed
- **npm** or **yarn** package manager
- **Gemini API Key** from Google AI Studio
- **Git** (optional, for version control)

---

## 🔑 Get Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key (keep it secure!)

---

## 📦 Installation Steps

### Step 1: Generate Synthetic Data

```bash
# Navigate to data directory
cd d:\BOI\kyc-copilot\data

# Install required Python package
pip install faker

# Generate 60 synthetic KYC cases
python generate_synthetic_data.py
```

**Expected Output:**
```
Generating synthetic KYC cases...
✅ Generated 60 cases in kyc_cases.json
✅ Generated 60 cases in kyc_cases.csv

📊 Summary:
Total cases: 60
Retail: 28
SME: 18
Corporate: 14
PEP cases: 9
Low risk: 15
Medium risk: 22
High risk: 18
Critical risk: 5
```

---

### Step 2: Setup Backend

```bash
# Navigate to backend directory
cd d:\BOI\kyc-copilot\backend

# Install Python dependencies
pip install -r requirements.txt
```

**Create Environment File:**

```bash
# Copy example env file
copy .env.example .env
```

**Edit `.env` file** and add your Gemini API key:
```
GEMINI_API_KEY=your_actual_gemini_api_key_here
PORT=8000
HOST=0.0.0.0
```

**Start Backend Server:**

```bash
# Run with uvicorn
uvicorn main:app --reload --port 8000
```

**Verify Backend:**
- Open browser: http://localhost:8000
- API Docs: http://localhost:8000/docs
- You should see: `{"message": "KYC Refresh & Remediation Copilot API", ...}`

---

### Step 3: Setup Frontend

```bash
# Navigate to frontend directory
cd d:\BOI\kyc-copilot\frontend

# Install Node.js dependencies
npm install
```

**Start Frontend Server:**

```bash
# Run development server
npm run dev
```

**Verify Frontend:**
- Open browser: http://localhost:3000
- You should see the KYC Copilot dashboard

---

## 🧪 Test the System

### 1. Load Cases

**Option A: Using Browser**
1. Keep backend running
2. The frontend will automatically load cases on first visit

**Option B: Using API**
```bash
curl -X POST http://localhost:8000/load_cases
```

### 2. View Dashboard
1. Navigate to http://localhost:3000
2. You should see statistics for 60 cases
3. Check the charts and numbers

### 3. Browse Cases
1. Click "Cases" in sidebar
2. Try filters (Risk Level, Customer Type, Status)
3. Use search to find specific cases

### 4. Test AI Features
1. Click on any case to view details
2. Click "Generate Summary" - wait for AI response
3. Click "Analyze Risk" - see AI risk assessment
4. Click "Generate Letter" - get customer communication
5. Add analyst notes
6. Click "Approve Case" or "Reject Case"

### 5. Check Audit Logs
1. Click "Audit Logs" in sidebar
2. See all system activities
3. Use search to filter logs

---

## 🐛 Troubleshooting

### Backend Issues

**Problem: `ModuleNotFoundError`**
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt
```

**Problem: `GEMINI_API_KEY not found`**
```bash
# Solution: Check .env file exists and has correct key
cat .env  # or type .env on Windows
```

**Problem: Port 8000 already in use**
```bash
# Solution: Use different port
uvicorn main:app --reload --port 8001

# Update frontend API URL in lib/api.ts
```

**Problem: Cases file not found**
```bash
# Solution: Generate data first
cd ../data
python generate_synthetic_data.py
```

### Frontend Issues

**Problem: `npm install` fails**
```bash
# Solution: Clear cache and retry
npm cache clean --force
npm install
```

**Problem: Cannot connect to backend**
```bash
# Solution: Verify backend is running
# Check http://localhost:8000 in browser
# Update API URL in frontend/lib/api.ts if needed
```

**Problem: Page not loading**
```bash
# Solution: Clear Next.js cache
rm -rf .next  # or rmdir /s .next on Windows
npm run dev
```

### AI Generation Issues

**Problem: AI features not working**
- Check Gemini API key is valid
- Check API key has credits/quota
- Check internet connection
- View backend logs for errors

**Problem: Slow AI responses**
- Gemini 2.5 Flash is fast, but depends on network
- Check your internet speed
- Try again if timeout occurs

---

## 🔧 Configuration

### Backend Configuration

**File: `backend/.env`**
```env
GEMINI_API_KEY=your_key_here
PORT=8000
HOST=0.0.0.0
```

**File: `backend/agents.py`**
```python
# Change model if needed
self.llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-exp",  # or other Gemini model
    temperature=0.3,  # Adjust creativity (0-1)
    max_output_tokens=2048  # Adjust response length
)
```

### Frontend Configuration

**File: `frontend/lib/api.ts`**
```typescript
// Change API URL if needed
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
```

**File: `frontend/tailwind.config.js`**
```javascript
// Customize colors
colors: {
  primary: {
    500: '#0ea5e9',  // Change primary color
    // ...
  }
}
```

---

## 📊 Data Management

### Regenerate Synthetic Data

```bash
cd data
python generate_synthetic_data.py
```

### Modify Data Generation

Edit `data/generate_synthetic_data.py`:
```python
# Change number of cases
NUM_CASES = 100  # Default: 60

# Add more occupations
OCCUPATIONS = [
    "Your occupation here",
    # ...
]
```

### Import Custom Data

Replace `data/kyc_cases.json` with your own data matching the schema:
```json
[
  {
    "customer_id": "CUS123456",
    "name": "John Doe",
    "age": 35,
    // ... (see models.py for full schema)
  }
]
```

---

## 🚀 Production Deployment

### Backend Deployment

```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend Deployment

```bash
# Build for production
npm run build

# Start production server
npm start
```

### Environment Variables for Production

```env
# Backend
GEMINI_API_KEY=your_production_key
PORT=8000
HOST=0.0.0.0
DATABASE_URL=postgresql://...  # If using database

# Frontend
NEXT_PUBLIC_API_URL=https://your-api-domain.com
```

---

## 📝 Development Tips

### Backend Development

```bash
# Run with auto-reload
uvicorn main:app --reload

# View logs
# Logs appear in terminal where uvicorn is running

# Test endpoints
# Use http://localhost:8000/docs for interactive API testing
```

### Frontend Development

```bash
# Run dev server
npm run dev

# Type checking
npx tsc --noEmit

# Format code (if using prettier)
npx prettier --write .
```

---

## 🔄 Update Instructions

### Update Backend Dependencies

```bash
cd backend
pip install --upgrade -r requirements.txt
```

### Update Frontend Dependencies

```bash
cd frontend
npm update
```

### Update Gemini Model

Edit `backend/agents.py`:
```python
self.llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-exp",  # Update model name
    # ...
)
```

---

## ✅ Verification Checklist

- [ ] Python 3.9+ installed
- [ ] Node.js 18+ installed
- [ ] Gemini API key obtained
- [ ] Synthetic data generated (60 cases)
- [ ] Backend dependencies installed
- [ ] Backend .env file created with API key
- [ ] Backend running on port 8000
- [ ] Frontend dependencies installed
- [ ] Frontend running on port 3000
- [ ] Can view dashboard
- [ ] Can browse cases
- [ ] AI features working (summary, risk, letter)
- [ ] Can approve/reject cases
- [ ] Audit logs visible

---

## 🆘 Getting Help

### Check Logs

**Backend Logs:**
- View terminal where `uvicorn` is running
- Look for error messages

**Frontend Logs:**
- Open browser DevTools (F12)
- Check Console tab for errors
- Check Network tab for API calls

### Common Commands

```bash
# Check Python version
python --version

# Check Node version
node --version

# Check if port is in use
netstat -ano | findstr :8000  # Windows
lsof -i :8000  # Mac/Linux

# Kill process on port
# Windows: taskkill /PID <PID> /F
# Mac/Linux: kill -9 <PID>
```

---

## 🎉 Success!

If everything is working:
- ✅ Backend API responding at http://localhost:8000
- ✅ Frontend UI at http://localhost:3000
- ✅ 60 cases loaded
- ✅ AI features generating responses
- ✅ Cases can be approved/rejected
- ✅ Audit logs tracking activities

**You're ready to explore the KYC Copilot!** 🚀
