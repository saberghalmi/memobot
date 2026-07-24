import streamlit as st
import ollama

st.set_page_config(page_title="ChatBot Pro", page_icon="💬", layout="centered")

st.markdown("""
    <style>
    .stApp {
        background-color: #f5f5f5;
        color: #1a1a1a;
    }
    .stApp, .stApp p, .stApp span, .stApp div, .stApp label {
        color: #1a1a1a;
    }
    [data-testid="stChatMessage"] {
        background-color: #ffffff;
        border-radius: 10px;
        padding: 10px;
        margin-bottom: 10px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }
    [data-testid="stChatMessage"] p {
        color: #1a1a1a !important;
    }
    .stChatInput textarea {
        color: #1a1a1a !important;
    }
    section[data-testid="stSidebar"] {
        background-color: #2c5282;
    }
    section[data-testid="stSidebar"] * {
        color: #ffffff !important;
    }
    .stButton button {
        background-color: #2c5282;
        color: white !important;
        border-radius: 6px;
        border: none;
    }
    .stButton button:hover {
        background-color: #3a6ba5;
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Options")
    if st.button("🗑️ Nouvelle conversation"):
        st.session_state.historique = []
        st.rerun()

if "historique" not in st.session_state:
    st.session_state.historique = []

for message in st.session_state.historique:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

message_utilisateur = st.chat_input("Écris ton message...")

if message_utilisateur:
    with st.chat_message("user"):
        st.markdown(message_utilisateur)

    st.session_state.historique.append({"role": "user", "content": message_utilisateur})

    with st.chat_message("assistant"):
        with st.spinner("Réflexion..."):
            reponse = ollama.chat(model="llama3.2", messages=st.session_state.historique)
            contenu_reponse = reponse["message"]["content"]
        st.markdown(contenu_reponse)

    st.session_state.historique.append({"role": "assistant", "content": contenu_reponse})