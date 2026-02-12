import requests
import json

# First upload a resume to get fresh data
with open("test_resume.txt", "rb") as f:
    files = {"file": f}
    response = requests.post("http://127.0.0.1:8000/api/upload/", files=files)
    
print("Upload Status:", response.status_code)
data = response.json()
resume_id = data['resume']['id']
analysis = data['analysis']
job_id = 5  # Use existing job

print(f"\nResume ID: {resume_id}")
print(f"Job ID: {job_id}")

print("\nAnalysis data:")
print(json.dumps(analysis, indent=2))

print("\nJob description:")
job_response = requests.get(f"http://127.0.0.1:8000/api/job/")
print("Job API status:", job_response.status_code)

# Test matching
match_data = {
    "resume_id": resume_id,
    "job_id": job_id
}

match_response = requests.post("http://127.0.0.1:8000/api/match/", json=match_data)
print(f"\nMatch Status: {match_response.status_code}")
print(f"Match Response: {match_response.json()}")

# Manual matching test
from api.services.matching_service import calculate_match_score

# Get job description manually
job_desc = "We are looking for a Senior Python Developer with 5+ years of experience in Django, React, and AWS. Must have strong skills in Python, JavaScript, and cloud technologies."

print(f"\nManual matching test:")
print(f"Job description: {job_desc}")
print(f"Analysis keys: {list(analysis.keys()) if isinstance(analysis, dict) else 'Not dict'}")

if isinstance(analysis, dict):
    print(f"Technologies: {analysis.get('Technologies', [])}")
    print(f"Skills: {analysis.get('Skills', [])}")
    
    manual_score = calculate_match_score(analysis, job_desc)
    print(f"Manual score: {manual_score}")
