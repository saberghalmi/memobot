import streamlit as st
import ollama
import json
import os

FICHIER_HISTORIQUE = "historique.json"

def charger_historique():
    if os.path.exists(FICHIER_HISTORIQUE):
        with open(FICHIER_HISTORIQUE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def sauvegarder_historique(historique):
    with open(FICHIER_HISTORIQUE, "w", encoding="utf-8") as f:
        json.dump(historique, f, ensure_ascii=False, indent=2)

st.set_page_config(page_title="MemoBot", page_icon="🧠", layout="centered")

st.markdown("""
    <style>
    .stApp {
        background-color: #f5f5f5;
        color: #1a1a1a;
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
    .stChatInput textarea {
        color: #1a1a1a !important;
    }
    .message-row {
        display: flex;
        margin-bottom: 12px;
        width: 100%;
    }
    .message-row.user {
        justify-content: flex-end;
    }
    .message-row.assistant {
        justify-content: flex-start;
    }
    .bubble {
        max-width: 70%;
        padding: 10px 15px;
        border-radius: 15px;
        font-size: 15px;
        line-height: 1.4;
    }
    .bubble.user {
        background-color: #2c5282;
        color: white;
        border-bottom-right-radius: 3px;
    }
    .bubble.assistant {
        background-color: #ffffff;
        color: #1a1a1a;
        border-bottom-left-radius: 3px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <div style="text-align:center; padding: 10px 0 20px 0;">
        <h1 style="color:#2c5282; font-family:'Georgia', serif; margin-bottom:0;">
            🧠 MemoBot
        </h1>
        <p style="color:#666666; font-size:14px; margin-top:4px;">
            Ton assistant qui n'oublie jamais la conversation
        </p>
    </div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Options")
    if st.button("🗑️ Nouvelle conversation"):
        st.session_state.historique = []
        sauvegarder_historique([])
        st.rerun()

if "historique" not in st.session_state:
    st.session_state.historique = charger_historique()

for message in st.session_state.historique:
    role = message["role"]
    contenu = message["content"]
    st.markdown(f"""
        <div class="message-row {role}">
            <div class="bubble {role}">{contenu}</div>
        </div>
    """, unsafe_allow_html=True)

message_utilisateur = st.chat_input("Écris ton message...")

if message_utilisateur:
    st.session_state.historique.append({"role": "user", "content": message_utilisateur})
    sauvegarder_historique(st.session_state.historique)

    reponse = ollama.chat(model="llama3.2", messages=st.session_state.historique)
    contenu_reponse = reponse["message"]["content"]

    st.session_state.historique.append({"role": "assistant", "content": contenu_reponse})
    sauvegarder_historique(st.session_state.historique)

    st.rerun()
