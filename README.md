\# 🧠 MemoBot — Chatbot avec Mémoire



Un chatbot local qui se souvient de toute la conversation, construit avec Python, Ollama (LLM en local) et Streamlit pour l'interface.



\## 📋 Description



MemoBot est un assistant conversationnel qui garde en mémoire l'historique complet des échanges, contrairement à un simple appel API classique où chaque requête est indépendante. L'interface reproduit le style des applications de messagerie modernes (bulles alignées à droite/gauche).



\## ✨ Fonctionnalités



\- 💬 Interface de chat moderne avec bulles alignées (utilisateur à droite, bot à gauche)

\- 🧠 Mémoire conversationnelle complète (le bot se souvient de tout l'échange)

\- 💾 Persistance de l'historique dans un fichier JSON (survit aux redémarrages)

\- 🗑️ Bouton pour réinitialiser la conversation

\- 🎨 Design personnalisé (thème bleu marine professionnel)

\- 🖥️ 100% local — aucune donnée envoyée sur internet, aucune clé API nécessaire

\- ⚠️ Gestion d'erreur si Ollama n'est pas lancé



\## 🛠️ Tech Stack



\- \*\*Python 3.12\*\*

\- \*\*\[Ollama](https://ollama.com)\*\* — exécution locale du modèle LLM (llama3.2)

\- \*\*\[Streamlit](https://streamlit.io)\*\* — interface web

\- \*\*JSON\*\* — persistance de l'historique de conversation



\## 📦 Installation



\### Prérequis

\- Python 3.12 installé

\- \[Ollama](https://ollama.com/download) installé sur ta machine



\### Étapes



1\. \*\*Cloner le projet\*\*

```bash

git clone https://github.com/saberghalmi/memobot.git

cd memobot

```



2\. \*\*Créer et activer un environnement virtuel\*\*

```bash

python -m venv venv

venv\\Scripts\\activate      # Windows

```



3\. \*\*Installer les dépendances\*\*

```bash

pip install -r requirements.txt

```



4\. \*\*Télécharger le modèle Ollama\*\*

```bash

ollama pull llama3.2

```



5\. \*\*Lancer l'application\*\*

```bash

streamlit run app.py

```



L'application s'ouvre automatiquement dans le navigateur à l'adresse `http://localhost:8501`.



\## 📁 Structure du projet



```

memobot/

├── app.py               # Application principale Streamlit

├── historique.json      # Historique de conversation (généré automatiquement)

├── requirements.txt     # Dépendances Python

└── README.md

```



\## 🎓 Ce que j'ai appris



\- Comment un LLM gère (ou plutôt ne gère pas nativement) l'historique de conversation

\- Les limites de la fenêtre de contexte (context window) et comment les contourner

\- L'utilisation de `st.session\_state` pour la persistance de données dans Streamlit

\- La gestion de mémoire conversationnelle avec un modèle local via Ollama

\- La création d'une interface de chat personnalisée avec CSS/HTML dans Streamlit



\## 🚀 Améliorations possibles



\- \[ ] Résumé automatique des longues conversations (memory compression)

\- \[ ] Support multi-conversations (plusieurs sessions sauvegardées)

\- \[ ] Choix du modèle depuis l'interface (llama3.2, mistral, etc.)

\- \[ ] Déploiement sur Streamlit Community Cloud



\## 👤 Auteur



\*\*Saber Ghalmi\*\*

Étudiant en Génie Informatique Industrielle — ENET'COM Sfax

Portfolio : \[saberghalmi.github.io](https://saberghalmi.github.io)

GitHub : \[@saberghalmi](https://github.com/saberghalmi)



\## 📄 Licence



Projet réalisé dans un cadre d'apprentissage personnel.



