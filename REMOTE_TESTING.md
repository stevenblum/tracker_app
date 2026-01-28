# Remote Testing Setup - Manual Steps

## Current Status
- ✅ Flask backend: Running on `http://127.0.0.1:5000`
- ✅ Mobile app: Ready to deploy via Expo
- ✅ Both on same machine

## To Test Remotely (Phone on Different WiFi)

### Option 1: Using Cloudflare Tunnel (Recommended - No signup)

**Step 1: Install Cloudflare Tunnel**
```bash
brew install cloudflare/cloudflare/cloudflared
```

**Step 2: Expose your backend**
```bash
cloudflared tunnel --url http://127.0.0.1:5000
```

You'll see output like:
```
Your quick tunnel has been created! Visit it at (it may take some time to be reachable):
https://your-random-string.trycloudflare.com
```

**Step 3: Copy that URL and update your mobile app**

In `mobile/src/config/env.ts`:
```typescript
export const API_BASE_URL = 'https://your-random-string.trycloudflare.com';
```

**Step 4: Save the file and hot-reload the app**

The mobile app will now send data to the Cloudflare URL.

### Option 2: Using LocalTunnel (Free, no signup)

**Step 1: Expose your backend**
```bash
npx localtunnel --port 5000
```

You'll see:
```
your url is: https://xyz-random.loca.lt
```

**Step 2: Update your mobile app**
```typescript
export const API_BASE_URL = 'https://xyz-random.loca.lt';
```

### Option 3: Using ngrok (Requires free account)

**Step 1: Sign up at https://dashboard.ngrok.com/signup**

**Step 2: Get your auth token from https://dashboard.ngrok.com/auth**

**Step 3: Authenticate locally**
```bash
ngrok authtoken YOUR_TOKEN
```

**Step 4: Expose backend**
```bash
ngrok http 5000
```

You'll see:
```
Forwarding    https://abc123-def456.ngrok.io
```

**Step 5: Update mobile app**
```typescript
export const API_BASE_URL = 'https://abc123-def456.ngrok.io';
```

---

## Testing Your Connection

After updating the API URL, test with:

```bash
# Get a token
TOKEN=$(curl -s -X POST https://your-tunnel-url/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"driver_id":"driver1","password":"test123"}' | jq -r '.access_token')

# Send a location
curl -X POST https://your-tunnel-url/v1/location \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "driver_id": "driver1",
    "timestamp_utc": "2026-01-28T20:15:00Z",
    "lat": 41.3551,
    "lng": -72.0963,
    "accuracy_m": 12,
    "speed_mps": 7.2,
    "heading_deg": 90,
    "app_state": "foreground"
  }'
```

---

## Mobile App Deployment

Once your API URL is set up:

```bash
cd /Users/sblum/Projects/tracker_app/mobile
npx expo start --tunnel
```

Scan the QR code with Expo Go app (available on App Store / Play Store) from your phone.

The app will:
1. Show login screen
2. After login, show "On Duty" toggle
3. When toggled on, send location data to your tunnel URL
