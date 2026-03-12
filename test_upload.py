import requests

# Test file upload
with open('Assets/StreamingAssets/user_model.glb', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://127.0.0.1:8000/generate-ar', files=files)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
