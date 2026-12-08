# pages/auth_components.py
import streamlit as st
from .user_database import UserDatabase

def login_page():
    """Affiche la page de connexion/inscription avec nouveau design"""
    
    # Appliquer le style global
    st.markdown("""
    <style>
        /* Theme principal - Blanc pur */
        .stApp {
            background: #ffffff;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }
        
        /* Container d'authentification */
        .auth-container {
            background: #ffffff;
            border-radius: 24px;
            padding: 3rem 2.5rem;
            border: 1px solid #e5e7eb;
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.05);
            max-width: 480px;
            margin: 2rem auto;
        }
        
        /* Header */
        .auth-header {
            text-align: center;
            margin-bottom: 2.5rem;
        }
        
        .auth-logo {
            font-size: 3.5rem;
            margin-bottom: 1rem;
            display: block;
        }
        
        .auth-title {
            font-size: 2.5rem;
            background: linear-gradient(90deg, #2563eb 0%, #7c3aed 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 800;
            margin-bottom: 0.5rem;
        }
        
        .auth-subtitle {
            color: #64748b;
            font-size: 1rem;
            margin-bottom: 0.5rem;
        }
        
        /* Input fields */
        .stTextInput > div > div > input {
            background: #ffffff;
            border: 2px solid #e5e7eb;
            border-radius: 12px;
            padding: 0.875rem 1rem;
            font-size: 0.95rem;
            transition: all 0.2s ease;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #3b82f6;
            box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
            background: #ffffff;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
            background: #f8fafc;
            border-radius: 12px;
            padding: 6px;
            margin-bottom: 2rem;
        }
        
        .stTabs [data-baseweb="tab"] {
            border-radius: 10px;
            padding: 0.75rem 1.25rem;
            font-weight: 600;
            transition: all 0.2s ease;
            flex: 1;
        }
        
        .stTabs [aria-selected="true"] {
            background: #ffffff;
            color: #2563eb;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        }
        
        /* Buttons */
        .auth-btn {
            background: linear-gradient(90deg, #2563eb 0%, #7c3aed 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 0.875rem 2rem !important;
            font-weight: 600 !important;
            font-size: 0.95rem !important;
            transition: all 0.3s ease !important;
            width: 100% !important;
            margin-top: 1rem !important;
            box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.2) !important;
        }
        
        .auth-btn:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 10px 15px -3px rgba(59, 130, 246, 0.3) !important;
        }
        
        /* Demo box */
        .demo-box {
            background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
            border: 1px solid #bae6fd;
            border-radius: 16px;
            padding: 1.25rem;
            margin-top: 2rem;
            font-size: 0.9rem;
        }
        
        /* Divider */
        .divider {
            display: flex;
            align-items: center;
            text-align: center;
            margin: 1.5rem 0;
            color: #94a3b8;
            font-size: 0.875rem;
        }
        
        .divider::before,
        .divider::after {
            content: '';
            flex: 1;
            border-bottom: 1px solid #e5e7eb;
        }
        
        .divider span {
            padding: 0 1rem;
        }
        
        /* Error/Success messages */
        .stAlert {
            border-radius: 12px !important;
            border: none !important;
        }
        
        /* Form labels */
        .stTextInput label, .stTextInput div {
            font-weight: 500 !important;
            color: #374151 !important;
            font-size: 0.9rem !important;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Container principal
    st.markdown('<div class="auth-container">', unsafe_allow_html=True)
    
    # Header
    st.markdown('<div class="auth-header">', unsafe_allow_html=True)
    st.markdown('<span class="auth-logo">🚗</span>', unsafe_allow_html=True)
    st.markdown('<h1 class="auth-title">Uber Analytics</h1>', unsafe_allow_html=True)
    st.markdown('<p class="auth-subtitle">Plateforme d\'intelligence mobilité</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Tabs
    tab_login, tab_register = st.tabs(["🔐 Connexion", "📝 Créer un compte"])
    
    with tab_login:
        st.markdown("### Connectez-vous à votre compte")
        
        col1, col2 = st.columns([1, 1])
        with col1:
            username = st.text_input("Nom d'utilisateur", placeholder="Entrez votre nom d'utilisateur", key="login_username")
        with col2:
            password = st.text_input("Mot de passe", type="password", placeholder="••••••••", key="login_password")
        
        if st.button("Se connecter", type="primary", use_container_width=True, key="login_btn"):
            if username and password:
                db = UserDatabase()
                success, message = db.login_user(username, password)
                if success:
                    st.session_state["logged_in"] = True
                    st.session_state["username"] = username
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
            else:
                st.warning("Veuillez remplir tous les champs")
        
        st.markdown('<div class="divider"><span>OU</span></div>', unsafe_allow_html=True)
        
        st.markdown("""
        <div class="demo-box">
            <p style="margin-bottom: 0.5rem; font-weight: 600; color: #0369a1;">💡 Compte de démonstration</p>
            <div style="background: #ffffff; padding: 0.75rem; border-radius: 8px; font-family: monospace; font-size: 0.85rem;">
                <div style="margin-bottom: 0.25rem;"><strong>Utilisateur:</strong> admin</div>
                <div><strong>Mot de passe:</strong> admin123</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with tab_register:
        st.markdown("### Créez votre compte")
        
        col1, col2 = st.columns(2)
        with col1:
            full_name = st.text_input("Nom complet", placeholder="John Doe", key="reg_fullname")
        with col2:
            email = st.text_input("Email", placeholder="john@example.com", key="reg_email")
        
        username = st.text_input("Nom d'utilisateur", placeholder="Choisissez un nom d'utilisateur", key="reg_username")
        
        col3, col4 = st.columns(2)
        with col3:
            password = st.text_input("Mot de passe", type="password", placeholder="Minimum 6 caractères", key="reg_password")
        with col4:
            confirm_password = st.text_input("Confirmer le mot de passe", type="password", placeholder="Répétez le mot de passe", key="reg_confirm")
        
        # Conditions d'utilisation
        st.markdown("""
        <div style="font-size: 0.8rem; color: #64748b; margin: 1rem 0;">
            En créant un compte, vous acceptez nos 
            <a href="#" style="color: #2563eb; text-decoration: none;">conditions d'utilisation</a> et notre 
            <a href="#" style="color: #2563eb; text-decoration: none;">politique de confidentialité</a>.
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Créer mon compte", type="primary", use_container_width=True, key="register_btn"):
            if not all([full_name, email, username, password, confirm_password]):
                st.warning("Veuillez remplir tous les champs")
            elif password != confirm_password:
                st.error("Les mots de passe ne correspondent pas")
            elif len(password) < 6:
                st.error("Le mot de passe doit contenir au moins 6 caractères")
            else:
                db = UserDatabase()
                success, message = db.register_user(username, password, full_name, email)
                if success:
                    st.success(message)
                    st.session_state["logged_in"] = True
                    st.session_state["username"] = username
                    st.rerun()
                else:
                    st.error(message)
    
    # Footer du formulaire
    st.markdown("""
    <div style="text-align: center; margin-top: 2.5rem; padding-top: 1.5rem; border-top: 1px solid #f1f5f9;">
        <p style="font-size: 0.8rem; color: #94a3b8; margin: 0;">
            © 2024 Uber Analytics • 
            <a href="#" style="color: #64748b; text-decoration: none;">Support</a> • 
            <a href="#" style="color: #64748b; text-decoration: none;">FAQ</a>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)