# 🤖 AI-Powered Resume Matching System

An intelligent SaaS platform that leverages advanced AI to match candidates with job opportunities through sophisticated resume analysis and explainable scoring algorithms.

## ✨ Features

### 🧠 AI-Powered Analysis
- **Claude 3 Sonnet Integration**: Advanced resume parsing and analysis
- **Skill Extraction**: Automatic identification of technical and soft skills
- **Technology Recognition**: Comprehensive tech stack detection
- **Experience Parsing**: Intelligent extraction from achievements
- **Education Analysis**: Degree level recognition and matching

### 🎯 Smart Matching Algorithm
- **Multi-Dimensional Scoring**: 5-category weighted system
  - Skills (30%)
  - Technologies (25%) 
  - Experience (20%)
  - Education (10%)
  - Keywords (15%)
- **Technology Variations**: 50+ technology mappings (JS → JavaScript, etc.)
- **Explainable AI**: Detailed breakdown of scoring decisions
- **Performance Indicators**: Color-coded performance metrics

### 🎨 Professional UI/UX
- **Modern React Frontend**: Responsive, intuitive interface
- **Gradient Design**: Professional visual aesthetics
- **Real-time Processing**: Instant AI analysis results
- **Progress Indicators**: Visual feedback for matching scores

### 🔧 Enterprise Architecture
- **Django REST API**: Scalable backend infrastructure
- **PostgreSQL Database**: Reliable data storage
- **AWS S3 Integration**: Secure file management
- **Modular Services**: Clean, maintainable codebase

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   FRONTEND      │    │    BACKEND      │    │   AI SERVICES   │
│   (React)        │    │   (Django)      │    │  (AWS Bedrock)  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ • React.js       │    │ • Django REST   │    │ • Claude 3      │
│ • Axios          │◄──►│ • PostgreSQL    │◄──►│ • Resume Analysis│
│ • Professional   │    │ • AWS S3        │    │ • JSON Parsing   │
│   UI/UX          │    │ • File Upload   │    │ • Skill Extraction│
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- AWS Account with Bedrock access
- PostgreSQL database

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/monishaasenthil/AI-powered-Resume-Matching.git
cd AI-powered-Resume-Matching
```

2. **Backend Setup**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **Configure Environment**
```bash
cp .env.template .env
# Edit .env with your AWS credentials and database settings
```

4. **Database Setup**
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

5. **Frontend Setup**
```bash
cd frontend
npm install
npm start
```

6. **Run Backend Server**
```bash
cd backend
python manage.py runserver
```

## 🔧 Configuration

### AWS Configuration
Add your AWS credentials to `backend/.env`:

```env
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_REGION=us-east-1
AWS_S3_BUCKET_NAME=your_s3_bucket_name
BEDROCK_MODEL=anthropic.claude-3-sonnet-20240229-v1:0
```

### Database Configuration
```env
DB_NAME=ai_resume_matcher
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```

## 📊 Usage

### 1. Upload Resume
- Navigate to the frontend application
- Click "Upload Resume" and select a PDF/DOC file
- AI will analyze and extract skills, technologies, experience, and education

### 2. Create Job Posting
- Fill in job title and description
- Include specific technologies and requirements for better matching

### 3. Calculate Match Score
- Click "Calculate Match Score" to see detailed compatibility analysis
- Review the explainable breakdown showing why each score was calculated

## 🎯 Matching Algorithm

The system uses a sophisticated weighted scoring approach:

### Experience Extraction
- Parses years from achievements ("Led teams" → 3+ years)
- Handles various formats ("5+", "3 plus", etc.)
- Fallback to education level for recent graduates

### Technology Matching
- **Direct Match**: Exact technology name match (1.0 points)
- **Variation Match**: Common abbreviations/variations (0.8 points)
- **Word-level Match**: Partial word overlap (0.7 points)

### Skill Matching
- **Direct Match**: Skill mentioned in job description (1.0 points)
- **Word-level Match**: Partial word overlap (0.5 points)
- **Partial Match**: Component words match (0.3 points)

### Explainability
Each match includes:
- Performance indicators (🟢 Excellent, 🟡 Good, 🟠 Fair, 🔴 Poor)
- Detailed reasoning for scores
- Specific match types and strengths

## 🚀 Deployment

### AWS Deployment
```bash
# Use provided deployment scripts
cd deployment
./aws_deploy.sh
```

### Docker Deployment
```bash
docker-compose up -d
```

## 📈 Performance

- **Resume Analysis**: ~2-3 seconds per resume
- **Matching Calculation**: ~1 second per match
- **Supported Formats**: PDF, DOC, DOCX, TXT
- **Max File Size**: 10MB

## 🔒 Security

- Environment variables protected with .gitignore
- AWS credentials stored securely
- File uploads validated and scanned
- Database encryption at rest

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Anthropic Claude 3** for advanced AI analysis
- **AWS Bedrock** for scalable AI infrastructure
- **Django** for robust backend framework
- **React** for modern frontend development

## 📞 Support

For questions and support:
- Create an issue on GitHub
- Email: [your-email@example.com]

---

**Built with ❤️ using cutting-edge AI technology**

*Transforming recruitment through intelligent matching and explainable AI*