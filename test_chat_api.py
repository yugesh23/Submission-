import requests

url = "http://localhost:8000/api/chat"

# First message
print("=== Message 1 ===")
r1 = requests.post(url, json={
    "message": "I am a farmer from Punjab",
    "language": "en"
})
print(f"Status: {r1.status_code}")
data1 = r1.json()
print(f"Response: {data1['response']}")
print(f"Profile complete: {data1['profile_complete']}")
print(f"Session ID: {data1['session_id']}")
session_id = data1['session_id']

# Second message
print("\n=== Message 2 ===")
r2 = requests.post(url, json={
    "message": "I am 40 years old male with income of 60000",
    "language": "en",
    "session_id": session_id
})
data2 = r2.json()
print(f"Response: {data2['response'][:200]}...")
print(f"Profile complete: {data2['profile_complete']}")
if data2['profile_complete']:
    print(f"Found {len(data2['schemes'])} schemes")
    print(f"Top scheme: {data2['schemes'][0]['name']}")
