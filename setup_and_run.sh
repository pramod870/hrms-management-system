#!/bin/bash

# HRMS Application - Automated Setup and Run Script
# This script sets up and runs both backend and frontend

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║${NC}          HRMS Application - Setup & Run Script            ${BLUE}║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Check if already in HRMS directory
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo -e "${RED}❌ Error: backend/ and frontend/ directories not found${NC}"
    echo "Please run this script from the HRMS root directory"
    exit 1
fi

# Function to setup backend
setup_backend() {
    echo -e "\n${YELLOW}⚙️  Setting up Backend...${NC}"
    cd backend
    
    # Check if venv exists
    if [ ! -d "venv" ]; then
        echo "Creating Python virtual environment..."
        python3 -m venv venv
    fi
    
    # Activate venv
    source venv/bin/activate
    
    # Install requirements
    echo "Installing Python dependencies..."
    pip install -q -r requirements.txt
    
    # Copy .env if doesn't exist
    if [ ! -f ".env" ]; then
        echo "Creating .env file..."
        cp .env.example .env
        echo -e "${GREEN}✅ .env created (configure with your settings)${NC}"
    fi
    
    cd ..
    echo -e "${GREEN}✅ Backend setup complete${NC}"
}

# Function to setup frontend
setup_frontend() {
    echo -e "\n${YELLOW}⚙️  Setting up Frontend...${NC}"
    cd frontend
    
    # Install npm dependencies
    if [ ! -d "node_modules" ]; then
        echo "Installing Node.js dependencies..."
        npm install -q --legacy-peer-deps
    fi
    
    # Copy .env if doesn't exist
    if [ ! -f ".env" ]; then
        echo "Creating .env file..."
        cp .env.example .env
        echo -e "${GREEN}✅ .env created${NC}"
    fi
    
    cd ..
    echo -e "${GREEN}✅ Frontend setup complete${NC}"
}

# Function to run backend
run_backend() {
    echo -e "\n${YELLOW}🚀 Starting Backend Server...${NC}"
    cd backend
    source venv/bin/activate
    echo -e "${GREEN}Backend running on http://localhost:5000${NC}"
    echo "Press Ctrl+C to stop"
    python run.py
}

# Function to run frontend
run_frontend() {
    echo -e "\n${YELLOW}🚀 Starting Frontend Server...${NC}"
    cd frontend
    echo -e "${GREEN}Frontend will run on http://localhost:3000${NC}"
    echo "Press Ctrl+C to stop"
    npm start
}

# Main menu
show_menu() {
    echo -e "\n${BLUE}What would you like to do?${NC}\n"
    echo "1) Complete Setup (backend + frontend)"
    echo "2) Setup Backend Only"
    echo "3) Setup Frontend Only"
    echo "4) Run Backend Only"
    echo "5) Run Frontend Only"
    echo "6) Setup All and Run Backend"
    echo "7) Setup All and Run Frontend"
    echo "8) Setup All and Show Instructions"
    echo "9) Exit"
    echo ""
}

# Parse arguments or show menu
if [ $# -eq 0 ]; then
    show_menu
    read -p "Enter your choice (1-9): " choice
else
    choice=$1
fi

case $choice in
    1)
        echo -e "\n${BLUE}Starting complete setup...${NC}"
        setup_backend
        setup_frontend
        echo -e "\n${GREEN}✅ Setup Complete!${NC}"
        echo -e "\n${YELLOW}Next Steps:${NC}"
        echo "1. Open two terminals"
        echo "2. In Terminal 1: cd backend && source venv/bin/activate && python run.py"
        echo "3. In Terminal 2: cd frontend && npm start"
        echo "4. Open browser: http://localhost:3000"
        ;;
    2)
        setup_backend
        ;;
    3)
        setup_frontend
        ;;
    4)
        if [ ! -d "backend/venv" ]; then
            echo -e "${RED}❌ Backend not set up. Run option 1 first${NC}"
            exit 1
        fi
        run_backend
        ;;
    5)
        if [ ! -d "frontend/node_modules" ]; then
            echo -e "${RED}❌ Frontend not set up. Run option 1 first${NC}"
            exit 1
        fi
        run_frontend
        ;;
    6)
        setup_backend
        setup_frontend
        run_backend
        ;;
    7)
        setup_backend
        setup_frontend
        run_frontend
        ;;
    8)
        setup_backend
        setup_frontend
        echo -e "\n${GREEN}✅ All Setup Complete!${NC}"
        echo -e "\n${BLUE}To run the application:${NC}\n"
        echo -e "${YELLOW}Terminal 1 (Backend):${NC}"
        echo "$ cd backend"
        echo "$ source venv/bin/activate"
        echo "$ python run.py"
        echo ""
        echo -e "${YELLOW}Terminal 2 (Frontend):${NC}"
        echo "$ cd frontend"
        echo "$ npm start"
        echo ""
        echo -e "${YELLOW}Then open your browser:${NC}"
        echo "http://localhost:3000"
        ;;
    9)
        echo "Exiting..."
        exit 0
        ;;
    *)
        echo -e "${RED}Invalid choice. Please run again and select 1-9${NC}"
        exit 1
        ;;
esac

echo ""
