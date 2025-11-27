@echo off
echo ========================================
echo Installing KYC Copilot Dependencies
echo ========================================
echo.

echo [1/2] Installing Backend Dependencies...
echo.
cd backend
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Backend installation failed!
    pause
    exit /b 1
)

echo.
echo [2/2] Installing Frontend Dependencies...
echo.
cd ..\frontend
call npm install
if errorlevel 1 (
    echo ERROR: Frontend installation failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo ✅ Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Create backend\.env file with your GEMINI_API_KEY
echo 2. Run start.bat to launch the application
echo.
pause
