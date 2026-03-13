#!/usr/bin/env python3
"""
Demo Script for Resume Ranking System
Generates sample resumes and demonstrates the system's capabilities
"""

import os
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from resume_parser import ResumeParser
from candidate_ranker import CandidateRanker, JobCriteria


# Sample resume data
SAMPLE_RESUMES = [
    {
        "name": "Sarah Chen",
        "email": "sarah.chen@email.com",
        "phone": "+1 (555) 123-4567",
        "summary": "Senior Python Developer with 7 years of experience in building scalable web applications.",
        "skills": [
            "Python", "Django", "Flask", "PostgreSQL", "MySQL", "REST API",
            "Docker", "Kubernetes", "AWS", "Git", "CI/CD", "Redis"
        ],
        "experience": [
            "Senior Software Engineer at TechCorp (2020-Present)",
            "Developed microservices architecture using Django and Docker",
            "Led team of 5 developers on cloud migration project",
            "",
            "Python Developer at StartupXYZ (2017-2020)",
            "Built REST APIs serving 1M+ requests per day",
            "Implemented CI/CD pipeline reducing deployment time by 60%"
        ],
        "education": [
            "M.S. Computer Science - Stanford University (2017)",
            "B.S. Computer Engineering - UC Berkeley (2015)"
        ]
    },
    {
        "name": "Michael Rodriguez",
        "email": "m.rodriguez@email.com",
        "phone": "+1 (555) 234-5678",
        "summary": "Full-stack developer with 6 years of experience in Python and modern web technologies.",
        "skills": [
            "Python", "Django", "JavaScript", "React", "PostgreSQL", "MongoDB",
            "AWS", "Docker", "Git", "REST API", "GraphQL"
        ],
        "experience": [
            "Lead Developer at WebSolutions Inc (2019-Present)",
            "Architected and deployed cloud-based applications on AWS",
            "Mentored junior developers and conducted code reviews",
            "",
            "Software Engineer at DigitalAgency (2016-2019)",
            "Developed Django applications for enterprise clients",
            "Integrated third-party APIs and payment gateways"
        ],
        "education": [
            "B.S. Software Engineering - MIT (2016)",
            "Minor in Data Science"
        ]
    },
    {
        "name": "Emily Watson",
        "email": "emily.watson@email.com",
        "phone": "+1 (555) 345-6789",
        "summary": "Python developer passionate about clean code and test-driven development.",
        "skills": [
            "Python", "Flask", "SQLAlchemy", "PostgreSQL", "Docker",
            "Git", "Linux", "REST API", "Unit Testing", "Agile"
        ],
        "experience": [
            "Python Developer at CloudTech (2019-Present)",
            "Built microservices using Flask and Docker",
            "Implemented automated testing increasing code coverage to 90%",
            "",
            "Junior Developer at CodeFactory (2018-2019)",
            "Contributed to open-source Python projects",
            "Participated in agile development practices"
        ],
        "education": [
            "B.S. Computer Science - University of Washington (2018)"
        ]
    },
    {
        "name": "David Kim",
        "email": "david.kim@email.com",
        "phone": "+1 (555) 456-7890",
        "summary": "Experienced software engineer specializing in backend development and cloud infrastructure.",
        "skills": [
            "Python", "Django", "Node.js", "PostgreSQL", "MySQL",
            "AWS", "Terraform", "Jenkins", "Git", "REST API"
        ],
        "experience": [
            "Senior Backend Engineer at FinTech Solutions (2018-Present)",
            "Designed and implemented RESTful APIs for financial applications",
            "Optimized database queries reducing response time by 40%",
            "",
            "Software Developer at Enterprise Systems (2016-2018)",
            "Developed Django applications for internal tools",
            "Automated deployment processes using Jenkins"
        ],
        "education": [
            "M.S. Software Engineering - Carnegie Mellon (2016)",
            "B.S. Computer Science - UCLA (2014)"
        ]
    },
    {
        "name": "Jennifer Martinez",
        "email": "j.martinez@email.com",
        "phone": "+1 (555) 567-8901",
        "summary": "Junior Python developer eager to grow and learn new technologies.",
        "skills": [
            "Python", "Flask", "SQL", "PostgreSQL", "Git",
            "HTML", "CSS", "JavaScript", "Linux"
        ],
        "experience": [
            "Junior Python Developer at StartupHub (2021-Present)",
            "Developed REST API endpoints using Flask",
            "Participated in code reviews and agile ceremonies",
            "",
            "Intern at TechLabs (2020-2021)",
            "Assisted in building internal tools with Python",
            "Learned version control and collaborative development"
        ],
        "education": [
            "B.S. Computer Science - University of Texas (2020)"
        ]
    }
]


def create_sample_pdf_resume(resume_data, output_path):
    """Create a sample PDF resume"""
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter
    y_position = height - 50
    
    # Name (large, bold)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, y_position, resume_data["name"])
    y_position -= 25
    
    # Contact info
    c.setFont("Helvetica", 11)
    c.drawString(50, y_position, f"{resume_data['email']} | {resume_data['phone']}")
    y_position -= 30
    
    # Summary
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_position, "PROFESSIONAL SUMMARY")
    y_position -= 15
    c.setFont("Helvetica", 10)
    
    # Wrap text
    summary_lines = [resume_data["summary"][i:i+80] for i in range(0, len(resume_data["summary"]), 80)]
    for line in summary_lines:
        c.drawString(50, y_position, line)
        y_position -= 12
    y_position -= 10
    
    # Skills
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_position, "TECHNICAL SKILLS")
    y_position -= 15
    c.setFont("Helvetica", 10)
    skills_text = ", ".join(resume_data["skills"])
    # Wrap skills
    skills_lines = [skills_text[i:i+90] for i in range(0, len(skills_text), 90)]
    for line in skills_lines:
        c.drawString(50, y_position, line)
        y_position -= 12
    y_position -= 10
    
    # Experience
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_position, "PROFESSIONAL EXPERIENCE")
    y_position -= 15
    c.setFont("Helvetica", 10)
    for exp in resume_data["experience"]:
        if exp:
            if y_position < 100:  # Check if we need a new page
                c.showPage()
                y_position = height - 50
            c.drawString(50, y_position, exp)
            y_position -= 12
    y_position -= 10
    
    # Education
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_position, "EDUCATION")
    y_position -= 15
    c.setFont("Helvetica", 10)
    for edu in resume_data["education"]:
        c.drawString(50, y_position, edu)
        y_position -= 12
    
    c.save()


def generate_sample_resumes(output_dir="demo_resumes"):
    """Generate sample PDF resumes"""
    Path(output_dir).mkdir(exist_ok=True)
    
    print(f"\n{'='*60}")
    print("GENERATING SAMPLE RESUMES")
    print(f"{'='*60}\n")
    
    for resume_data in SAMPLE_RESUMES:
        filename = f"{resume_data['name'].replace(' ', '_')}.pdf"
        filepath = os.path.join(output_dir, filename)
        create_sample_pdf_resume(resume_data, filepath)
        print(f"✓ Created: {filename}")
    
    print(f"\n✓ Successfully generated {len(SAMPLE_RESUMES)} sample resumes in '{output_dir}/' directory\n")
    return output_dir


def run_demo():
    """Run complete demo of the system"""
    print("\n" + "="*60)
    print("RESUME RANKING SYSTEM - DEMO")
    print("="*60 + "\n")
    
    # Step 1: Generate sample resumes
    resume_dir = generate_sample_resumes()
    
    # Step 2: Set up job criteria
    print(f"{'='*60}")
    print("SETTING UP JOB CRITERIA")
    print(f"{'='*60}\n")
    
    criteria = JobCriteria(
        title="Senior Python Developer",
        required_skills=["python", "django", "postgresql", "rest api"],
        preferred_skills=["docker", "aws", "redis"],
        min_years_experience=5,
        education_requirements=["bachelor", "computer science"]
    )
    
    print(f"Position: {criteria.title}")
    print(f"Required Skills: {', '.join(criteria.required_skills)}")
    print(f"Preferred Skills: {', '.join(criteria.preferred_skills)}")
    print(f"Minimum Experience: {criteria.min_years_experience} years")
    print(f"Education: {', '.join(criteria.education_requirements)}\n")
    
    # Step 3: Parse resumes
    print(f"{'='*60}")
    print("PARSING RESUMES")
    print(f"{'='*60}\n")
    
    parser = ResumeParser()
    candidates = parser.parse_multiple_resumes(resume_dir)
    
    print(f"\n✓ Successfully parsed {len(candidates)} resumes\n")
    
    # Step 4: Rank candidates
    print(f"{'='*60}")
    print("RANKING CANDIDATES")
    print(f"{'='*60}\n")
    
    ranker = CandidateRanker(criteria)
    ranked_candidates = ranker.rank_candidates(candidates)
    
    # Step 5: Display results
    print(f"\n{'='*80}")
    print(f"RANKING RESULTS - TOP {len(ranked_candidates)} CANDIDATES")
    print(f"{'='*80}\n")
    
    print(f"{'Rank':<6} {'Name':<25} {'Score':<8} {'Skills':<8} {'Exp':<8} {'Edu':<8}")
    print(f"{'-'*6} {'-'*25} {'-'*8} {'-'*8} {'-'*8} {'-'*8}")
    
    for candidate in ranked_candidates:
        print(f"{candidate.rank:<6} "
              f"{candidate.candidate_name[:24]:<25} "
              f"{candidate.total_score:<8.2f} "
              f"{candidate.skills_score:<8.2f} "
              f"{candidate.experience_score:<8.2f} "
              f"{candidate.education_score:<8.2f}")
    
    # Step 6: Detailed breakdown
    print(f"\n{'='*80}")
    print("DETAILED BREAKDOWN - TOP 3 CANDIDATES")
    print(f"{'='*80}\n")
    
    for candidate in ranked_candidates[:3]:
        print(f"\n{candidate.rank}. {candidate.candidate_name}")
        print(f"   Email: {candidate.candidate_email}")
        print(f"   Total Score: {candidate.total_score}%")
        print(f"   Component Scores: Skills={candidate.skills_score}%, "
              f"Experience={candidate.experience_score}%, Education={candidate.education_score}%")
        print(f"   ✓ Matched Required Skills ({len(candidate.matched_required_skills)}): "
              f"{', '.join(candidate.matched_required_skills) if candidate.matched_required_skills else 'None'}")
        print(f"   ✓ Matched Preferred Skills ({len(candidate.matched_preferred_skills)}): "
              f"{', '.join(candidate.matched_preferred_skills) if candidate.matched_preferred_skills else 'None'}")
        print(f"   ✗ Missing Required Skills ({len(candidate.missing_required_skills)}): "
              f"{', '.join(candidate.missing_required_skills) if candidate.missing_required_skills else 'None'}")
    
    # Step 7: Export results
    output_file = "demo_ranking_results.json"
    ranker.export_ranking_report(candidates, output_file)
    print(f"\n\n✓ Results exported to: {output_file}")
    
    print(f"\n{'='*60}")
    print("DEMO COMPLETED SUCCESSFULLY!")
    print(f"{'='*60}\n")
    print("Next steps:")
    print("1. Check the 'demo_resumes/' directory to see generated sample resumes")
    print("2. View 'demo_ranking_results.json' for detailed JSON output")
    print("3. Open 'web_interface.html' in your browser for the interactive dashboard")
    print("4. Try with your own resumes using: python main.py --resumes ./resumes --criteria job_criteria_example.json\n")


if __name__ == "__main__":
    try:
        run_demo()
    except Exception as e:
        print(f"\n✗ Error running demo: {e}")
        import traceback
        traceback.print_exc()
