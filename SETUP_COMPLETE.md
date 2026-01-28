# Development Setup Complete ✓

Your Tracker App project is now fully initialized and ready for development!

## What's Been Set Up

### ✅ Mobile App (React Native + Expo)
- **Location**: `/mobile/`
- **Dependencies installed**: ✓ Expo, location tracking, secure storage, SQLite
- **Structure**:
  - `src/config/env.ts` — API URLs and tracking modes
  - `src/auth/authService.ts` — JWT authentication
  - `src/tracking/locationQueue.ts` — SQLite persistence
  - `src/tracking/locationSender.ts` — Reliable delivery with retry
  - `src/tracking/trackingService.ts` — Main tracking interface
  - `src/ui/OnDutyScreen.tsx` — UI for driver (login, duty toggle, modes)

### ✅ Backend (Flask API)
- **Location**: `/server/`
- **Dependencies installed**: ✓ Flask, CORS, JWT, Redis, Postgres driver
- **Files**:
  - `app.py` — Flask server with auth and location endpoints
  - `requirements.txt` — Python dependencies
  - `venv/` — Virtual environment ready to use

### ✅ Documentation
- `README.md` — Quick start guide
- `.github/copilot-instructions.md` — AI agent guidance
- `plan/commands.md` — Development commands and troubleshooting
- `planning.md` — Full architecture (existing)

### ✅ Configuration
- `.gitignore` — Excludes node_modules, venv, etc.
- `mobile/package.json` — Updated with location, SQLite, secure-store, uuid

## Quick Start

### 1. Start Backend
```bash
cd server
source venv/bin/activate
flask run
```
Backend listens on `http://127.0.0.1:5000`

### 2. Start Mobile
```bash
cd mobile
npm start
```
Press `i` for iOS simulator or `s` for Android emulator

### 3. Test Flow
- Tap "Login" (use any driver ID, e.g., `D123`)
- Tap "ON DUTY" to start tracking
- Backend logs will show location updates hitting `/v1/location`

## Key File Locations

| Component | File |
|-----------|------|
| Mobile Config | `mobile/src/config/env.ts` |
| Auth Logic | `mobile/src/auth/authService.ts` |
| Queue (persistence) | `mobile/src/tracking/locationQueue.ts` |
| Sender (retry logic) | `mobile/src/tracking/locationSender.ts` |
| Main Service | `mobile/src/tracking/trackingService.ts` |
| UI Screen | `mobile/src/ui/OnDutyScreen.tsx` |
| API Server | `server/app.py` |
| API Docs | `.github/copilot-instructions.md` |

## Architecture At A Glance

```
Phone (React Native)              Server (Flask)              Storage
└─ trackingService.ts     →       /v1/location POST    →    Redis (live)
   └─ locationQueue.ts            /v1/auth/login              Postgres (history)
   └─ locationSender.ts                                 ↑
      (retry + backoff)      ← JWT auth token ←────────
```

## Next Steps

1. **Start both services** (see Quick Start above)
2. **Test in simulator** — Manual testing of login and on-duty toggle
3. **Verify data flow**:
   - Check backend logs for POST requests
   - Verify Redis has location data: `redis-cli KEYS "location:*"`
4. **Expand as needed**:
   - Add Postgres history table (optional)
   - Integrate real authentication backend
   - Add viewer/admin dashboard
   - Set up Cloudflare Tunnel for production

## Important Notes

### Mobile
- **API_BASE_URL** in `mobile/src/config/env.ts` defaults to placeholder
  - Update to your actual API domain (or Cloudflare tunnel URL)
- **Secure Storage**: Tokens are stored securely (not in localStorage)
- **Background Tracking**: Requires "Always" permission on iOS (app explains why)

### Backend
- **JWT_SECRET_KEY** in `server/app.py` is a placeholder
  - **CHANGE IN PRODUCTION!**
- **Localhost Binding**: Server binds to `127.0.0.1` (Cloudflare tunnel handles public)
- **Redis Optional**: If Redis unavailable, location data is lost on restart
  - Install Redis: `brew install redis && redis-server`

### Database
- **Optional Postgres**: Currently code connects but doesn't persist
  - Uncomment Postgres logic in `app.py` when DB is set up
- **SQLite Queue**: Persists locally on mobile, survives app restarts

## Troubleshooting

### Mobile won't connect to backend
1. Verify backend running: `curl http://127.0.0.1:5000/health`
2. Check `API_BASE_URL` in `mobile/src/config/env.ts`
3. Ensure simulator and localhost are connected

### "npm ERR! MODULE_NOT_FOUND"
```bash
cd mobile
rm -rf node_modules
npm install
```

### Flask port 5000 already in use
```bash
lsof -i :5000
kill -9 <PID>
```

### Virtual environment not active
```bash
cd server
source venv/bin/activate
```

## AI Agent Usage

This project includes AI-friendly documentation:
- `.github/copilot-instructions.md` — Guides GitHub Copilot (or similar) on patterns
- Clear module separation — Each service is independently testable
- Consistent naming — Services, queues, senders follow clear conventions

## What's Left (Post-MVP)

- Postgres integration for long-term history
- Cloudflare Tunnel setup for production exposure
- Real authentication backend (database of drivers)
- Viewer/admin dashboard
- Advanced retry strategies and monitoring
- Multi-tenant RBAC support

---

**You're ready to build!** 🚀

For more details, see:
- [README.md](README.md)
- [.github/copilot-instructions.md](.github/copilot-instructions.md)
- [plan/commands.md](plan/commands.md)
