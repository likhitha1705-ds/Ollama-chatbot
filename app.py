import streamlit as st
import requests
from streamlit_lottie import st_lottie
from ollama_logic import OllamaBackend

# Page configuration for a premium, clean look
st.set_page_config(
    page_title="Ollama Chatbot", 
    page_icon="🤖", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Function to load lottie animation
def load_lottieurl(url: str):
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except:
        return None

# Load a more futuristic 3D AI animation
lottie_ai = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_myejioos.json")

# Cyberpunk Neon UI Styling
# Pure Python implementation using st.markdown for inline "Design Aesthetics"
st.markdown("""
    <style>
    /* Global Background and Text */
    .stApp {
        background-color: #050505;
        color: #e0e0e0;
    }
    
    /* Header Styling */
    .chat-header {
        font-family: 'Orbitron', sans-serif;
        color: #ff00ff;
        text-shadow: 0 0 10px #ff00ff, 0 0 20px #ff00ff;
        text-align: center;
        font-size: 3.5rem;
        font-weight: 900;
        margin-bottom: 0px;
        padding-top: 10px;
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #050505;
    }
    ::-webkit-scrollbar-thumb {
        background: #00f2ff;
        border-radius: 10px;
    }
    
    /* Chat Message Styling */
    div[data-testid="stChatMessage"] {
        background-color: rgba(20, 20, 20, 0.8);
        border: 1px solid #00f2ff;
        border-radius: 15px;
        box-shadow: 0 0 10px rgba(0, 242, 255, 0.2);
        margin-bottom: 15px;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0a0a0a !important;
        border-right: 1px solid #ff00ff;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;900&display=swap" rel="stylesheet">
    """, unsafe_allow_html=True)

# Top UI: 3D Animation and Title
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if lottie_ai:
        st_lottie(lottie_ai, height=200, key="cyber_ai")
    st.markdown('<h1 class="chat-header">Ollama Chatbot</h1>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Initialize backend in session state
if "backend" not in st.session_state:
    st.session_state.backend = OllamaBackend()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.markdown("<h2 style='color: #ff00ff;'>CORE SETTINGS</h2>", unsafe_allow_html=True)
    if st.button("RESET SYSTEM", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.markdown("<p style='color: #00f2ff;'>NEURAL LINK: ACTIVE</p>", unsafe_allow_html=True)
    st.markdown("<p style='color: #888;'>v2.0 Turbo</p>", unsafe_allow_html=True)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Input command..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get streaming response from backend
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        # Prepare message history for Ollama
        api_messages = [
            {"role": m["role"], "content": m["content"]} 
            for m in st.session_state.messages
        ]
        
        # Stream the response
        for chunk in st.session_state.backend.generate_response(api_messages):
            full_response += chunk
            # Add a "glitch" cursor effect while streaming
            cursor = "█" if len(full_response) % 2 == 0 else " "
            response_placeholder.markdown(full_response + cursor)
        
        response_placeholder.markdown(full_response)
        
    # Add assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
