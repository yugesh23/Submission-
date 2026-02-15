from typing import Dict, List

class DocumentGenerator:
    """Generates personalized document checklists and application guides"""
    
    # State-specific documents
    STATE_SPECIFIC_DOCS = {
        "maharashtra": ["Domicile Certificate (Maharashtra)"],
        "karnataka": ["Domicile Certificate (Karnataka)"],
        "tamil nadu": ["Nativity Certificate (Tamil Nadu)"]
    }
    
    # Category-specific documents
    CATEGORY_SPECIFIC_DOCS = {
        "sc": ["SC Certificate"],
        "st": ["ST Certificate"],
        "obc": ["OBC Certificate"]
    }
    
    def generate_checklist(self, scheme: Dict, profile: Dict) -> Dict:
        """Generate personalized document checklist"""
        # Start with base documents from scheme
        documents = scheme.get("documents", []).copy()
        
        # Add state-specific documents
        state = profile.get("state", "").lower()
        if state in self.STATE_SPECIFIC_DOCS:
            documents.extend(self.STATE_SPECIFIC_DOCS[state])
        
        # Add category-specific documents
        category = profile.get("category", "").lower()
        if category in self.CATEGORY_SPECIFIC_DOCS:
            documents.extend(self.CATEGORY_SPECIFIC_DOCS[category])
        
        # Remove duplicates
        documents = list(set(documents))
        
        return {
            "scheme_name": scheme["name"],
            "documents": documents,
            "total_documents": len(documents)
        }
    
    def format_application_guide(self, scheme: Dict) -> Dict:
        """Format step-by-step application instructions"""
        return {
            "scheme_name": scheme["name"],
            "application_steps": scheme.get("application_steps", []),
            "official_link": scheme.get("official_link", ""),
            "helpline": scheme.get("helpline", ""),
            "total_steps": len(scheme.get("application_steps", []))
        }
    
    def generate_complete_guide(self, scheme: Dict, profile: Dict) -> Dict:
        """Generate complete application guide with documents and steps"""
        checklist = self.generate_checklist(scheme, profile)
        guide = self.format_application_guide(scheme)
        
        return {
            "scheme_name": scheme["name"],
            "description": scheme.get("description", ""),
            "benefits": scheme.get("benefits", ""),
            "benefit_amount": scheme.get("benefit_amount", ""),
            "documents_required": checklist["documents"],
            "application_steps": guide["application_steps"],
            "official_link": guide["official_link"],
            "helpline": guide["helpline"]
        }
