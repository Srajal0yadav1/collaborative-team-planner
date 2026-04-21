import requests
import random
from datetime import datetime, timedelta

# Base URL of your running API
BASE_URL = "http://127.0.0.1:8000"

def test_backend_flow():
    print("🚀 STARTING FULL BACKEND TEST...\n")

    # Generate random user to ensure fresh test
    rand_id = random.randint(1000, 9999)
    test_username = f"testuser_{rand_id}"
    test_password = "TestPass123!"
    
    # --- STEP 1: REGISTER ---
    print(f"1️⃣  Step 1: Registering '{test_username}'...")
    register_payload = {
        "username": test_username,
        "password": test_password,
        "role": "BusinessAnalyst"
    }
    
    try:
        requests.post(f"{BASE_URL}/register", json=register_payload)
        print("   ✅ Registration Successful!")
    except Exception as e:
        print(f"   ❌ Connection Error: {e}")
        return

    # --- STEP 2: LOGIN ---
    print(f"\n2️⃣  Step 2: Logging in...")
    login_payload = {"username": test_username, "password": test_password}
    login_response = requests.post(f"{BASE_URL}/login", json=login_payload)
    
    if login_response.status_code == 200:
        token = login_response.json()['access_token']
        print("   ✅ Login Success! Token acquired.")
    else:
        print(f"   ❌ Login Failed: {login_response.text}")
        return

    # Define Headers (Token) for protected steps
    headers = {"Authorization": f"Bearer {token}"}

    # --- STEP 3: CREATE EVENT (New!) ---
    print(f"\n3️⃣  Step 3: Creating a new Calendar Event...")
    
    event_payload = {
        "title": "Project Deadline",
        "start": datetime.now().isoformat(),
        "end": (datetime.now() + timedelta(hours=2)).isoformat(),
        "description": "Finalizing the backend testing script."
    }

    create_response = requests.post(f"{BASE_URL}/events/", json=event_payload, headers=headers)

    if create_response.status_code == 200:
        print("   ✅ Event Created Successfully!")
        print(f"   📝 Event ID: {create_response.json()['EventID']}")
    else:
        print(f"   ❌ Create Event Failed: {create_response.text}")

    # --- STEP 4: GET EVENTS ---
    print("\n4️⃣  Step 4: Fetching All Events to verify...")
    events_response = requests.get(f"{BASE_URL}/events/", headers=headers)

    if events_response.status_code == 200:
        events = events_response.json()
        print(f"   ✅ Success! Found {len(events)} event(s) in database.")
        print(f"   📄 Data: {events}")
    else:
        print(f"   ❌ Fetch Failed: {events_response.status_code}")

if __name__ == "__main__":
    test_backend_flow()
























# import requests

# # This is the address where uvicorn is running
# BASE_URL = "http://127.0.0.1:8000"

# def test_backend_flow():
#     print("🚀 STARTING BACKEND CHECK...\n")

#     # --- 1. LOGIN ---
#     print("1️⃣  Step 1: Logging in as 'user1'...")
#     login_payload = {
#         "username": "user1",
#         "password": "pass1234"  # Make sure this matches your Register step!
#     }
    
#     # We send a POST request to http://127.0.0.1:8000/login
#     try:
#         login_response = requests.post(f"{BASE_URL}/login", json=login_payload)
#     except requests.exceptions.ConnectionError:
#         print("❌ Error: Could not connect to server. Is 'uvicorn' running?")
#         return

#     if login_response.status_code == 200:
#         data = login_response.json()
#         token = data['access_token']
#         print("   ✅ Login Success!")
#         print(f"   🔑 Token received: {token[:20]}... (truncated)\n")
#     else:
#         print(f"   ❌ Login Failed. Server said: {login_response.text}")
#         return

#     # --- 2. ACCESS EVENTS (Protected) ---
#     print("2️⃣  Step 2: Accessing Protected '/events' data...")
    
#     # We attach the token to the header, exactly how React does it
#     headers = {
#         "Authorization": f"Bearer {token}"
#     }

#     events_response = requests.get(f"{BASE_URL}/events/", headers=headers)

#     if events_response.status_code == 200:
#         events = events_response.json()
#         print("   ✅ Authorized Access Success!")
#         print(f"   📅 You have {len(events)} events in the database.")
#         print(f"   📄 Event Data: {events}")
#     elif events_response.status_code == 401:
#         print("   ❌ Access Denied (401). The token was rejected.")
#     else:
#         print(f"   ❌ Error: {events_response.status_code} - {events_response.text}")

# if __name__ == "__main__":
#     test_backend_flow()