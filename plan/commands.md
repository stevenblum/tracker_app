# Development Setup Commands

## Initial Setup (One-time)

```bash
# Install Homebrew dependencies (macOS)
HOMEBREW_NO_AUTO_UPDATE=1 brew install node

# Mobile setup
cd tracker_app/mobile
npm install

# Backend setup
cd ../server
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Running Locally

### Terminal 1: Flask Backend
```bash
cd tracker_app/server
source venv/bin/activate
flask run
```
Server runs on `http://127.0.0.1:5000`

### Terminal 2: Mobile App
```bash
cd tracker_app/mobile
npm start
```
Press `i` for iOS or `s` for Android in the Expo prompt

### Terminal 3: Redis (Optional, for testing)
```bash
redis-cli
# View last known locations:
# > KEYS "location:*"
# > GET "location:D123"
```

## Testing Workflow

1. **Backend Ready**: Verify `http://127.0.0.1:5000/health` returns `{"status": "ok"}`
2. **Mobile Ready**: Expo shows QR code and simulator loads
3. **Manual Test**:
   - Tap "Login" (driver ID: `D123`, password: `password123`)
   - Tap "ON DUTY" toggle
   - Check backend logs for `POST /v1/location` requests
   - Verify queue entries in SQLite (via Chrome DevTools or logs)

## Useful Commands

### Mobile
```bash
cd mobile
npm start              # Start dev server
npm run android        # Run on Android emulator
npm run ios            # Run on iOS simulator
npm run web            # Run in web browser
```

### Backend
```bash
cd server
source venv/bin/activate
flask run              # Start dev server (debug=True)
flask shell            # Interactive Python shell
pip install <package>  # Add new dependency
```

### Redis (if installed)
```bash
redis-cli
> PING
> KEYS "location:*"
> GET "location:D123"
> DEL "location:D123"
```

## Troubleshooting

### "Module not found" errors on mobile
```bash
cd mobile
npm install
```

### Flask won't start (port already in use)
```bash
# Find process using port 5000
lsof -i :5000
# Kill it
kill -9 <PID>
```

### Expo "Network error" in simulator
- Ensure backend is running on `127.0.0.1:5000`
- Check `API_BASE_URL` in `mobile/src/config/env.ts`
- Simulator and localhost must be accessible

### Redis connection errors
- If Redis not available, backend still works (location data is lost on restart)
- Install Redis locally: `brew install redis` and run `redis-server`

## CI/CD (Future)

When ready, set up:
- GitHub Actions for mobile builds (EAS, Android emulator)
- Flask testing with pytest
- Docker for backend deployment
