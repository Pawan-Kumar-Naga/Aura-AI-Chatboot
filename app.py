import streamlit as st
import streamlit.components.v1 as components
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

st.set_page_config(page_title="Aura AI", page_icon="✨", layout="wide")

# --- DYNAMIC 3D BACKGROUND COMPONENT ---
# This creates the moving lines effect using a background layer
components.html(
    """
    <div id="particles-js" style="position: fixed; width: 100vw; height: 100vh; top: 0; left: 0; z-index: -1; background-color: #05050a;"></div>
    <script src="https://jsdelivr.net"></script>
    <script>
        particlesJS("particles-js", {
            "particles": {
                "number": { "value": 100, "density": { "enable": true, "value_area": 800 } },
                "color": { "value": "#00d2ff" },
                "shape": { "type": "circle" },
                "opacity": { "value": 0.5 },
                "size": { "value": 3 },
                "line_linked": { "enable": true, "distance": 150, "color": "#00d2ff", "opacity": 0.4, "width": 1 },
                "move": { "enable": true, "speed": 3 }
            },
            "interactivity": {
                "events": { "onhover": { "enable": true, "mode": "grab" } }
            }
        });
    </script>
    <style>
        body { margin: 0; overflow: hidden; }
    </style>
    """,
    height=0, # Keeps the component hidden while the background runs
)

# --- UI STYLING ---
st.markdown("""
    <style>
    /* Make the main app transparent so we can see the particles */
    .stApp {
        background: transparent;
    }
    .chat-header {
        text-align: center;
        font-size: 4rem;
        background: linear-gradient(90deg, #00d2ff, #9d50bb);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        margin-bottom: 0px;
    }
    /* Hover lift effect for messages */
    [data-testid="stChatMessage"] {
        transition: all 0.3s ease;
        border: 1px solid rgba(255,255,255,0.05);
    }
    [data-testid="stChatMessage"]:hover {
        transform: scale(1.02);
        background-color: rgba(255,255,255,0.1) !important;
        border: 1px solid #00d2ff;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<h1 class="chat-header">Aura AI</h1>', unsafe_allow_html=True)

# --- CHAT LOGIC ---
model = init_chat_model("groq:meta-llama/llama-4-scout-17b-16e-instruct")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask Aura..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = model.invoke(prompt)
                st.markdown(response.content)
                st.session_state.messages.append({"role": "assistant", "content": response.content})
            except Exception as e:
                st.error(f"Error: {e}")

with st.sidebar:
    st.title("Control")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
