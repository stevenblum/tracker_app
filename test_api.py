#!/usr/bin/env python3
"""
Quick test script to verify backend API is working
Tests authentication and location endpoints
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:5000"

def test_health():
    """Test health endpoint"""
    print("\n🏥 Testing Health Endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        return True
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_login():
    """Test authentication endpoint"""
    print("\n🔐 Testing Login Endpoint...")
    try:
        response = requests.post(
            f"{BASE_URL}/v1/auth/login",
            json={"driver_id": "D123", "password": "test123"},
            headers={"Content-Type": "application/json"}
        )
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Response: {json.dumps(data, indent=2)}")
        
        if response.status_code == 200:
            token = data.get("access_token")
            print(f"   ✓ Token received: {token[:20]}...")
            return token
        return None
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return None

def test_post_location(token):
    """Test location POST endpoint"""
    print("\n📍 Testing Location POST Endpoint...")
    try:
        location_data = {
            "driver_id": "D123",
            "timestamp_utc": datetime.utcnow().isoformat() + "Z",
            "lat": 41.3551,
            "lng": -72.0963,
            "accuracy_m": 12,
            "speed_mps": 7.2,
            "heading_deg": 90,
            "app_state": "background",
            "device_id": "test-device-123"
        }
        
        response = requests.post(
            f"{BASE_URL}/v1/location",
            json=location_data,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_get_locations(token):
    """Test get all locations endpoint"""
    print("\n📊 Testing Get All Locations Endpoint...")
    try:
        response = requests.get(
            f"{BASE_URL}/v1/locations/latest",
            headers={"Authorization": f"Bearer {token}"}
        )
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Response: {json.dumps(data, indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_get_driver_location(token):
    """Test get specific driver location"""
    print("\n👤 Testing Get Driver Location Endpoint...")
    try:
        response = requests.get(
            f"{BASE_URL}/v1/locations/D123",
            headers={"Authorization": f"Bearer {token}"}
        )
        print(f"   Status: {response.status_code}")
        data = response.json()
        print(f"   Response: {json.dumps(data, indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 70)
    print("TRACKER APP API TEST SUITE")
    print("=" * 70)
    
    # Test health
    if not test_health():
        print("\n❌ Backend not responding. Start Flask server first:")
        print("   cd server && FLASK_APP=app.py python -m flask run")
        exit(1)
    
    # Test login
    token = test_login()
    if not token:
        print("\n❌ Login failed")
        exit(1)
    
    # Test location submission
    if not test_post_location(token):
        print("\n⚠️  Location POST failed")
    
    # Test get all locations
    if not test_get_locations(token):
        print("\n⚠️  Get locations failed")
    
    # Test get driver location
    if not test_get_driver_location(token):
        print("\n⚠️  Get driver location failed")
    
    print("\n" + "=" * 70)
    print("✓ API TEST COMPLETE")
    print("=" * 70)
    print("\nNext steps:")
    print("  1. Mobile app is running in Expo (npm start)")
    print("  2. Press 'i' for iOS or 's' for Android in the Expo prompt")
    print("  3. Tap 'Login' on the app (driver ID: D123)")
    print("  4. Tap 'ON DUTY' to start location tracking")
    print("=" * 70)
