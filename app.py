from flask import Flask, jsonify, request
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from datetime import datetime
from profile_analyzer import ProfileAnalyzer
from eligibility_engine import EligibilityEngine
from nlp_processor import NLPProcessor
from chat_manager import ChatSessionManager
from analytics_engine import AnalyticsEngine
from document_generator import DocumentGenerator

app = Flask(__name__)
profile_analyzer = ProfileAnalyzer()
eligibility_engine = EligibilityEngine()
nlp_processor = NLPProcessor()
chat_manager = ChatSessionManager()
analytics_engine = AnalyticsEngine()
document_generator = DocumentGenerator()

# Data Models
@dataclass
class Profile:
    income_range: Optional[str] = None
    state: Optional[str] = None
    gender: Optional[str] = None
    occupation: Optional[str] = None
    age_group: Optional[str] = None
    category: Optional[str] = None
    additional_info: Dict = field(default_factory=dict)

@dataclass
class Scheme:
    id: str
    name: str
    description: str
    ministry: str
    benefits: str
    benefit_amount: str
    eligibility: Dict
    documents: List[str]
    application_steps: List[str]
    official_link: str
    helpline: str = ""

@dataclass
class ChatSession:
    session_id: str
    messages: List[Dict] = field(default_factory=list)
    profile: Dict = field(default_factory=dict)
    language: str = "en"
    recommended_schemes: List = field(default_factory=list)

@dataclass
class AnalyticsRecord:
    session_id: str
    timestamp: str
    profile: Dict
    schemes_recommended: List
    interaction_complete: bool

# Health check endpoint
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "JanConnect AI"}), 200

# Profile endpoint
@app.route('/api/profile', methods=['POST'])
def extract_profile():
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({
                "error": "validation_error",
                "message": "Missing required field: text"
            }), 400
        
        text = data['text']
        language = data.get('language', 'en')
        
        # Extract profile
        profile = profile_analyzer.extract_profile(text, language)
        
        # Identify missing fields
        missing_fields = profile_analyzer.identify_missing_fields(profile)
        
        return jsonify({
            "profile": profile,
            "missing_fields": missing_fields
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": "server_error",
            "message": str(e)
        }), 500

# Schemes endpoint
@app.route('/api/schemes', methods=['GET'])
def get_schemes():
    try:
        # Get profile from query parameters
        profile = {}
        
        if request.args.get('income_range'):
            profile['income_range'] = request.args.get('income_range')
        if request.args.get('state'):
            profile['state'] = request.args.get('state')
        if request.args.get('gender'):
            profile['gender'] = request.args.get('gender')
        if request.args.get('occupation'):
            profile['occupation'] = request.args.get('occupation')
        if request.args.get('age_group'):
            profile['age_group'] = request.args.get('age_group')
        if request.args.get('category'):
            profile['category'] = request.args.get('category')
        
        # Match schemes
        schemes = eligibility_engine.match_schemes(profile)
        
        return jsonify({
            "schemes": schemes,
            "count": len(schemes)
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": "server_error",
            "message": str(e)
        }), 500

# Chat endpoint
@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({
                "error": "validation_error",
                "message": "Missing required field: message"
            }), 400
        
        message = data['message']
        session_id = data.get('session_id', None)
        language = data.get('language', None)
        
        # Create or get session
        if session_id is None:
            session_id = chat_manager.create_session()
        
        # Detect language if not provided
        if language is None:
            language = nlp_processor.detect_language(message)
        
        # Add user message to session
        chat_manager.add_message(session_id, "user", message)
        chat_manager.update_session(session_id, {"language": language})
        
        # Translate to English for processing if needed
        message_en = nlp_processor.translate(message, language, "en") if language != "en" else message
        
        # Extract profile information
        extracted_profile = profile_analyzer.extract_profile(message_en, "en")
        
        # Get current profile and update
        current_profile = chat_manager.get_profile(session_id)
        current_profile.update(extracted_profile)
        chat_manager.update_session(session_id, {"profile": current_profile})
        
        # Check if profile is complete
        missing_fields = profile_analyzer.identify_missing_fields(current_profile)
        
        if missing_fields:
            # Ask clarifying question
            question = profile_analyzer.generate_clarifying_question(missing_fields[0], language)
            response = question
            
            # Add assistant message
            chat_manager.add_message(session_id, "assistant", response)
            
            return jsonify({
                "response": response,
                "language": language,
                "session_id": session_id,
                "extracted_profile": extracted_profile,
                "profile_complete": False,
                "missing_fields": missing_fields
            }), 200
        
        else:
            # Profile complete, get scheme recommendations
            schemes = eligibility_engine.match_schemes(current_profile)
            chat_manager.update_session(session_id, {"recommended_schemes": schemes})
            
            # Record interaction for analytics
            analytics_engine.record_interaction(session_id, current_profile, schemes)
            
            # Generate response
            if schemes:
                response_en = f"Great! I found {len(schemes)} schemes for you. Here are the top recommendations:\n\n"
                for i, scheme in enumerate(schemes[:3]):
                    response_en += f"{i+1}. {scheme['name']}: {scheme['benefits']}\n"
                response_en += "\nWould you like more details about any of these schemes?"
            else:
                response_en = "I couldn't find any schemes matching your profile. Please check your information or contact support."
            
            # Translate response back to user's language
            response = nlp_processor.translate(response_en, "en", language)
            
            # Add assistant message
            chat_manager.add_message(session_id, "assistant", response)
            
            return jsonify({
                "response": response,
                "language": language,
                "session_id": session_id,
                "extracted_profile": extracted_profile,
                "profile_complete": True,
                "schemes": schemes[:5]  # Return top 5 schemes
            }), 200
        
    except Exception as e:
        return jsonify({
            "error": "server_error",
            "message": str(e)
        }), 500

# Analytics endpoint
@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    try:
        metrics = analytics_engine.get_dashboard_metrics()
        return jsonify(metrics), 200
    except Exception as e:
        return jsonify({
            "error": "server_error",
            "message": str(e)
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
