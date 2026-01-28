"""
Flask API server for Driver Location Streaming MVP
Handles driver authentication and location updates
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import redis
import json
from datetime import timedelta

app = Flask(__name__)

# Configuration
app.config['JWT_SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=30)

# Initialize extensions
CORS(app)
jwt = JWTManager(app)

# Redis connection for "last known location" store
try:
    redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
    redis_client.ping()
except Exception as e:
    print(f"Warning: Redis not available: {e}")
    redis_client = None


# ============================================================================
# Authentication Endpoints
# ============================================================================

@app.route('/v1/auth/login', methods=['POST'])
def login():
    """
    Login endpoint: authenticate driver and return JWT token
    
    Request body:
    {
        "driver_id": "D123",
        "password": "secret"
    }
    """
    data = request.get_json()
    driver_id = data.get('driver_id')
    password = data.get('password')
    
    # TODO: Validate against database (for now, accept any driver_id)
    if not driver_id:
        return jsonify({'error': 'driver_id required'}), 400
    
    access_token = create_access_token(identity=driver_id)
    return jsonify({'access_token': access_token}), 200


@app.route('/v1/auth/logout', methods=['POST'])
@jwt_required()
def logout():
    """Logout endpoint (placeholder; JWT is stateless)"""
    return jsonify({'message': 'logged out'}), 200


# ============================================================================
# Location Endpoints
# ============================================================================

@app.route('/v1/location', methods=['POST'])
@jwt_required()
def post_location():
    """
    Receive location update from driver
    
    Request body:
    {
        "driver_id": "D123",
        "timestamp_utc": "2026-01-28T20:15:00Z",
        "lat": 41.3551,
        "lng": -72.0963,
        "accuracy_m": 12,
        "speed_mps": 7.2,
        "heading_deg": 90,
        "app_state": "background",
        "device_id": "9d2b1b7c-..."
    }
    """
    driver_id = get_jwt_identity()
    data = request.get_json()
    
    if not data or 'lat' not in data or 'lng' not in data:
        return jsonify({'error': 'lat and lng required'}), 400
    
    # Store in Redis as "last known location"
    if redis_client:
        location_key = f"location:{driver_id}"
        try:
            redis_client.set(location_key, json.dumps(data), ex=86400)  # 24h expiry
        except Exception as e:
            print(f"Redis write error: {e}")
    
    # TODO: Optional - write to Postgres for history
    
    return jsonify({'message': 'location received'}), 200


@app.route('/v1/locations/latest', methods=['GET'])
@jwt_required()
def get_latest_locations():
    """
    Get latest locations for all drivers (admin/viewer endpoint)
    Returns dict of driver_id -> latest location
    """
    if not redis_client:
        return jsonify({'error': 'data store unavailable'}), 503
    
    try:
        locations = {}
        for key in redis_client.keys("location:*"):
            driver_id = key.replace("location:", "")
            location_data = redis_client.get(key)
            if location_data:
                locations[driver_id] = json.loads(location_data)
        
        return jsonify(locations), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/v1/locations/<driver_id>', methods=['GET'])
@jwt_required()
def get_driver_location(driver_id):
    """Get latest location for a specific driver"""
    if not redis_client:
        return jsonify({'error': 'data store unavailable'}), 503
    
    try:
        location_data = redis_client.get(f"location:{driver_id}")
        if location_data:
            return jsonify(json.loads(location_data)), 200
        else:
            return jsonify({'error': 'driver not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# Health & Status
# ============================================================================

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'internal server error'}), 500


if __name__ == '__main__':
    # Run on localhost only (Cloudflare tunnel will handle public exposure)
    app.run(host='127.0.0.1', port=5000, debug=True)
