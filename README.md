# Driver Location Streaming MVP

Real-time driver location tracking for iOS and Android with offline reliability and cloud exposure via Cloudflare Tunnel.

## Quick Start

### Prerequisites
- **Node.js** (v18+): `brew install node`
- **Python 3.8+**: Pre-installed on macOS
- **Xcode** (for iOS testing): `brew install xcode`
- **Android Studio** (for Android testing): Download from https://developer.android.com/studio

### Mobile Setup (React Native + Expo)

```bash
cd mobile
npm install
npm start
```

Press `i` for iOS simulator or `s` for Android emulator.

### Backend Setup (Flask)

```bash
cd server
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run development server (listens on http://127.0.0.1:5000)
flask run
```

## Project Structure

```
tracker_app/
├── mobile/                     # React Native app (Expo)
│   ├── src/
│   │   ├── config/            # Environment & tracking settings
│   │   ├── auth/              # Driver authentication
│   │   ├── tracking/          # Location queue, sender, service
│   │   └── ui/                # Screen components
│   └── package.json           # Dependencies
│
├── server/                     # Flask API
│   ├── app.py                 # Main Flask application
│   ├── requirements.txt        # Python dependencies
│   └── venv/                  # Virtual environment
│
├── infra/                      # Infrastructure
│   └── cloudflared/           # Cloudflare tunnel config
│
├── .github/
│   └── copilot-instructions.md # AI agent guidance
│
└── planning.md                # Architecture & design docs
```

## Key Features

### Mobile
- **Background Tracking**: Continuous location updates (locked phone)
- **Offline Reliability**: SQLite queue + exponential backoff retry
- **Battery Efficient**: Multiple tracking modes (high/low/off)
- **Secure**: Token-based auth, GUID device ID (no IMEI)

### Backend
- **Authentication**: JWT-based driver login
- **Location Ingestion**: `/v1/location` POST endpoint
- **Fast Lookup**: Redis for "last known location"
- **History**: Optional Postgres for analytics

### Infra
- **Cloudflare Tunnel**: Secure public exposure (no inbound ports)
- **TLS**: Automatic HTTPS via Cloudflare

## API Endpoints

### Authentication
- `POST /v1/auth/login` — Driver login (returns JWT)
- `POST /v1/auth/logout` — Logout

### Location
- `POST /v1/location` — Submit location update (requires auth)
- `GET /v1/locations/latest` — Get all drivers' latest locations (requires auth)
- `GET /v1/locations/<driver_id>` — Get specific driver's location (requires auth)

### Health
- `GET /health` — Health check

## Development Workflows

### Testing the Full Flow
1. Start Flask backend: `flask run` (port 5000)
2. Start mobile app: `npm start` in `mobile/`
3. Simulator will load; tap "Login" and toggle "ON DUTY"
4. Backend logs will show location updates hitting `/v1/location`

### Debugging Mobile
- Open Expo DevTools (press `d` in terminal)
- Check console for `[TrackingService]`, `[LocationQueue]`, `[LocationSender]` logs
- Queue persists across app restarts (useful for testing retry logic)

### Debugging Backend
- Enable Flask debug mode (set `debug=True` in `app.run()`)
- Check Redis queue: `redis-cli KEYS "location:*"`
- Monitor incoming requests in terminal

## Configuration

### Mobile (`mobile/src/config/env.ts`)
- `API_BASE_URL` — Change to your Cloudflare tunnel URL
- `TRACKING_CONFIG` — Intervals and accuracy for high/low modes
- `QUEUE_CONFIG` — Max queue size, batch sizes

### Backend (`server/app.py`)
- `JWT_SECRET_KEY` — Change in production!
- `JWT_ACCESS_TOKEN_EXPIRES` — Token lifetime
- `CORS` settings — Restrict origins in production

## External Dependencies

### Mobile
- `expo-location` — Background location tracking
- `expo-sqlite` — Local persistence queue
- `expo-secure-store` — Secure token storage
- `uuid` — Device ID generation

### Backend
- `flask` — Web framework
- `flask-cors` — Cross-origin requests
- `flask-jwt-extended` — JWT authentication
- `redis` — Last-known location store
- `psycopg2-binary` — Postgres adapter (optional)

## Common Tasks

### Add a New Location Field
1. Update mobile payload in `trackingService.ts`
2. Update backend schema in `app.py`
3. Add database column if using Postgres

### Improve Retry Logic
- Modify `locationSender.ts` backoff algorithm
- Keep queue logic separate for independent testing

### Add Viewer Dashboard
- Create server-only endpoint (localhost-bound)
- Query Redis via `/v1/locations/latest`
- No public internet exposure

### Optimize Battery Usage
- Adjust modes in `config/env.ts`
- Use adaptive sampling based on speed/accuracy
- Test on real devices

## MVP Non-Goals

- Route optimization, job assignment, multi-tenant RBAC
- Long-term telemetry analytics
- These are planned for post-MVP phases

## References

- [Copilot Instructions](/.github/copilot-instructions.md) — AI agent guidance
- [Planning Doc](/planning.md) — Full architecture details
- [Code Architecture Doc](/code_architecture.md) — Detailed module design (when available)

## Support

For issues or questions, refer to:
- Flask docs: http://flask.pocoo.org/
- React Native docs: https://reactnative.dev/
- Expo docs: https://docs.expo.dev/
- Cloudflare Tunnel docs: https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/
