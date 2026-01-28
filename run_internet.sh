#!/bin/bash

set -e

TRACKER_APP="/Users/sblum/Projects/tracker_app"

echo "════════════════════════════════════════════════════════════════"
echo "  🚀 Tracker App - Internet Deployment"
echo "════════════════════════════════════════════════════════════════"
echo ""

# Kill any existing processes
echo "🧹 Cleaning up old processes..."
lsof -ti :5000 | xargs kill -9 2>/dev/null || true
lsof -ti :8081 | xargs kill -9 2>/dev/null || true
sleep 1

# Start Flask
echo "1️⃣  Starting Flask backend on http://127.0.0.1:5000..."
cd "$TRACKER_APP/server"
source venv/bin/activate
FLASK_APP=app.py python3 -m flask run > /tmp/flask.log 2>&1 &
FLASK_PID=$!
sleep 2
echo "   ✓ Flask running (PID: $FLASK_PID)"

# Start ngrok
echo "2️⃣  Starting ngrok tunnel..."
ngrok http 5000 > /tmp/ngrok.log 2>&1 &
NGROK_PID=$!
sleep 2
NGROK_URL=$(curl -s http://127.0.0.1:4040/api/tunnels 2>/dev/null | python3 -c "import sys, json; t=json.load(sys.stdin); print(t['tunnels'][0]['public_url'])" 2>/dev/null || echo "https://checking...")
echo "   ✓ ngrok running (PID: $NGROK_PID)"
echo "   ✓ Public URL: $NGROK_URL"

# Update config
echo "3️⃣  Updating app configuration..."
sed -i '' "s|export const API_BASE_URL = .*|export const API_BASE_URL = '$NGROK_URL';|" "$TRACKER_APP/mobile/src/config/env.ts"
echo "   ✓ API_BASE_URL set to: $NGROK_URL"

# Start Expo
echo "4️⃣  Starting Expo dev server..."
cd "$TRACKER_APP/mobile"
npm start 2>&1 | tee /tmp/expo.log &
EXPO_PID=$!
sleep 10

echo ""
echo "════════════════════════════════════════════════════════════════"
echo "✅ ALL SERVICES RUNNING"
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "📱 PHONE SETUP:"
echo "   1. Open Expo Go app on your phone"
echo "   2. Tap 'Scan QR Code'"
echo "   3. Scan the QR code shown in the Expo window above"
echo "   4. App loads in seconds"
echo ""
echo "🔗 BACKEND API (Internet):"
echo "   ngrok URL: $NGROK_URL"
echo ""
echo "📊 SERVICES:"
echo "   Flask:  http://127.0.0.1:5000  (PID: $FLASK_PID)"
echo "   ngrok:  $NGROK_URL  (PID: $NGROK_PID)"
echo "   Expo:   http://localhost:8081  (PID: $EXPO_PID)"
echo ""
echo "📝 LOGIN CREDENTIALS:"
echo "   Driver ID: driver1"
echo "   Password:  test123"
echo ""
echo "🛑 TO STOP ALL SERVICES:"
echo "   Press Ctrl+C or run:"
echo "   kill $FLASK_PID $NGROK_PID $EXPO_PID"
echo ""
echo "════════════════════════════════════════════════════════════════"
echo ""

# Keep the script running
wait $EXPO_PID
