import re
from typing import Dict, List

def parse_resume_to_ats_format(raw_text: str) -> Dict:
    """
    Convert complex resume text to ATS-friendly structured format
    """
    
    # Clean the text
    cleaned_text = clean_resume_text(raw_text)
    
    # Extract sections
    sections = extract_sections(cleaned_text)
    
    # Parse each section
    ats_data = {
        "contact_info": extract_contact_info(cleaned_text),
        "summary": extract_summary(sections.get("SUMMARY", "")),
        "experience": parse_experience(sections.get("EXPERIENCE", sections.get("PROFESSIONAL EXPERIENCE", ""))),
        "education": parse_education(sections.get("EDUCATION", "")),
        "skills": parse_skills(sections.get("SKILLS", sections.get("TECHNICAL SKILLS", ""))),
        "projects": parse_projects(sections.get("PROJECTS", sections.get("ACADEMIC PROJECTS", ""))),
        "certifications": parse_certifications(sections.get("CERTIFICATIONS", ""))
    }
    
    return ats_data

def clean_resume_text(text: str) -> str:
    """Clean and normalize resume text"""
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Fix common bullet issues
    text = re.sub(r'[-•]', '•', text)
    
    # Fix section headers
    text = re.sub(r'([A-Z][A-Z\s]+)', lambda m: m.group(1).strip(), text)
    
    # Remove special characters that break parsers
    text = re.sub(r'[^\w\s\-\.\,\•\:\;\(\)/@]', '', text)
    
    return text.strip()

def extract_sections(text: str) -> Dict[str, str]:
    """Extract different sections from resume"""
    
    sections = {}
    
    # Common section headers
    section_patterns = {
        "SUMMARY": r"(SUMMARY|OBJECTIVE|PROFILE)(.*?)(?=EXPERIENCE|EDUCATION|SKILLS|PROJECTS|CERTIFICATIONS|$)",
        "EXPERIENCE": r"(EXPERIENCE|PROFESSIONAL EXPERIENCE|WORK EXPERIENCE)(.*?)(?=EDUCATION|SKILLS|PROJECTS|CERTIFICATIONS|SUMMARY|$)",
        "EDUCATION": r"(EDUCATION|ACADEMIC|QUALIFICATION)(.*?)(?=EXPERIENCE|SKILLS|PROJECTS|CERTIFICATIONS|SUMMARY|$)",
        "SKILLS": r"(SKILLS|TECHNICAL SKILLS|COMPETENCIES)(.*?)(?=EXPERIENCE|EDUCATION|PROJECTS|CERTIFICATIONS|SUMMARY|$)",
        "PROJECTS": r"(PROJECTS|ACADEMIC PROJECTS|PERSONAL PROJECTS)(.*?)(?=EXPERIENCE|EDUCATION|SKILLS|CERTIFICATIONS|SUMMARY|$)",
        "CERTIFICATIONS": r"(CERTIFICATIONS|LICENSES|COURSES)(.*?)(?=EXPERIENCE|EDUCATION|SKILLS|PROJECTS|SUMMARY|$)"
    }
    
    for section_name, pattern in section_patterns.items():
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            sections[section_name] = match.group(2).strip()
    
    return sections

def extract_contact_info(text: str) -> Dict[str, str]:
    """Extract contact information"""
    
    contact = {}
    
    # Email
    email_match = re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
    if email_match:
        contact["email"] = email_match.group()
    
    # Phone
    phone_match = re.search(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', text)
    if phone_match:
        contact["phone"] = phone_match.group()
    
    # LinkedIn
    linkedin_match = re.search(r'linkedin\.com/in/[\w-]+', text, re.IGNORECASE)
    if linkedin_match:
        contact["linkedin"] = f"https://www.{linkedin_match.group()}"
    
    return contact

def extract_summary(summary_text: str) -> str:
    """Extract and clean summary"""
    
    # Remove bullet points and clean
    summary = re.sub(r'^[•\-\s]+', '', summary_text, flags=re.MULTILINE)
    summary = re.sub(r'\s+', ' ', summary).strip()
    
    return summary

def parse_experience(exp_text: str) -> List[Dict]:
    """Parse work experience"""
    
    experiences = []
    
    # Split by bullet points or numbered items
    exp_items = re.split(r'[•\n]\s*', exp_text)
    
    for item in exp_items:
        item = item.strip()
        if len(item) > 20:  # Filter out very short items
            experiences.append({
                "description": item,
                "duration": extract_duration(item)
            })
    
    return experiences

def parse_education(edu_text: str) -> List[Dict]:
    """Parse education information"""
    
    education = []
    
    # Look for degree patterns
    degree_patterns = [
        r'(B\.?Tech|B\.?Sc|M\.?Tech|M\.?Sc|Ph\.?D|Master|Bachelor)[^•\n]*',
        r'(Engineering|Computer Science|Data Science|AI)[^•\n]*'
    ]
    
    for pattern in degree_patterns:
        matches = re.findall(pattern, edu_text, re.IGNORECASE)
        for match in matches:
            education.append({
                "degree": match.strip(),
                "details": extract_edu_details(match, edu_text)
            })
    
    return education

def parse_skills(skills_text: str) -> Dict[str, List[str]]:
    """Parse and categorize skills"""
    
    skills = {
        "programming_languages": [],
        "ml_frameworks": [],
        "tools": [],
        "domains": []
    }
    
    # Common skill categories
    programming_langs = ["Python", "Java", "C++", "JavaScript", "R", "SQL"]
    ml_frameworks = ["TensorFlow", "PyTorch", "Scikit-learn", "Keras", "BERT", "GPT"]
    tools = ["Git", "Docker", "AWS", "Azure", "Linux", "Jupyter", "Tableau"]
    domains = ["Machine Learning", "Deep Learning", "NLP", "Computer Vision", "Data Science"]
    
    text_lower = skills_text.lower()
    
    for lang in programming_langs:
        if lang.lower() in text_lower:
            skills["programming_languages"].append(lang)
    
    for framework in ml_frameworks:
        if framework.lower() in text_lower:
            skills["ml_frameworks"].append(framework)
    
    for tool in tools:
        if tool.lower() in text_lower:
            skills["tools"].append(tool)
    
    for domain in domains:
        if domain.lower() in text_lower:
            skills["domains"].append(domain)
    
    return skills

def parse_projects(projects_text: str) -> List[Dict]:
    """Parse project information"""
    
    projects = []
    
    # Split by bullet points
    project_items = re.split(r'[•\n]\s*', projects_text)
    
    for item in project_items:
        item = item.strip()
        if len(item) > 30:  # Filter out very short items
            projects.append({
                "title": extract_project_title(item),
                "description": item,
                "technologies": extract_project_tech(item)
            })
    
    return projects

def parse_certifications(cert_text: str) -> List[str]:
    """Parse certifications"""
    
    certifications = []
    
    # Look for certification patterns
    cert_patterns = [
        r'(Certified|Certificate)[^•\n]*',
        r'(AWS|Azure|Google|Coursera|Udemy)[^•\n]*(Certificate|Certified)',
    ]
    
    for pattern in cert_patterns:
        matches = re.findall(pattern, cert_text, re.IGNORECASE)
        certifications.extend(matches)
    
    return certifications

# Helper functions
def extract_duration(text: str) -> str:
    """Extract duration from text"""
    duration_match = re.search(r'(\d{4}|\d+\s*(years?|months?))', text, re.IGNORECASE)
    return duration_match.group() if duration_match else ""

def extract_edu_details(degree: str, full_text: str) -> str:
    """Extract education details"""
    # Look for university name near degree
    context_match = re.search(f'{degree}(.{{0,100}})', full_text, re.IGNORECASE)
    return context_match.group(1).strip() if context_match else ""

def extract_project_title(text: str) -> str:
    """Extract project title"""
    # First sentence is usually the title
    sentences = re.split(r'[.!?]', text)
    return sentences[0].strip() if sentences else text[:50]

def extract_project_tech(text: str) -> List[str]:
    """Extract technologies from project"""
    tech_keywords = ["Python", "TensorFlow", "PyTorch", "AWS", "Azure", "React", "Node.js"]
    
    tech_found = []
    text_lower = text.lower()
    
    for tech in tech_keywords:
        if tech.lower() in text_lower:
            tech_found.append(tech)
    
    return tech_found
