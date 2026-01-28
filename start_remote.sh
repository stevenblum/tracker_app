#!/bin/bash
set -e

TRACKER_APP_DIR="/Users/sblum/Projects/tracker_app"
export PATH=$PATH:~/.local/bin

echo "════════════════════════════════════════════════════════════════"
echo "  Tracker App - Remote Testing Setup"
echo "════════════════════════════════════════════════════════════════"

# Kill any existing processes on ports 5000, 8081, 8082, 4040
echo "🧹 Cleaning up old processes..."
lsof -ti :5000 | xargs kill -9 2>/dev/null || true
lsof -ti :8081 | xargs kill -9 2>/dev/null || true
lsof -ti :8082 | xargs kill -9 2>/dev/null || true
lsof -ti :4040 | xargs kill -9 2>/dev/null || true
sleep 1

echo "🚀 Starting Services..."

# Start Flask
echo "1️⃣  Starting Flask backend..."
cd "$TRACKER_APP_DIR/server"
source venv/bin/activate
FLASK_APP=app.py python3 -m flask run > /tmp/flask.log 2>&1 &
FLASK_PID=$!
echo "   ✓ Flask running (PID: $FLASK_PID)"
sleep 2

# Start ngrok
echo "2️⃣  Starting ngrok tunnel..."
ngrok http 5000 > /tmp/ngrok.log 2>&1 &
NGROK_PID=$!
echo "   ✓ ngrok running (PID: $NGROK_PID)"
sleep 3

# Get ngrok URL
NGROK_URL=$(curl -s http://127.0.0.1:4040/api/tunnels 2>/dev/null | python3 -c "import sys, json; print(json.load(sys.stdin)['tunnels'][0]['public_url'])" 2>/dev/null || echo "https://unknown.ngrok.io")

echo ""
echo "════════════════════════════════════════════════════════════════"
echo "✓ All services running!"
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "🌐 Ngrok Public URL (for your mobile app):"
echo "   $NGROK_URL"
echo ""
echo "Next steps:"
echo "1. Update mobile/src/config/env.ts with:"
echo "   export const API_BASE_URL = '$NGROK_URL';"
echo ""
echo "2. Start Expo:"
echo "   cd mobile && npx expo start --tunnel"
echo ""
echo "3. Scan QR code with Expo Go on your phone"
echo ""
echo "🛑 To stop all services:"
echo "   kill $FLASK_PID $NGROK_PID"
echo ""

# Keep script running
wait
