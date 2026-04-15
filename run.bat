@echo off
REM AI Debate Bot - Run Script for Windows
REM This script sets up the environment and runs the Flask application

echo.
echo 🤖 AI Debate Bot - Starting Application
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔌 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
python -c "import flask" >nul 2>&1
if %errorlevel% neq 0 (
    echo 📥 Installing dependencies...
    pip install -r requirements.txt
)

REM Run the application
echo.
echo ✅ Starting Flask application...
echo 📍 Access the app at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
