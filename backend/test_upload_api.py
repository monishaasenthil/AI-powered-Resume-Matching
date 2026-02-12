import requests
import os

# Test the upload API
url = "http://127.0.0.1:8000/api/upload/"

# Create a test file
test_file_path = "test_resume.txt"
with open(test_file_path, "w") as f:
    f.write("John Doe\nSoftware Engineer\nExperience: 5 years\nSkills: Python, Django, React")

# Upload the file
with open(test_file_path, "rb") as f:
    files = {"file": f}
    response = requests.post(url, files=files)

print("Status Code:", response.status_code)
print("Response:", response.json())

# Clean up
os.remove(test_file_path)
