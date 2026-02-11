import requests
import json

BASE_URL = "http://127.0.0.1:8000/api/chat/"

def test_chat_api():
    print("Testing Chat API...")

    # Test 1: Send a message (New Session)
    payload = {"message": "Hello, chatbot!"}
    try:
        response = requests.post(BASE_URL, json=payload)
        print(f"Test 1 Status Code: {response.status_code}")
        print(f"Test 1 Response: {response.json()}")
        
        if response.status_code == 200:
            data = response.json()
            session_id = data.get("session_id")
            
            # Test 2: Continue Session
            if session_id:
                print(f"\nContinuing session {session_id}...")
                payload_2 = {"message": "How are you?", "session_id": session_id}
                response_2 = requests.post(BASE_URL, json=payload_2)
                print(f"Test 2 Status Code: {response_2.status_code}")
                print(f"Test 2 Response: {response_2.json()}")
            else:
                print("Test 2 Skipped: No session_id returned.")
        else:
            print("Test 1 Failed.")

    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the server. Make sure it is running.")
    except Exception as e:
        print(f"An error occurred: {e}")

    # Test 3: Invalid Request (Empty Message)
    print("\nTesting Invalid Request (Empty Message)...")
    payload_3 = {"message": ""}
    try:
        response_3 = requests.post(BASE_URL, json=payload_3)
        print(f"Test 3 Status Code: {response_3.status_code}")
        print(f"Test 3 Response: {response_3.json()}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    test_chat_api()
