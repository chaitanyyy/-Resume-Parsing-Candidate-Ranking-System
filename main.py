"""
Resume Ranking System - Main Application
Complete pipeline for parsing resumes and ranking candidates
"""

import argparse
import json
from pathlib import Path
from typing import List, Dict
import sys
import os

from resume_parser import ResumeParser
from candidate_ranker import CandidateRanker, JobCriteria


class ResumeRankingSystem:
    """Main system orchestrating resume parsing and candidate ranking"""
    
    def __init__(self):
        self.parser = ResumeParser()
        self.ranker = None
        self.candidates = []
    
    def load_job_criteria_from_file(self, filepath: str) -> JobCriteria:
        """Load job criteria from JSON file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        return JobCriteria(
            title=data.get('title', 'Position'),
            required_skills=data.get('required_skills', []),
            preferred_skills=data.get('preferred_skills', []),
            min_years_experience=data.get('min_years_experience', 0),
            education_requirements=data.get('education_requirements', []),
            weights=data.get('weights')
        )
    
    def create_sample_job_criteria(self, output_file: str = 'job_criteria_template.json'):
        """Create a sample job criteria template"""
        template = {
            "title": "Senior Software Engineer",
            "required_skills": [
                "python",
                "java",
                "sql",
                "rest api",
                "git"
            ],
            "preferred_skills": [
                "docker",
                "kubernetes",
                "aws",
                "react",
                "machine learning"
            ],
            "min_years_experience": 5,
            "education_requirements": [
                "bachelor",
                "computer science",
                "engineering"
            ],
            "weights": {
                "required_skills": 0.40,
                "preferred_skills": 0.20,
                "experience": 0.25,
                "education": 0.15
            }
        }
        
        with open(output_file, 'w') as f:
            json.dump(template, f, indent=2)
        
        print(f"✓ Sample job criteria template created: {output_file}")
        print(f"\nNext steps:")
        print(f"  1. Edit {output_file} with your job requirements")
        print(f"  2. Create a './resumes' folder with resume files (PDF/DOCX)")
        print(f"  3. Run: python main.py --resumes ./resumes --criteria {output_file}")
        return output_file
    
    def parse_resumes(self, resume_directory: str) -> List[Dict]:
        """Parse all resumes from directory"""
        print(f"\n{'='*60}")
        print(f"PARSING RESUMES FROM: {resume_directory}")
        print(f"{'='*60}\n")
        
        self.candidates = self.parser.parse_multiple_resumes(resume_directory)
        
        print(f"\n✓ Successfully parsed {len(self.candidates)} resumes\n")
        return self.candidates
    
    def set_job_criteria(self, criteria: JobCriteria):
        """Set job criteria for ranking"""
        self.ranker = CandidateRanker(criteria)
        
        print(f"\n{'='*60}")
        print(f"JOB CRITERIA SET: {criteria.title}")
        print(f"{'='*60}")
        print(f"Required Skills: {', '.join(criteria.required_skills)}")
        print(f"Preferred Skills: {', '.join(criteria.preferred_skills)}")
        print(f"Min Experience: {criteria.min_years_experience} years")
        print(f"Education: {', '.join(criteria.education_requirements)}")
        print(f"{'='*60}\n")
    
    def rank_candidates(self, top_n: int = None):
        """Rank candidates and display results"""
        if not self.ranker:
            raise ValueError("Job criteria not set. Call set_job_criteria() first.")
        
        if not self.candidates:
            raise ValueError("No candidates to rank. Call parse_resumes() first.")
        
        print(f"\n{'='*60}")
        print(f"RANKING CANDIDATES")
        print(f"{'='*60}\n")
        
        ranked = self.ranker.rank_candidates(self.candidates)
        
        if top_n:
            ranked = ranked[:top_n]
        
        return ranked
    
    def display_ranking_results(self, ranked_candidates: List, detailed: bool = False):
        """Display ranking results in a formatted table"""
        print(f"\n{'='*80}")
        print(f"RANKING RESULTS - TOP {len(ranked_candidates)} CANDIDATES")
        print(f"{'='*80}\n")
        
        # Header
        print(f"{'Rank':<6} {'Name':<25} {'Score':<8} {'Skills':<8} {'Exp':<8} {'Edu':<8}")
        print(f"{'-'*6} {'-'*25} {'-'*8} {'-'*8} {'-'*8} {'-'*8}")
        
        for candidate in ranked_candidates:
            print(f"{candidate.rank:<6} "
                  f"{candidate.candidate_name[:24]:<25} "
                  f"{candidate.total_score:<8.2f} "
                  f"{candidate.skills_score:<8.2f} "
                  f"{candidate.experience_score:<8.2f} "
                  f"{candidate.education_score:<8.2f}")
        
        if detailed:
            print(f"\n{'='*80}")
            print("DETAILED BREAKDOWN")
            print(f"{'='*80}\n")
            
            for candidate in ranked_candidates[:5]:  # Show detailed info for top 5
                print(f"\n{candidate.rank}. {candidate.candidate_name}")
                print(f"   Email: {candidate.candidate_email}")
                print(f"   Total Score: {candidate.total_score}%")
                print(f"   ✓ Matched Required Skills ({len(candidate.matched_required_skills)}): "
                      f"{', '.join(candidate.matched_required_skills) if candidate.matched_required_skills else 'None'}")
                print(f"   ✓ Matched Preferred Skills ({len(candidate.matched_preferred_skills)}): "
                      f"{', '.join(candidate.matched_preferred_skills) if candidate.matched_preferred_skills else 'None'}")
                print(f"   ✗ Missing Required Skills ({len(candidate.missing_required_skills)}): "
                      f"{', '.join(candidate.missing_required_skills) if candidate.missing_required_skills else 'None'}")
    
    def export_results(self, ranked_candidates: List, output_file: str = 'ranking_results.json'):
        """Export ranking results to JSON"""
        self.ranker.export_ranking_report(self.candidates, output_file)
        print(f"\n✓ Results exported to: {output_file}")
    
    def run_complete_pipeline(self, resume_directory: str, criteria_file: str, 
                             top_n: int = 10, detailed: bool = True, 
                             export_file: str = None):
        """Run the complete pipeline from parsing to ranking"""
        # Parse resumes
        self.parse_resumes(resume_directory)
        
        # Load criteria
        criteria = self.load_job_criteria_from_file(criteria_file)
        self.set_job_criteria(criteria)
        
        # Rank candidates
        ranked = self.rank_candidates(top_n)
        
        # Display results
        self.display_ranking_results(ranked, detailed=detailed)
        
        # Export if requested
        if export_file:
            self.export_results(ranked, export_file)
        
        return ranked


def main():
    """Command-line interface"""
    parser = argparse.ArgumentParser(
        description='Resume Parsing and Candidate Ranking System',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Create sample job criteria template
  python main.py --create-template
  
  # Run complete pipeline
  python main.py --resumes ./resumes --criteria job_criteria.json
  
  # Show top 5 candidates with detailed breakdown
  python main.py --resumes ./resumes --criteria job_criteria.json --top 5 --detailed
  
  # Export results to JSON
  python main.py --resumes ./resumes --criteria job_criteria.json --export results.json
        """
    )
    
    parser.add_argument('--resumes', '-r', 
                       help='Directory containing resume files (PDF/DOCX)')
    parser.add_argument('--criteria', '-c', 
                       help='JSON file with job criteria')
    parser.add_argument('--top', '-t', type=int, default=10,
                       help='Number of top candidates to display (default: 10)')
    parser.add_argument('--detailed', '-d', action='store_true',
                       help='Show detailed breakdown of top candidates')
    parser.add_argument('--export', '-e', 
                       help='Export results to JSON file')
    parser.add_argument('--create-template', action='store_true',
                       help='Create sample job criteria template')
    
    args = parser.parse_args()
    
    system = ResumeRankingSystem()
    
    # Handle template creation
    if args.create_template:
        system.create_sample_job_criteria()
        return
    
    # Validate required arguments
    if not args.resumes or not args.criteria:
        parser.print_help()
        print("\n" + "="*70)
        print("ERROR: Missing required arguments!")
        print("="*70)
        print("\n⚠️  You need to provide both --resumes and --criteria arguments.")
        print("\nQuick Start:")
        print("  1. Create a template:  python main.py --create-template")
        print("  2. Create a folder:    mkdir resumes")
        print("  3. Add resume files to the 'resumes' folder")
        print("  4. Run the system:     python main.py --resumes ./resumes --criteria job_criteria_template.json")
        print("="*70)
        sys.exit(1)
    
    # Check if files/directories exist
    if not os.path.exists(args.resumes):
        print(f"\n✗ Error: Resume directory '{args.resumes}' does not exist!")
        print(f"   Create it with: mkdir {args.resumes}")
        sys.exit(1)
    
    if not os.path.exists(args.criteria):
        print(f"\n✗ Error: Criteria file '{args.criteria}' does not exist!")
        print(f"   Create it with: python main.py --create-template")
        sys.exit(1)
    
    # Run pipeline
    try:
        system.run_complete_pipeline(
            resume_directory=args.resumes,
            criteria_file=args.criteria,
            top_n=args.top,
            detailed=args.detailed,
            export_file=args.export
        )
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()