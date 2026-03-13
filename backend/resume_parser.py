import pdfplumber
import re
from typing import List
from .knowledge_base import get_all_known_skills, SKILL_SYNONYMS

def extract_text_from_pdf(pdf_file_path: str) -> str:
    """Extracts text from a given PDF file path."""
    text = ""
    try:
        with pdfplumber.open(pdf_file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error parsing PDF: {e}")
    return text

def parse_skills_from_text(text: str) -> List[str]:
    """
    Extracts known skills from free text using string matching and regex.
    Normalizes the skills found.
    """
    found_skills = set()
    text_lower = text.lower()
    
    # Simple word boundary matching for skills
    known_skills = get_all_known_skills()
    
    for skill in known_skills:
        # Use regex to find exact word matches to avoid partial string matches 
        # e.g., finding "c" inside "scratch"
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(skill)
            
    for synonym, canonical in SKILL_SYNONYMS.items():
        pattern = r'\b' + re.escape(synonym) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.add(canonical)
            
    return sorted(list(found_skills))

def parse_resume(pdf_file_path: str) -> List[str]:
    """End-to-end resume skill extraction."""
    text = extract_text_from_pdf(pdf_file_path)
    if not text:
        return []
    return parse_skills_from_text(text)
