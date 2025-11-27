# 🎯 QUICK START GUIDE

## ⚡ 3-Minute Setup

### Step 1: Setup Environment (1 minute)
```bash
cd d:\BOI\kyc-copilot\backend
copy .env.example .env
```

**Edit `.env` file and add your Gemini API key:**
```
GEMINI_API_KEY=your_actual_key_here
```

Get your key from: https://makersuite.google.com/app/apikey

---

### Step 2: Install Dependencies (1 minute)
```bash
cd d:\BOI\kyc-copilot
install.bat
```

This will install:
- Backend: FastAPI, LangChain, Gemini SDK
- Frontend: Next.js, React, Tailwind CSS

---

### Step 3: Start Application (30 seconds)
```bash
cd d:\BOI\kyc-copilot
start.bat
```

This will:
1. Start backend server on port 8000
2. Start frontend server on port 3000
3. Open browser automatically

---

## 🌐 Access Points

| Service | URL | Description |
|---------|-----|-------------|
| **Frontend** | http://localhost:3000 | Main application UI |
| **Backend** | http://localhost:8000 | API server |
| **API Docs** | http://localhost:8000/docs | Interactive API documentation |

---

## 🎮 First Steps in the Application

### 1. View Dashboard (Auto-loads on startup)
- See 60 cases loaded
- View statistics and charts
- Check risk distribution

### 2. Browse Cases
- Click "Cases" in sidebar
- Try filters (Risk Level, Customer Type)
- Search for specific cases

### 3. Review a Case
- Click any case card
- View customer profile
- See risk information

### 4. Test AI Features
- Click "Generate Summary" → Wait 3-5 seconds
- Click "Analyze Risk" → See AI assessment
- Click "Generate Letter" → Get customer communication

### 5. Complete a Case
- Add analyst notes
- Select final risk level
- Click "Approve Case"
- Check audit logs

---

## 🔧 Troubleshooting

### Backend won't start?
```bash
# Check if Python is installed
python --version

# Reinstall dependencies
cd backend
pip install -r requirements.txt
```

### Frontend won't start?
```bash
# Check if Node.js is installed
node --version

# Reinstall dependencies
cd frontend
npm install
```

### AI features not working?
- Check Gemini API key in `.env`
- Verify internet connection
- Check backend terminal for errors

### Port already in use?
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID)
taskkill /PID <PID> /F
```

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| `README.md` | Complete system overview |
| `SETUP.md` | Detailed setup instructions |
| `PROJECT_SUMMARY.md` | Delivery summary |
| `docs/API.md` | API documentation |
| `docs/WORKFLOW.md` | System workflow |

---

## ✅ Verification Checklist

After starting the application, verify:

- [ ] Backend responds at http://localhost:8000
- [ ] Frontend loads at http://localhost:3000
- [ ] Dashboard shows 60 cases
- [ ] Can navigate to Cases page
- [ ] Can click on a case to view details
- [ ] "Generate Summary" button works
- [ ] "Analyze Risk" button works
- [ ] "Generate Letter" button works
- [ ] Can add analyst notes
- [ ] Can approve/reject cases
- [ ] Audit logs page shows activities

---

## 🎯 What You Can Do

### As an Analyst:
1. **Review Cases**: Browse 60 synthetic KYC cases
2. **Get AI Help**: Generate summaries, risk assessments, letters
3. **Make Decisions**: Approve or reject cases
4. **Track Activity**: View audit logs

### As a Developer:
1. **Explore Code**: Clean, well-documented codebase
2. **Test APIs**: Use Swagger UI at /docs
3. **Customize**: Modify prompts, add features
4. **Learn**: Study AI integration patterns

---

## 🚀 Next Actions

### Immediate:
- [x] System is ready to use
- [ ] Add your Gemini API key
- [ ] Run install.bat
- [ ] Run start.bat
- [ ] Explore the application

### Future Enhancements:
- [ ] Add database (PostgreSQL)
- [ ] Add authentication
- [ ] Add file upload
- [ ] Add email integration
- [ ] Deploy to production

---

## 📞 Need Help?

1. **Check Documentation**: See README.md and SETUP.md
2. **View API Docs**: http://localhost:8000/docs
3. **Check Logs**: View terminal output
4. **Verify Setup**: Follow SETUP.md step by step

---

## 🎉 You're All Set!

The KYC Copilot is ready to use. Just:
1. Add your Gemini API key
2. Run install.bat
3. Run start.bat
4. Start reviewing cases!

**Happy KYC Processing!** 🚀
