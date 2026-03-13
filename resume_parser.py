"""
Resume Parser Module
Extracts structured information from resumes using NLP techniques
"""

import re
from typing import Dict, List, Optional, Tuple
from pathlib import Path
import pdfplumber
from docx import Document
import json


class ResumeParser:
    """Parse and extract structured data from resumes"""
    
    def __init__(self):
        # Common skill keywords to detect
        self.skill_keywords = {
            'programming': [
                'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 
                'swift', 'kotlin', 'go', 'rust', 'typescript', 'scala', 'r',
                'html', 'css', 'sql', 'nosql', 'react', 'angular', 'vue',
                'node.js', 'django', 'flask', 'spring', 'asp.net'
            ],
            'data_science': [
                'machine learning', 'deep learning', 'nlp', 'computer vision',
                'tensorflow', 'pytorch', 'scikit-learn', 'pandas', 'numpy',
                'data analysis', 'statistics', 'neural networks', 'ai',
                'data mining', 'big data', 'hadoop', 'spark'
            ],
            'cloud': [
                'aws', 'azure', 'gcp', 'google cloud', 'docker', 'kubernetes',
                'devops', 'ci/cd', 'jenkins', 'terraform', 'ansible'
            ],
            'database': [
                'mysql', 'postgresql', 'mongodb', 'redis', 'oracle', 'sql server',
                'dynamodb', 'cassandra', 'elasticsearch'
            ],
            'soft_skills': [
                'leadership', 'communication', 'teamwork', 'problem solving',
                'project management', 'agile', 'scrum', 'collaboration'
            ]
        }
        
        # Education keywords
        self.education_keywords = [
            'bachelor', 'master', 'phd', 'doctorate', 'mba', 'b.sc', 'm.sc',
            'b.tech', 'm.tech', 'b.e', 'm.e', 'computer science', 'engineering',
            'university', 'college', 'institute', 'degree'
        ]
        
        # Experience indicators
        self.experience_keywords = [
            'experience', 'work history', 'employment', 'professional experience',
            'career', 'positions held'
        ]
    
    def extract_text_from_pdf(self, filepath: str) -> str:
        """Extract text from PDF resume"""
        text = ""
        try:
            with pdfplumber.open(filepath) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
        return text
    
    def extract_text_from_docx(self, filepath: str) -> str:
        """Extract text from DOCX resume"""
        text = ""
        try:
            doc = Document(filepath)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        except Exception as e:
            print(f"Error extracting text from DOCX: {e}")
        return text
    
    def extract_text(self, filepath: str) -> str:
        """Extract text from resume (PDF or DOCX)"""
        filepath = Path(filepath)
        if filepath.suffix.lower() == '.pdf':
            return self.extract_text_from_pdf(str(filepath))
        elif filepath.suffix.lower() in ['.docx', '.doc']:
            return self.extract_text_from_docx(str(filepath))
        else:
            raise ValueError(f"Unsupported file format: {filepath.suffix}")
    
    def extract_email(self, text: str) -> Optional[str]:
        """Extract email address from text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        return emails[0] if emails else None
    
    def extract_phone(self, text: str) -> Optional[str]:
        """Extract phone number from text"""
        # Matches various phone formats
        phone_patterns = [
            r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\+?\d{10,}',
        ]
        for pattern in phone_patterns:
            phones = re.findall(pattern, text)
            if phones:
                return phones[0]
        return None
    
    def extract_name(self, text: str) -> Optional[str]:
        """Extract candidate name (usually first line or near top)"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if lines:
            # Take first non-empty line as name (common resume format)
            first_line = lines[0]
            # Check if it looks like a name (not email, phone, etc.)
            if not re.search(r'[@\d]', first_line) and len(first_line.split()) <= 4:
                return first_line
        return None
    
    def extract_skills(self, text: str) -> Dict[str, List[str]]:
        """Extract skills from resume text"""
        text_lower = text.lower()
        found_skills = {}
        
        for category, skills in self.skill_keywords.items():
            category_skills = []
            for skill in skills:
                # Use word boundaries for better matching
                pattern = r'\b' + re.escape(skill) + r'\b'
                if re.search(pattern, text_lower):
                    category_skills.append(skill)
            if category_skills:
                found_skills[category] = category_skills
        
        return found_skills
    
    def extract_education(self, text: str) -> List[str]:
        """Extract education information"""
        text_lower = text.lower()
        education = []
        
        # Find education section
        lines = text.split('\n')
        in_education_section = False
        
        for i, line in enumerate(lines):
            line_lower = line.lower()
            
            # Check if we're entering education section
            if any(keyword in line_lower for keyword in ['education', 'academic', 'qualification']):
                in_education_section = True
                continue
            
            # Check if we're leaving education section
            if in_education_section and any(keyword in line_lower for keyword in self.experience_keywords):
                break
            
            # Extract education entries
            if in_education_section or any(edu_word in line_lower for edu_word in self.education_keywords):
                if line.strip() and len(line.strip()) > 10:
                    education.append(line.strip())
        
        return education[:5]  # Limit to first 5 entries
    
    def extract_years_of_experience(self, text: str) -> Optional[float]:
        """Estimate years of experience from resume"""
        # Look for explicit mentions
        patterns = [
            r'(\d+)\+?\s*years?\s+(?:of\s+)?experience',
            r'experience:\s*(\d+)\+?\s*years?',
            r'(\d+)\+?\s*years?\s+in\s+(?:the\s+)?(?:field|industry)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text.lower())
            if matches:
                return float(matches[0])
        
        # Try to extract years from work history dates
        year_pattern = r'\b(19|20)\d{2}\b'
        years = [int(year) for year in re.findall(year_pattern, text)]
        if len(years) >= 2:
            years.sort()
            # Approximate experience as difference between oldest and newest year
            return float(years[-1] - years[0])
        
        return None
    
    def parse_resume(self, filepath: str) -> Dict:
        """Parse complete resume and return structured data"""
        text = self.extract_text(filepath)
        
        resume_data = {
            'filepath': filepath,
            'name': self.extract_name(text),
            'email': self.extract_email(text),
            'phone': self.extract_phone(text),
            'skills': self.extract_skills(text),
            'education': self.extract_education(text),
            'years_of_experience': self.extract_years_of_experience(text),
            'raw_text': text
        }
        
        return resume_data
    
    def parse_multiple_resumes(self, directory: str) -> List[Dict]:
        """Parse all resumes in a directory"""
        directory_path = Path(directory)
        resumes = []
        
        for file in directory_path.glob('*'):
            if file.suffix.lower() in ['.pdf', '.docx', '.doc']:
                try:
                    resume_data = self.parse_resume(str(file))
                    resumes.append(resume_data)
                    print(f"Successfully parsed: {file.name}")
                except Exception as e:
                    print(f"Error parsing {file.name}: {e}")
        
        return resumes


if __name__ == "__main__":
    # Test the parser
    parser = ResumeParser()
    print("Resume Parser initialized successfully!")
    print(f"Tracking {sum(len(skills) for skills in parser.skill_keywords.values())} skill keywords")
