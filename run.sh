#!/bin/bash
# Solulu Chatbot - Quick Start Script for Linux/Mac

echo ""
echo "========================================"
echo "  Solulu - Emotional Support Chatbot"
echo "  Quick Start Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3 from https://www.python.org/"
    exit 1
fi

echo "[1/3] Checking Python installation..."
python3 --version
echo ""

echo "[2/3] Installing dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "Dependencies installed successfully!"
echo ""

echo "[3/3] Starting Solulu Backend Server..."
echo ""
echo "========================================"
echo "  Server Starting..."
echo "  Open http://localhost:5000/api/health to test"
echo "  Open index.html in browser to chat"
echo "  Open analytics.html to view insights"
echo "========================================"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 app.py
