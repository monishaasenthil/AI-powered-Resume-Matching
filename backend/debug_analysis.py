import requests

# Get the latest resume with analysis
response = requests.get("http://127.0.0.1:8000/api/test/")
print("Testing API connection:", response.status_code)

# Let's check what we have in the database by uploading a new resume
with open("test_resume.txt", "rb") as f:
    files = {"file": f}
    response = requests.post("http://127.0.0.1:8000/api/upload/", files=files)
    
print("Upload Status:", response.status_code)
data = response.json()
print("Resume ID:", data['resume']['id'])
print("Analysis structure:")
print(data['analysis'])

# Check the actual structure
analysis = data['analysis']
print("\nKeys in analysis:", list(analysis.keys()) if isinstance(analysis, dict) else "Not a dict")

if 'completion' in analysis:
    print("\nCompletion content:")
    print(analysis['completion'])
