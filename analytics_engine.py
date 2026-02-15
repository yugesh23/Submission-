from typing import Dict, List
from datetime import datetime
from collections import Counter

class AnalyticsEngine:
    """Tracks and aggregates usage metrics"""
    
    def __init__(self):
        self.interactions = []
    
    def record_interaction(self, session_id: str, profile: Dict, schemes: List):
        """Record user interaction for analytics"""
        interaction = {
            "session_id": session_id,
            "timestamp": datetime.now().isoformat(),
            "profile": profile,
            "schemes_recommended": [s["id"] for s in schemes] if schemes else [],
            "scheme_count": len(schemes),
            "interaction_complete": len(schemes) > 0
        }
        
        self.interactions.append(interaction)
    
    def get_dashboard_metrics(self) -> Dict:
        """Return aggregated metrics for dashboard"""
        if not self.interactions:
            return {
                "total_interactions": 0,
                "unique_sessions": 0,
                "completion_rate": 0.0,
                "average_schemes_per_user": 0.0,
                "top_schemes": [],
                "user_demographics": {}
            }
        
        # Total interactions
        total_interactions = len(self.interactions)
        
        # Unique sessions
        unique_sessions = len(set(i["session_id"] for i in self.interactions))
        
        # Completion rate
        completed = sum(1 for i in self.interactions if i["interaction_complete"])
        completion_rate = completed / total_interactions if total_interactions > 0 else 0.0
        
        # Average schemes per user
        total_schemes = sum(i["scheme_count"] for i in self.interactions)
        avg_schemes = total_schemes / total_interactions if total_interactions > 0 else 0.0
        
        # Top schemes
        all_schemes = []
        for i in self.interactions:
            all_schemes.extend(i["schemes_recommended"])
        scheme_counts = Counter(all_schemes)
        top_schemes = [{"scheme_id": scheme, "count": count} 
                      for scheme, count in scheme_counts.most_common(10)]
        
        # User demographics
        demographics = self._calculate_demographics()
        
        return {
            "total_interactions": total_interactions,
            "unique_sessions": unique_sessions,
            "completion_rate": round(completion_rate, 2),
            "average_schemes_per_user": round(avg_schemes, 2),
            "top_schemes": top_schemes,
            "user_demographics": demographics
        }
    
    def get_top_schemes(self, limit: int = 10) -> List[Dict]:
        """Return most recommended schemes"""
        all_schemes = []
        for i in self.interactions:
            all_schemes.extend(i["schemes_recommended"])
        
        scheme_counts = Counter(all_schemes)
        return [{"scheme_id": scheme, "count": count} 
                for scheme, count in scheme_counts.most_common(limit)]
    
    def _calculate_demographics(self) -> Dict:
        """Calculate user demographic distribution"""
        states = []
        occupations = []
        age_groups = []
        genders = []
        
        for i in self.interactions:
            profile = i["profile"]
            if "state" in profile:
                states.append(profile["state"])
            if "occupation" in profile:
                occupations.append(profile["occupation"])
            if "age_group" in profile:
                age_groups.append(profile["age_group"])
            if "gender" in profile:
                genders.append(profile["gender"])
        
        return {
            "by_state": dict(Counter(states).most_common(10)),
            "by_occupation": dict(Counter(occupations).most_common(10)),
            "by_age_group": dict(Counter(age_groups)),
            "by_gender": dict(Counter(genders))
        }
