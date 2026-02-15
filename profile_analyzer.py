import re
from typing import Dict, List, Optional

class ProfileAnalyzer:
    """Extracts user profile information from conversational text"""
    
    # Indian states
    STATES = [
        "andhra pradesh", "arunachal pradesh", "assam", "bihar", "chhattisgarh",
        "goa", "gujarat", "haryana", "himachal pradesh", "jharkhand", "karnataka",
        "kerala", "madhya pradesh", "maharashtra", "manipur", "meghalaya", "mizoram",
        "nagaland", "odisha", "punjab", "rajasthan", "sikkim", "tamil nadu",
        "telangana", "tripura", "uttar pradesh", "uttarakhand", "west bengal",
        "delhi", "jammu and kashmir", "ladakh", "puducherry", "chandigarh",
        "andaman and nicobar", "dadra and nagar haveli", "daman and diu", "lakshadweep"
    ]
    
    # Occupation keywords
    OCCUPATIONS = {
        "farmer": ["farmer", "agriculture", "cultivator", "farming", "किसान", "விவசாயி", "రైతు"],
        "student": ["student", "studying", "college", "school", "छात्र", "மாணவர்", "విద్యార్థి"],
        "teacher": ["teacher", "professor", "educator", "शिक्षक", "ஆசிரியர்", "ఉపాధ్యాయుడు"],
        "self-employed": ["self-employed", "business", "entrepreneur", "स्वरोजगार"],
        "government employee": ["government", "govt", "सरकारी"],
        "private employee": ["private", "company", "निजी"],
        "senior citizen": ["senior", "retired", "pension", "वरिष्ठ", "முதியவர்", "సీనియర్"],
        "unemployed": ["unemployed", "jobless", "बेरोजगार"]
    }
    
    # Income range patterns
    INCOME_PATTERNS = {
        "0-50000": ["below 50000", "less than 50000", "under 50000", "poor", "bpl"],
        "50000-100000": ["50000 to 100000", "50k to 1 lakh", "between 50000 and 100000"],
        "100000-250000": ["1 lakh to 2.5 lakh", "100000 to 250000", "middle income"],
        "250000+": ["above 250000", "more than 2.5 lakh", "high income"]
    }
    
    # Age group patterns
    AGE_PATTERNS = {
        "0-18": ["child", "minor", "below 18", "under 18", "kid", "बच्चा"],
        "18-35": ["young", "youth", "18 to 35", "युवा"],
        "35-60": ["middle age", "35 to 60", "adult", "मध्यम आयु"],
        "60+": ["senior", "elderly", "above 60", "old", "वरिष्ठ"]
    }
    
    # Category keywords
    CATEGORIES = {
        "sc": ["sc", "scheduled caste", "अनुसूचित जाति"],
        "st": ["st", "scheduled tribe", "अनुसूचित जनजाति"],
        "obc": ["obc", "other backward class", "अन्य पिछड़ा वर्ग"],
        "general": ["general", "सामान्य"]
    }
    
    # Gender keywords
    GENDERS = {
        "male": ["male", "man", "boy", "पुरुष", "ஆண்", "పురుషుడు"],
        "female": ["female", "woman", "girl", "महिला", "பெண்", "స్త్రీ"],
        "other": ["other", "transgender", "अन्य"]
    }
    
    def extract_profile(self, text: str, language: str = "en") -> Dict:
        """Extract profile fields from conversational text"""
        text_lower = text.lower()
        profile = {}
        
        # Extract state
        for state in self.STATES:
            if state in text_lower:
                profile["state"] = state.title()
                break
        
        # Extract occupation
        for occupation, keywords in self.OCCUPATIONS.items():
            if any(keyword in text_lower for keyword in keywords):
                profile["occupation"] = occupation
                break
        
        # Extract income range
        for income_range, patterns in self.INCOME_PATTERNS.items():
            if any(pattern in text_lower for pattern in patterns):
                profile["income_range"] = income_range
                break
        
        # Extract numeric income and map to range
        income_match = re.search(r'(?:income|earn|salary).*?(\d+)', text_lower)
        if income_match and "income_range" not in profile:
            income = int(income_match.group(1))
            if income < 50000:
                profile["income_range"] = "0-50000"
            elif income < 100000:
                profile["income_range"] = "50000-100000"
            elif income < 250000:
                profile["income_range"] = "100000-250000"
            else:
                profile["income_range"] = "250000+"
        
        # Extract age group
        for age_group, patterns in self.AGE_PATTERNS.items():
            if any(pattern in text_lower for pattern in patterns):
                profile["age_group"] = age_group
                break
        
        # Extract numeric age and map to group
        age_match = re.search(r'(?:age|years old|year old).*?(\d+)', text_lower)
        if age_match and "age_group" not in profile:
            age = int(age_match.group(1))
            if age < 18:
                profile["age_group"] = "0-18"
            elif age < 35:
                profile["age_group"] = "18-35"
            elif age < 60:
                profile["age_group"] = "35-60"
            else:
                profile["age_group"] = "60+"
        
        # Extract category
        for category, keywords in self.CATEGORIES.items():
            if any(keyword in text_lower for keyword in keywords):
                profile["category"] = category
                break
        
        # Extract gender
        for gender, keywords in self.GENDERS.items():
            if any(keyword in text_lower for keyword in keywords):
                profile["gender"] = gender
                break
        
        # Extract additional info (land size, etc.)
        land_match = re.search(r'(\d+)\s*(?:acre|hectare)', text_lower)
        if land_match:
            if "additional_info" not in profile:
                profile["additional_info"] = {}
            profile["additional_info"]["land_size"] = f"{land_match.group(1)} acres"
        
        return profile
    
    def identify_missing_fields(self, profile: Dict) -> List[str]:
        """Return list of missing required fields"""
        required_fields = ["income_range", "state", "gender", "occupation", "age_group"]
        missing = []
        
        for field in required_fields:
            if field not in profile or not profile[field]:
                missing.append(field)
        
        return missing
    
    def generate_clarifying_question(self, missing_field: str, language: str = "en") -> str:
        """Generate question to collect missing information"""
        questions = {
            "en": {
                "income_range": "What is your annual income range?",
                "state": "Which state do you live in?",
                "gender": "What is your gender?",
                "occupation": "What is your occupation?",
                "age_group": "What is your age?",
                "category": "Do you belong to any category (SC/ST/OBC/General)?"
            },
            "hi": {
                "income_range": "आपकी वार्षिक आय सीमा क्या है?",
                "state": "आप किस राज्य में रहते हैं?",
                "gender": "आपका लिंग क्या है?",
                "occupation": "आपका व्यवसाय क्या है?",
                "age_group": "आपकी उम्र क्या है?",
                "category": "क्या आप किसी श्रेणी (SC/ST/OBC/सामान्य) से संबंधित हैं?"
            },
            "ta": {
                "income_range": "உங்கள் ஆண்டு வருமான வரம்பு என்ன?",
                "state": "நீங்கள் எந்த மாநிலத்தில் வசிக்கிறீர்கள்?",
                "gender": "உங்கள் பாலினம் என்ன?",
                "occupation": "உங்கள் தொழில் என்ன?",
                "age_group": "உங்கள் வயது என்ன?",
                "category": "நீங்கள் எந்த வகையைச் சேர்ந்தவர் (SC/ST/OBC/பொது)?"
            },
            "te": {
                "income_range": "మీ వార్షిక ఆదాయ పరిధి ఏమిటి?",
                "state": "మీరు ఏ రాష్ట్రంలో నివసిస్తున్నారు?",
                "gender": "మీ లింగం ఏమిటి?",
                "occupation": "మీ వృత్తి ఏమిటి?",
                "age_group": "మీ వయస్సు ఎంత?",
                "category": "మీరు ఏదైనా వర్గానికి చెందినవారా (SC/ST/OBC/సాధారణ)?"
            }
        }
        
        lang_questions = questions.get(language, questions["en"])
        return lang_questions.get(missing_field, f"Please provide your {missing_field}")
