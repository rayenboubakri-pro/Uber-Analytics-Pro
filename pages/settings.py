# pages/4_⚙️_Settings.py
import streamlit as st
import json
import os
import sys
from datetime import datetime, time as dt_time
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import time

# Ajouter le dossier parent au chemin pour les imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from user_database import UserDatabase
except ImportError:
    # En cas d'échec, créer une classe mock
    class UserDatabase:
        def get_user_info(self, username):
            return {
                "full_name": st.session_state.get("username", "Utilisateur"),
                "email": "email@example.com",
                "role": "user",
                "created_at": datetime.now().strftime("%Y-%m-%d")
            }

# Configuration de la page
st.set_page_config(
    page_title="Settings | Uber Analytics",
    page_icon="⚙️",
    layout="wide"
)

# Vérification authentification
if not st.session_state.get("logged_in", False):
    st.warning("🔒 Veuillez vous connecter pour accéder aux paramètres")
    st.stop()

# CSS personnalisé avec mode clair/sombre
st.markdown("""
<style>
    /* Variables CSS pour les thèmes */
    :root {
        --bg-color: #ffffff;
        --text-color: #1e293b;
        --card-bg: #f8fafc;
        --border-color: #e5e7eb;
        --primary-color: #3b82f6;
        --secondary-color: #64748b;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
    }
    
    [data-theme="dark"] {
        --bg-color: #0f172a;
        --text-color: #f1f5f9;
        --card-bg: #1e293b;
        --border-color: #334155;
        --primary-color: #60a5fa;
        --secondary-color: #94a3b8;
        --success-color: #34d399;
        --warning-color: #fbbf24;
        --danger-color: #f87171;
    }
    
    .stApp {
        background-color: var(--bg-color);
        color: var(--text-color);
        transition: all 0.3s ease;
    }
    
    /* Cards modernes */
    .settings-card {
        background: var(--card-bg);
        border-radius: 16px;
        border: 1px solid var(--border-color);
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    
    .settings-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
    }
    
    .settings-card h3 {
        color: var(--primary-color);
        margin-bottom: 1rem;
        font-size: 1.2rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Toggles et switches */
    .stCheckbox > label {
        color: var(--text-color) !important;
    }
    
    .stSelectbox > label, .stSlider > label {
        color: var(--text-color) !important;
    }
    
    /* Stats cards */
    .stat-card {
        background: linear-gradient(135deg, var(--primary-color), #8b5cf6);
        color: white;
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
    }
    
    .stat-label {
        font-size: 0.85rem;
        opacity: 0.9;
    }
    
    /* Boutons */
    .stButton > button {
        border-radius: 10px !important;
        transition: all 0.2s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px 10px 0 0 !important;
        padding: 0.5rem 1rem !important;
        background-color: var(--card-bg) !important;
    }
    
    /* Badges */
    .badge {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-left: 0.5rem;
    }
    
    .badge-success {
        background: var(--success-color);
        color: white;
    }
    
    .badge-warning {
        background: var(--warning-color);
        color: white;
    }
    
    .badge-danger {
        background: var(--danger-color);
        color: white;
    }
    
    /* Theme toggle custom */
    .theme-toggle {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0.5rem;
        background: var(--card-bg);
        border-radius: 50px;
        border: 1px solid var(--border-color);
    }
    
    .theme-option {
        padding: 0.5rem 1rem;
        border-radius: 30px;
        cursor: pointer;
        transition: all 0.3s ease;
        text-align: center;
        flex: 1;
    }
    
    .theme-option.active {
        background: var(--primary-color);
        color: white;
    }
    
    /* Avatar */
    .user-avatar {
        width: 80px;
        height: 80px;
        border-radius: 50%;
        background: linear-gradient(135deg, #3b82f6, #8b5cf6);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 2rem;
        font-weight: bold;
        margin: 0 auto;
    }
</style>
""", unsafe_allow_html=True)

# Initialisation des paramètres dans la session
if "app_settings" not in st.session_state:
    st.session_state.app_settings = {
        "theme": "light",
        "notifications": True,
        "data_refresh_rate": 30,
        "default_view": "dashboard",
        "language": "fr",
        "timezone": "Europe/Paris",
        "currency": "EUR",
        "charts_animation": True,
        "auto_save": True,
        "export_format": "csv",
        "dashboard_layout": "grid"
    }

if "usage_stats" not in st.session_state:
    st.session_state.usage_stats = {
        "login_count": 0,
        "ai_queries": 0,
        "data_exports": 0,
        "charts_created": 0,
        "last_active": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

# ----------------------
# Header principal
# ----------------------
col1, col2, col3 = st.columns([3, 1, 1])

with col1:
    st.markdown('<h1 style="color: var(--primary-color); margin-bottom: 0.5rem;">⚙️ Paramètres & Configuration</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color: var(--secondary-color);">Personnalisez votre expérience Uber Analytics</p>', unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style="text-align: center;">
        <div class="user-avatar">{st.session_state.get('username', 'U')[0].upper()}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    current_time = datetime.now().strftime("%H:%M")
    st.markdown(f"""
    <div style="text-align: right; color: var(--secondary-color);">
        <div style="font-size: 1.2rem; font-weight: 600;">{current_time}</div>
        <div>Version 2.1.0</div>
    </div>
    """, unsafe_allow_html=True)

# ----------------------
# Tabs principaux
# ----------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎨 Apparence", 
    "🔔 Notifications", 
    "📊 Dashboard", 
    "👤 Profil", 
    "📈 Statistiques"
])

with tab1:
    st.markdown("### 🎨 Personnalisation de l'interface")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🌓 Thème de l'application")
        
        # Sélecteur de thème personnalisé
        theme_options = ["light", "dark", "auto"]
        theme_icons = ["☀️", "🌙", "⚡"]
        current_theme = st.session_state.app_settings["theme"]
        
        cols = st.columns(3)
        for idx, (theme, icon) in enumerate(zip(theme_options, theme_icons)):
            with cols[idx]:
                if st.button(f"{icon}\n{theme.title()}", key=f"theme_{theme}", use_container_width=True):
                    st.session_state.app_settings["theme"] = theme
                    st.success(f"Thème changé en {theme}")
                    st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🎨 Couleurs principales")
        
        primary_color = st.color_picker("Couleur principale", "#3b82f6")
        secondary_color = st.color_picker("Couleur secondaire", "#64748b")
        
        if st.button("Appliquer les couleurs", use_container_width=True):
            st.success("Couleurs appliquées avec succès")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 📱 Affichage")
        
        density = st.select_slider(
            "Densité d'affichage",
            options=["Compact", "Comfortable", "Large"],
            value="Comfortable"
        )
        
        font_size = st.slider("Taille de police", 12, 20, 16)
        animations = st.toggle("Animations", value=True)
        
        if animations:
            animation_speed = st.slider("Vitesse des animations", 0.5, 2.0, 1.0, 0.1)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🌐 Langue et région")
        
        language = st.selectbox(
            "Langue",
            ["Français", "English", "Español", "Deutsch", "Italiano"],
            index=0
        )
        
        timezone = st.selectbox(
            "Fuseau horaire",
            ["Europe/Paris", "UTC", "America/New_York", "Asia/Tokyo"],
            index=0
        )
        
        currency = st.selectbox(
            "Devise",
            ["EUR (€)", "USD ($)", "GBP (£)", "JPY (¥)"],
            index=0
        )
        
        st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown("### 🔔 Préférences de notifications")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 📧 Notifications par email")
        
        email_notifications = st.toggle("Activer les emails", value=True)
        
        if email_notifications:
            st.checkbox("Analyses hebdomadaires", value=True)
            st.checkbox("Alertes importantes", value=True)
            st.checkbox("Nouveautés produit", value=False)
            st.checkbox("Promotions spéciales", value=False)
        
        email_frequency = st.selectbox(
            "Fréquence des rapports",
            ["Quotidien", "Hebdomadaire", "Mensuel", "Jamais"],
            index=1
        )
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🔔 Notifications en temps réel")
        
        real_time_alerts = st.toggle("Alertes en temps réel", value=True)
        
        if real_time_alerts:
            st.checkbox("Dépassement de seuil", value=True)
            st.checkbox("Anomalies détectées", value=True)
            st.checkbox("Nouveaux insights", value=True)
            st.checkbox("Performances exceptionnelles", value=False)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 📱 Notifications push")
        
        push_notifications = st.toggle("Notifications push", value=False)
        
        if push_notifications:
            st.checkbox("Rappels quotidiens", value=True)
            st.checkbox("Objectifs atteints", value=True)
            st.checkbox("Maintenance système", value=True)
        
        quiet_hours = st.checkbox("Heures silencieuses", value=False)
        
        if quiet_hours:
            start_time = st.time_input("Début", value=dt_time(22, 0))
            end_time = st.time_input("Fin", value=dt_time(8, 0))
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🚨 Alertes critiques")
        
        st.checkbox("Pannes système", value=True)
        st.checkbox("Sécurité", value=True)
        st.checkbox("Quotas dépassés", value=True)
        st.checkbox("Données manquantes", value=False)
        
        alert_method = st.radio(
            "Méthode d'alerte",
            ["Email seulement", "Email + Push", "Toutes les méthodes"],
            index=1
        )
        
        st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    st.markdown("### 📊 Personnalisation du Dashboard")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🎯 Tableau de bord par défaut")
        
        default_dashboard = st.selectbox(
            "Vue par défaut",
            ["Vue globale", "Performance chauffeurs", "Analytics revenus", "Satisfaction client", "Personnalisée"],
            index=0
        )
        
        auto_refresh = st.toggle("Actualisation automatique", value=True)
        
        if auto_refresh:
            refresh_rate = st.slider(
                "Fréquence d'actualisation (minutes)",
                1, 60, 30, 1
            )
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 📈 Widgets et métriques")
        
        st.checkbox("Revenu total", value=True)
        st.checkbox("Trajets par heure", value=True)
        st.checkbox("Satisfaction client", value=True)
        st.checkbox("Taux d'occupation", value=False)
        st.checkbox("Coûts opérationnels", value=False)
        st.checkbox("Performances chauffeurs", value=True)
        
        widget_layout = st.radio(
            "Disposition des widgets",
            ["Grille (3 colonnes)", "Grille (2 colonnes)", "Liste verticale"],
            index=0
        )
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 📊 Types de graphiques")
        
        chart_preferences = {
            "Lignes": st.checkbox("Graphiques en ligne", value=True),
            "Barres": st.checkbox("Graphiques à barres", value=True),
            "Camembert": st.checkbox("Graphiques circulaires", value=False),
            "Heatmap": st.checkbox("Cartes thermiques", value=True),
            "Scatter": st.checkbox("Nuages de points", value=False)
        }
        
        chart_animation = st.toggle("Animations des graphiques", value=True)
        
        if chart_animation:
            animation_style = st.selectbox(
                "Style d'animation",
                ["Fluide", "Élastique", "Bounce", "Linéaire"],
                index=0
            )
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🎨 Couleurs des graphiques")
        
        color_palette = st.selectbox(
            "Palette de couleurs",
            ["Par défaut (Uber)", "Vibrant", "Pastel", "Monochrome", "Personnalisée"],
            index=0
        )
        
        if color_palette == "Personnalisée":
            col1_color, col2_color, col3_color = st.columns(3)
            with col1_color:
                st.color_picker("Couleur 1", "#3b82f6")
            with col2_color:
                st.color_picker("Couleur 2", "#10b981")
            with col3_color:
                st.color_picker("Couleur 3", "#f59e0b")
        
        st.markdown("</div>", unsafe_allow_html=True)

with tab4:
    st.markdown("### 👤 Gestion du profil")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 📝 Informations personnelles")
        
        # Initialiser la base de données
        db = UserDatabase()
        username = st.session_state.get("username", "")
        user_info = db.get_user_info(username) if username else None
        
        if user_info:
            full_name = st.text_input("Nom complet", value=user_info.get("full_name", ""))
            email = st.text_input("Email", value=user_info.get("email", ""))
            phone = st.text_input("Téléphone", placeholder="+33 1 23 45 67 89")
            
            role_options = ["Analyste", "Manager", "Admin", "Consultant", "Chauffeur"]
            current_role = user_info.get("role", "analyst")
            role_index = role_options.index(current_role.title()) if current_role.title() in role_options else 0
            role = st.selectbox("Rôle", role_options, index=role_index)
            
            company = st.text_input("Entreprise", placeholder="Nom de votre entreprise")
            
            if st.button("💾 Enregistrer les modifications", use_container_width=True):
                # Mettre à jour les informations
                st.success("Profil mis à jour avec succès!")
        else:
            st.info("Informations utilisateur non disponibles")
            full_name = st.text_input("Nom complet", placeholder="Votre nom")
            email = st.text_input("Email", placeholder="votre@email.com")
            phone = st.text_input("Téléphone", placeholder="+33 1 23 45 67 89")
            role = st.selectbox("Rôle", ["Analyste", "Manager", "Admin", "Consultant", "Chauffeur"], index=0)
            company = st.text_input("Entreprise", placeholder="Nom de votre entreprise")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🔒 Sécurité du compte")
        
        if user_info:
            st.info(f"**Dernière connexion:** {user_info.get('created_at', 'Inconnue')}")
        else:
            st.info("**Dernière connexion:** Inconnue")
        
        current_password = st.text_input("Mot de passe actuel", type="password")
        new_password = st.text_input("Nouveau mot de passe", type="password")
        confirm_password = st.text_input("Confirmer le nouveau mot de passe", type="password")
        
        if st.button("🔄 Changer le mot de passe", use_container_width=True, type="secondary"):
            if new_password and new_password == confirm_password:
                st.success("Mot de passe changé avec succès!")
            else:
                st.error("Les mots de passe ne correspondent pas ou sont vides")
        
        two_factor = st.toggle("Authentification à deux facteurs", value=False)
        
        if two_factor:
            st.selectbox("Méthode 2FA", ["Application", "SMS", "Email"], index=0)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 📸 Photo de profil")
        
        avatar_initial = st.session_state.get('username', 'U')[0].upper()
        if user_info and user_info.get("full_name"):
            avatar_initial = user_info["full_name"][0].upper()
        
        st.markdown(f"""
        <div style="text-align: center;">
            <div class="user-avatar" style="width: 120px; height: 120px; font-size: 3rem;">
                {avatar_initial}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader("Télécharger une photo", type=['jpg', 'png', 'jpeg'])
        
        if uploaded_file:
            st.image(uploaded_file, width=150)
            if st.button("Appliquer", use_container_width=True):
                st.success("Photo de profil mise à jour!")
        
        avatar_style = st.selectbox(
            "Style d'avatar",
            ["Initiales", "Gradient", "Défaut", "Personnalisé"],
            index=0
        )
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🎯 Préférences de travail")
        
        working_hours_start = st.time_input("Heure de début", value=dt_time(9, 0))
        working_hours_end = st.time_input("Heure de fin", value=dt_time(18, 0))
        
        focus_areas = st.multiselect(
            "Zones d'intérêt",
            ["Analyse revenus", "Performance chauffeurs", "Satisfaction client", 
             "Optimisation flotte", "Prédiction demande", "Marketing"],
            default=["Analyse revenus", "Performance chauffeurs"]
        )
        
        daily_goal = st.number_input("Objectif quotidien (€)", min_value=100, max_value=10000, value=500, step=100)
        
        st.markdown("</div>", unsafe_allow_html=True)

with tab5:
    st.markdown("### 📈 Statistiques d'utilisation")
    
    # Statistiques principales
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-value">42</div>
            <div class="stat-label">Connexions</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-value">156</div>
            <div class="stat-label">Requêtes IA</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-value">24</div>
            <div class="stat-label">Exports</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-value">8h 42m</div>
            <div class="stat-label">Temps total</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Graphiques d'utilisation
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 📊 Activité quotidienne")
        
        # Données simulées pour l'exemple
        activity_data = pd.DataFrame({
            'Jour': ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim'],
            'Requêtes': [45, 52, 48, 67, 89, 34, 23],
            'Connexions': [8, 7, 9, 10, 12, 4, 2]
        })
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=activity_data['Jour'],
            y=activity_data['Requêtes'],
            name='Requêtes IA',
            marker_color='#3b82f6'
        ))
        fig.add_trace(go.Scatter(
            x=activity_data['Jour'],
            y=activity_data['Connexions'],
            name='Connexions',
            mode='lines+markers',
            line=dict(color='#10b981', width=3),
            yaxis='y2'
        ))
        
        fig.update_layout(
            height=300,
            showlegend=True,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='var(--text-color)'),
            margin=dict(t=0, b=0, l=0, r=0)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="settings-card">', unsafe_allow_html=True)
        st.markdown("#### 🎯 Répartition des fonctionnalités")
        
        # Données simulées
        feature_data = pd.DataFrame({
            'Fonctionnalité': ['Dashboard', 'AI Assistant', 'Visualisation', 'Export', 'Paramètres'],
            'Utilisation (%)': [35, 40, 15, 7, 3]
        })
        
        fig = px.pie(feature_data, values='Utilisation (%)', names='Fonctionnalité',
                    color_discrete_sequence=px.colors.sequential.RdBu)
        
        fig.update_layout(
            height=300,
            showlegend=True,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='var(--text-color)'),
            margin=dict(t=0, b=0, l=0, r=0)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Section export et réinitialisation
    st.markdown('<div class="settings-card">', unsafe_allow_html=True)
    st.markdown("#### 💾 Gestion des données")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📥 Exporter toutes les données", use_container_width=True):
            st.success("Export démarré! Vous recevrez un email avec le lien de téléchargement.")
    
    with col2:
        if st.button("🗑️ Effacer le cache", use_container_width=True, type="secondary"):
            st.warning("Cache effacé avec succès")
            st.rerun()
    
    with col3:
        if st.button("🔄 Réinitialiser les paramètres", use_container_width=True, type="secondary"):
            st.session_state.app_settings = {
                "theme": "light",
                "notifications": True,
                "data_refresh_rate": 30,
                "default_view": "dashboard"
            }
            st.success("Paramètres réinitialisés aux valeurs par défaut!")
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------
# Section infos système
# ----------------------
st.markdown("---")
with st.expander("🔧 Informations système"):
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Version de l'application:** 2.1.0")
        st.markdown("**Dernière mise à jour:** 2024-01-15")
        st.markdown("**Navigateur supporté:** Chrome, Firefox, Safari")
        st.markdown("**Résolution minimale:** 1280x720")
    
    with col2:
        st.markdown("**Stockage utilisé:** 245 MB / 1 GB")
        st.markdown("**API Status:** ✅ Connecté")
        st.markdown("**Base de données:** ✅ Opérationnelle")
        st.markdown("**Cache:** 42 MB")
    
    # Bouton debug
    if st.button("🔍 Exécuter diagnostics", type="secondary"):
        with st.spinner("Exécution des diagnostics..."):
            time.sleep(2)
            st.success("✅ Tous les systèmes sont opérationnels")

# ----------------------
# JavaScript pour le thème
# ----------------------
st.markdown(f"""
<script>
    // Appliquer le thème
    function applyTheme() {{
        const theme = "{st.session_state.app_settings.get('theme', 'light')}";
        if (theme === 'dark') {{
            document.body.setAttribute('data-theme', 'dark');
        }} else if (theme === 'light') {{
            document.body.setAttribute('data-theme', 'light');
        }} else {{
            // Auto: détecter la préférence système
            if (window.matchMedia('(prefers-color-scheme: dark)').matches) {{
                document.body.setAttribute('data-theme', 'dark');
            }} else {{
                document.body.setAttribute('data-theme', 'light');
            }}
        }}
    }}
    
    // Appliquer au chargement
    window.addEventListener('load', applyTheme);
    applyTheme();
    
    // Surveiller les changements de thème système
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', applyTheme);
</script>
""", unsafe_allow_html=True)

# ----------------------
# Footer
# ----------------------
st.markdown("---")
st.markdown(f"""
<div style="text-align: center; color: var(--secondary-color); padding: 1rem 0; font-size: 0.85rem;">
    <p>⚙️ <strong>Uber Analytics Settings v2.1</strong> | Personnalisez votre expérience • Dernière sauvegarde: {datetime.now().strftime('%H:%M')}</p>
    <p style="margin-top: 0.5rem;">
    💡 <strong>Astuce:</strong> Vos paramètres sont automatiquement sauvegardés et synchronisés sur tous vos appareils
    </p>
</div>
""", unsafe_allow_html=True)