import re
from typing import Dict, List, Tuple

def calculate_match_score(resume_analysis: Dict, job_description: str) -> float:
    """
    Advanced matching algorithm with weighted scoring and explainability
    """
    
    print(f"DEBUG: Starting advanced matching calculation")
    print(f"DEBUG: resume_analysis keys: {list(resume_analysis.keys()) if resume_analysis else 'None'}")
    print(f"DEBUG: job_description: {job_description[:200]}...")
    
    if not resume_analysis or not job_description:
        print("DEBUG: Missing resume analysis or job description")
        return 0.0

    # Normalize job description
    job_text = job_description.lower()
    job_words = set(re.findall(r'\b\w+\b', job_text))
    
    print(f"DEBUG: Job words extracted: {len(job_words)} unique terms")
    
    # Extract and normalize resume data
    resume_skills = extract_and_normalize_skills(resume_analysis)
    resume_techs = extract_and_normalize_technologies(resume_analysis)
    resume_experience = extract_experience_years(resume_analysis)
    resume_education = extract_education_level(resume_analysis)
    
    print(f"DEBUG: Resume skills: {resume_skills}")
    print(f"DEBUG: Resume technologies: {resume_techs}")
    print(f"DEBUG: Resume experience: {resume_experience}")
    
    # Calculate weighted scores with explanations
    scores = {
        'skills': calculate_skill_match(resume_skills, job_text, job_words),
        'technologies': calculate_tech_match(resume_techs, job_text, job_words),
        'experience': calculate_experience_match(resume_experience, job_text),
        'education': calculate_education_match(resume_education, job_text),
        'keywords': calculate_keyword_match(resume_analysis, job_words)
    }
    
    # Apply weights
    weights = {
        'skills': 0.30,
        'technologies': 0.25,
        'experience': 0.20,
        'education': 0.10,
        'keywords': 0.15
    }
    
    # Calculate final weighted score
    final_score = 0.0
    explanation = []
    
    explanation.append("🎯 **MATCH SCORE BREAKDOWN**")
    explanation.append("")
    
    for category, score in scores.items():
        weighted_score = score * weights[category]
        final_score += weighted_score
        
        # Add explanation for each category
        category_explanation = get_category_explanation(category, score, weights[category])
        explanation.append(category_explanation)
        
        print(f"DEBUG: {category}: {score:.2f} × {weights[category]} = {weighted_score:.2f}")
    
    # Bonus points
    bonus_explanation = []
    if scores['technologies'] >= 0.8:
        final_score += 0.05
        bonus_explanation.append("✅ **+5% Bonus**: Strong technology match (≥80%)")
    
    if scores['skills'] >= 0.8:
        final_score += 0.05
        bonus_explanation.append("✅ **+5% Bonus**: Strong skill match (≥80%)")
    
    if bonus_explanation:
        explanation.append("")
        explanation.append("🎁 **BONUS POINTS**")
        for bonus in bonus_explanation:
            explanation.append(bonus)
    
    # Cap at 1.0 (100%)
    final_score = min(final_score, 1.0)
    
    # Add final summary
    explanation.append("")
    explanation.append("📊 **FINAL SCORE**")
    explanation.append(f"**{final_score:.2f} ({final_score*100:.0f}%)**")
    
    # Store explanation in the analysis for frontend display
    if isinstance(resume_analysis, dict):
        resume_analysis['score_explanation'] = explanation
        resume_analysis['detailed_scores'] = scores
        resume_analysis['final_score'] = final_score
    
    print(f"DEBUG: Final score: {final_score:.2f}")
    return round(final_score, 2)

def get_category_explanation(category: str, score: float, weight: float) -> str:
    """Generate human-readable explanation for each scoring category"""
    
    explanations = {
        'skills': (
            f"🔧 **Skills Match**: {score:.2f} × {weight:.0%} = {score*weight:.2f}\n"
            f"   • Matches technical and soft skills mentioned in job description\n"
            f"   • Includes direct, partial, and word-level matching"
        ),
        'technologies': (
            f"💻 **Technologies Match**: {score:.2f} × {weight:.0%} = {score*weight:.2f}\n"
            f"   • Matches specific technologies, frameworks, and tools\n"
            f"   • Includes variations (e.g., 'JS' matches 'JavaScript')"
        ),
        'experience': (
            f"💼 **Experience Match**: {score:.2f} × {weight:.0%} = {score*weight:.2f}\n"
            f"   • Compares years of experience to job requirements\n"
            f"   • Rewards meeting or exceeding experience requirements"
        ),
        'education': (
            f"🎓 **Education Match**: {score:.2f} × {weight:.0%} = {score*weight:.2f}\n"
            f"   • Matches education level to job requirements\n"
            f"   • Over-qualification gets full credit"
        ),
        'keywords': (
            f"🔍 **Keyword Match**: {score:.2f} × {weight:.0%} = {score*weight:.2f}\n"
            f"   • Overall keyword overlap between resume and job\n"
            f"   • Excludes common stop words for meaningful matching"
        )
    }
    
    base_explanation = explanations.get(category, f"**{category.title()}**: {score:.2f} × {weight:.0%} = {score*weight:.2f}")
    
    # Add performance indicator
    if score >= 0.8:
        performance = "🟢 **Excellent**"
    elif score >= 0.6:
        performance = "🟡 **Good**"
    elif score >= 0.4:
        performance = "🟠 **Fair**"
    else:
        performance = "🔴 **Poor**"
    
    return f"{base_explanation}\n   • Performance: {performance}"

def extract_and_normalize_skills(resume_analysis: Dict) -> List[str]:
    """Extract and normalize skills from resume analysis"""
    skills = resume_analysis.get("Skills", [])
    
    # Handle nested structures
    if isinstance(skills, dict) and "skills" in skills:
        skills = skills["skills"]
    
    # Normalize and clean
    normalized_skills = []
    for skill in skills:
        if isinstance(skill, str):
            # Clean and normalize
            clean_skill = skill.strip().lower()
            # Remove common prefixes/suffixes
            clean_skill = re.sub(r'^(skill|skills?|technical|programming)\s*', '', clean_skill)
            clean_skill = re.sub(r'\s*(skill|skills?|technical|programming)$', '', clean_skill)
            
            if clean_skill and len(clean_skill) > 2:
                normalized_skills.append(clean_skill)
    
    return normalized_skills

def extract_and_normalize_technologies(resume_analysis: Dict) -> List[str]:
    """Extract and normalize technologies from resume analysis"""
    techs = resume_analysis.get("Technologies", [])
    
    # Handle nested structures
    if isinstance(techs, dict) and "technologies" in techs:
        techs = techs["technologies"]
    
    # Normalize and clean
    normalized_techs = []
    for tech in techs:
        if isinstance(tech, str):
            clean_tech = tech.strip().lower()
            # Remove common prefixes
            clean_tech = re.sub(r'^(tech|technology|framework|tool)\s*', '', clean_tech)
            
            if clean_tech and len(clean_tech) > 2:
                normalized_techs.append(clean_tech)
    
    return normalized_techs

def extract_experience_years(resume_analysis: Dict) -> str:
    """Extract years of experience with better parsing and fallback to achievements"""
    experience = resume_analysis.get("YearsOfExperience", "")
    
    if isinstance(experience, str):
        print(f"DEBUG: Raw experience string: '{experience}'")
        
        # Extract number from experience string - handle various formats
        years_match = re.search(r'(\d+)', experience)
        if years_match:
            years = years_match.group(1)
            print(f"DEBUG: Extracted years: {years}")
            return years
        
        # Handle common phrases
        if "5+" in experience or "5 plus" in experience.lower():
            print("DEBUG: Detected 5+ years")
            return "5"
        elif "3+" in experience or "3 plus" in experience.lower():
            print("DEBUG: Detected 3+ years")
            return "3"
        elif "2+" in experience or "2 plus" in experience.lower():
            print("DEBUG: Detected 2+ years")
            return "2"
        elif "1+" in experience or "1 plus" in experience.lower():
            print("DEBUG: Detected 1+ years")
            return "1"
        
        # If "Not specified", try to extract from achievements
        if "not specified" in experience.lower() or not experience.strip():
            print("DEBUG: Experience not specified, checking achievements...")
            achievements = resume_analysis.get("KeyAchievements", [])
            
            # Look for experience indicators in achievements
            exp_indicators = []
            for achievement in achievements:
                if isinstance(achievement, str):
                    # Look for years mentioned in achievements
                    year_matches = re.findall(r'(\d+)\s*(?:years?|yrs?)', achievement.lower())
                    exp_indicators.extend(year_matches)
                    
                    # Look for leadership/lead indicators
                    if any(word in achievement.lower() for word in ["led", "lead", "leadership", "team lead", "senior"]):
                        exp_indicators.append("3")  # Assume 3+ years for leadership roles
                    
                    # Look for complex project indicators
                    if any(word in achievement.lower() for word in ["developed", "built", "implemented", "designed"]):
                        exp_indicators.append("2")  # Assume 2+ years for complex projects
            
            if exp_indicators:
                # Take the highest year mentioned
                max_years = max(int(year) for year in exp_indicators)
                print(f"DEBUG: Extracted {max_years} years from achievements")
                return str(max_years)
            
            # Default based on education level (B.Tech suggests 0-2 years)
            education = resume_analysis.get("Education", [])
            if education and isinstance(education, list):
                for edu in education:
                    if isinstance(edu, dict) and "Degree" in edu:
                        degree = edu["Degree"].lower()
                        if "b.tech" in degree or "bachelor" in degree:
                            print("DEBUG: Recent graduate, estimating 1 year")
                            return "1"
    
    print("DEBUG: No years found, defaulting to 0")
    return "0"

def extract_education_level(resume_analysis: Dict) -> str:
    """Extract education level with better parsing"""
    education = resume_analysis.get("Education", [])
    
    if isinstance(education, list) and education:
        for edu in education:
            if isinstance(edu, dict):
                degree = edu.get("Degree", "").lower()
                print(f"DEBUG: Raw degree: '{degree}'")
                
                # Check for PhD
                if any(word in degree for word in ["phd", "ph.d", "doctor", "doctorate"]):
                    print("DEBUG: Detected PhD")
                    return "phd"
                
                # Check for Master's
                elif any(word in degree for word in ["master", "ms", "m.s", "m.tech", "m.sc", "meng"]):
                    print("DEBUG: Detected Master's")
                    return "masters"
                
                # Check for Bachelor's (including B.Tech variations)
                elif any(word in degree for word in ["bachelor", "bs", "b.s", "b.tech", "b.sc", "beng", "bengg"]):
                    print("DEBUG: Detected Bachelor's")
                    return "bachelors"
                
                # Check for specific degree patterns
                elif "b.tech" in degree:
                    print("DEBUG: Detected B.Tech")
                    return "bachelors"
                
                elif "ai & data science" in degree:
                    print("DEBUG: Detected AI & Data Science program (B.Tech level)")
                    return "bachelors"
    
    print("DEBUG: No specific education level detected")
    return "unknown"

def calculate_skill_match(skills: List[str], job_text: str, job_words: set) -> float:
    """Calculate skill matching score with detailed matching"""
    if not skills:
        return 0.0
    
    matches = 0
    match_details = []
    
    for skill in skills:
        match_type = None
        match_strength = 0
        
        # Direct match in job text
        if skill in job_text:
            match_type = "Direct"
            match_strength = 1.0
        # Word-level match
        elif any(word in skill for word in job_words):
            match_type = "Word-level"
            match_strength = 0.5
        # Partial match
        elif any(skill_word in job_text for skill_word in skill.split()):
            match_type = "Partial"
            match_strength = 0.3
        
        if match_type:
            matches += match_strength
            match_details.append(f"   • '{skill}' - {match_type} match ({match_strength:.1f})")
    
    score = matches / len(skills)
    
    # Log detailed matches
    if match_details:
        print(f"DEBUG: Skill matches found:")
        for detail in match_details:
            print(f"DEBUG: {detail}")
    
    print(f"DEBUG: Skill match: {matches:.1f}/{len(skills)} = {score:.2f}")
    return min(score, 1.0)

def calculate_tech_match(technologies: List[str], job_text: str, job_words: set) -> float:
    """Calculate technology matching score with detailed matching"""
    if not technologies:
        return 0.0
    
    matches = 0
    match_details = []
    
    for tech in technologies:
        match_type = None
        match_strength = 0
        
        # Direct match
        if tech in job_text:
            match_type = "Direct"
            match_strength = 1.0
        # Word-level match
        elif any(word in tech for word in job_words):
            match_type = "Word-level"
            match_strength = 0.7
        # Partial match for common tech variations
        elif check_tech_variations(tech, job_text):
            match_type = "Variation"
            match_strength = 0.8
        
        if match_type:
            matches += match_strength
            match_details.append(f"   • '{tech}' - {match_type} match ({match_strength:.1f})")
    
    score = matches / len(technologies)
    
    # Log detailed matches
    if match_details:
        print(f"DEBUG: Technology matches found:")
        for detail in match_details:
            print(f"DEBUG: {detail}")
    
    print(f"DEBUG: Tech match: {matches:.1f}/{len(technologies)} = {score:.2f}")
    return min(score, 1.0)

def calculate_experience_match(experience: str, job_text: str) -> float:
    """Calculate experience matching score with detailed reasoning"""
    try:
        years = int(experience)
    except (ValueError, TypeError):
        years = 0
    
    # Look for experience requirements in job
    exp_requirements = re.findall(r'(\d+)\s*(?:years?|yrs?)', job_text)
    
    if not exp_requirements:
        # No specific requirement, give better score based on having experience
        if years >= 5:
            score = 0.8
            reason = f"Strong experience ({years} years, no specific requirement)"
        elif years >= 3:
            score = 0.6
            reason = f"Good experience ({years} years, no specific requirement)"
        elif years >= 1:
            score = 0.4
            reason = f"Moderate experience ({years} years, no specific requirement)"
        else:
            score = 0.1
            reason = f"Minimal experience ({years} years, no specific requirement)"
        
        print(f"DEBUG: No specific experience requirement, score based on {years} years: {score:.2f}")
        return score
    
    required_years = int(exp_requirements[0])
    
    if years >= required_years:
        score = 1.0
        reason = f"Meets requirement ({years} ≥ {required_years})"
    elif years >= required_years * 0.8:
        score = 0.8
        reason = f"Close to requirement ({years} vs {required_years})"
    elif years >= required_years * 0.5:
        score = 0.6
        reason = f"Below requirement ({years} vs {required_years})"
    else:
        score = 0.3
        reason = f"Significantly below requirement ({years} vs {required_years})"
    
    print(f"DEBUG: Experience match: {score:.2f} - {reason}")
    return score

def calculate_education_match(education: str, job_text: str) -> float:
    """Calculate education matching score with detailed reasoning"""
    education_requirements = {
        "phd": ["phd", "doctor", "doctorate"],
        "masters": ["master", "ms", "m.s", "m.tech"],
        "bachelors": ["bachelor", "bs", "b.s", "b.tech", "undergraduate"]
    }
    
    job_text_lower = job_text.lower()
    
    for level, keywords in education_requirements.items():
        if any(keyword in job_text_lower for keyword in keywords):
            if education == level:
                score = 1.0
                reason = f"Exact match ({education})"
            elif education == "phd" and level in ["masters", "bachelors"]:
                score = 1.0
                reason = f"Over-qualified (PhD vs {level})"
            elif education == "masters" and level == "bachelors":
                score = 1.0
                reason = f"Over-qualified (Master's vs Bachelor's)"
            else:
                score = 0.3
                reason = f"Under-qualified ({education} vs {level})"
            
            print(f"DEBUG: Education match: {score:.2f} - {reason}")
            return score
    
    # No specific education requirement
    print(f"DEBUG: No specific education requirement, score: 0.7")
    return 0.7

def calculate_keyword_match(resume_analysis: Dict, job_words: set) -> float:
    """Calculate general keyword matching with detailed analysis"""
    # Extract all text content from resume analysis
    all_text = ""
    
    for key, value in resume_analysis.items():
        if isinstance(value, str):
            all_text += " " + value
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, str):
                    all_text += " " + item
                elif isinstance(item, dict):
                    for sub_key, sub_value in item.items():
                        if isinstance(sub_value, str):
                            all_text += " " + sub_value
    
    # Normalize and extract keywords
    resume_words = set(re.findall(r'\b\w+\b', all_text.lower()))
    
    if not resume_words:
        return 0.0
    
    # Calculate keyword overlap
    common_words = resume_words.intersection(job_words)
    
    # Remove common words that don't matter
    stop_words = {"the", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by", "is", "are", "was", "were", "be", "been", "have", "has", "had", "do", "does", "did", "will", "would", "could", "should", "may", "might", "can", "must", "shall", "a", "an", "as", "if", "then", "else", "when", "where", "why", "how", "what", "which", "who", "whom", "whose", "this", "that", "these", "those", "i", "you", "he", "she", "it", "we", "they", "me", "him", "her", "us", "them", "my", "your", "his", "its", "our", "their"}
    
    meaningful_words = common_words - stop_words
    
    score = len(meaningful_words) / len(job_words) if job_words else 0.0
    
    print(f"DEBUG: Keyword match: {len(meaningful_words)} meaningful words / {len(job_words)} job words = {score:.2f}")
    
    # Show some matched keywords for debugging
    if meaningful_words:
        sample_matches = list(meaningful_words)[:5]
        print(f"DEBUG: Sample matched keywords: {sample_matches}")
    
    return min(score, 1.0)

def check_tech_variations(tech: str, job_text: str) -> bool:
    """Check for technology variations and common abbreviations"""
    tech_variations = {
        "python": ["py", "python3", "python 3"],
        "javascript": ["js", "node", "nodejs", "node.js", "ecmascript"],
        "tensorflow": ["tf", "tensor flow"],
        "pytorch": ["torch", "py torch"],
        "react": ["reactjs", "react.js", "reactjs"],
        "aws": ["amazon web services", "amazon", "ec2", "s3", "lambda"],
        "sql": ["mysql", "postgresql", "postgres", "sqlite", "database"],
        "git": ["github", "gitlab", "bitbucket", "version control"],
        "docker": ["container", "containers", "dockerfile"],
        "kubernetes": ["k8s", "kube", "k8s"],
        "java": ["jvm", "jdk", "jre"],
        "c++": ["cpp", "cplus", "c plus plus"],
        "c#": ["csharp", "c sharp", ".net"],
        "html": ["html5", "hyperlink", "markup"],
        "css": ["css3", "stylesheet", "styles"],
        "machine learning": ["ml", "ai", "artificial intelligence"],
        "deep learning": ["dl", "neural network", "nn"],
        "natural language processing": ["nlp", "text processing"],
        "computer vision": ["cv", "image processing", "opencv"],
        "data science": ["ds", "analytics", "big data"],
        "devops": ["deployment", "ci/cd", "continuous integration"],
        "rest": ["restful", "api", "web service"],
        "graphql": ["gql", "query language"],
        "mongodb": ["mongo", "nosql", "document database"],
        "redis": ["cache", "caching", "key-value"],
        "angular": ["ng", "angularjs", "typescript"],
        "vue": ["vuejs", "vue.js", "javascript framework"],
        "bootstrap": ["css framework", "ui framework"],
        "jenkins": ["ci", "automation", "build tool"],
        "linux": ["ubuntu", "centos", "debian", "unix"],
        "windows": ["win", "microsoft", "azure"],
        "macos": ["mac", "osx", "apple"]
    }
    
    tech_lower = tech.lower()
    job_text_lower = job_text.lower()
    
    for main_tech, variations in tech_variations.items():
        if tech_lower == main_tech:
            return any(var in job_text_lower for var in variations)
        elif tech_lower in variations:
            return main_tech in job_text_lower
    
    return False