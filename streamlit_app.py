import streamlit as st
import requests
import json

# Page config
st.set_page_config(
    page_title="JanConnect AI - Government Scheme Assistant",
    page_icon="🏛️",
    layout="wide"
)

# API base URL
API_BASE = "http://localhost:8000"

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "session_id" not in st.session_state:
    st.session_state.session_id = None

# Sidebar
st.sidebar.title("🏛️ JanConnect AI")
st.sidebar.markdown("### Government Scheme Assistant")
st.sidebar.markdown("---")

# Language selector
language = st.sidebar.selectbox(
    "Select Language",
    ["en", "hi", "ta", "te"],
    format_func=lambda x: {
        "en": "English",
        "hi": "हिंदी (Hindi)",
        "ta": "தமிழ் (Tamil)",
        "te": "తెలుగు (Telugu)"
    }[x]
)

# Navigation
page = st.sidebar.radio("Navigate", ["Chat", "Analytics"])

if page == "Chat":
    st.title("💬 Chat with JanConnect AI")
    st.markdown("Tell me about yourself and I'll help you find government schemes you're eligible for!")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            
            # Display schemes if available
            if "schemes" in message and message["schemes"]:
                st.markdown("### 📋 Eligible Schemes")
                for i, scheme in enumerate(message["schemes"][:3]):
                    with st.expander(f"{i+1}. {scheme['name']} - Match: {scheme['match_score']*100}%"):
                        st.markdown(f"**Benefits:** {scheme['benefits']}")
                        st.markdown(f"**Amount:** {scheme['benefit_amount']}")
                        st.markdown(f"**Why eligible:** {', '.join(scheme['eligibility_reasons'])}")
                        st.markdown(f"**Official Link:** [{scheme['official_link']}]({scheme['official_link']})")
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Call API
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    f"{API_BASE}/api/chat",
                    json={
                        "message": prompt,
                        "language": language,
                        "session_id": st.session_state.session_id
                    }
                )
                
                if response.status_code == 200:
                    data = response.json()
                    
                    # Update session ID
                    st.session_state.session_id = data["session_id"]
                    
                    # Add assistant message
                    assistant_message = {
                        "role": "assistant",
                        "content": data["response"]
                    }
                    
                    # Add schemes if profile complete
                    if data.get("profile_complete") and "schemes" in data:
                        assistant_message["schemes"] = data["schemes"]
                    
                    st.session_state.messages.append(assistant_message)
                    
                    # Rerun to display new message
                    st.rerun()
                else:
                    st.error(f"Error: {response.json().get('message', 'Unknown error')}")
            
            except Exception as e:
                st.error(f"Connection error: {str(e)}")

elif page == "Analytics":
    st.title("📊 Analytics Dashboard")
    
    # Fetch analytics
    try:
        response = requests.get(f"{API_BASE}/api/analytics")
        
        if response.status_code == 200:
            data = response.json()
            
            # Key metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Interactions", data["total_interactions"])
            
            with col2:
                st.metric("Unique Sessions", data["unique_sessions"])
            
            with col3:
                st.metric("Completion Rate", f"{data['completion_rate']*100:.0f}%")
            
            with col4:
                st.metric("Avg Schemes/User", f"{data['average_schemes_per_user']:.1f}")
            
            st.markdown("---")
            
            # Top schemes
            st.subheader("🏆 Most Recommended Schemes")
            if data["top_schemes"]:
                for i, scheme in enumerate(data["top_schemes"][:5]):
                    st.markdown(f"{i+1}. **{scheme['scheme_id']}** - {scheme['count']} recommendations")
            else:
                st.info("No data available yet")
            
            st.markdown("---")
            
            # Demographics
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("👥 User Demographics by State")
                if data["user_demographics"]["by_state"]:
                    for state, count in list(data["user_demographics"]["by_state"].items())[:5]:
                        st.markdown(f"- **{state}**: {count}")
                else:
                    st.info("No data available yet")
            
            with col2:
                st.subheader("💼 User Demographics by Occupation")
                if data["user_demographics"]["by_occupation"]:
                    for occupation, count in list(data["user_demographics"]["by_occupation"].items())[:5]:
                        st.markdown(f"- **{occupation}**: {count}")
                else:
                    st.info("No data available yet")
        
        else:
            st.error("Failed to load analytics")
    
    except Exception as e:
        st.error(f"Connection error: {str(e)}")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.info(
    "JanConnect AI helps Indian citizens discover and apply for government schemes "
    "through an AI-powered multilingual chatbot."
)
