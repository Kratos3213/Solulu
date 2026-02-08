@echo off
REM Solulu Chatbot - Quick Start Script for Windows
REM This script sets up and runs the Solulu chatbot

echo.
echo ========================================
echo   Solulu - Emotional Support Chatbot
echo   Quick Start Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/3] Checking Python installation...
python --version
echo.

echo [2/3] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo [3/3] Starting Solulu Backend Server...
echo.
echo ========================================
echo   Server Starting...
echo   Open http://localhost:5000/api/health to test
echo   Open index.html in browser to chat
echo   Open analytics.html to view insights
echo ========================================
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
