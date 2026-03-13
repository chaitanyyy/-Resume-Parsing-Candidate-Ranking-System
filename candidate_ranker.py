"""
Candidate Ranking Module
Scores and ranks candidates based on job requirements
"""

from typing import Dict, List, Tuple
import json
from dataclasses import dataclass, asdict


@dataclass
class JobCriteria:
    """Job requirements and criteria for ranking"""
    title: str
    required_skills: List[str]
    preferred_skills: List[str] = None
    min_years_experience: float = 0
    education_requirements: List[str] = None
    weights: Dict[str, float] = None
    
    def __post_init__(self):
        if self.preferred_skills is None:
            self.preferred_skills = []
        if self.education_requirements is None:
            self.education_requirements = []
        if self.weights is None:
            # Default weights
            self.weights = {
                'required_skills': 0.40,
                'preferred_skills': 0.20,
                'experience': 0.25,
                'education': 0.15
            }


@dataclass
class CandidateScore:
    """Scoring breakdown for a candidate"""
    candidate_name: str
    candidate_email: str
    total_score: float
    skills_score: float
    experience_score: float
    education_score: float
    matched_required_skills: List[str]
    matched_preferred_skills: List[str]
    missing_required_skills: List[str]
    rank: int = 0
    
    def to_dict(self):
        return asdict(self)


class CandidateRanker:
    """Rank candidates based on job criteria"""
    
    def __init__(self, job_criteria: JobCriteria):
        self.criteria = job_criteria
    
    def normalize_skill(self, skill: str) -> str:
        """Normalize skill name for comparison"""
        return skill.lower().strip().replace('-', ' ').replace('_', ' ')
    
    def calculate_skills_match(self, candidate_skills: Dict[str, List[str]], 
                              required_skills: List[str], 
                              preferred_skills: List[str]) -> Tuple[float, List[str], List[str], List[str]]:
        """
        Calculate skill match score
        Returns: (score, matched_required, matched_preferred, missing_required)
        """
        # Flatten all candidate skills
        all_candidate_skills = []
        for skill_list in candidate_skills.values():
            all_candidate_skills.extend([self.normalize_skill(s) for s in skill_list])
        
        # Normalize required and preferred skills
        norm_required = [self.normalize_skill(s) for s in required_skills]
        norm_preferred = [self.normalize_skill(s) for s in preferred_skills]
        
        # Calculate matches
        matched_required = []
        missing_required = []
        
        for req_skill in norm_required:
            # Check for exact or partial matches
            found = False
            for cand_skill in all_candidate_skills:
                if req_skill in cand_skill or cand_skill in req_skill:
                    matched_required.append(req_skill)
                    found = True
                    break
            if not found:
                missing_required.append(req_skill)
        
        matched_preferred = []
        for pref_skill in norm_preferred:
            for cand_skill in all_candidate_skills:
                if pref_skill in cand_skill or cand_skill in pref_skill:
                    matched_preferred.append(pref_skill)
                    break
        
        # Calculate score
        required_score = len(matched_required) / len(norm_required) if norm_required else 1.0
        preferred_score = len(matched_preferred) / len(norm_preferred) if norm_preferred else 0.0
        
        # Weight: 70% required, 30% preferred
        combined_score = (required_score * 0.7) + (preferred_score * 0.3)
        
        return combined_score, matched_required, matched_preferred, missing_required
    
    def calculate_experience_score(self, candidate_years: float) -> float:
        """Calculate experience score"""
        if candidate_years is None:
            return 0.5  # Unknown experience gets neutral score
        
        min_required = self.criteria.min_years_experience
        
        if candidate_years >= min_required:
            # Score based on how much they exceed minimum (with diminishing returns)
            excess_years = candidate_years - min_required
            # Cap at 200% of requirement for max score
            return min(1.0, 0.8 + (excess_years / (min_required * 2)) * 0.2)
        else:
            # Penalty for not meeting minimum
            return candidate_years / min_required if min_required > 0 else 0.5
    
    def calculate_education_score(self, candidate_education: List[str]) -> float:
        """Calculate education score"""
        if not self.criteria.education_requirements:
            return 1.0  # No requirements means full score
        
        if not candidate_education:
            return 0.0  # No education info means no score
        
        # Combine all education text
        education_text = ' '.join(candidate_education).lower()
        
        # Check for matches
        matches = 0
        for requirement in self.criteria.education_requirements:
            if requirement.lower() in education_text:
                matches += 1
        
        return matches / len(self.criteria.education_requirements)
    
    def score_candidate(self, candidate: Dict) -> CandidateScore:
        """Score a single candidate against job criteria"""
        # Calculate component scores
        skills_score, matched_req, matched_pref, missing_req = self.calculate_skills_match(
            candidate.get('skills', {}),
            self.criteria.required_skills,
            self.criteria.preferred_skills
        )
        
        experience_score = self.calculate_experience_score(
            candidate.get('years_of_experience')
        )
        
        education_score = self.calculate_education_score(
            candidate.get('education', [])
        )
        
        # Calculate weighted total score
        weights = self.criteria.weights
        total_score = (
            (skills_score * (weights['required_skills'] + weights['preferred_skills'])) +
            (experience_score * weights['experience']) +
            (education_score * weights['education'])
        )
        
        return CandidateScore(
            candidate_name=candidate.get('name', 'Unknown'),
            candidate_email=candidate.get('email', 'N/A'),
            total_score=round(total_score * 100, 2),  # Convert to percentage
            skills_score=round(skills_score * 100, 2),
            experience_score=round(experience_score * 100, 2),
            education_score=round(education_score * 100, 2),
            matched_required_skills=matched_req,
            matched_preferred_skills=matched_pref,
            missing_required_skills=missing_req
        )
    
    def rank_candidates(self, candidates: List[Dict]) -> List[CandidateScore]:
        """Score and rank all candidates"""
        scored_candidates = []
        
        for candidate in candidates:
            try:
                score = self.score_candidate(candidate)
                scored_candidates.append(score)
            except Exception as e:
                print(f"Error scoring candidate {candidate.get('name', 'Unknown')}: {e}")
        
        # Sort by total score (descending)
        scored_candidates.sort(key=lambda x: x.total_score, reverse=True)
        
        # Assign ranks
        for i, candidate in enumerate(scored_candidates, 1):
            candidate.rank = i
        
        return scored_candidates
    
    def get_top_candidates(self, candidates: List[Dict], top_n: int = 10) -> List[CandidateScore]:
        """Get top N candidates"""
        ranked = self.rank_candidates(candidates)
        return ranked[:top_n]
    
    def export_ranking_report(self, candidates: List[Dict], output_file: str = 'ranking_report.json'):
        """Export detailed ranking report to JSON"""
        ranked = self.rank_candidates(candidates)
        
        report = {
            'job_title': self.criteria.title,
            'total_candidates': len(candidates),
            'ranking_date': None,  # Could add datetime if needed
            'criteria': {
                'required_skills': self.criteria.required_skills,
                'preferred_skills': self.criteria.preferred_skills,
                'min_years_experience': self.criteria.min_years_experience,
                'education_requirements': self.criteria.education_requirements
            },
            'ranked_candidates': [candidate.to_dict() for candidate in ranked]
        }
        
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        return output_file


if __name__ == "__main__":
    # Example usage
    criteria = JobCriteria(
        title="Senior Python Developer",
        required_skills=["python", "django", "postgresql", "rest api"],
        preferred_skills=["docker", "aws", "react"],
        min_years_experience=5,
        education_requirements=["bachelor", "computer science"]
    )
    
    print(f"Job Criteria: {criteria.title}")
    print(f"Required Skills: {', '.join(criteria.required_skills)}")
    print(f"Scoring Weights: {criteria.weights}")
