"""
Final validation test for JanConnect AI
Tests all core functionality end-to-end
"""
import requests
import json

API_BASE = "http://localhost:8000"

print("=" * 60)
print("JanConnect AI - Final Validation Test")
print("=" * 60)

# Test 1: Health Check
print("\n[1/6] Testing Health Check...")
r = requests.get(f"{API_BASE}/health")
assert r.status_code == 200, "Health check failed"
assert r.json()["status"] == "healthy", "Health status not healthy"
print("✓ Health check passed")

# Test 2: Profile Extraction
print("\n[2/6] Testing Profile Extraction...")
r = requests.post(f"{API_BASE}/api/profile", json={
    "text": "I am a 30 year old farmer from Punjab with income of 75000",
    "language": "en"
})
assert r.status_code == 200, "Profile extraction failed"
data = r.json()
assert "profile" in data, "Profile not in response"
assert data["profile"]["occupation"] == "farmer", "Occupation not extracted"
assert data["profile"]["state"] == "Punjab", "State not extracted"
print(f"✓ Profile extraction passed - Extracted: {data['profile']}")

# Test 3: Scheme Matching
print("\n[3/6] Testing Scheme Matching...")
r = requests.get(f"{API_BASE}/api/schemes", params={
    "income_range": "50000-100000",
    "state": "Punjab",
    "occupation": "farmer",
    "age_group": "18-35",
    "gender": "male"
})
assert r.status_code == 200, "Scheme matching failed"
data = r.json()
assert "schemes" in data, "Schemes not in response"
assert len(data["schemes"]) > 0, "No schemes matched"
print(f"✓ Scheme matching passed - Found {len(data['schemes'])} schemes")
print(f"  Top scheme: {data['schemes'][0]['name']} (Score: {data['schemes'][0]['match_score']})")

# Test 4: Chat Flow (Multi-turn)
print("\n[4/6] Testing Chat Flow...")
# First message
r1 = requests.post(f"{API_BASE}/api/chat", json={
    "message": "I am a farmer from Karnataka",
    "language": "en"
})
assert r1.status_code == 200, "Chat message 1 failed"
data1 = r1.json()
assert "session_id" in data1, "Session ID not created"
assert data1["profile_complete"] == False, "Profile should not be complete"
session_id = data1["session_id"]
print(f"✓ Chat message 1 passed - Session: {session_id[:8]}...")

# Second message
r2 = requests.post(f"{API_BASE}/api/chat", json={
    "message": "I am 45 years old male with income of 80000 per year",
    "language": "en",
    "session_id": session_id
})
assert r2.status_code == 200, "Chat message 2 failed"
data2 = r2.json()
assert data2["profile_complete"] == True, "Profile should be complete"
assert "schemes" in data2, "Schemes not returned"
print(f"✓ Chat message 2 passed - Profile complete, {len(data2['schemes'])} schemes found")

# Test 5: Analytics
print("\n[5/6] Testing Analytics...")
r = requests.get(f"{API_BASE}/api/analytics")
assert r.status_code == 200, "Analytics failed"
data = r.json()
assert "total_interactions" in data, "Total interactions not in response"
assert data["total_interactions"] > 0, "No interactions recorded"
print(f"✓ Analytics passed - {data['total_interactions']} interactions recorded")
print(f"  Completion rate: {data['completion_rate']*100:.0f}%")
print(f"  Avg schemes/user: {data['average_schemes_per_user']:.1f}")

# Test 6: Language Detection
print("\n[6/6] Testing Language Detection...")
r = requests.post(f"{API_BASE}/api/chat", json={
    "message": "मैं एक किसान हूं",  # Hindi: "I am a farmer"
})
assert r.status_code == 200, "Language detection failed"
data = r.json()
assert data["language"] == "hi", f"Expected Hindi (hi), got {data['language']}"
print(f"✓ Language detection passed - Detected: {data['language']}")

# Summary
print("\n" + "=" * 60)
print("✅ ALL TESTS PASSED!")
print("=" * 60)
print("\nSystem Status:")
print("  • Flask API: Running on port 8000")
print("  • All endpoints: Functional")
print("  • Profile extraction: Working")
print("  • Scheme matching: Working")
print("  • Chat flow: Working")
print("  • Analytics: Working")
print("  • Language detection: Working")
print("\nNext Steps:")
print("  1. Start Streamlit UI: streamlit run streamlit_app.py")
print("  2. Open browser: http://localhost:8501")
print("  3. Test the chat interface")
print("  4. View analytics dashboard")
print("\n" + "=" * 60)
