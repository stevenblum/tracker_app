#!/bin/bash
# Start all development services

set -e

PROJECT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "════════════════════════════════════════════════════════════════"
echo "  Tracker App - Development Startup"
echo "════════════════════════════════════════════════════════════════"
echo ""

# Kill any existing processes on our ports
echo "📋 Cleaning up old processes..."
lsof -i :5000 2>/dev/null | grep -v COMMAND | awk '{print $2}' | xargs kill -9 2>/dev/null || true
sleep 1

echo ""
echo "🚀 Starting Services..."
echo ""

# Start Flask backend
echo "1️⃣  Starting Flask backend (http://127.0.0.1:5000)..."
cd "$PROJECT_DIR/server"
source venv/bin/activate
FLASK_APP=app.py python3 -m flask run &
FLASK_PID=$!
sleep 2

# Check Flask is running
if ! kill -0 $FLASK_PID 2>/dev/null; then
    echo "❌ Flask failed to start"
    exit 1
fi
echo "   ✓ Flask running (PID: $FLASK_PID)"

# Start Expo
echo ""
echo "2️⃣  Starting Expo mobile (http://localhost:8082)..."
cd "$PROJECT_DIR/mobile"
npm start &
EXPO_PID=$!
sleep 3
echo "   ✓ Expo running (PID: $EXPO_PID)"

echo ""
echo "════════════════════════════════════════════════════════════════"
echo "✓ All services running!"
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "📱 Mobile App:"
echo "   Press 'i' for iOS simulator or 'a' for Android"
echo ""
echo "🔗 Backend API:"
echo "   Health: curl http://127.0.0.1:5000/health"
echo "   Test:   python3 test_api.py"
echo ""
echo "📚 Documentation:"
echo "   Quick start: cat DEVELOPMENT.md"
echo "   Commands:   cat plan/commands.md"
echo ""
echo "🛑 To stop:"
echo "   Press Ctrl+C here, or kill manually:"
echo "   kill $FLASK_PID $EXPO_PID"
echo ""
echo "════════════════════════════════════════════════════════════════"

# Keep script running
wait
