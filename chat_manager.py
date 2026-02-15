from typing import Dict, List
from datetime import datetime
import uuid

class ChatSessionManager:
    """Manages conversation state for chat sessions"""
    
    def __init__(self):
        self.sessions = {}
    
    def create_session(self, session_id: str = None) -> str:
        """Create a new chat session"""
        if session_id is None:
            session_id = str(uuid.uuid4())
        
        self.sessions[session_id] = {
            "session_id": session_id,
            "messages": [],
            "profile": {},
            "language": "en",
            "recommended_schemes": [],
            "created_at": datetime.now().isoformat()
        }
        
        return session_id
    
    def get_session(self, session_id: str) -> Dict:
        """Get session by ID"""
        if session_id not in self.sessions:
            # Create new session if doesn't exist
            self.create_session(session_id)
        
        return self.sessions[session_id]
    
    def update_session(self, session_id: str, updates: Dict):
        """Update session data"""
        if session_id not in self.sessions:
            self.create_session(session_id)
        
        session = self.sessions[session_id]
        
        # Update profile
        if "profile" in updates:
            session["profile"].update(updates["profile"])
        
        # Update language
        if "language" in updates:
            session["language"] = updates["language"]
        
        # Update recommended schemes
        if "recommended_schemes" in updates:
            session["recommended_schemes"] = updates["recommended_schemes"]
    
    def add_message(self, session_id: str, role: str, text: str):
        """Add a message to session"""
        if session_id not in self.sessions:
            self.create_session(session_id)
        
        message = {
            "role": role,
            "text": text,
            "timestamp": datetime.now().isoformat()
        }
        
        self.sessions[session_id]["messages"].append(message)
    
    def get_messages(self, session_id: str) -> List[Dict]:
        """Get all messages for a session"""
        session = self.get_session(session_id)
        return session["messages"]
    
    def get_profile(self, session_id: str) -> Dict:
        """Get profile for a session"""
        session = self.get_session(session_id)
        return session["profile"]
    
    def get_language(self, session_id: str) -> str:
        """Get language for a session"""
        session = self.get_session(session_id)
        return session["language"]
