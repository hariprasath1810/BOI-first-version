@echo off
echo ========================================
echo KYC Copilot - Quick Start
echo ========================================
echo.

echo [1/3] Starting Backend Server...
echo.
cd backend
start cmd /k "echo Backend Server && uvicorn main:app --reload --port 8000"
timeout /t 5 /nobreak > nul

echo [2/3] Starting Frontend Server...
echo.
cd ..\frontend
start cmd /k "echo Frontend Server && npm run dev"
timeout /t 3 /nobreak > nul

echo [3/3] Opening Browser...
echo.
timeout /t 10 /nobreak > nul
start http://localhost:3000

echo.
echo ========================================
echo ✅ KYC Copilot is starting!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Press any key to exit this window...
pause > nul
