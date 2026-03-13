from typing import List, Dict, Any
from .knowledge_base import CAREERS, get_all_known_skills, SKILL_SYNONYMS

def normalize_skill(skill: str) -> str:
    s = skill.lower().strip()
    return SKILL_SYNONYMS.get(s, s)

def analyze_user_skills(user_skills: List[str]) -> Dict[str, Any]:
    """
    Takes a list of user skills and compares them against all known careers.
    Returns match scores and missing skills for each career.
    """
    normalized_user_skills = set(normalize_skill(s) for s in user_skills)
    
    career_matches = []
    
    for career in CAREERS:
        required_skills = set(career["skills"])
        
        # Calculate intersection and difference
        matched_skills = normalized_user_skills.intersection(required_skills)
        missing_skills = required_skills.difference(normalized_user_skills)
        
        # Calculate match percentage
        if not required_skills:
            match_score = 0.0
        else:
            match_score = len(matched_skills) / len(required_skills)
            
        career_matches.append({
            "title": career["title"],
            "description": career["description"],
            "match_score": round(match_score * 100, 1), # Percentage
            "missing_skills": sorted(list(missing_skills)),
            "matched_skills": sorted(list(matched_skills))
        })
        
    # Sort careers by match score descending
    career_matches.sort(key=lambda x: x["match_score"], reverse=True)
    
    return {
        "user_skills": sorted(list(normalized_user_skills)),
        "career_matches": career_matches
    }
