import requests

url = "http://localhost:8000/api/schemes"
params = {
    "income_range": "0-50000",
    "state": "Punjab",
    "occupation": "farmer",
    "age_group": "35-60",
    "gender": "male"
}

r = requests.get(url, params=params)
print(f"Status: {r.status_code}")
data = r.json()
print(f"Found {data['count']} schemes\n")
print("Top 3 schemes:")
for i, scheme in enumerate(data['schemes'][:3]):
    print(f"{i+1}. {scheme['name']} - Score: {scheme['match_score']}")
