# Development Guide - Getting Started

## ✅ What's Running

You now have the full application stack ready:

### **Backend (Flask)**
- Status: Ready to start
- Port: `http://127.0.0.1:5000`
- Command: `cd server && FLASK_APP=app.py python -m flask run`

### **Mobile (Expo)**
- Status: Running
- Local: `http://localhost:8082`
- Scan QR code with Expo Go app or use simulator

---

## 🚀 Next Steps

### Step 1: Start Flask Backend (If Not Running)

Open a new terminal:

```bash
cd /Users/sblum/Projects/tracker_app/server
FLASK_APP=app.py python -m flask run
```

You should see:
```
 * Running on http://127.0.0.1:5000/
```

### Step 2: Launch Mobile Simulator

The Expo dev server should already be running. In the terminal showing Expo:

- **For iOS**: Press `i`
- **For Android**: Press `a` (requires Android Studio)

The simulator will load the app.

### Step 3: Test the Flow

#### Test Backend Directly (Optional)

```bash
# In another terminal, test the API:
python3 test_api.py
```

This will:
1. ✓ Check health endpoint
2. ✓ Login (get JWT token)
3. ✓ Submit a location
4. ✓ Retrieve all locations
5. ✓ Retrieve driver location

#### Test Via Mobile App

1. **Login Screen** appears
   - Enter any driver ID (e.g., `D123`)
   - Tap "Login"

2. **Main Screen** shows duty toggle
   - Tap "ON DUTY" to start tracking
   - Grant location permissions (iOS: "Always" required)

3. **Tracking Active**
   - Toggle between "High Accuracy" and "Low Power" modes
   - Last update time shows when locations were sent
   - Queue size shows pending locations

4. **Backend Logs** show incoming requests:
   ```
   POST /v1/location - driver D123 location received
   ```

---

## 📚 File Navigation

### Key Backend Files
| File | Purpose |
|------|---------|
| `server/app.py` | Flask API server |
| `test_api.py` | API test script |
| `server/requirements.txt` | Python dependencies |

### Key Mobile Files
| File | Purpose |
|------|---------|
| `mobile/src/config/env.ts` | API config & modes |
| `mobile/src/auth/authService.ts` | Login & tokens |
| `mobile/src/tracking/locationQueue.ts` | SQLite queue |
| `mobile/src/tracking/locationSender.ts` | Retry logic |
| `mobile/src/ui/OnDutyScreen.tsx` | Driver UI |

---

## 🔧 Common Commands

### Backend
```bash
# Start server
cd server && FLASK_APP=app.py python -m flask run

# Access Python shell (for testing)
cd server && python -m flask shell

# Install new package
cd server && pip install <package>
```

### Mobile
```bash
# Start Expo dev server
cd mobile && npm start

# Install dependencies
cd mobile && npm install

# Add package
cd mobile && npm install <package>
```

### Testing
```bash
# Run API tests
python3 test_api.py

# Test specific endpoint with curl
curl http://127.0.0.1:5000/health
```

---

## 🐛 Debugging

### Mobile Debugging
1. In Expo terminal, press `j` to open debugger
2. Check console logs (prepend `[ServiceName]` for filtering)
   - `[TrackingService]` — location tracking logs
   - `[LocationQueue]` — queue operations
   - `[LocationSender]` — retry attempts

### Backend Debugging
1. Flask runs in debug mode (auto-reload)
2. Check terminal for request logs
3. Errors appear in red

### Redis (Optional)
If Redis installed, check queue:
```bash
redis-cli
> KEYS "location:*"
> GET "location:D123"
```

---

## 📝 Important Settings

### Mobile (`src/config/env.ts`)
```typescript
// Update API_BASE_URL for production
export const API_BASE_URL = 'https://api.yourdomain.com';

// Tracking modes
export const TRACKING_CONFIG = {
  high: { interval: 30000, distanceFilter: 0 },    // 30s, max accuracy
  low: { interval: 120000, distanceFilter: 50 },   // 2min, 50m filter
};
```

### Backend (`server/app.py`)
```python
# CHANGE BEFORE PRODUCTION
app.config['JWT_SECRET_KEY'] = 'your-secret-key-change-in-production'

# Bind to localhost (Cloudflare tunnel exposes publicly)
app.run(host='127.0.0.1', port=5000)
```

---

## 🔄 Development Workflow

### Adding a Feature

1. **Plan** — What files need to change?
2. **Backend** — Modify `server/app.py` first
3. **Mobile** — Update relevant service (tracking, auth, config)
4. **Test** — Run `test_api.py` + mobile simulator
5. **Debug** — Check logs in both terminals

### Example: Add Battery Percentage

1. **Backend**: Add `battery_percent` field to location endpoint
2. **Mobile**: Update `trackingService.ts` to capture battery
3. **Test**: Run API test, verify battery in response

---

## 📊 Architecture Reminder

```
Phone (Expo)              Server (Flask)           Storage
─────────────            ──────────────           ───────
     │                        │
     ├─ Location              │
     │  Updates  ────────────→ /v1/location
     │  (queue)
     │
     ├─ Auth ────────────────→ /v1/auth/login
     │  (JWT)                  (returns token)
     │
     └─ Query ────────────────→ /v1/locations/latest
                                (requires auth)

Reliability: Queue → Sender → Retry (exponential backoff)
Persistence: SQLite (mobile) + Redis (server, optional)
```

---

## ✨ Next Development Ideas

### Short-term
- [ ] Add real password authentication (database)
- [ ] Integrate with Postgres for history
- [ ] Create admin dashboard to view live locations
- [ ] Add battery optimization hints

### Medium-term
- [ ] Set up Cloudflare Tunnel for production
- [ ] Configure Docker for deployment
- [ ] Add metrics/monitoring
- [ ] Build automated tests

### Long-term
- [ ] Route optimization
- [ ] Job assignment system
- [ ] Multi-tenant support
- [ ] Advanced analytics

---

## 💡 Tips

- **Logs are your friend** — All services log with prefixes: `[ServiceName]`
- **Queue survives crashes** — SQLite persists across app restarts
- **Retry is automatic** — Failed sends retry with backoff
- **Test incrementally** — Use `test_api.py` before testing in mobile
- **Frontend is minimal** — Focus on backend logic for MVP

---

## Getting Help

- **Flask docs**: https://flask.palletsprojects.com/
- **React Native**: https://reactnative.dev/
- **Expo**: https://docs.expo.dev/
- **Project docs**: Check `/plan/commands.md` for more commands

**Happy coding!** 🎉
