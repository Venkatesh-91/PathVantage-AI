from typing import List, Dict, Any
from .resource_matcher import get_resources_for_skill

def generate_roadmap(target_career: str, missing_skills: List[str]) -> List[Dict[str, Any]]:
    """
    Generates a personalized, 4-phase learning roadmap based on missing skills.
    Integrates specific book and YouTube resource recommendations.
    """
    if not missing_skills:
        return [
            {
                "phase": "Phase 1: Polish & Networking",
                "duration": "1-2 Weeks",
                "focus": "Refining your professional presence",
                "steps": [
                    {
                        "title": "Resume Review",
                        "description": "Tailor your resume for the target role.",
                        "resources": [{"type": "link", "label": "Google: Resume Best Practices 2024", "url": "https://www.google.com/search?q=professional+resume+best+practices+2024"}]
                    },
                    {
                        "title": "Networking Strategy",
                        "description": "Connect with professionals in the field.",
                        "resources": [{"type": "link", "label": "LinkedIn: Networking Guide", "url": "https://www.linkedin.com/business/talent/blog/talent-acquisition/how-to-network-on-linkedin"}]
                    }
                ]
            }
        ]

    roadmap = []
    num_skills = len(missing_skills)
    
    # Phase 1: Foundation
    p1_skills = missing_skills[:max(1, num_skills // 3)]
    roadmap.append({
        "phase": "Phase 1: Foundation",
        "duration": "1-2 Months",
        "focus": "Core concepts and basics",
        "steps": [
            {
                "title": f"Learn {skill.title()}",
                "description": f"Master the fundamentals of {skill}.",
                "resources": get_resources_for_skill(skill)
            } for skill in p1_skills
        ]
    })
    
    remaining = missing_skills[len(p1_skills):]
    
    # Phase 2: Intermediate
    if remaining:
        p2_skills = remaining[:max(1, len(remaining) // 2)]
        roadmap.append({
            "phase": "Phase 2: Intermediate Application",
            "duration": "2-3 Months",
            "focus": "Applying skills in small projects",
            "steps": [
                {
                    "title": f"Build with {skill.title()}",
                    "description": f"Create mini-projects utilizing {skill}.",
                    "resources": get_resources_for_skill(skill)
                } for skill in p2_skills
            ]
        })
        
        remaining = remaining[len(p2_skills):]
        
    # Phase 3: Advanced
    if remaining:
        roadmap.append({
            "phase": "Phase 3: Advanced Mastery",
            "duration": "1-2 Months",
            "focus": "Complex problems and integration",
            "steps": [
                {
                    "title": f"Master {skill.title()}",
                    "description": f"Deep dive into advanced topics for {skill}.",
                    "resources": get_resources_for_skill(skill)
                } for skill in remaining
            ]
        })
        
    # Phase 4: Capstone (Always add this)
    roadmap.append({
        "phase": "Phase 4: Portfolio Capstone",
        "duration": "1 Month",
        "focus": "Building a comprehensive final project",
        "steps": [
            {
                "title": f"{target_career} Portfolio Project",
                "description": "Integrate all newly learned skills into a single, polished project to show employers.",
                "resources": [
                    {"type": "link", "label": "Personal GitHub", "url": "https://github.com/"},
                    {"type": "link", "label": "Portfolio Website", "url": "https://www.google.com/search?q=how+to+build+a+portfolio+website"}
                ]
            }
        ]
    })
        
    return roadmap
