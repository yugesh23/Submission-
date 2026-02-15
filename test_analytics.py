import requests

# Simulate some interactions first
chat_url = "http://localhost:8000/api/chat"

print("Creating test interactions...")
for i in range(3):
    r = requests.post(chat_url, json={
        "message": f"I am a farmer from Punjab, age 40, male, income 60000",
        "language": "en"
    })
    print(f"Interaction {i+1}: {r.status_code}")

# Get analytics
print("\n=== Analytics ===")
analytics_url = "http://localhost:8000/api/analytics"
r = requests.get(analytics_url)
print(f"Status: {r.status_code}")
data = r.json()
print(f"Total interactions: {data['total_interactions']}")
print(f"Unique sessions: {data['unique_sessions']}")
print(f"Completion rate: {data['completion_rate']}")
print(f"Average schemes per user: {data['average_schemes_per_user']}")
print(f"\nTop schemes:")
for scheme in data['top_schemes'][:3]:
    print(f"  - {scheme['scheme_id']}: {scheme['count']} times")
