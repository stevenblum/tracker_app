# Getting Your App on a Phone

## Current State
✅ **Backend running** on `http://127.0.0.1:5000`  
✅ **Expo dev server running** on port 8081/8082  
⚠️ **API URL needs updating** (currently placeholder)

---

## Step 1: Update API Configuration (CRITICAL)

Before testing, update the app's API endpoint to reach your local Flask server:

```bash
# Edit this file:
mobile/src/config/env.ts

# Change line 1 from:
export const API_BASE_URL = 'https://api.yourdomain.com'

# To:
export const API_BASE_URL = 'http://127.0.0.1:5000'
```

**Why?** The app needs to know where your backend is. For local testing, it's `127.0.0.1:5000`.

---

## Step 2: Choose Your Deployment Method

### 📱 **Option A: Physical Phone (RECOMMENDED — Easiest)**

1. **Install Expo Go** on your iPhone or Android:
   - iPhone: App Store → Search "Expo Go" → Install
   - Android: Play Store → Search "Expo Go" → Install

2. **Connect to Same Network**: Phone and Mac must be on same WiFi

3. **Start Expo dev server** (if not already running):
   ```bash
   cd /Users/sblum/Projects/tracker_app/mobile
   npm start
   ```

4. **Scan QR Code**:
   - Open Expo Go app on your phone
   - Tap the "Scan QR code" button
   - Point camera at the QR code in your terminal
   - App loads in seconds!

### 💻 **Option B: iOS Simulator (Fast, needs Xcode)**

```bash
cd /Users/sblum/Projects/tracker_app/mobile
npm start
# When Expo menu appears, press 'i' then Enter
```

Simulator launches automatically (requires Xcode installed).

### 🤖 **Option C: Android Emulator (needs Android Studio)**

```bash
cd /Users/sblum/Projects/tracker_app/mobile
npm start
# When Expo menu appears, press 'a' then Enter
```

Android emulator must be running first.

---

## Step 3: Test the App

Once the app opens, you should see the **OnDutyScreen**:

1. **Login**:
   - Driver ID: `driver1` (or any ID)
   - Password: `test123` (Flask accepts any password in MVP)
   - Tap "Login"

2. **Toggle On Duty**:
   - Watch the button turn green (on) or red (off)
   - Check your backend logs — should see `POST /v1/location` requests

3. **Verify Backend**:
   ```bash
   # In another terminal:
   curl http://127.0.0.1:5000/health
   # Should return: {"status":"healthy","timestamp":"..."}
   
   curl http://127.0.0.1:5000/v1/locations/latest
   # Should show locations from all drivers
   ```

---

## Troubleshooting

### **"Connection refused" error in app**
→ Update `API_BASE_URL` to `http://127.0.0.1:5000` in `mobile/src/config/env.ts`

### **App loads but won't login**
→ Check Flask logs (`http://127.0.0.1:5000` tab in terminal) for errors

### **"Cannot connect to localhost" on physical phone**
→ Use your Mac's **actual IP** instead of `127.0.0.1`:
```bash
# Find your Mac's IP:
ipconfig getifaddr en0

# Update env.ts to use that IP:
export const API_BASE_URL = 'http://192.168.1.XX:5000'
```

### **Expo dev server won't start**
→ Run this to clear cache:
```bash
cd mobile
npx expo start --clear
```

### **Port 8081/8082 already in use**
→ Kill old process:
```bash
lsof -i :8081
kill -9 <PID>
```

---

## Next Steps

1. ✅ Update `API_BASE_URL` in config
2. ✅ Open app on phone/simulator
3. ✅ Login and test on/off duty toggle
4. ✅ Watch backend receive location data
5. Then: Integrate with Cloudflare Tunnel for remote testing

---

## Quick Commands Reference

```bash
# Start both services (from project root)
./dev.sh

# Start just mobile dev server
cd mobile && npm start

# Start just Flask backend
cd server && source venv/bin/activate && FLASK_APP=app.py python3 -m flask run

# Test backend
python3 test_api.py

# View backend logs
curl http://127.0.0.1:5000/v1/locations/latest
```
