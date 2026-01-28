# Feature Roadmap - What's Next

## ✅ Completed (MVP Foundation)

### Mobile App
- ✅ Expo project setup
- ✅ Location tracking service (background capable)
- ✅ SQLite queue for offline persistence
- ✅ Automatic retry with exponential backoff
- ✅ JWT authentication integration
- ✅ On-duty toggle UI
- ✅ Tracking mode selection (high/low power)
- ✅ Secure token storage

### Backend
- ✅ Flask API server
- ✅ JWT authentication endpoints
- ✅ Location submission endpoint (`POST /v1/location`)
- ✅ Location retrieval endpoints (all + specific driver)
- ✅ Redis integration (optional, graceful fallback)
- ✅ CORS enabled for mobile requests
- ✅ Error handling and validation

### Infrastructure
- ✅ Git configuration
- ✅ Python virtual environment
- ✅ NPM dependencies
- ✅ Development documentation
- ✅ API testing script

---

## 🔜 Priority 1: Core Features (This Week)

### Mobile
- [ ] **Improve OnDutyScreen UI**
  - Add driver name display
  - Show current status more prominently
  - Add settings for tracking modes
  - Display queue size and sent count

- [ ] **Foreground/Background Detection**
  - Determine if app is visible or backgrounded
  - Update `app_state` field accordingly

- [ ] **Battery Status Tracking**
  - Add battery level to location payload
  - Display battery status in UI

### Backend
- [ ] **Driver Database**
  - Create users table for authentication
  - Hash passwords (bcrypt)
  - Validate credentials on login

- [ ] **Postgres Integration**
  - Set up location history table
  - Write locations to Postgres on receipt
  - Add endpoint to query historical locations

### Testing & Verification
- [ ] **Unit Tests**
  - Test location queue operations
  - Test retry logic
  - Test API endpoints

- [ ] **Integration Tests**
  - Full flow: queue → send → receive

---

## 🟡 Priority 2: Polish & Performance (Week 2)

### Mobile
- [ ] **Improved Error Handling**
  - Show user-friendly error messages
  - Retry indicators
  - Connection status indicator

- [ ] **Battery Optimization**
  - Adaptive tracking intervals based on battery
  - Stop tracking on low battery (< 15%)
  - Option for user to set custom intervals

- [ ] **Permissions Management**
  - Check permissions on startup
  - Handle permission denial gracefully
  - Show why "Always" permission is needed (iOS)

### Backend
- [ ] **Rate Limiting**
  - Prevent abuse
  - Return 429 on rate limit
  - Mobile should handle retry

- [ ] **Analytics Dashboard**
  - Server-only endpoint to view all drivers
  - Map visualization of last known locations
  - Location history timeline

- [ ] **Logging & Monitoring**
  - Structured logs (JSON)
  - Request tracking (correlation IDs)
  - Error alerting

### Infra
- [ ] **Docker Setup**
  - Dockerfile for Flask app
  - docker-compose for local dev
  - Easy deployment

- [ ] **Environment Configuration**
  - Load from .env files
  - Different configs for dev/staging/prod
  - Secrets management

---

## 🟢 Priority 3: Production Ready (Week 3+)

### Mobile
- [ ] **App Store Submission**
  - iOS: TestFlight setup
  - Android: Google Play Console
  - Privacy policy

- [ ] **Geofencing (Optional)**
  - Trigger events on zone entry/exit
  - Reduce tracking when at rest

- [ ] **Offline Improvements**
  - Queue status UI
  - Compression for large batches
  - Smart deletion of old entries

### Backend
- [ ] **Cloudflare Tunnel Integration**
  - Setup tunnel config
  - Custom domain
  - SSL/TLS verification

- [ ] **Scalability**
  - Connection pooling (Postgres)
  - Caching strategies
  - Load testing

- [ ] **Reliability**
  - Backup strategies
  - Failover handling
  - Data integrity checks

- [ ] **Security Hardening**
  - HTTPS enforcement
  - CORS restrictions by origin
  - Rate limiting per driver
  - Data encryption at rest

### Monitoring & Operations
- [ ] **Observability**
  - Application metrics (Prometheus)
  - Logs aggregation (ELK stack)
  - Error tracking (Sentry)

- [ ] **Automated Deployments**
  - CI/CD pipeline (GitHub Actions)
  - Automated testing
  - Staging environment

---

## 💡 High-Value Additions (If Time)

### Post-MVP Features
- **Route Optimization** — Calculate efficient delivery routes
- **Job Assignment** — Assign deliveries to drivers
- **Navigation Integration** — Open turn-by-turn navigation
- **Photo Capture** — Take photos at delivery locations
- **Geofencing** — Automatic tracking start/stop
- **Offline Maps** — Use cached maps in no-signal areas
- **Notifications** — Push alerts for events
- **Multi-language** — Localization support

### Admin Features
- **Driver Management** — Create/edit drivers
- **Analytics Dashboard** — Distance, time, coverage
- **Reports** — Daily/weekly activity summaries
- **Audit Logs** — Track all system activity

---

## 🎯 Development Priorities

### This Sprint
1. **Get it working** ← You are here
2. **Database integration** (Postgres for history)
3. **Better error handling** (mobile + backend)
4. **Real authentication** (driver database)

### Next Sprint
1. Admin/viewer dashboard
2. Comprehensive testing
3. Performance optimization
4. Docker setup

### Beyond
1. Production deployment
2. Scaling considerations
3. Advanced features
4. Monitoring & observability

---

## 📋 Testing Checklist

### Manual Testing
- [ ] Login with any driver ID works
- [ ] Toggle on duty starts/stops tracking
- [ ] Locations appear in backend
- [ ] App survives network failures
- [ ] Queue persists after app restart
- [ ] High/low mode switching works

### Backend Testing
- [ ] Health check passes
- [ ] Login returns valid JWT
- [ ] Invalid token rejected (401)
- [ ] Location saves successfully
- [ ] Location retrieval works
- [ ] CORS headers present

### Load Testing (Later)
- [ ] Handle 100+ concurrent drivers
- [ ] 1000s of location updates/sec
- [ ] Large queue backlog recovery

---

## 📚 Documentation To Update

As you build, update these files:
- [ ] `DEVELOPMENT.md` — Add new commands/workflows
- [ ] `.github/copilot-instructions.md` — Update patterns
- [ ] `README.md` — Update features section
- [ ] `plan/commands.md` — New test/build commands
- [ ] Code comments — Explain complex logic

---

## Quick Feature Complexity Guide

| Feature | Mobile | Backend | Time |
|---------|--------|---------|------|
| Foreground/background detection | 2h | N/A | 2h |
| Battery status | 2h | 1h | 3h |
| Driver database + real auth | N/A | 4h | 4h |
| Postgres history | N/A | 3h | 3h |
| Admin dashboard | N/A | 8h | 8h |
| Rate limiting | N/A | 2h | 2h |
| Unit tests | 6h | 4h | 10h |
| Docker setup | 2h | 2h | 4h |
| Cloudflare tunnel | 1h | 1h | 2h |

---

## 🚀 Next Action

Based on what you want to build next, here are suggested workflows:

### If adding features to mobile:
```bash
# 1. Update trackingService.ts or relevant file
# 2. Test locally in simulator
# 3. Verify backend logs show changes
# 4. Commit and document
```

### If adding features to backend:
```bash
# 1. Update server/app.py
# 2. Test with: python3 test_api.py
# 3. Verify mobile can consume the changes
# 4. Commit and document
```

### If adding new endpoint:
```bash
# 1. Add route in server/app.py
# 2. Add client method in mobile service
# 3. Update test_api.py
# 4. Test end-to-end
```

---

## Questions to Guide Development

Before implementing a feature, ask:

1. **Does the mobile app need changes?** (service/UI/config)
2. **Does the backend API need changes?** (new endpoint/field)
3. **Does the database need changes?** (new table/column)
4. **How will I test this?** (manual/automated/both)
5. **Should this be documented?** (README/comments/guide)

---

Good luck with development! 🎉

For current progress, check: `git log` (after you commit)
For questions, refer to: `/plan/commands.md` or `DEVELOPMENT.md`
