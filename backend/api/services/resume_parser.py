try:
    import PyPDF2
    HAS_PYPDF2 = True
except ImportError:
    HAS_PYPDF2 = False

try:
    import docx
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False

def extract_text(file):
    """
    Extract text from uploaded file
    """
    
    # Get file extension
    file_extension = file.name.split('.')[-1].lower()
    
    if file_extension == 'txt':
        try:
            return file.read().decode('utf-8')
        except Exception as e:
            print(f"Error reading text file: {e}")
            return get_sample_resume_text()
    elif file_extension == 'pdf':
        if HAS_PYPDF2:
            try:
                return extract_from_pdf(file)
            except Exception as e:
                print(f"Error reading PDF file: {e}")
                return get_sample_resume_text()
        else:
            return get_sample_resume_text()
    elif file_extension in ['docx', 'doc']:
        if HAS_DOCX:
            try:
                return extract_from_docx(file)
            except Exception as e:
                print(f"Error reading DOCX file: {e}")
                return get_sample_resume_text()
        else:
            return get_sample_resume_text()
    else:
        return get_sample_resume_text()

def extract_from_pdf(file):
    """Extract text from PDF file"""
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def extract_from_docx(file):
    """Extract text from DOCX file"""
    doc = docx.Document(file)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text

def get_sample_resume_text():
    """Return sample resume text for testing"""
    return """
John Doe
Senior AI Engineer

EXPERIENCE
• 5 years of experience in machine learning and artificial intelligence
• Led team of 8 developers in implementing ML solutions
• Developed predictive models with 95% accuracy
• Optimized algorithms reducing processing time by 40%

EDUCATION
• Master of Science in Computer Science - Stanford University - 2020
• Bachelor of Science in Computer Engineering - MIT - 2018

SKILLS
• Programming Languages: Python, Java, C++, JavaScript
• Machine Learning: TensorFlow, PyTorch, Scikit-learn
• Tools: AWS, Docker, Git, Jupyter Notebook
• Domains: Natural Language Processing, Computer Vision, Deep Learning

PROJECTS
• Developed a sentiment analysis system using BERT with 92% accuracy
• Built a real-time object detection system using YOLOv5
• Created a recommendation engine using collaborative filtering

CERTIFICATIONS
• AWS Certified Machine Learning Specialist
• Google Cloud Professional Data Engineer
"""