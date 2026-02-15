from langdetect import detect, LangDetectException
from typing import Dict, Optional

class NLPProcessor:
    """Handles language detection, translation, and entity extraction"""
    
    def __init__(self):
        self.translation_cache = {}
        
        # Language code mapping
        self.lang_map = {
            "en": "en",
            "hi": "hi",
            "ta": "ta",
            "te": "te"
        }
        
        # Simple translation dictionary for common phrases (MVP)
        self.translations = {
            "hi": {
                "What is your annual income range?": "आपकी वार्षिक आय सीमा क्या है?",
                "Which state do you live in?": "आप किस राज्य में रहते हैं?",
                "What is your gender?": "आपका लिंग क्या है?",
                "What is your occupation?": "आपका व्यवसाय क्या है?",
                "What is your age?": "आपकी उम्र क्या है?",
            },
            "ta": {
                "What is your annual income range?": "உங்கள் ஆண்டு வருமான வரம்பு என்ன?",
                "Which state do you live in?": "நீங்கள் எந்த மாநிலத்தில் வசிக்கிறீர்கள்?",
                "What is your gender?": "உங்கள் பாலினம் என்ன?",
                "What is your occupation?": "உங்கள் தொழில் என்ன?",
                "What is your age?": "உங்கள் வயது என்ன?",
            },
            "te": {
                "What is your annual income range?": "మీ వార్షిక ఆదాయ పరిధి ఏమిటి?",
                "Which state do you live in?": "మీరు ఏ రాష్ట్రంలో నివసిస్తున్నారు?",
                "What is your gender?": "మీ లింగం ఏమిటి?",
                "What is your occupation?": "మీ వృత్తి ఏమిటి?",
                "What is your age?": "మీ వయస్సు ఎంత?",
            }
        }
    
    def detect_language(self, text: str) -> str:
        """Detect language code (en, hi, ta, te)"""
        try:
            detected = detect(text)
            
            # Map detected language to supported languages
            if detected in self.lang_map:
                return self.lang_map[detected]
            
            # Default to English if unsupported language
            return "en"
            
        except LangDetectException:
            # If detection fails, default to English
            return "en"
    
    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text between languages (simple dictionary-based for MVP)"""
        # No translation needed if same language
        if source_lang == target_lang:
            return text
        
        # If source is English and target is supported, use dictionary
        if source_lang == "en" and target_lang in self.translations:
            return self.translations[target_lang].get(text, text)
        
        # For MVP, return original text if translation not available
        return text
    
    def extract_entities(self, text: str) -> Dict:
        """Extract named entities (locations, numbers, dates)"""
        # Simple regex-based entity extraction
        import re
        
        entities = {}
        
        # Extract numbers
        numbers = re.findall(r'\d+', text)
        if numbers:
            entities['numbers'] = numbers
        
        # Extract potential locations (capitalized words)
        locations = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        if locations:
            entities['locations'] = locations
        
        return entities
