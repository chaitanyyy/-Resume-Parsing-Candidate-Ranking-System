# TalentRank - Resume Parsing & Candidate Ranking System

An intelligent NLP-powered system for automatically parsing resumes and ranking candidates based on job criteria. This project demonstrates expertise in Natural Language Processing, information retrieval, and intelligent recruitment solutions.

## 🎯 Features

- **Automated Resume Parsing**: Extract structured data from PDF and DOCX resumes
- **NLP-Based Information Extraction**: Intelligent extraction of skills, experience, education, and contact information
- **Flexible Ranking Algorithm**: Configurable scoring weights for different criteria
- **Professional Web Interface**: Modern dashboard for interactive candidate analysis
- **Batch Processing**: Process multiple resumes simultaneously
- **Detailed Analytics**: Comprehensive scoring breakdown and skill matching
- **Export Capabilities**: JSON export for integration with other systems

## 📋 System Requirements

- Python 3.8 or higher
- Modern web browser (for web interface)
- 500MB disk space for dependencies

## 🚀 Installation

### 1. Clone or Download the Project

```bash
# If you have the files in a directory
cd resume-ranking-system
```

### 2. Install Python Dependencies

```bash
pip install pdfplumber python-docx --break-system-packages
```

### 3. Verify Installation

```bash
python main.py --create-template
```

This should create a `job_criteria_template.json` file.

## 📖 Usage

### Command Line Interface

#### 1. Create Job Criteria Template

```bash
python main.py --create-template
```

Edit the generated `job_criteria_template.json` to match your job requirements:

```json
{
  "title": "Senior Software Engineer",
  "required_skills": ["python", "java", "sql", "rest api", "git"],
  "preferred_skills": ["docker", "kubernetes", "aws", "react"],
  "min_years_experience": 5,
  "education_requirements": ["bachelor", "computer science"],
  "weights": {
    "required_skills": 0.40,
    "preferred_skills": 0.20,
    "experience": 0.25,
    "education": 0.15
  }
}
```

#### 2. Prepare Resume Directory

Create a directory and place your resume files (PDF or DOCX):

```bash
mkdir resumes
# Copy your resume files into this directory
```

#### 3. Run the Ranking System

```bash
# Basic usage
python main.py --resumes ./resumes --criteria job_criteria_template.json

# Show top 5 with detailed breakdown
python main.py --resumes ./resumes --criteria job_criteria_template.json --top 5 --detailed

# Export results to JSON
python main.py --resumes ./resumes --criteria job_criteria_template.json --export results.json
```

#### 4. View Results

The system will display:
- Ranked list of candidates
- Overall and component scores
- Matched and missing skills
- Detailed breakdown for top candidates

### Web Interface

1. Open `web_interface.html` in your browser
2. Set job criteria in the control panel
3. Upload resume files (drag & drop or click to browse)
4. Click "Analyze & Rank Candidates"
5. View interactive ranking results

## 🧠 How It Works

### 1. Resume Parsing (`resume_parser.py`)

The parser extracts:
- **Contact Information**: Name, email, phone number
- **Skills**: Technical and soft skills using keyword matching
- **Education**: Degrees and qualifications
- **Experience**: Years of experience estimation

**Supported Formats**:
- PDF (using pdfplumber)
- DOCX/DOC (using python-docx)

### 2. Candidate Ranking (`candidate_ranker.py`)

The ranking algorithm uses a weighted scoring system:

**Component Scores**:
- **Required Skills** (40% default): Match rate against required skills
- **Preferred Skills** (20% default): Match rate against preferred skills
- **Experience** (25% default): Years of experience vs. requirement
- **Education** (15% default): Match against education requirements

**Total Score Calculation**:
```
Total Score = (Required Skills × 0.40) + (Preferred Skills × 0.20) + 
              (Experience × 0.25) + (Education × 0.15)
```

### 3. Skill Matching

The system uses intelligent matching:
- **Normalization**: Case-insensitive, handles hyphens and underscores
- **Partial Matching**: "machine learning" matches "ML" or "machine-learning"
- **Category Organization**: Groups skills by type (programming, data science, cloud, etc.)

## 📊 Example Output

### Console Output

```
============================================================
RANKING RESULTS - TOP 5 CANDIDATES
============================================================

Rank   Name                      Score    Skills   Exp      Edu     
------ ------------------------- -------- -------- -------- --------
1      Sarah Chen                92.00    95.00    90.00    88.00
2      Michael Rodriguez         87.00    88.00    85.00    90.00
3      Emily Watson              82.00    85.00    78.00    85.00
4      David Kim                 78.00    80.00    75.00    80.00
5      Jennifer Martinez         75.00    75.00    72.00    78.00

============================================================
DETAILED BREAKDOWN
============================================================

1. Sarah Chen
   Email: sarah.chen@email.com
   Total Score: 92.0%
   ✓ Matched Required Skills (4): python, django, postgresql, rest api
   ✓ Matched Preferred Skills (2): docker, aws
   ✗ Missing Required Skills (0): None
```

### JSON Export

```json
{
  "job_title": "Senior Python Developer",
  "total_candidates": 15,
  "ranked_candidates": [
    {
      "candidate_name": "Sarah Chen",
      "candidate_email": "sarah.chen@email.com",
      "total_score": 92.0,
      "skills_score": 95.0,
      "experience_score": 90.0,
      "education_score": 88.0,
      "matched_required_skills": ["python", "django", "postgresql"],
      "matched_preferred_skills": ["docker", "aws"],
      "missing_required_skills": [],
      "rank": 1
    }
  ]
}
```

## 🎨 Web Interface Features

- **Elegant Corporate Design**: Professional, refined aesthetic
- **Interactive Dashboard**: Real-time analysis visualization
- **Drag & Drop Upload**: Easy resume file management
- **Dynamic Skill Chips**: Visual skill management
- **Animated Results**: Smooth transitions and progress bars
- **Responsive Layout**: Works on desktop and tablet

## 🔧 Customization

### Adjust Scoring Weights

Modify the weights in your job criteria JSON:

```json
{
  "weights": {
    "required_skills": 0.50,  // Increase emphasis on required skills
    "preferred_skills": 0.15,
    "experience": 0.20,
    "education": 0.15
  }
}
```

### Add Custom Skill Categories

Edit `resume_parser.py` to add new skill categories:

```python
self.skill_keywords = {
    'programming': [...],
    'data_science': [...],
    'cloud': [...],
    'your_category': ['skill1', 'skill2', 'skill3']
}
```

### Modify Experience Calculation

Adjust the experience scoring logic in `candidate_ranker.py`:

```python
def calculate_experience_score(self, candidate_years: float) -> float:
    # Customize this method for your needs
    pass
```

## 📁 Project Structure

```
resume-ranking-system/
├── resume_parser.py          # Resume parsing and text extraction
├── candidate_ranker.py        # Ranking algorithm and scoring
├── main.py                    # CLI application
├── web_interface.html         # Web-based dashboard
├── job_criteria_template.json # Example job criteria
├── README.md                  # This file
└── resumes/                   # Directory for resume files
    ├── resume1.pdf
    ├── resume2.docx
    └── ...
```

## 🧪 Testing with Sample Data

The system includes sample candidate data in the web interface for demonstration. To test with real resumes:

1. Collect resume files in PDF or DOCX format
2. Place them in a `resumes/` directory
3. Create job criteria matching the position
4. Run the analysis

## 🔒 Privacy & Security

- **Local Processing**: All resume data is processed locally
- **No Cloud Upload**: Files are not transmitted to external servers
- **Data Control**: Full control over candidate information
- **Secure Storage**: Results stored in local JSON files

## 🎓 Skills Demonstrated

This project validates expertise in:

- **Natural Language Processing (NLP)**
  - Text extraction from documents
  - Named entity recognition
  - Pattern matching and regular expressions
  - Information extraction algorithms

- **Information Retrieval**
  - Document parsing
  - Metadata extraction
  - Text normalization
  - Similarity matching

- **Recruitment Technology**
  - Applicant tracking systems (ATS) concepts
  - Candidate scoring algorithms
  - Resume screening automation
  - HR analytics

- **Software Engineering**
  - Modular architecture
  - Clean code principles
  - CLI development
  - Web interface design

## 🚧 Future Enhancements

Potential improvements:
- [ ] Machine learning-based skill extraction
- [ ] Resume template recognition
- [ ] Multi-language support
- [ ] Database integration
- [ ] Email notification system
- [ ] Advanced analytics dashboard
- [ ] PDF resume generation
- [ ] Interview scheduling integration

## 📝 License

This project is provided as-is for educational and demonstration purposes.

## 🤝 Contributing

Feel free to fork and enhance this project. Some areas for contribution:
- Additional file format support
- Improved NLP algorithms
- Enhanced UI/UX
- Performance optimizations
- Test coverage

## 📧 Support

For questions or issues, please refer to the documentation or examine the source code. Each module is well-commented and includes docstrings.

## 🏆 Acknowledgments

Built with:
- **pdfplumber**: PDF text extraction
- **python-docx**: DOCX document handling
- **Modern CSS**: Professional web interface
- **Vanilla JavaScript**: Interactive frontend

---

**TalentRank** - Intelligent Resume Analysis & Candidate Ranking System
