#!/bin/bash

# HRMS Quick Start - One Command Setup & Run
# Usage: bash quick_start.sh

cd "$(dirname "$0")"

echo "🚀 HRMS Application - Quick Start"
echo ""

# Backend Setup
echo "Setting up backend..."
cd backend
python3 -m venv venv 2>/dev/null || true
source venv/bin/activate
pip install -q -r requirements.txt 2>/dev/null || pip install -r requirements.txt
[ ! -f .env ] && cp .env.example .env

# Frontend Setup  
cd ../frontend
[ ! -d node_modules ] && npm install -q --legacy-peer-deps
[ ! -f .env ] && cp .env.example .env

cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "🎯 To run the application, open TWO terminals:"
echo ""
echo "Terminal 1 (Backend):"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  python run.py"
echo ""
echo "Terminal 2 (Frontend):"
echo "  cd frontend"
echo "  npm start"
echo ""
echo "Then open: http://localhost:3000"
echo ""
