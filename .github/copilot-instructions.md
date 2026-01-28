# Copilot Instructions for Tracker App

## Project Overview
Driver Location Streaming MVP — a monorepo combining React Native mobile app + Flask backend for real-time driver location tracking with offline reliability and Cloudflare Tunnel exposure.

**Core Value**: Enable background location tracking (even when phone is locked) with guaranteed delivery via persistent queuing and retries.

---

## Architecture Essentials

### The Three-Tier System
1. **Mobile (React Native)** → Local persistence + reliable transport
2. **API (Flask)** → Auth + endpoint handling  
3. **Data Stores** → Redis (fast "last known") + Postgres (durable history)

**Critical Data Flow**: 
- Mobile: Location → Queue (SQLite) → Sender (exponential backoff) → API
- Server: API receives at `/v1/location` → Redis update + optional Postgres insert
- Viewer: Local polling on `/v1/locations/latest`

### Key Architectural Decision: Cloudflare Tunnel
- **Why**: No inbound port exposure; TLS handled by Cloudflare
- **How**: `cloudflared` daemon forwards `https://api.yourdomain.com` → `127.0.0.1:5000` (Flask)
- **Impact**: All development assumes localhost-only API bindings

---

## Mobile App Patterns

### Module Structure (`mobile/src/`)
- **`config/`**: Environment flags, API URLs, tracking defaults (sampling intervals, distance filters)
- **`auth/`**: Token lifecycle (login, secure storage, refresh, logout)
- **`tracking/`**: Core business logic — service layer with clear interface:
  - `startTracking(driverContext)` / `stopTracking()`
  - `setTrackingMode(mode)` — `high|low|off` for battery efficiency
- **`ui/`**: Minimal UI — `OnDutyScreen.tsx` (toggle), `PermissionsScreen.tsx` (explain "Always" requirement)

### Reliability Pattern: Queue → Sender → Retry
```
locationQueue.ts          locationSender.ts
├─ SQLite persistence      ├─ POST /v1/location
├─ Dedupe + drop policy    ├─ Auth headers
└─ Retry scheduling        └─ Exponential backoff (401, 429, 5xx)
```
**Convention**: Queue handles *persistence*, Sender handles *transport*. Never lose a location to network hiccups.

### Location Payload Structure
```json
{
  "driver_id": "D123",
  "timestamp_utc": "2026-01-28T20:15:00Z",
  "lat": 41.3551, "lng": -72.0963,
  "accuracy_m": 12,
  "speed_mps": 7.2, "heading_deg": 90,
  "app_state": "background",
  "device_id": "9d2b1b7c..." // stable GUID, not IMEI
}
```
**Key detail**: Always include `app_state` (foreground|background) for analytics; use stable GUID for device ID to preserve privacy.

---

## Backend Conventions

### Flask Endpoint Design
- Follow REST pattern: `/v1/location` (POST for sends), `/v1/locations/latest` (GET for polling)
- All endpoints require driver auth (likely JWT or bearer token)
- Return structured JSON with HTTP status codes: `200` success, `401` auth failure, `429` rate limit, `5xx` retry

### Database Access Pattern
- **Redis**: Immediate writes for "last known location per driver" (high read/write frequency)
- **Postgres**: Optional history table for analytics; use async writes if volume is high

### Authentication & Security
- Drivers authenticate once (login) → receive token (JWT recommended)
- Token used in all subsequent location pings (Bearer header or query param)
- Server validates token before storing location

---

## Monorepo Layout
```
root/
├─ mobile/                # React Native app
│  └─ src/
│     ├─ config/         # API_BASE_URL, environment flags
│     ├─ auth/           # Token management
│     ├─ tracking/       # Queue, Sender, Service
│     └─ ui/             # Screens
├─ server/               # Flask API + routes
│  └─ infra/             # Cloudflare config, deployment
├─ docs/                 # Architecture docs (this file references planning.md)
└─ plan/                 # Detailed planning (commands.md, prompts.md)
```

---

## Development Workflows

### Mobile Setup (React Native + Expo)
**Initial Setup (macOS)**:
```bash
# Install Node.js (if not present)
brew install node

# Install Expo CLI globally
npm install -g expo-cli

# Navigate to mobile directory and install dependencies
cd mobile
npm install

# Start development server
npx expo start
# Press 'i' for iOS simulator or 's' for Android emulator
```

**Key Tools**:
- **Expo** (recommended for MVP): Fast iteration, no native build setup
- **Xcode** (iOS testing): Required for iOS simulator
- **Android Studio** (Android testing): Required for Android emulator

### Backend Setup (Flask)
**Initial Setup (macOS)**:
```bash
# Create Python virtual environment
cd server
python3 -m venv venv
source venv/bin/activate

# Install Flask + required dependencies
pip install flask flask-cors flask-jwt-extended redis psycopg2-binary

# Run development server
flask run  # Runs on http://127.0.0.1:5000
```

**Key Dependencies**:
- `flask`: Core web framework
- `flask-cors`: Cross-origin requests (mobile → API)
- `flask-jwt-extended`: Driver authentication/token management
- `redis`: "Last known location" store
- `psycopg2-binary`: Postgres adapter for history

### Infra: Cloudflare Tunnel
- `cloudflared` runs locally to expose `127.0.0.1:5000` as `https://api.yourdomain.com`
- See `infra/cloudflared/` for tunnel configuration

---

## Common Agent Tasks
1. **Add a new location field** (e.g., battery %)
   - Update payload struct in mobile
   - Update mobile sender headers
   - Add schema column to Postgres (if persisting)
   - Update backend validator

2. **Improve retry logic**
   - Modify `locationSender.ts` backoff algorithm
   - Keep queue separate — test independently

3. **Add viewer dashboard**
   - Server-only endpoint (localhost-bound)
   - Polls `/v1/locations/latest` local API
   - No public internet exposure

4. **Optimize battery usage**
   - Adjust tracking modes in `config/tracking.ts`
   - Use adaptive sampling based on speed/accuracy
   - Test on real devices in `high|low|off` modes

---

## MVP Scope (Non-goals)
- Route optimization, job assignment, multi-tenant RBAC, long-term telemetry
- These are planned for post-MVP phases

---

## References
- [planning.md](../../planning.md) — Full architecture + payload examples
- [code_architecture.md](../../code_architecture.md) — Detailed module design (when available)
- Flask docs: http://flask.pocoo.org/
- React Native background: https://github.com/react-native-background-actions (or similar)
