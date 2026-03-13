# Quick Start Guide - TalentRank Resume Ranking System

## 🚀 Get Started in 3 Minutes

### Step 1: Install Dependencies (30 seconds)

```bash
pip install pdfplumber python-docx --break-system-packages
```

### Step 2: Run the Demo (1 minute)

```bash
python demo.py
```

This will:
- Generate 5 sample PDF resumes
- Parse them automatically
- Rank candidates based on predefined criteria
- Display results in a formatted table
- Export results to JSON

### Step 3: Try the Web Interface (30 seconds)

```bash
# Open in your browser
open web_interface.html
# or double-click the file
```

The web interface includes sample data so you can explore the UI immediately.

---

## 📝 Use with Your Own Resumes

### Option 1: Command Line

```bash
# 1. Create job criteria
python main.py --create-template

# 2. Edit job_criteria_template.json to match your needs

# 3. Create a resumes directory and add your files
mkdir my_resumes
# Copy your PDF/DOCX resumes to my_resumes/

# 4. Run the analysis
python main.py --resumes ./my_resumes --criteria job_criteria_template.json --detailed
```

### Option 2: Web Interface

1. Open `web_interface.html`
2. Edit job criteria in the control panel
3. Drag & drop your resume files
4. Click "Analyze & Rank Candidates"

---

## 📊 Understanding the Results

### Score Breakdown

Each candidate receives four scores:

1. **Total Score** (0-100%): Overall match quality
2. **Skills Score**: Match against required/preferred skills
3. **Experience Score**: Years of experience vs. requirement
4. **Education Score**: Match against education requirements

### Ranking Algorithm

Default weights:
- Required Skills: 40%
- Preferred Skills: 20%
- Experience: 25%
- Education: 15%

### Skill Matching

The system uses intelligent matching:
- Case-insensitive
- Partial matches (e.g., "machine learning" matches "ML")
- Handles variations (hyphens, underscores, etc.)

---

## 🎯 Common Use Cases

### 1. Screen Candidates for Technical Positions

```json
{
  "title": "Senior Full-Stack Developer",
  "required_skills": ["javascript", "react", "node.js", "sql"],
  "preferred_skills": ["typescript", "aws", "docker"],
  "min_years_experience": 5
}
```

### 2. Find Data Science Talent

```json
{
  "title": "Data Scientist",
  "required_skills": ["python", "machine learning", "statistics", "sql"],
  "preferred_skills": ["tensorflow", "pytorch", "aws"],
  "min_years_experience": 3,
  "education_requirements": ["master", "phd", "data science"]
}
```

### 3. Entry-Level Positions

```json
{
  "title": "Junior Developer",
  "required_skills": ["python", "git", "sql"],
  "preferred_skills": ["django", "react"],
  "min_years_experience": 0,
  "weights": {
    "required_skills": 0.35,
    "preferred_skills": 0.15,
    "experience": 0.15,
    "education": 0.35
  }
}
```

---

## 🔧 Customization Tips

### Adjust Scoring Weights

Emphasize skills over experience:
```json
{
  "weights": {
    "required_skills": 0.50,
    "preferred_skills": 0.25,
    "experience": 0.15,
    "education": 0.10
  }
}
```

### Focus on Education

For research or academic positions:
```json
{
  "weights": {
    "required_skills": 0.30,
    "preferred_skills": 0.15,
    "experience": 0.20,
    "education": 0.35
  }
}
```

---

## 📁 Project Files

- `resume_parser.py` - Resume parsing engine
- `candidate_ranker.py` - Ranking algorithm
- `main.py` - Command-line interface
- `demo.py` - Demo with sample data
- `web_interface.html` - Interactive dashboard
- `README.md` - Complete documentation

---

## 💡 Tips for Best Results

### 1. Resume Quality
- Use standard resume formats (PDF or DOCX)
- Include clear section headers (Skills, Experience, Education)
- List skills explicitly

### 2. Job Criteria
- Be specific with required skills
- Use common skill names (e.g., "javascript" not "JS")
- Set realistic experience requirements

### 3. Skill Keywords
- Use lowercase in job criteria
- Include variations (e.g., both "postgresql" and "postgres")
- Add domain-specific skills to resume_parser.py if needed

---

## 🐛 Troubleshooting

### "No module named 'pdfplumber'"
```bash
pip install pdfplumber --break-system-packages
```

### Resume not parsing correctly
- Check if file is PDF or DOCX
- Ensure file is not password-protected
- Try opening file manually to verify it's not corrupted

### Low scores across all candidates
- Review job criteria (might be too strict)
- Check if skill names match what's in resumes
- Adjust scoring weights

---

## 🎓 Next Steps

1. **Explore the Code**: All modules are well-commented
2. **Customize**: Add your own skill categories or scoring logic
3. **Integrate**: Use JSON output in your existing systems
4. **Extend**: Add database storage, email notifications, etc.

---

## 📞 Need Help?

- Read the full README.md
- Check the demo output
- Examine the sample resumes in demo_resumes/
- Review the generated ranking_results.json

---

**Happy Recruiting! 🎯**

Built with Python, NLP, and modern web technologies.
