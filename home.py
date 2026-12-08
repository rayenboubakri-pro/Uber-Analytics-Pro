# home.py - Page principale
import streamlit as st

# Configuration
st.set_page_config(
    page_title="Uber Analytics Pro",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Appliquer le style global
st.markdown("""
<style>
    /* Main Theme - Blanc pur */
    .stApp {
        background: #ffffff;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }
    
    /* Page d'accueil */
    .hero-section {
        min-height: 100vh;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 2rem;
    }
    
    /* Logo principal */
    .hero-logo {
        font-size: 5rem;
        margin-bottom: 1.5rem;
        display: block;
        text-align: center;
        animation: float 6s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-15px); }
    }
    
    .hero-title {
        font-size: 3.5rem;
        background: linear-gradient(90deg, #2563eb 0%, #7c3aed 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        margin-bottom: 0.5rem;
        text-align: center;
        letter-spacing: -0.5px;
    }
    
    .hero-subtitle {
        font-size: 1.25rem;
        color: #64748b;
        text-align: center;
        margin-bottom: 3rem;
        max-width: 600px;
        margin-left: auto;
        margin-right: auto;
        line-height: 1.6;
    }
    
    /* Features section */
    .features-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 4rem 2rem;
        margin-top: 4rem;
        border-radius: 32px;
    }
    
    .section-title {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 3rem;
    }
    
    .features-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1.5rem;
        max-width: 1200px;
        margin: 0 auto;
    }
    
    .feature-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-10px);
        background: rgba(255, 255, 255, 0.15);
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1.5rem;
        display: block;
    }
    
    .feature-title {
        color: white;
        font-size: 1.25rem;
        font-weight: 600;
        margin-bottom: 0.75rem;
    }
    
    .feature-desc {
        color: rgba(255, 255, 255, 0.8);
        font-size: 0.95rem;
        line-height: 1.5;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        margin-top: 4rem;
        padding: 2rem;
        color: #64748b;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialisation session
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# Import des modules
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'pages'))

try:
    from pages.auth_components import login_page
    from pages.user_database import UserDatabase
    # st.success("✅ Modules chargés avec succès")
except ImportError as e:
    st.error(f"❌ Erreur d'import: {e}")
    def login_page():
        st.error("Modules non trouvés. Vérifiez la structure des fichiers.")

# ----------------------
# Page de login
# ----------------------
if not st.session_state["logged_in"]:
    # Section héro
    st.markdown('<div class="hero-section">', unsafe_allow_html=True)
    st.markdown('<div style="max-width: 800px; width: 100%;">', unsafe_allow_html=True)
    
    # Logo et titre
    st.markdown('<span class="hero-logo">🚗✨</span>', unsafe_allow_html=True)
    st.markdown('<h1 class="hero-title">Uber Analytics Pro</h1>', unsafe_allow_html=True)
    st.markdown('<p class="hero-subtitle">Plateforme d\'intelligence mobilité alimentée par l\'IA pour des analyses avancées, des prédictions et des optimisations en temps réel.</p>', unsafe_allow_html=True)
    
    # Formulaire d'authentification
    login_page()
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Section des fonctionnalités
    st.markdown('<div class="features-section">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">🚀 Pourquoi choisir Uber Analytics Pro ?</h2>', unsafe_allow_html=True)
    
    features = [
        {"icon": "📊", "title": "Analytics Avancés", "desc": "Machine Learning & Prédictions en temps réel"},
        {"icon": "🤖", "title": "IA Intelligente", "desc": "Recommandations personnalisées et automatisation"},
        {"icon": "📈", "title": "Visualisations", "desc": "Graphiques interactifs et dashboards dynamiques"},
        {"icon": "⚡", "title": "Performance", "desc": "Optimisation des opérations et réduction des coûts"},
        {"icon": "🔒", "title": "Sécurité", "desc": "Données chiffrées et authentification sécurisée"},
        {"icon": "🌐", "title": "Cloud", "desc": "Accessible depuis n'importe où, à tout moment"}
    ]
    
    st.markdown('<div class="features-grid">', unsafe_allow_html=True)
    for feature in features:
        st.markdown(f"""
        <div class="feature-card">
            <span class="feature-icon">{feature['icon']}</span>
            <h3 class="feature-title">{feature['title']}</h3>
            <p class="feature-desc">{feature['desc']}</p>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Footer
    st.markdown("""
    <div class="footer">
        <p>© 2024 Uber Analytics Pro • Plateforme d'intelligence mobilité</p>
        <p>Powered by AI & Advanced Analytics • Tous droits réservés</p>
    </div>
    """, unsafe_allow_html=True)

else:
    # Rediriger vers la page d'accueil
    st.switch_page("pages/Acceuil.py")