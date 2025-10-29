#!/bin/bash

# ScholarBuddy Pro - One-Click Run Script
# This script starts both backend and frontend

echo "🎓 Starting ScholarBuddy Pro..."
echo ""

# Check if backend/.env exists
if [ ! -f "backend/.env" ]; then
    echo "❌ Error: backend/.env not found"
    echo "Please create backend/.env with your NVIDIA_API_KEY"
    echo "Example: NVIDIA_API_KEY=nvapi-your-key-here"
    exit 1
fi

# Check if backend/credentials.json exists
if [ ! -f "backend/credentials.json" ]; then
    echo "⚠️  Warning: backend/credentials.json not found"
    echo "Google Calendar integration will not work"
    echo "See SETUP.md for instructions on getting credentials.json"
    echo ""
fi

# Start backend in background
echo "Starting backend..."
cd backend
source venv/bin/activate 2>/dev/null || python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt -q
python main.py &
BACKEND_PID=$!
cd ..

echo "✅ Backend started (PID: $BACKEND_PID)"
echo ""

# Wait for backend to be ready
echo "Waiting for backend to be ready..."
sleep 3

# Start frontend in background
echo "Starting frontend..."
cd frontend
npm install --silent 2>/dev/null
npm start &
FRONTEND_PID=$!
cd ..

echo "✅ Frontend started (PID: $FRONTEND_PID)"
echo ""
echo "🚀 ScholarBuddy Pro is running!"
echo ""
echo "Backend:  http://localhost:8000"
echo "Frontend: http://localhost:3000 (will open automatically)"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Wait for Ctrl+C
trap "echo ''; echo 'Stopping servers...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT

# Keep script running
wait

