import boto3
import json
import os
import re
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def analyze_resume_text(text):

    # Debug environment variables
    bedrock_model = os.getenv("BEDROCK_MODEL")
    aws_access_key = os.getenv("AWS_ACCESS_KEY_ID")
    aws_secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
    aws_region = os.getenv("AWS_REGION")
    
    print(f"DEBUG: BEDROCK_MODEL = {bedrock_model}")
    print(f"DEBUG: AWS_ACCESS_KEY_ID = {aws_access_key}")
    print(f"DEBUG: AWS_REGION = {aws_region}")
    
    if not bedrock_model:
        return {"error": "BEDROCK_MODEL environment variable not set"}
    
    if not aws_access_key or not aws_secret_key:
        return {"error": "AWS credentials not configured"}

    client = boto3.client(
        "bedrock-runtime",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        region_name=aws_region
    )

    body = json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 800,
        "messages": [
            {
                "role": "user",
                "content": f"""You are an expert AI resume analyst. Analyze this ATS-formatted resume and extract key information accurately.

RESUME TEXT:
{text}

IMPORTANT INSTRUCTIONS:
1. Extract ONLY what is explicitly mentioned in the text
2. Do not assume or invent any information
3. If information is not present, use "Not specified"
4. Focus on technical skills, experience, and achievements
5. Return valid JSON format

Extract and return:
{{
  "Skills": [
    "List all technical and soft skills mentioned",
    "Include programming languages, tools, methodologies"
  ],
  "YearsOfExperience": "Total years of experience if mentioned, otherwise Not specified",
  "Technologies": [
    "List all specific technologies/frameworks mentioned",
    "Include ML frameworks, databases, cloud services"
  ],
  "Education": [
    {{
      "Degree": "Exact degree name",
      "University": "University name", 
      "Year": "Graduation year"
    }}
  ],
  "KeyAchievements": [
    "List specific achievements with metrics if available",
    "Include project outcomes, impact, recognition"
  ]
}}

CRITICAL: Return ONLY the JSON object. No additional text or explanations."""
            }
        ]
    })

    response = client.invoke_model(
        modelId=bedrock_model,
        body=body
    )

    result = json.loads(response["body"].read())

    # Extract the actual JSON content from Claude's response
    if 'content' in result and len(result['content']) > 0:
        content_text = result['content'][0]['text']
        
        # Try to extract JSON from the text using regex
        json_match = re.search(r'\{.*\}', content_text, re.DOTALL)
        if json_match:
            try:
                json_str = json_match.group()
                parsed_result = json.loads(json_str)
                return parsed_result
            except json.JSONDecodeError:
                pass
        
        # If regex fails, return the raw content
        return {"raw_content": content_text}
    
    return result