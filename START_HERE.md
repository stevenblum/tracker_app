# 🚀 START HERE - Tracker App Development

Welcome! Your driver location tracking MVP is fully set up and ready to develop.

## ⚡ Quick Start (60 seconds)

### Option 1: Automated Start (Recommended)
```bash
cd /Users/sblum/Projects/tracker_app
./dev.sh
```

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd /Users/sblum/Projects/tracker_app/server
FLASK_APP=app.py python -m flask run
# Runs on http://127.0.0.1:5000
```

**Terminal 2 - Mobile:**
```bash
cd /Users/sblum/Projects/tracker_app/mobile
npm start
# Press 'i' for iOS or 'a' for Android
```

That's it! You're up and running. ✓

---

## 📋 What You Have

### ✅ Backend (Flask)
- RESTful API with JWT auth
- Location endpoint (POST)
- Location retrieval (GET)
- Automatic health checks
- CORS enabled for mobile

### ✅ Mobile (React Native + Expo)
- Background location tracking
- SQLite persistence queue
- Automatic retry with backoff
- Secure token storage
- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- Oes- On-- On-- On-- On-- On-- On-- On-- On-i.py`- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- On-- Oes- tion
- On-- On-- On-- O — Developmen- On-- On-- On-- O — Developmen- Onadmap
- `.githu- `.githu- `.githu- `.githu- � AI agent guidan- 
- - - - - - - - - - - �� Commo- - - - - - - - - - - �� What to D- - - - - - - - - - - �� Commo- - - - - With- - - - - - - - - - - �� Commo- n3 te- - - - - - - - - - - �e:
- ✓ Health check
- ✓ Login (gets JWT tok- ✓ Login (gets JWT tok- ✓ Login (getsoc- ✓ Lo##- ✓ Login (gets JWT tok- ✓ Login ator opens automatically
- Tap "Login" (any driver ID, e.g., `D123`)
- Grant location permissions
- Tap "ON DUTY" to start tracking
- Watch backend logs for location updates

### 3. Explore the Code

**Most Important Files:**

| What | Where |
|------|-------|
| **API Server** | `server/app.py` |
| **Auth Service** | `mobile/src/auth/authService.ts` |
| **Location Queue** | `mobi| **Location Queue** | `mobi| **Location Queue** | `mobi| **Location Queue** | `mobi| **Location Queue** | `mobi| **Location Queue** | `mobi| **Location Queue** | `mobi| **Location Queue** | `mobi| **nDutyScreen.tsx` |
| **Configuration** | `mobile/src/config/env.ts` |

---

#############################################� Retry Pattern
```
Location from GPS
  ↓
Stored in SQLite (offline-safe)
  ↓
Sender attempts POST to /v1/location
  ↓
Success? → Remove from queue
Failure? → Retry with backoff (1s, 2s, 4s, 8s...)
```

### API Flow
```
Mobile App                Backend
    ↓                       ↑
POST /v1/location    ← Location data
    (JWT required)
    ↓
Stored in Redis         (oStored in Redis       ↓
GETGETGETGETGETGETGETGETGETGETGETGJWT required)
Returns all driver locations
``````````````````Documentat``````````````````Documee b```````````````u ``````````:

**I **I **I **I **I **I **I **I **I |---
**I **I **I **I **I **I **I **I **I |---
`````Doart
Understand architecture | → `.github/copilot-instructions.md`
Find common commands | → `plan/commands.md`
See feature ideas | → `ROADMAP.md`
Test the API | → `test_api.py` source code
Understand backend | → `server/app.py` source code
Understand mobile | → `mobile/src/` (start with config/env.ts)

---

## 🔧 Most Useful Commands

```bash
# Backend
cd server
FLASK_APP=app.py FLASon -m flask run           # Start server
python -m flask shell                     python -m flask sl with app
pytpytpytpytpytpytpytpytpytpytpytpytpytpytpytpytpytst apl enppoints

# Mobile# Mobile# Mobile# Mobile# Mobile                          # Start Expo
npm install <package>                          # Add dependency
npm run android / npm run ios                  # Run specific platform

# Testing
python3 test_api.py                            # Run all API tests
curl http://127.0.0.1:5000/health              # Health check

# Utilities
./dev.sh                      ./dev.sh              rt everything
kill kill killi kill kill killi kill kill killi kill kill killi kill kill ki-

############################################# Edit the Config First
```bash
# Mobile# Mobile# Mobile# Mobile# Mobile# Mobile# M/c# Mobile# Mobile# Mobile# Mobile# Mobile# Mobile# y
sssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss
### Code S### Code S### Code S### ue** (SQLite) ### Codepersistence
- **Sender** (backgrounded) handles transport
- Keep them separate! Test independently
- All services log with `[ServiceName]` prefix

### Before Committing
- Test API: `python3 test_api.py`
- Test mobile: manual simulator test
- Update docs if you changed behavior
- Check logs f- Check logs f- Check logs f- Check logs f- Check logs f- Chec't- Check logs f- Check logs f- Check logs f- Check logs f- Check logs app.py python- Check logs f- Check logs f- Check logs f- Check logs f- Check lla- Check logs f- Check logs f- Check logs f- Check log Check API_BASE_URL in- Check logs f- Check logs f- Check logs f- Check logs f- Chelocalhost:5000

### Queue not clearing
- Check `LocationSender` is running
- Check b- Check b- Check b- Check b- Check b- Check b- Check b- Check inal feels frozen
- Press `Ctrl+C` to stop current service
- Use `./dev.sh` to cleanly start all services

---

## 🎉 Success Indicators

You'll know everything is working when:

✓ `python3 test_api.py` passes all tests  
✓ Mobile app loads in✓ Mobile app loads in✓ Mobile app loads D  
✓ Can toggle "ON DUTY"  
✓ Backend ✓ Backend ✓ Backend ✓ Backend ✓ BackeLocations appear in backe✓ Backend ✓ Backend ✓ What's✓ Backend ✓ Backend orking:

1. *1. *1. *1. *1. *1. *1. *1. *1.  database (Postgres)
2. **Admin Dashboard** — View all drivers on a map
3. **Better Auth** — Proper password hashing, user management
4. **Monitoring** — See queue health, retry rates
5. **Production** — Cloudflare Tunnel, Docker, monitoring

See `ROADMAP.md` for detailed feature prioritization.

---

## 📞 Need Help?

- **Commands**: `cat plan/commands.md`
- **Architecture**: `cat .github/copilot-instructions.md`
- **Features**: `- **Features**: `- **Features**: `- **Features**: `- **Features**: `- **Features**: `urce- **Features**: `- **Features**: `- *--


 **Features**: `- **Features**: `- **Featurs running **Features**: `- **Fetest_api.py`
- ✓ Verify mobile simulator work- ✓ Verify mobile simulator work- ✓ Ver� - ✓ Verify mobile simulator work- ✓ Verify mobile simulator work-uc- ✓ Verify mobilns? Check the docs. Code issues? Check the logs.
You've got this! Start with `./dev.sh` and go from there.
