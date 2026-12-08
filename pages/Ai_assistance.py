# pages/3_🤖_AI_Assistance.py - Chatbot IA avec Google Gemini
import streamlit as st
import google.generativeai as genai
import pandas as pd
from datetime import datetime
import json
import os
from typing import Dict, List
import time

# Configuration de la page
st.set_page_config(
    page_title="AI Assistant | Uber Analytics",
    page_icon="🤖",
    layout="wide"
)

# ----------------------
# CSS moderne - Thème amélioré
# ----------------------
st.markdown("""
<style>
    /* Main Theme - Blanc pur */
    .stApp {
        background: #ffffff;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }
    
    /* Sidebar - Blanc avec légère ombre */
    [data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e5e7eb;
        box-shadow: 2px 0 10px rgba(0, 0, 0, 0.03);
    }
    
    /* Header Principal */
    .main-header {
        font-size: 2.8rem;
        background: linear-gradient(90deg, #2563eb 0%, #7c3aed 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }
    
    /* Chat Container amélioré */
    .chat-container {
        background: white;
        border-radius: 20px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
        padding: 2rem;
        height: 65vh;
        overflow-y: auto;
        margin-bottom: 2rem;
        transition: all 0.3s ease;
    }
    
    .chat-container:hover {
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.08);
        border-color: #d1d5db;
    }
    
    /* Messages améliorés */
    .user-message {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        padding: 1.2rem 1.5rem;
        border-radius: 18px 18px 4px 18px;
        margin: 0.8rem 0;
        max-width: 80%;
        margin-left: auto;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.2);
        transition: transform 0.2s ease;
    }
    
    .user-message:hover {
        transform: translateX(-5px);
    }
    
    .ai-message {
        background: #f8fafc;
        color: #1e293b;
        padding: 1.2rem 1.5rem;
        border-radius: 18px 18px 18px 4px;
        margin: 0.8rem 0;
        max-width: 80%;
        margin-right: auto;
        border: 1px solid #e2e8f0;
        position: relative;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.03);
        transition: transform 0.2s ease;
    }
    
    .ai-message:hover {
        transform: translateX(5px);
    }
    
    .ai-message::before {
        content: '🤖';
        position: absolute;
        left: -40px;
        top: 50%;
        transform: translateY(-50%);
        font-size: 1.2rem;
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        box-shadow: 0 4px 10px rgba(59, 130, 246, 0.3);
    }
    
    /* Input Area améliorée */
    .input-container {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 20px;
        padding: 1.2rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
        transition: all 0.3s ease;
    }
    
    .input-container:focus-within {
        border-color: #3b82f6;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.15);
        transform: translateY(-2px);
    }
    
    /* Quick Actions améliorées */
    .quick-action {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 0.8rem 1rem;
        margin: 0.3rem;
        cursor: pointer;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        font-size: 0.9rem;
        text-align: center;
        color: #4b5563;
        box-shadow: 0 2px 5px rgba(0, 0, 0, 0.03);
    }
    
    .quick-action:hover {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-color: #3b82f6;
        color: #2563eb;
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.15);
    }
    
    /* Typing animation améliorée */
    .typing-indicator {
        display: flex;
        padding: 1.5rem;
        align-items: center;
        background: #f8fafc;
        border-radius: 15px;
        margin: 1rem 0;
    }
    
    .typing-dot {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        margin: 0 3px;
        animation: typing 1.4s infinite ease-in-out;
    }
    
    @keyframes typing {
        0%, 80%, 100% { transform: scale(0.6); opacity: 0.5; }
        40% { transform: scale(1); opacity: 1; }
    }
    
    /* User Info Card - Design élégant */
    .user-info-card {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid #e2e8f0;
        margin: 1rem 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    
    .user-avatar {
        font-size: 2.5rem;
        margin-right: 1rem;
        display: inline-block;
    }
    
    .user-name {
        font-size: 1.2rem;
        color: #1e293b;
        font-weight: 600;
        margin-bottom: 0.25rem;
    }
    
    .user-role {
        font-size: 0.9rem;
        color: #64748b;
        background: #e2e8f0;
        padding: 0.25rem 0.75rem;
        border-radius: 12px;
        display: inline-block;
        margin-top: 0.5rem;
    }
    
    /* Metric Cards améliorées */
    .metric-card {
        background: white;
        border-radius: 20px;
        padding: 1.5rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        text-align: center;
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
        border-radius: 20px 20px 0 0;
    }
    
    .metric-value {
        font-size: 2.2rem;
        font-weight: 800;
        color: #1e293b;
        margin-bottom: 0.5rem;
        line-height: 1;
    }
    
    .metric-label {
        font-size: 0.85rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 600;
    }
    
    /* Status Indicator */
    .status-indicator {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-right: 8px;
    }
    
    .status-online {
        background: #10b981;
        box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.2);
    }
    
    /* Divider amélioré */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
        margin: 1.5rem 0;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 1.8rem;
        color: #1e293b;
        margin: 2rem 0 1.5rem 0;
        padding-bottom: 0.75rem;
        border-bottom: 2px solid #f1f5f9;
        font-weight: 700;
        position: relative;
    }
    
    .section-header::after {
        content: '';
        position: absolute;
        bottom: -2px;
        left: 0;
        width: 60px;
        height: 2px;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
    }
    
    /* Buttons améliorés */
    .stButton > button {
        background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(59, 130, 246, 0.3);
    }
    
    /* Feature Cards */
    .feature-card {
        background: white;
        border-radius: 18px;
        padding: 2rem;
        border: 1px solid #e5e7eb;
        height: 100%;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .feature-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 25px 35px -5px rgba(0, 0, 0, 0.1);
        border-color: #d1d5db;
    }
    
    .feature-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
    }
    
    /* Suggestions améliorées */
    .suggestion-chip {
        background: linear-gradient(135deg, #e8f0fe 0%, #f3f4f6 100%);
        border: 1px solid #d2e3fc;
        border-radius: 20px;
        padding: 0.6rem 1.5rem;
        margin: 0.4rem;
        display: inline-block;
        cursor: pointer;
        transition: all 0.3s ease;
        color: #2563eb;
        font-weight: 500;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }
    
    .suggestion-chip:hover {
        background: linear-gradient(135deg, #d2e3fc 0%, #e5e7eb 100%);
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(37, 99, 235, 0.15);
        color: #1d4ed8;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------
# Vérification authentification
# ----------------------
if not st.session_state.get("logged_in", False):
    st.warning("🔒 Veuillez vous connecter pour accéder à l'assistant IA")
    st.stop()

# ----------------------
# Configuration Gemini (VOTRE CLÉ API INTÉGRÉE)
# ----------------------
GEMINI_API_KEY = "AIzaSyDELUQuNhkCzHTUm2XFtMmMyiGEjaWHIXc"

# Configuration initiale de la session
if "gemini_configured" not in st.session_state:
    st.session_state.gemini_configured = False
    st.session_state.gemini_api_key = GEMINI_API_KEY
    st.session_state.gemini_model = "gemini-pro"  # Modèle par défaut

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": "👋 Bonjour ! Je suis votre assistant IA Uber Analytics, alimenté par Google Gemini. Je peux vous aider à analyser vos données, générer des insights, prédire des tendances et répondre à vos questions sur la mobilité. Comment puis-je vous aider aujourd'hui ?",
            "timestamp": datetime.now().strftime("%H:%M")
        }
    ]

if "thinking" not in st.session_state:
    st.session_state.thinking = False

if "message_count" not in st.session_state:
    st.session_state.message_count = 0

# ----------------------
# Récupérer les infos utilisateur pour la sidebar
# ----------------------
try:
    from user_database import UserDatabase
    db = UserDatabase()
    user_info = db.get_user_info(st.session_state.get("username", ""))
except:
    user_info = {
        'full_name': st.session_state.get("username", "Utilisateur"),
        'email': 'user@example.com',
        'role': 'Analyste',
        'created_at': datetime.now().strftime("%Y-%m-%d")
    }

# ----------------------
# Sidebar améliorée
# ----------------------
with st.sidebar:
    # Logo et header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem; padding: 1.5rem 0;">
        <div style="font-size: 3rem; background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem;">🤖</div>
        <h2 style="color: #1e293b; margin-bottom: 0.2rem; font-size: 1.5rem; font-weight: 700;">Assistant IA</h2>
        <p style="color: #64748b; font-size: 0.85rem;">Gemini Powered Analytics</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Carte utilisateur
    st.markdown('<div class="user-info-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown('<div class="user-avatar">👤</div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="user-name">{user_info.get("full_name", "Utilisateur")}</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="color: #64748b; font-size: 0.9rem;">{user_info.get("email", "user@example.com")}</div>', unsafe_allow_html=True)
        st.markdown(f'<span class="status-indicator status-online"></span><span style="color: #10b981; font-size: 0.8rem;">En ligne</span>', unsafe_allow_html=True)
    
    st.markdown('<div style="margin-top: 1rem;">', unsafe_allow_html=True)
    st.markdown(f'<span class="user-role">{user_info.get("role", "Analyste").title()}</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Navigation
    st.markdown('<h3 style="color: #1e293b; margin: 1.5rem 0 1rem 0;">📍 Navigation</h3>', unsafe_allow_html=True)
    
    menu_options = [
        ("🏠 Accueil", "Acceuil.py"),
        ("📈 Visualisation", "Visualisation.py"),
        ("🧠 Modeling", "modeling.py"),
        ("🤖 AI Assistant", "Ai_assistance.py"),
        ("⚙️ Paramètres", "settings.py")
    ]
    
    for option, page in menu_options:
        if st.button(f"{option}", use_container_width=True, key=f"nav_{page}"):
            st.switch_page(f"pages/{page}")
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Configuration Gemini
    st.markdown("### 🤖 Configuration IA")
    
    # Afficher la clé API intégrée
    st.success(f"✅ **Clé API intégrée activée**")
    st.code(f"{GEMINI_API_KEY[:15]}...", language="text")
    
    # Sélection du modèle
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        available_models = genai.list_models()
        model_names = [model.name for model in available_models]
        
        # Filtrer les modèles génératifs disponibles
        valid_models = []
        for model_name in model_names:
            if 'models/' in model_name:
                model_id = model_name.replace('models/', '')
                if any(x in model_id.lower() for x in ['gemini', 'text', 'generate']):
                    if 'vision' not in model_id.lower():
                        valid_models.append(model_id)
        
        if not valid_models:
            valid_models = ["gemini-pro", "text-bison-001"]
        
        selected_model = st.selectbox(
            "Modèle Gemini",
            valid_models,
            index=0 if "gemini-pro" in valid_models else 0,
            help="Sélectionnez le modèle d'IA à utiliser"
        )
        
        st.session_state.gemini_model = selected_model
        
    except Exception as e:
        st.error(f"❌ Erreur de configuration: {str(e)[:80]}")
        selected_model = "gemini-pro"
        st.session_state.gemini_model = selected_model
    
    # Paramètres avancés
    with st.expander("⚙️ Paramètres avancés"):
        temperature = st.slider(
            "Créativité (Temperature)", 
            0.0, 1.0, 0.7, 0.1,
            help="0 = plus précis, 1 = plus créatif"
        )
        
        max_output_tokens = st.slider(
            "Longueur max réponse", 
            100, 2048, 1024, 100,
            help="Nombre maximum de tokens dans la réponse"
        )
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Stats du chat
    st.markdown("### 📊 Statistiques")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{len(st.session_state.chat_history)}</div>
            <div class="metric-label">Messages</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{st.session_state.message_count}</div>
            <div class="metric-label">Session</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Boutons de contrôle
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Effacer Chat", use_container_width=True, type="secondary"):
            st.session_state.chat_history = [
                {
                    "role": "assistant",
                    "content": "👋 Conversation réinitialisée. Comment puis-je vous aider ?",
                    "timestamp": datetime.now().strftime("%H:%M")
                }
            ]
            st.session_state.message_count = 0
            st.rerun()
    
    with col2:
        export_disabled = len(st.session_state.chat_history) <= 1
        if st.button("💾 Exporter", use_container_width=True, type="secondary", disabled=export_disabled):
            chat_data = {
                "timestamp": datetime.now().isoformat(),
                "user": st.session_state.get("username", "anonymous"),
                "model": st.session_state.gemini_model,
                "messages": st.session_state.chat_history
            }
            
            json_data = json.dumps(chat_data, indent=2, ensure_ascii=False)
            
            st.download_button(
                label="📥 Télécharger JSON",
                data=json_data,
                file_name=f"uber_ai_chat_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
                mime="application/json",
                use_container_width=True
            )
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Bouton déconnexion
    if st.button("🚪 Déconnexion", use_container_width=True, key="logout_ai"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# ----------------------
# Fonctions principales Gemini (inchangées)
# ----------------------
def initialize_gemini_model():
    """Initialise et retourne le modèle Gemini configuré"""
    try:
        if not GEMINI_API_KEY:
            return None, "❌ Clé API Gemini non configurée"
        
        # Configuration de l'API
        genai.configure(api_key=GEMINI_API_KEY)
        
        # Configuration de sécurité
        safety_settings = [
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            }
        ]
        
        # Configuration du modèle
        generation_config = {
            "temperature": temperature if 'temperature' in locals() else 0.7,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": max_output_tokens if 'max_output_tokens' in locals() else 1024,
        }
        
        try:
            model = genai.GenerativeModel(
                model_name=st.session_state.gemini_model,
                generation_config=generation_config,
                safety_settings=safety_settings
            )
        except Exception as model_error:
            st.warning(f"Modèle {st.session_state.gemini_model} non disponible. Utilisation de gemini-pro.")
            model = genai.GenerativeModel(
                model_name="gemini-pro",
                generation_config=generation_config,
                safety_settings=safety_settings
            )
        
        st.session_state.gemini_configured = True
        return model, None
        
    except Exception as e:
        return None, f"❌ Erreur d'initialisation Gemini: {str(e)}"

def call_gemini_api(user_message: str, chat_history: List[Dict]) -> str:
    """Appelle l'API Gemini avec l'historique de conversation"""
    try:
        model, error = initialize_gemini_model()
        if error:
            return error
        
        # Préparer le contexte système pour Uber Analytics
        system_prompt = """Tu es un expert en analyse de données Uber et optimisation de la mobilité.
        Spécialisé dans:
        1. Analyse de performance des chauffeurs
        2. Optimisation des revenus et tarification
        3. Prédiction de demande et gestion de flotte
        4. Analyse de satisfaction client
        5. Segmentation de marché et stratégie

        Tu dois:
        - Fournir des réponses précises et basées sur les données
        - Utiliser des statistiques et des métriques pertinentes
        - Proposer des recommandations actionnables
        - Structurer les réponses de manière claire
        - Utiliser du markdown pour améliorer la lisibilité
        - Être professionnel mais accessible

        Format recommandé pour les analyses:
        ## 🎯 Insight Principal
        **Contexte:** [Explication brève]
        **Données:** [Chiffres clés]
        **Impact:** [Effet potentiel]

        ## 📋 Actions Recommandées
        1. [Action 1 avec détails]
        2. [Action 2 avec détails]
        3. [Action 3 avec détails]

        ## 📊 KPI à Surveiller
        - [KPI 1]: [Valeur cible et fréquence]
        - [KPI 2]: [Valeur cible et fréquence]

        Pour les prédictions:
        - Inclure un niveau de confiance
        - Mentionner les facteurs d'influence
        - Proposer des scénarios alternatifs

        Pour les optimisations:
        - Estimer le gain potentiel
        - Détailler les étapes d'implémentation
        - Identifier les risques et mitigations"""
        
        # Construire l'historique de conversation
        chat = model.start_chat(history=[])
        
        # Ajouter l'historique récent
        history_text = ""
        for msg in chat_history[-6:]:  # Garder les 6 derniers messages pour contexte
            if msg["role"] == "user":
                history_text += f"Utilisateur: {msg['content']}\n"
            elif msg["role"] == "assistant":
                history_text += f"Assistant: {msg['content']}\n"
        
        prompt = f"{system_prompt}\n\nHistorique de conversation:\n{history_text}\n\nNouvelle question utilisateur: {user_message}\n\nFournis une réponse complète et structurée:"
        
        # Générer la réponse avec timeout
        response = model.generate_content(prompt)
        
        # Incrémenter le compteur de messages
        st.session_state.message_count += 1
        
        return response.text
        
    except Exception as e:
        error_msg = str(e).lower()
        if "quota" in error_msg or "resource exhausted" in error_msg:
            return "⚠️ Limite de quota atteinte pour l'API Gemini. L'API gratuite a des limites d'utilisation. Réessayez dans quelques heures ou contactez l'administrateur."
        elif "api key" in error_msg or "permission" in error_msg or "invalid" in error_msg:
            return "❌ Problème avec la clé API Gemini. Veuillez vérifier la configuration."
        elif "safety" in error_msg:
            return "⚠️ La requête a été bloquée pour des raisons de sécurité. Veuillez reformuler votre question."
        elif "timeout" in error_msg:
            return "⏱️ Délai d'attente dépassé. Le serveur met trop de temps à répondre. Réessayez avec une question plus simple."
        elif "404" in error_msg or "not found" in error_msg:
            return "❌ Modèle non disponible. Le modèle sélectionné n'existe pas dans cette version de l'API. Essayez avec 'gemini-pro'."
        else:
            return f"⚠️ Erreur technique: {str(e)[:150]}..."

def format_gemini_response(text: str) -> str:
    """Formate la réponse Gemini pour une meilleure présentation"""
    # Ajouter des sauts de ligne pour les listes
    text = text.replace("• ", "\n• ")
    text = text.replace("- ", "\n- ")
    
    # Formater les titres
    text = text.replace("## ", "\n## ")
    text = text.replace("### ", "\n### ")
    
    # Formater les sections spécifiques avec emojis
    sections = [
        ("Insight Principal:", "🎯"),
        ("Contexte:", "📝"),
        ("Données:", "📊"),
        ("Impact:", "⚡"),
        ("Actions Recommandées:", "📋"),
        ("KPI à Surveiller:", "📈"),
        ("Recommandation:", "💡"),
        ("Étapes:", "📍"),
        ("Risques:", "⚠️"),
        ("Gain Potentiel:", "💰"),
        ("Prédiction:", "🔮"),
        ("Optimisation:", "⚙️"),
        ("Conseil:", "💎"),
        ("Note:", "📌"),
        ("Exemple:", "✨")
    ]
    
    for section, emoji in sections:
        if section in text:
            text = text.replace(section, f"\n**{emoji} {section}**\n")
    
    return text

# ----------------------
# Interface principale améliorée
# ----------------------
# Header avec statut API
col1, col2, col3 = st.columns([3, 1, 1])

with col1:
    st.markdown('<h1 class="main-header">🤖 Assistant IA Uber Analytics</h1>', unsafe_allow_html=True)
    
    # Statut API amélioré
    api_status_class = "status-active"
    api_status_text = f"✅ Google Gemini Pro - {selected_model}"
    
    st.markdown(f"""
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 1.5rem;">
        <span style="padding: 0.4rem 1rem; background: #dcfce7; color: #166534; border-radius: 20px; font-size: 0.85rem; font-weight: 600; border: 1px solid #bbf7d0;">
            {api_status_text}
        </span>
        <span style="padding: 0.4rem 1rem; background: #e8f0fe; color: #1d4ed8; border-radius: 20px; font-size: 0.85rem; font-weight: 600; border: 1px solid #d2e3fc;">
            👤 {st.session_state.get('username', 'Invité')}
        </span>
    </div>
    """, unsafe_allow_html=True)

with col2:
    if st.button("🔄 Rafraîchir", use_container_width=True, help="Actualiser l'interface"):
        st.rerun()

with col3:
    st.markdown(f"""
    <div style="text-align: right; color: #64748b; font-size: 0.9rem;">
        <div style="font-size: 0.8rem; color: #94a3b8; margin-bottom: 0.3rem;">🕐 {datetime.now().strftime('%H:%M')}</div>
        <div style="font-weight: 700; color: #1e293b;">{st.session_state.message_count}</div>
        <div style="font-size: 0.8rem;">requêtes IA</div>
    </div>
    """, unsafe_allow_html=True)

# Suggestions rapides améliorées
st.markdown('<h2 class="section-header">💡 Questions rapides</h2>', unsafe_allow_html=True)

suggestions = [
    ("💰", "Optimiser mes revenus Uber", "Stratégies de maximisation des gains"),
    ("📊", "Analyser la performance chauffeurs", "Indicateurs et optimisation"),
    ("🔮", "Prédire la demande de demain", "Analyse prédictive et tendances"),
    ("🎯", "Segmenter ma clientèle efficacement", "Marketing et personnalisation"),
    ("⚡", "Réduire les temps d'attente clients", "Optimisation opérationnelle"),
    ("😊", "Améliorer la satisfaction client", "Retours et améliorations"),
    ("🌍", "Analyser le revenue par zone", "Géomarketing et stratégie"),
    ("📈", "Générer un rapport analytics", "Reporting automatique")
]

# Afficher les suggestions en grille 2x4
for i in range(0, len(suggestions), 4):
    cols = st.columns(4)
    for j in range(4):
        if i + j < len(suggestions):
            with cols[j]:
                emoji, title, desc = suggestions[i + j]
                if st.button(
                    f"{emoji} {title}", 
                    key=f"sugg_{i+j}", 
                    use_container_width=True,
                    help=desc
                ):
                    st.session_state.chat_input = title
                    st.rerun()

# Conteneur de chat
st.markdown('<div class="chat-container" id="chat-container">', unsafe_allow_html=True)

# Afficher l'historique
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="user-message">
            <div style="font-weight: 600; margin-bottom: 0.5rem;">👤 Vous</div>
            <div>{msg['content']}</div>
            <div style="font-size: 0.75rem; color: rgba(255,255,255,0.8); margin-top: 0.5rem; text-align: right;">
                {msg.get('timestamp', '')}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="ai-message">
            <div style="font-weight: 600; color: #3b82f6; margin-bottom: 0.5rem;">🤖 Assistant Gemini</div>
            <div>{format_gemini_response(msg['content'])}</div>
            <div style="font-size: 0.75rem; color: #64748b; margin-top: 0.5rem; text-align: right;">
                {msg.get('timestamp', '')} • {st.session_state.gemini_model}
            </div>
        </div>
        """, unsafe_allow_html=True)

# Indicateur de "typing"
if st.session_state.thinking:
    st.markdown("""
    <div class="typing-indicator">
        <div class="typing-dot" style="animation-delay: 0s"></div>
        <div class="typing-dot" style="animation-delay: 0.2s"></div>
        <div class="typing-dot" style="animation-delay: 0.4s"></div>
        <span style="color: #475569; font-size: 0.95rem; margin-left: 15px; font-weight: 500;">
            Gemini génère une réponse personnalisée...
        </span>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# JavaScript pour auto-scroll
st.markdown("""
<script>
    // Auto-scroll vers le bas du chat
    function scrollToBottom() {
        var container = document.getElementById('chat-container');
        if (container) {
            container.scrollTop = container.scrollHeight;
        }
    }
    
    // Exécuter après chaque mise à jour
    window.addEventListener('load', scrollToBottom);
    setTimeout(scrollToBottom, 100);
    setInterval(scrollToBottom, 500);
</script>
""", unsafe_allow_html=True)

# Zone de saisie améliorée
st.markdown('<div class="section-header">💬 Conversation IA</div>', unsafe_allow_html=True)

# Utiliser une variable de session pour préserver l'input
if "chat_input" not in st.session_state:
    st.session_state.chat_input = ""

col1, col2 = st.columns([5, 1])

with col1:
    user_input = st.text_area(
        " ",
        value=st.session_state.chat_input,
        placeholder="Ex: Comment optimiser mes revenus Uber avec l'analyse de données ? Quels sont les meilleurs horaires pour travailler ? Comment réduire mes coûts d'opération ?",
        label_visibility="collapsed",
        height=100,
        max_chars=2000,
        key="chat_input_area"
    )

with col2:
    send_disabled = not user_input.strip()
    send_button = st.button(
        "📤 Envoyer", 
        use_container_width=True, 
        type="primary",
        disabled=send_disabled,
        help="Envoyer votre question à l'IA"
    )

# Traitement de la requête
if send_button and user_input.strip():
    # Enregistrer le message utilisateur
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input,
        "timestamp": datetime.now().strftime("%H:%M")
    })
    
    # Réinitialiser l'input
    st.session_state.chat_input = ""
    
    # Afficher l'indicateur de traitement
    st.session_state.thinking = True
    
    # Rafraîchir pour montrer le message utilisateur
    st.rerun()

# Si nous venons d'envoyer un message, appeler l'API
if st.session_state.thinking:
    # Dernier message utilisateur
    last_user_message = st.session_state.chat_history[-1]["content"]
    
    # Appeler Gemini avec un indicateur de progression
    progress_text = st.empty()
    progress_text.info("Gemini analyse votre question...")
    
    try:
        ai_response = call_gemini_api(last_user_message, st.session_state.chat_history)
        progress_text.empty()
        
    except Exception as e:
        ai_response = f"❌ Erreur lors de l'appel à l'API: {str(e)[:100]}"
        progress_text.error("Erreur lors de la génération de la réponse")
    
    # Enregistrer la réponse
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": ai_response,
        "timestamp": datetime.now().strftime("%H:%M")
    })
    
    # Réinitialiser l'état
    st.session_state.thinking = False
    
    # Rafraîchir pour montrer la réponse
    st.rerun()

# ----------------------
# Section Features améliorée
# ----------------------
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">🚀 Fonctionnalités Premium</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size: 2.5rem; margin-bottom: 1.5rem;">📊</div>
        <h4 style="color: #1e293b; margin-bottom: 0.8rem;">Analyse Avancée</h4>
        <p style="color: #64748b; font-size: 0.95rem; line-height: 1.5;">
        Insights basés sur les données, KPI personnalisés, tendances prédictives et analyses de performance détaillées.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size: 2.5rem; margin-bottom: 1.5rem;">💡</div>
        <h4 style="color: #1e293b; margin-bottom: 0.8rem;">Recommandations IA</h4>
        <p style="color: #64748b; font-size: 0.95rem; line-height: 1.5;">
        Stratégies d'optimisation intelligentes, actions concrètes et plans étape par étape basés sur vos données.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size: 2.5rem; margin-bottom: 1.5rem;">⚡</div>na
        <h4 style="color: #1e293b; margin-bottom: 0.8rem;">Google Gemini Pro</h4>
        <p style="color: #64748b; font-size: 0.95rem; line-height: 1.5;">
        Modèle d'IA dernier cri avec compréhension contextuelle naturelle et réponses précises pour l'analytique.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ----------------------
# Footer amélioré
# ----------------------
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown(f"""
<div style="text-align: center; color: #94a3b8; padding: 2rem 0; font-size: 0.85rem;">
    <div style="display: inline-flex; align-items: center; gap: 8px; margin-bottom: 0.5rem;">
        <div style="width: 6px; height: 6px; background: #10b981; border-radius: 50%;"></div>
        <p><strong>Uber Analytics AI Assistant v2.1</strong> • Powered by Google Gemini API • Session active</p>
    </div>
    <p style="margin-top: 0.5rem; font-size: 0.8rem; color: #cbd5e1;">
    💡 <strong>Conseil expert:</strong> Plus votre question est précise et contextuelle, plus la réponse sera pertinente et actionnable pour votre activité Uber
    </p>
</div>
""", unsafe_allow_html=True)