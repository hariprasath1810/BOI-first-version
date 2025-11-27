# 🔧 Git Setup Guide

## ✅ Files Created

1. **`.gitignore`** - Comprehensive ignore rules for the entire project
2. **`.env.example`** - Example environment variables file

---

## 📋 What's Ignored

### **🔒 Sensitive Files (NEVER committed)**
- `.env` files (all variants)
- API keys and secrets
- Credentials

### **🐍 Python/Backend**
- `__pycache__/` - Python cache
- `*.pyc` - Compiled Python files
- `venv/`, `env/` - Virtual environments
- `.pytest_cache/` - Test cache
- `*.log` - Log files

### **⚛️ Node.js/Next.js/Frontend**
- `node_modules/` - Dependencies
- `.next/` - Next.js build
- `out/` - Production build
- `*.log` - Log files
- `.vercel/` - Vercel deployment

### **💻 IDE Files**
- `.vscode/` - VS Code settings
- `.idea/` - IntelliJ/PyCharm
- `*.sublime-*` - Sublime Text

### **🖥️ OS Files**
- `.DS_Store` - macOS
- `Thumbs.db` - Windows
- `*~` - Linux backup files

---

## 🚀 Initial Git Setup

### **1. Initialize Git Repository**
```bash
cd d:\BOI\kyc-copilot
git init
```

### **2. Add All Files**
```bash
git add .
```

### **3. Check What Will Be Committed**
```bash
git status
```

**You should NOT see:**
- ❌ `.env` files
- ❌ `node_modules/`
- ❌ `__pycache__/`
- ❌ `.next/`
- ❌ `venv/` or `env/`

**You SHOULD see:**
- ✅ `.gitignore`
- ✅ `.env.example`
- ✅ All source code files
- ✅ Documentation files
- ✅ Configuration files

### **4. Make Initial Commit**
```bash
git commit -m "Initial commit: KYC Copilot with enhanced features"
```

---

## 🌐 Connect to Remote Repository

### **Option 1: GitHub**
```bash
# Create a new repository on GitHub first, then:
git remote add origin https://github.com/yourusername/kyc-copilot.git
git branch -M main
git push -u origin main
```

### **Option 2: GitLab**
```bash
# Create a new repository on GitLab first, then:
git remote add origin https://gitlab.com/yourusername/kyc-copilot.git
git branch -M main
git push -u origin main
```

### **Option 3: Azure DevOps**
```bash
# Create a new repository on Azure DevOps first, then:
git remote add origin https://dev.azure.com/yourorg/kyc-copilot/_git/kyc-copilot
git branch -M main
git push -u origin main
```

---

## 🔐 Environment Variables Setup

### **For New Team Members:**

1. **Copy the example file:**
   ```bash
   cp .env.example backend/.env
   ```

2. **Edit `backend/.env` and add your Gemini API key:**
   ```
   GEMINI_API_KEY=your_actual_api_key_here
   ```

3. **NEVER commit the `.env` file!**
   - It's already in `.gitignore`
   - Only commit `.env.example`

---

## 📝 Commit Message Guidelines

### **Format:**
```
<type>: <subject>

<body>

<footer>
```

### **Types:**
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting)
- `refactor:` - Code refactoring
- `test:` - Adding tests
- `chore:` - Maintenance tasks

### **Examples:**
```bash
git commit -m "feat: add risk heatmap visualization"
git commit -m "fix: resolve consistency check validation error"
git commit -m "docs: update API documentation with new endpoints"
```

---

## 🔄 Common Git Commands

### **Check Status:**
```bash
git status
```

### **Add Files:**
```bash
git add .                    # Add all files
git add backend/agents.py    # Add specific file
```

### **Commit Changes:**
```bash
git commit -m "Your message here"
```

### **Push to Remote:**
```bash
git push origin main
```

### **Pull Latest Changes:**
```bash
git pull origin main
```

### **Create New Branch:**
```bash
git checkout -b feature/new-feature
```

### **Switch Branch:**
```bash
git checkout main
```

### **Merge Branch:**
```bash
git checkout main
git merge feature/new-feature
```

---

## ⚠️ Important Notes

### **NEVER Commit:**
- ❌ `.env` files with real API keys
- ❌ `node_modules/` directory
- ❌ `__pycache__/` directory
- ❌ `.next/` build directory
- ❌ Virtual environment folders
- ❌ Log files
- ❌ Database files with real data

### **ALWAYS Commit:**
- ✅ Source code files
- ✅ `.env.example` (without real keys)
- ✅ Documentation
- ✅ Configuration files
- ✅ `.gitignore`
- ✅ `requirements.txt` and `package.json`

---

## 🔍 Verify .gitignore is Working

### **Test if sensitive files are ignored:**
```bash
# This should show "ignored" for .env files
git check-ignore -v backend/.env
git check-ignore -v node_modules/
git check-ignore -v __pycache__/
```

### **If a file is being tracked that should be ignored:**
```bash
# Remove from git tracking (but keep local file)
git rm --cached backend/.env
git commit -m "chore: remove .env from tracking"
```

---

## 📦 .gitignore Sections

The `.gitignore` file includes:

1. **Sensitive Files** - API keys, credentials, .env files
2. **Python/Backend** - Cache, virtual environments, compiled files
3. **Node.js/Frontend** - node_modules, .next, build files
4. **IDEs** - VS Code, IntelliJ, PyCharm, Sublime
5. **OS Files** - macOS, Windows, Linux system files
6. **Project Specific** - Logs, temp files, data files
7. **Documentation** - Build artifacts
8. **Testing** - Coverage reports, cache

---

## ✅ Checklist Before First Commit

- [ ] `.gitignore` file created
- [ ] `.env.example` file created
- [ ] Real `.env` file is NOT in git (check with `git status`)
- [ ] `node_modules/` is NOT in git
- [ ] `__pycache__/` is NOT in git
- [ ] `.next/` is NOT in git
- [ ] All source code files are included
- [ ] Documentation is included
- [ ] README.md is up to date

---

## 🎯 Quick Start

```bash
# 1. Initialize repository
git init

# 2. Add all files
git add .

# 3. Check what will be committed
git status

# 4. Make initial commit
git commit -m "Initial commit: KYC Copilot with enhanced features"

# 5. Add remote (replace with your URL)
git remote add origin https://github.com/yourusername/kyc-copilot.git

# 6. Push to remote
git push -u origin main
```

---

**Your project is now ready for version control!** 🎉

All sensitive files are protected, and your code is ready to be shared safely.
