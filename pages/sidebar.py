# pages/sidebar.py
import streamlit as st
from .user_database import UserDatabase

def show_sidebar():
    """Affiche la sidebar avec navigation"""
    with st.sidebar:
        # Logo et en-tête
        st.markdown("""
        <div style="text-align: center; margin-bottom: 2rem;">
            <h1 style="font-size: 2rem; color: #3b82f6; margin-bottom: 0.5rem;">🚖</h1>
            <h3 style="color: #1e293b; margin-bottom: 0.2rem;">Uber Analytics Pro</h3>
            <p style="color: #64748b; font-size: 0.85rem;">Dashboard v2.0</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Menu de navigation
        st.markdown("### 📍 Navigation")
        
        # Options du menu
        menu_options = {
    "🏠 Accueil": "pages/Accueil.py",
    "📊 Visualisation": "pages/visualisation.py",
    "🧠 Modeling": {
        "🔮 Prédiction": "pages/modeling/prediction.py",
        "📉 Réduction de dimension": "pages/modeling/reduction_dimension.py",
        "🧩 Segmentation des trajets": "pages/modeling/segmentation.py"
    },
    "🤖 AI Assistance": "pages/Ai_assistance.py",
    "⚙️ Settings": "pages/settings.py"
}

        
        # Créer les boutons de navigation
        for option, page_path in menu_options.items():
            if st.button(option, use_container_width=True, key=f"nav_{option}"):
                st.session_state["selected_page"] = page_path
                st.switch_page(page_path)
        
        st.markdown("---")
        
        # Informations utilisateur
        if st.session_state.get("logged_in", False):
            db = UserDatabase()
            user_info = db.get_user_info(st.session_state.get("username", ""))
            
            if user_info:
                st.markdown("""
                <div style="background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
                    border-radius: 12px;
                    padding: 1rem;
                    border: 1px solid #bae6fd;
                    margin-bottom: 1rem;">
                """, unsafe_allow_html=True)
                
                st.markdown(f"**👤 {user_info['full_name']}**")
                st.markdown(f"✉️ {user_info['email']}")
                st.markdown(f"🎯 {user_info.get('role', 'user').title()}")
                
                st.markdown("</div>", unsafe_allow_html=True)
            
            # Bouton déconnexion
            if st.button("🚪 Déconnexion", use_container_width=True, type="secondary"):
                st.session_state.clear()
                st.rerun()