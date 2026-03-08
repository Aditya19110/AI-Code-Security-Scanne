#!/bin/bash

# CodeGuard AI - Quick Start Script
# This script sets up and runs the CodeGuard AI system

echo "🚀 CodeGuard AI - Quick Start"
echo "=============================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.9 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18 or higher."
    exit 1
fi

echo "✓ Node.js found: $(node --version)"
echo ""

# Backend Setup
echo "📦 Setting up Backend..."
echo "------------------------"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install backend dependencies
echo "Installing Python dependencies..."
cd backend
pip install -q --upgrade pip
pip install -q -r requirements.txt

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit backend/.env and add your API keys!"
fi

# Initialize database
echo "Initializing database..."
python -c "from database.models import init_db; init_db()" 2>/dev/null || echo "Database already initialized"

cd ..
echo "✓ Backend setup complete"
echo ""

# Frontend Setup
echo "🎨 Setting up Frontend..."
echo "------------------------"

cd frontend

# Install frontend dependencies if node_modules doesn't exist
if [ ! -d "node_modules" ]; then
    echo "Installing npm dependencies..."
    npm install
else
    echo "Dependencies already installed"
fi

cd ..
echo "✓ Frontend setup complete"
echo ""

# Start servers
echo "🚀 Starting CodeGuard AI..."
echo "=============================="
echo ""

# Start backend in background
echo "Starting backend server (http://localhost:8000)..."
cd backend
python main.py &
BACKEND_PID=$!
cd ..

# Wait for backend to start
sleep 3

# Start frontend
echo "Starting frontend (http://localhost:3000)..."
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "✓ CodeGuard AI is running!"
echo "=============================="
echo ""
echo "Frontend: http://localhost:3000"
echo "Backend API: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all servers"
echo ""

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo '\n\n👋 Shutting down CodeGuard AI...'; exit" INT

wait
