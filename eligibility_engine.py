import json
from typing import Dict, List, Tuple

class EligibilityEngine:
    """Matches user profiles against scheme eligibility criteria"""
    
    def __init__(self, schemes_file: str = "schemes_data.json"):
        """Load schemes from JSON file"""
        with open(schemes_file, 'r', encoding='utf-8') as f:
            self.schemes = json.load(f)
    
    def match_schemes(self, profile: Dict) -> List[Dict]:
        """Return eligible schemes ranked by relevance"""
        eligible_schemes = []
        
        for scheme in self.schemes:
            match_score = self.calculate_match_score(profile, scheme)
            
            # Only include schemes with match score >= 0.6
            if match_score >= 0.6:
                eligibility_reasons = self.explain_eligibility(profile, scheme)
                
                eligible_schemes.append({
                    "id": scheme["id"],
                    "name": scheme["name"],
                    "description": scheme["description"],
                    "benefits": scheme["benefits"],
                    "benefit_amount": scheme["benefit_amount"],
                    "match_score": round(match_score, 2),
                    "eligibility_reasons": eligibility_reasons,
                    "documents": scheme["documents"],
                    "application_steps": scheme["application_steps"],
                    "official_link": scheme["official_link"],
                    "helpline": scheme.get("helpline", "")
                })
        
        # Sort by match score descending
        eligible_schemes.sort(key=lambda x: x["match_score"], reverse=True)
        
        return eligible_schemes
    
    def calculate_match_score(self, profile: Dict, scheme: Dict) -> float:
        """Calculate 0-1 match score between profile and scheme"""
        eligibility = scheme["eligibility"]
        matches = 0
        total_criteria = 0
        
        # Check income range
        if "income_range" in profile and eligibility.get("income_range"):
            total_criteria += 1
            if profile["income_range"] in eligibility["income_range"]:
                matches += 1
        
        # Check state
        if "state" in profile and eligibility.get("states"):
            total_criteria += 1
            if "all" in eligibility["states"] or profile["state"].lower() in [s.lower() for s in eligibility["states"]]:
                matches += 1
        
        # Check gender
        if "gender" in profile and eligibility.get("gender"):
            total_criteria += 1
            if "all" in eligibility["gender"] or profile["gender"] in eligibility["gender"]:
                matches += 1
        
        # Check occupation
        if "occupation" in profile and eligibility.get("occupations"):
            total_criteria += 1
            if "all" in eligibility["occupations"] or profile["occupation"] in eligibility["occupations"]:
                matches += 1
        
        # Check age group
        if "age_group" in profile and eligibility.get("age_groups"):
            total_criteria += 1
            if "all" in eligibility["age_groups"] or profile["age_group"] in eligibility["age_groups"]:
                matches += 1
        
        # Check category
        if "category" in profile and eligibility.get("categories"):
            total_criteria += 1
            if "all" in eligibility["categories"] or profile["category"] in eligibility["categories"]:
                matches += 1
        
        # Calculate match score
        if total_criteria == 0:
            return 0.0
        
        return matches / total_criteria
    
    def explain_eligibility(self, profile: Dict, scheme: Dict) -> List[str]:
        """Return list of reasons why scheme matches"""
        reasons = []
        eligibility = scheme["eligibility"]
        
        # Income match
        if "income_range" in profile and eligibility.get("income_range"):
            if profile["income_range"] in eligibility["income_range"]:
                reasons.append(f"Income range: {profile['income_range']}")
        
        # State match
        if "state" in profile and eligibility.get("states"):
            if "all" in eligibility["states"] or profile["state"].lower() in [s.lower() for s in eligibility["states"]]:
                reasons.append(f"State: {profile['state']}")
        
        # Gender match
        if "gender" in profile and eligibility.get("gender"):
            if "all" in eligibility["gender"] or profile["gender"] in eligibility["gender"]:
                reasons.append(f"Gender: {profile['gender']}")
        
        # Occupation match
        if "occupation" in profile and eligibility.get("occupations"):
            if "all" in eligibility["occupations"] or profile["occupation"] in eligibility["occupations"]:
                reasons.append(f"Occupation: {profile['occupation']}")
        
        # Age group match
        if "age_group" in profile and eligibility.get("age_groups"):
            if "all" in eligibility["age_groups"] or profile["age_group"] in eligibility["age_groups"]:
                reasons.append(f"Age group: {profile['age_group']}")
        
        # Category match
        if "category" in profile and eligibility.get("categories"):
            if "all" in eligibility["categories"] or profile["category"] in eligibility["categories"]:
                reasons.append(f"Category: {profile['category']}")
        
        return reasons
