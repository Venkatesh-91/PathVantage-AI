from pydantic import BaseModel
from typing import List, Dict, Optional

class SkillInput(BaseModel):
    skills: List[str]

class LearningStep(BaseModel):
    title: str
    description: str
    resources: List[Dict[str, str]]

class RoadmapPhase(BaseModel):
    phase: str
    duration: str
    focus: str
    steps: List[LearningStep]

class CareerPath(BaseModel):
    title: str
    match_score: float
    description: str
    missing_skills: List[str]
    readiness_score: float
    domain_scores: Dict[str, float]
    interview_questions: List[Dict[str, str]]
    # Phase 3 Fields
    certifications: List[Dict[str, str]] = []
    portfolio_projects: List[Dict[str, str]] = []
    market_data: Dict[str, str] = {}
    resume_verbs: List[str] = []
    roadmap: List[RoadmapPhase]

class AnalysisResult(BaseModel):
    user_skills: List[str]
    recommended_careers: List[CareerPath]
