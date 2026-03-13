from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
import tempfile
from typing import List

from .models import SkillInput, AnalysisResult, CareerPath
from .knowledge_base import CAREERS
from .resume_parser import parse_resume, parse_skills_from_text
from .skill_analyzer import analyze_user_skills
from .recommender import recommender
from .roadmap_generator import generate_roadmap

app = FastAPI(title="AI Career Mentor API")

# Enable CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- API Routes ---

@app.get("/api/careers")
async def get_careers():
    """Returns a list of all available career paths."""
    return [{"title": c["title"], "description": c["description"]} for c in CAREERS]

@app.post("/api/analyze-skills", response_model=AnalysisResult)
async def analyze_skills_endpoint(input_data: SkillInput):
    """Analyzes a manually provided list of skills."""
    return process_analysis(input_data.skills)

@app.post("/api/upload-resume", response_model=AnalysisResult)
async def upload_resume_endpoint(file: UploadFile = File(...)):
    """Parses a PDF resume, extracts skills, and returns the analysis."""
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    # Save uploaded file to a temporary location
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_path = tmp_file.name
            
        # Parse resume for skills
        extracted_skills = parse_resume(tmp_path)
    finally:
        # Clean up temporary file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
            
    if not extracted_skills:
        # Return empty result instead of throwing an error for a resume with no recognized skills
        extracted_skills = []
        
    return process_analysis(extracted_skills)

from .interview_gen import get_skill_domain, get_interview_questions

def process_analysis(skills: List[str]) -> dict:
    """Core logic shared between manual input and resume upload."""
    
    # 1. Base skill gap analysis
    gap_analysis = analyze_user_skills(skills)
    normalized_skills = gap_analysis["user_skills"]
    career_gaps = {c["title"]: c for c in gap_analysis["career_matches"]}
    
    # 2. Get AI Recommendations (top 3)
    recommendations = recommender.recommend(normalized_skills, top_n=3)
    
    final_careers = []
    for rec in recommendations:
        title = rec["title"]
        gap_info = career_gaps[title]
        
        # 3. Phase 2 Enhancements:
        # Calculate Domain Scores for Radar Chart
        domain_scores = {"Frontend": 0, "Backend": 0, "Data": 0, "Data Science": 0, "DevOps": 0, "UI/UX": 0}
        matched_set = set(gap_info["matched_skills"])
        total_career_skills = len(gap_info["matched_skills"]) + len(gap_info["missing_skills"])
        
        for skill in gap_info["matched_skills"]:
            domain = get_skill_domain(skill)
            if domain in domain_scores:
                domain_scores[domain] += 1
                
        # Normalize domain scores to percentage relative to this career's requirements
        # (This makes the chart show where you match vs the career)
        norm_domain_scores = {}
        for d, count in domain_scores.items():
            norm_domain_scores[d] = round((count / max(1, total_career_skills)) * 100, 1)

        # Calculate readiness score (weighted - matching skills are worth more than just 1:1 ratio)
        readiness_score = gap_info["match_score"]
        
        # Get interview questions
        interview_qs = get_interview_questions(title)

        # 4. Phase 3 Enhancements:
        # Extract metadata from knowledge base
        career_meta = next((c for c in CAREERS if c["title"] == title), {})
        
        # 5. Generate Roadmap
        roadmap = generate_roadmap(title, gap_info["missing_skills"])
            
        final_careers.append({
            "title": title,
            "description": rec["description"],
            "match_score": gap_info["match_score"],
            "missing_skills": gap_info["missing_skills"],
            "readiness_score": readiness_score,
            "domain_scores": norm_domain_scores,
            "interview_questions": interview_qs,
            # Phase 3 Fields
            "certifications": career_meta.get("certifications", []),
            "portfolio_projects": career_meta.get("portfolio_projects", []),
            "market_data": career_meta.get("market_data", {}),
            "resume_verbs": career_meta.get("resume_verbs", []),
            "roadmap": roadmap
        })
        
    return {
        "user_skills": normalized_skills,
        "recommended_careers": final_careers
    }

# Ensure the frontend folder exists, otherwise we can't mount it yet
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(FRONTEND_DIR):
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
