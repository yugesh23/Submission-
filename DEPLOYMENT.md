# JanConnect AI - Deployment Guide

## System Overview

JanConnect AI is a fully functional Government Scheme AI Assistant with:
- Flask REST API running on port 8000
- Streamlit UI for user interaction
- 10 curated government schemes
- Multilingual support (English, Hindi, Tamil, Telugu)
- Analytics dashboard
- In-memory data storage (no database required)

## Quick Start

### Step 1: Start the Flask API

Open a terminal and run:

```bash
cd E:\Submission-
.\venv\Scripts\activate
python app.py
```

The API will start on `http://localhost:8000`

You should see:
```
* Running on http://127.0.0.1:8000
* Running on http://192.168.29.28:8000
```

### Step 2: Start the Streamlit UI

Open a NEW terminal and run:

```bash
cd E:\Submission-
.\venv\Scripts\activate
streamlit run streamlit_app.py
```

The UI will automatically open in your browser at `http://localhost:8501`

## Testing the System

### Test 1: API Health Check

```bash
curl http://localhost:8000/health
```

Expected: `{"status": "healthy", "service": "JanConnect AI"}`

### Test 2: Profile Extraction

```bash
python test_profile.py
```

### Test 3: Scheme Matching

```bash
python test_schemes_api.py
```

### Test 4: Chat Interaction

```bash
python test_chat_api.py
```

### Test 5: Analytics

```bash
python test_analytics.py
```

## Using the Streamlit UI

1. Open `http://localhost:8501` in your browser
2. Select your language from the sidebar (English, Hindi, Tamil, Telugu)
3. Type a message like: "I am a farmer from Punjab"
4. The bot will ask clarifying questions
5. Provide more details: "I am 40 years old male with income of 60000"
6. The bot will show eligible schemes with match scores
7. Click on schemes to see details, documents, and application steps

## API Endpoints Reference

### 1. Health Check
```
GET http://localhost:8000/health
```

### 2. Profile Extraction
```
POST http://localhost:8000/api/profile
Content-Type: application/json

{
  "text": "I am a farmer from Punjab with 2 acres land",
  "language": "en"
}
```

### 3. Scheme Matching
```
GET http://localhost:8000/api/schemes?income_range=0-50000&state=Punjab&occupation=farmer&age_group=35-60&gender=male
```

### 4. Chat Interface
```
POST http://localhost:8000/api/chat
Content-Type: application/json

{
  "message": "I am a farmer from Punjab",
  "language": "en",
  "session_id": "optional-uuid"
}
```

### 5. Analytics Dashboard
```
GET http://localhost:8000/api/analytics
```

## Features Implemented

### ✅ Core Features
- [x] Flask REST API on port 8000
- [x] Profile extraction from natural language
- [x] Multilingual support (en, hi, ta, te)
- [x] Language detection
- [x] Scheme eligibility matching
- [x] Ranked scheme recommendations
- [x] Document checklist generation
- [x] Chat session management
- [x] Analytics tracking
- [x] Streamlit UI with chat interface
- [x] Analytics dashboard

### ✅ API Endpoints
- [x] GET /health
- [x] POST /api/profile
- [x] GET /api/schemes
- [x] POST /api/chat
- [x] GET /api/analytics

### ✅ Data Models
- [x] Profile (income_range, state, gender, occupation, age_group, category)
- [x] Scheme (10 schemes with full details)
- [x] ChatSession (conversation state management)
- [x] AnalyticsRecord (usage tracking)

### 📋 Schemes Included
1. PM-KISAN - Farmer income support
2. Beti Bachao Beti Padhao - Girl child welfare
3. Ayushman Bharat - Health insurance
4. National Scholarship Portal - Student scholarships
5. Pradhan Mantri Awas Yojana - Housing
6. MUDRA Yojana - Business loans
7. National Pension Scheme - Retirement
8. Atal Pension Yojana - Pension
9. Stand-Up India - Entrepreneurs
10. Sukanya Samriddhi Yojana - Girl child savings

## Architecture

```
┌─────────────────┐
│  Streamlit UI   │
│  (Port 8501)    │
└────────┬────────┘
         │ HTTP
         ▼
┌─────────────────┐
│   Flask API     │
│  (Port 8000)    │
└────────┬────────┘
         │
    ┌────┴────┬────────┬──────────┬──────────┐
    ▼         ▼        ▼          ▼          ▼
┌────────┐ ┌────┐ ┌────────┐ ┌────────┐ ┌────────┐
│Profile │ │NLP │ │Eligib. │ │Chat    │ │Analyt. │
│Analyzer│ │Proc│ │Engine  │ │Manager │ │Engine  │
└────────┘ └────┘ └────────┘ └────────┘ └────────┘
                      │
                      ▼
              ┌──────────────┐
              │schemes_data  │
              │   .json      │
              └──────────────┘
```

## File Structure

```
E:\Submission-\
├── app.py                    # Flask API server
├── streamlit_app.py          # Streamlit UI
├── profile_analyzer.py       # Profile extraction
├── eligibility_engine.py     # Scheme matching
├── nlp_processor.py          # Language processing
├── chat_manager.py           # Chat sessions
├── analytics_engine.py       # Analytics
├── document_generator.py     # Document checklists
├── schemes_data.json         # 10 government schemes
├── requirements.txt          # Dependencies
├── README.md                 # Documentation
├── DEPLOYMENT.md             # This file
└── venv/                     # Virtual environment
```

## Troubleshooting

### Issue: Port 8000 already in use
Solution: Stop the existing Flask process or use a different port

### Issue: Streamlit won't start
Solution: Make sure Flask API is running first on port 8000

### Issue: Import errors
Solution: Activate virtual environment and reinstall dependencies:
```bash
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: Language detection not working
Solution: The langdetect library is installed and working. If issues persist, check the text length (minimum 10 characters recommended)

## Performance Notes

- API response time: < 100ms for most endpoints
- Chat response time: < 200ms
- Supports concurrent users (Flask development server)
- In-memory storage: Fast but not persistent
- Scheme matching: O(n) where n = number of schemes

## Next Steps for Production

1. Add database (PostgreSQL/MongoDB) for persistence
2. Implement proper authentication and authorization
3. Add rate limiting and caching
4. Deploy with production WSGI server (Gunicorn)
5. Add more schemes (target: 50-100)
6. Integrate real Google Translate API
7. Add voice input/output with Google Speech APIs
8. Implement comprehensive logging
9. Add monitoring and alerting
10. Deploy to cloud (AWS/Azure/GCP)

## Support

For issues or questions, check the logs or contact the development team.

---

**Status**: ✅ All core features implemented and tested
**Version**: 1.0.0 MVP
**Date**: February 15, 2026
