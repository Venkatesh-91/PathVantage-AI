from typing import List, Dict, Any
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans
from .knowledge_base import CAREERS, get_all_known_skills

class CareerRecommender:
    def __init__(self):
        self.all_skills = get_all_known_skills()
        self.skill_to_idx = {skill: i for i, skill in enumerate(self.all_skills)}
        self.career_vectors = self._build_career_vectors()
        
    def _create_skill_vector(self, skills: List[str]) -> np.ndarray:
        """Converts a list of skills into a binary vector."""
        vec = np.zeros(len(self.all_skills))
        for skill in skills:
            if skill in self.skill_to_idx:
                vec[self.skill_to_idx[skill]] = 1
        return vec
        
    def _build_career_vectors(self) -> np.ndarray:
        vectors = []
        for career in CAREERS:
            vectors.append(self._create_skill_vector(career["skills"]))
        return np.array(vectors)

    def recommend(self, user_skills: List[str], top_n: int = 3) -> List[Dict[str, Any]]:
        """
        Calculates cosine similarity between user skills and career profiles.
        Returns top N career recommendations.
        """
        user_vector = self._create_skill_vector(user_skills)
        
        # Reshape for sklearn
        user_vector = user_vector.reshape(1, -1)
        
        # Calculate similarities
        similarities = cosine_similarity(user_vector, self.career_vectors)[0]
        
        # Get indices of top N matches
        top_indices = similarities.argsort()[-top_n:][::-1]
        
        recommendations = []
        for idx in top_indices:
            career = CAREERS[idx]
            score = similarities[idx]
            
            # Simple fallback if no skills match to not return 0 score for everything
            if score == 0.0 and len(user_skills) == 0:
                pass # let it be 0
            
            recommendations.append({
                "title": career["title"],
                "similarity_score": round(score, 3), # Cosine distance
                "description": career["description"]
            })
            
        return recommendations

# Singleton instance
recommender = CareerRecommender()
