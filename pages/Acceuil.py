
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

# Configuration
st.set_page_config(
    page_title="Dashboard | Uber Analytics Pro",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS moderne - Thème blanc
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
    
    /* Cards Design */
    .dashboard-card {
        background: #ffffff;
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        height: 100%;
    }
    
    .dashboard-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        border-color: #d1d5db;
    }
    
    /* Metric Cards */
    .metric-card {
        composes: dashboard-card;
        text-align: center;
        position: relative;
        overflow: hidden;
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
        font-size: 2.8rem;
        font-weight: 800;
        color: #1e293b;
        margin-bottom: 0.5rem;
        line-height: 1;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    .metric-change {
        display: inline-block;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    
    .positive {
        background: #dcfce7;
        color: #166534;
        border: 1px solid #bbf7d0;
    }
    
    .negative {
        background: #fee2e2;
        color: #991b1b;
        border: 1px solid #fecaca;
    }
    
    /* Target Cards */
    .target-card {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 18px;
        padding: 2rem;
        border: 1px solid #e5e7eb;
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .target-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        border-color: #d1d5db;
    }
    
    .target-icon {
        font-size: 2.5rem;
        margin-bottom: 1.5rem;
        display: inline-block;
        padding: 0.75rem;
        background: #ffffff;
        border-radius: 12px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    
    /* Buttons */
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
    
    /* Logout Button */
    .logout-btn {
        background: #ffffff !important;
        color: #ef4444 !important;
        border: 1px solid #fca5a5 !important;
        box-shadow: none !important;
    }
    
    .logout-btn:hover {
        background: #fee2e2 !important;
        transform: translateY(-2px) !important;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 1.8rem;
        color: #1e293b;
        margin: 3rem 0 1.5rem 0;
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
    
    /* Welcome Message */
    .welcome-message {
        font-size: 1.1rem;
        color: #475569;
        line-height: 1.6;
        margin-bottom: 2rem;
        padding: 1rem;
        background: #f8fafc;
        border-radius: 12px;
        border-left: 4px solid #3b82f6;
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
    
    /* Quick Stats */
    .quick-stats {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem;
        background: #f8fafc;
        border-radius: 12px;
        margin: 1rem 0;
    }
    
    .stat-item {
        text-align: center;
    }
    
    .stat-value {
        font-size: 1.2rem;
        font-weight: 700;
        color: #1e293b;
    }
    
    .stat-label {
        font-size: 0.8rem;
        color: #64748b;
    }
    
    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
        margin: 2rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Vérifier login
if not st.session_state.get("logged_in", False):
    st.warning("🔒 Veuillez vous connecter pour accéder au dashboard")
    st.stop()

# ----------------------
# Récupérer les infos utilisateur
# ----------------------
try:
    from user_database import UserDatabase
    db = UserDatabase()
    user_info = db.get_user_info(st.session_state.get("username", ""))
except:
    user_info = {
        'full_name': 'Utilisateur',
        'email': 'user@example.com',
        'role': 'user',
        'created_at': datetime.now().strftime("%Y-%m-%d")
    }

# ----------------------
# Sidebar Personnalisée
# ----------------------
with st.sidebar:
    # Logo et header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem; padding: 1.5rem 0;">
        <div style="font-size: 2.5rem; color: #3b82f6; margin-bottom: 0.5rem;">🚗</div>
        <h2 style="color: #1e293b; margin-bottom: 0.2rem; font-size: 1.5rem;">Uber Analytics Pro</h2>
        <p style="color: #64748b; font-size: 0.85rem;">Dashboard Intelligence</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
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
    st.markdown(f'<span class="user-role">{user_info.get("role", "user").title()}</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Bouton déconnexion
    if st.button("🚪 Déconnexion", use_container_width=True, key="logout_main"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
    
    st.markdown("---")
    
    # Navigation
    st.markdown("### 📍 Navigation")
    
    menu_options = [
        ("🏠 Accueil", "Accueil.py"),
        ("📈 Visualisation", "Visualisation.py"),
        ("🧠 Modeling","modeling.py"),
        ("🤖 AI Assistant", "Ai_assistance.py"),
        ("⚙️ Paramètres", "settings.py")
    ]
    
    for option, page in menu_options:
        if st.button(f"{option}", use_container_width=True, key=f"nav_{page}"):
            st.switch_page(f"pages/{page}")
    
    st.markdown("---")
    
    # Quick Stats
    st.markdown("### 📊 Statistiques")
    st.markdown('<div class="quick-stats">', unsafe_allow_html=True)
    st.markdown("""
    <div class="stat-item">
        <div class="stat-value">98%</div>
        <div class="stat-label">Dispo</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">24/7</div>
        <div class="stat-label">Support</div>
    </div>
    <div class="stat-item">
        <div class="stat-value">99.9%</div>
        <div class="stat-label">Uptime</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------------
# Header Principal
# ----------------------
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    st.markdown('<h1 class="main-header">Uber Analytics Pro</h1>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="welcome-message">
    👋 <strong>Bonjour {user_info.get('full_name', '')} !</strong><br>
    Bienvenue sur votre dashboard intelligence mobilité. 
    Optimisez vos opérations avec des insights prédictifs en temps réel.
    </div>
    """, unsafe_allow_html=True)

with col2:
    date_filter = st.selectbox(
        "📅 Période d'analyse",
        ["Aujourd'hui", "7 derniers jours", "30 derniers jours", "Trimestre"],
        key="date_filter"
    )

with col3:
    if st.button("🔄 Actualiser les données", use_container_width=True):
        st.rerun()

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ----------------------
# Section: Cibles Principales
# ----------------------
st.markdown('<h2 class="section-header">🎯 Cibles Principales du Projet</h2>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="target-card">
        <div class="target-icon">🏢</div>
        <h3 style="color: #1e293b; margin-bottom: 0.75rem;">Entreprises de Mobilité</h3>
        <p style="color: #475569; font-size: 0.95rem; line-height: 1.6;">
        <strong style="color: #2563eb;">Uber, Bolt, etc.</strong><br>
        • Optimiser la flotte<br>
        • Ajuster les tarifs<br>
        • Stratégie globale
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="target-card">
        <div class="target-icon">👨‍✈️</div>
        <h3 style="color: #1e293b; margin-bottom: 0.75rem;">Chauffeurs</h3>
        <p style="color: #475569; font-size: 0.95rem; line-height: 1.6;">
        <strong style="color: #2563eb;">Partners drivers</strong><br>
        • Anticiper la demande<br>
        • Trajets rentables<br>
        • Planning optimisé
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="target-card">
        <div class="target-icon">👥</div>
        <h3 style="color: #1e293b; margin-bottom: 0.75rem;">Clients</h3>
        <p style="color: #475569; font-size: 0.95rem; line-height: 1.6;">
        <strong style="color: #2563eb;">User experience</strong><br>
        • Service rapide<br>
        • Adapté aux besoins<br>
        • Tarification juste
        </p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="target-card">
        <div class="target-icon">📋</div>
        <h3 style="color: #1e293b; margin-bottom: 0.75rem;">Gestionnaires</h3>
        <p style="color: #475569; font-size: 0.95rem; line-height: 1.6;">
        <strong style="color: #2563eb;">Logistique & Flotte</strong><br>
        • Zones à forte demande<br>
        • Disponibilité véhicules<br>
        • Optimisation ressources
        </p>
    </div>
    """, unsafe_allow_html=True)

# ----------------------
# Section: Métriques KPIs
# ----------------------
st.markdown('<h2 class="section-header">📊 Tableau de Bord en Temps Réel</h2>', unsafe_allow_html=True)

# Row 1 - Métriques principales
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">12.8K</div>
        <div class="metric-label">Trajets Quotidiens</div>
        <span class="metric-change positive">+12.5%</span>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 1rem;">↗️ +1,423 vs hier</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">$124.8K</div>
        <div class="metric-label">Revenue Journalier</div>
        <span class="metric-change positive">+8.2%</span>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 1rem;">💰 Mois en cours</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">4.8K</div>
        <div class="metric-label">Clients Actifs</div>
        <span class="metric-change positive">+3.7%</span>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 1rem;">👥 +172 nouveaux</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">4.8★</div>
        <div class="metric-label">Satisfaction</div>
        <span class="metric-change positive">+0.3</span>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 1rem;">⭐ Score clients</p>
    </div>
    """, unsafe_allow_html=True)

# Row 2 - Métriques secondaires
st.markdown('<div style="margin: 2rem 0;"></div>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">1.2K</div>
        <div class="metric-label">Chauffeurs Online</div>
        <span class="metric-change positive">+5.2%</span>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 1rem;">👨‍✈️ Disponibles</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">4.2min</div>
        <div class="metric-label">Temps Attente</div>
        <span class="metric-change negative">-8.1%</span>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 1rem;">⏱️ Amélioration</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">96.7%</div>
        <div class="metric-label">Acceptation</div>
        <span class="metric-change positive">+1.2%</span>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 1rem;">✅ Trajets acceptés</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-value">24</div>
        <div class="metric-label">Villes Actives</div>
        <span class="metric-change positive">+2</span>
        <p style="color: #64748b; font-size: 0.85rem; margin-top: 1rem;">🏙️ Zones couvertes</p>
    </div>
    """, unsafe_allow_html=True)

# ----------------------
# Section: Fonctionnalités
# ----------------------
st.markdown('<h2 class="section-header">🚀 Fonctionnalités Principales</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="dashboard-card">
        <div style="font-size: 2.5rem; background: linear-gradient(90deg, #3b82f6, #8b5cf6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 1rem;">📊</div>
        <h3 style="color: #1e293b; margin-bottom: 1rem;">Analytics Avancés</h3>
        <p style="color: #475569; line-height: 1.6; font-size: 0.95rem;">
        • Machine Learning prédictif<br>
        • Analyse comportementale<br>
        • Dashboard interactif<br>
        • Rapports automatiques
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="dashboard-card">
        <div style="font-size: 2.5rem; background: linear-gradient(90deg, #8b5cf6, #ec4899); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 1rem;">🤖</div>
        <h3 style="color: #1e293b; margin-bottom: 1rem;">AI Assistance</h3>
        <p style="color: #475569; line-height: 1.6; font-size: 0.95rem;">
        • Recommandations intelligentes<br>
        • Chatbot conversationnel<br>
        • Prédiction de demande<br>
        • Optimisation dynamique
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="dashboard-card">
        <div style="font-size: 2.5rem; background: linear-gradient(90deg, #10b981, #3b82f6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 1rem;">⚡</div>
        <h3 style="color: #1e293b; margin-bottom: 1rem;">Performance</h3>
        <p style="color: #475569; line-height: 1.6; font-size: 0.95rem;">
        • Monitoring temps réel<br>
        • Alertes automatiques<br>
        • KPI personnalisés<br>
        • Benchmarks sectoriels
        </p>
    </div>
    """, unsafe_allow_html=True)

# ----------------------
# Section: Actions Rapides
# ----------------------
st.markdown('<h2 class="section-header">⚡ Actions Rapides</h2>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("📊 Lancer l'Analyse", use_container_width=True):
        st.switch_page("pages/overview.py")

with col2:
    if st.button("📈 Visualiser", use_container_width=True):
        st.switch_page("pages/visualisation.py")

with col3:
    if st.button("🤖 Assistant IA", use_container_width=True):
        st.switch_page("pages/3_🤖_AI_Assistance.py")

with col4:
    if st.button("⚙️ Paramètres", use_container_width=True):
        st.switch_page("pages/4_⚙️_Settings.py")

# ----------------------
# Footer avec info utilisateur
# ----------------------
st.markdown("---")

col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    st.markdown(f"""
    <div style="color: #64748b; font-size: 0.9rem;">
        👤 <strong>{user_info.get('full_name', 'Utilisateur')}</strong> | 
        ✉️ {user_info.get('email', 'user@example.com')} | 
        🎯 {user_info.get('role', 'user').title()}
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="color: #64748b; font-size: 0.9rem; text-align: center;">
        🕐 Session: {datetime.now().strftime('%H:%M')}
    </div>
    """, unsafe_allow_html=True)

with col3:
    if st.button("🚪 Déconnexion", use_container_width=True, key="logout_footer"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

st.markdown("""
<div style="text-align: center; color: #94a3b8; padding: 2rem 0; font-size: 0.85rem;">
    <p>🚗 <strong>Uber Analytics Pro</strong> - Plateforme d'intelligence mobilité avancée • v2.0</p>
    <p style="margin-top: 0.5rem;">
    📍 Cibles: Entreprises • Chauffeurs • Clients • Gestionnaires | 
    📅 Dernière mise à jour: {}
    </p>
</div>
""".format(datetime.now().strftime("%d/%m/%Y %H:%M")), unsafe_allow_html=True)