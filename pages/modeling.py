# pages/modeling.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import mean_absolute_error, r2_score, silhouette_score
import io
import time

# Configuration de la page
st.set_page_config(
    page_title="Modeling | Uber Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé - Design moderne blanc
st.markdown("""
<style>
    /* Main Theme - Blanc pur */
    .stApp {
        background: #ffffff;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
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
    
    /* Section Cards */
    .section-card {
        background: #ffffff;
        border-radius: 20px;
        padding: 2.5rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        height: 100%;
        position: relative;
        overflow: hidden;
    }
    
    .section-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.15);
        border-color: #d1d5db;
    }
    
    .section-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
        border-radius: 20px 20px 0 0;
    }
    
    .section-icon {
        font-size: 3.5rem;
        margin-bottom: 1.5rem;
        display: inline-block;
    }
    
    .section-title {
        font-size: 1.8rem;
        color: #1e293b;
        font-weight: 700;
        margin-bottom: 1rem;
        line-height: 1.2;
    }
    
    .section-description {
        font-size: 1rem;
        color: #64748b;
        line-height: 1.6;
        margin-bottom: 2rem;
    }
    
    /* Feature Cards */
    .feature-card {
        background: #f8fafc;
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid #e5e7eb;
        transition: all 0.3s ease;
        cursor: pointer;
        height: 100%;
    }
    
    .feature-card:hover {
        background: #ffffff;
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
        border-color: #3b82f6;
    }
    
    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
        color: #3b82f6;
    }
    
    .feature-title {
        font-size: 1.2rem;
        color: #1e293b;
        font-weight: 600;
        margin-bottom: 0.75rem;
    }
    
    .feature-description {
        font-size: 0.95rem;
        color: #64748b;
        line-height: 1.5;
    }
    
    /* Algorithm Cards */
    .algorithm-card {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid #e2e8f0;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .algorithm-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 30px rgba(0, 0, 0, 0.1);
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        border-color: #3b82f6;
    }
    
    .algorithm-header {
        display: flex;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .algorithm-icon {
        font-size: 2rem;
        margin-right: 1rem;
        background: #3b82f6;
        color: white;
        width: 50px;
        height: 50px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    
    .algorithm-name {
        font-size: 1.3rem;
        font-weight: 700;
        color: #1e293b;
    }
    
    /* Buttons */
    .primary-btn {
        background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 1rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.2);
        cursor: pointer;
        width: 100%;
    }
    
    .primary-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(59, 130, 246, 0.3);
    }
    
    .secondary-btn {
        background: #ffffff;
        color: #3b82f6;
        border: 2px solid #3b82f6;
        border-radius: 12px;
        padding: 1rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        cursor: pointer;
        width: 100%;
    }
    
    .secondary-btn:hover {
        background: #3b82f6;
        color: white;
        transform: translateY(-2px);
    }
    
    /* Stats Cards */
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .stat-item {
        background: #ffffff;
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid #e5e7eb;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-item:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.08);
    }
    
    .stat-value {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1e293b;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 600;
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        background: #f8fafc;
        padding: 0.5rem;
        border-radius: 16px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px;
        padding: 1rem 2rem;
        background: transparent;
        color: #64748b;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background: #3b82f6;
        color: white;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.2);
    }
    
    /* Progress Bar */
    .progress-container {
        background: #f1f5f9;
        border-radius: 10px;
        height: 8px;
        overflow: hidden;
        margin: 1rem 0;
    }
    
    .progress-bar {
        height: 100%;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
        border-radius: 10px;
        transition: width 0.3s ease;
    }
    
    /* Input Fields */
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        padding: 1rem;
        font-size: 1rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #3b82f6;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
    }
    
    /* Divider */
    .styled-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
        margin: 3rem 0;
    }
    
    /* Badge */
    .badge {
        display: inline-block;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-left: 0.5rem;
    }
    
    .badge-new {
        background: linear-gradient(90deg, #10b981, #34d399);
        color: white;
    }
    
    .badge-popular {
        background: linear-gradient(90deg, #f59e0b, #fbbf24);
        color: white;
    }
    
    .badge-advanced {
        background: linear-gradient(90deg, #8b5cf6, #a78bfa);
        color: white;
    }
    
    /* Model Performance */
    .model-perf-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 2rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
    }
    
    .perf-metric {
        text-align: center;
        padding: 1.5rem;
    }
    
    .perf-value {
        font-size: 2.2rem;
        font-weight: 800;
        color: #1e293b;
    }
    
    .perf-label {
        font-size: 0.9rem;
        color: #64748b;
        margin-top: 0.5rem;
    }
    
    /* File Upload */
    .file-upload-area {
        border: 2px dashed #cbd5e1;
        border-radius: 20px;
        padding: 3rem;
        text-align: center;
        background: #f8fafc;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .file-upload-area:hover {
        border-color: #3b82f6;
        background: #f1f5f9;
    }
    
    .upload-icon {
        font-size: 4rem;
        color: #94a3b8;
        margin-bottom: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Vérification authentification
if not st.session_state.get("logged_in", False):
    st.warning("🔒 Veuillez vous connecter pour accéder aux outils de modeling")
    st.stop()

# Initialisation des variables de session
if "current_dataset" not in st.session_state:
    st.session_state.current_dataset = None
if "selected_model" not in st.session_state:
    st.session_state.selected_model = None
if "model_results" not in st.session_state:
    st.session_state.model_results = {}

# ----------------------
# HEADER PRINCIPAL
# ----------------------
col1, col2, col3= st.columns([3, 1, 1])

with col1:
    st.markdown('<h1 class="main-header">📈 Modeling Center</h1>', unsafe_allow_html=True)
    st.markdown("""
    <p style="color: #64748b; font-size: 1.2rem; margin-bottom: 2rem;">
    Plateforme avancée de modélisation prédictive et d'analyse de données Uber. 
    Sélectionnez une catégorie pour commencer.
    </p>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align: center; background: #f8fafc; border-radius: 16px; padding: 1.5rem; border: 1px solid #e5e7eb;">
        <div style="font-size: 2rem; color: #3b82f6; margin-bottom: 0.5rem;">📊</div>
        <div style="font-weight: 600; color: #1e293b;">Dataset</div>
        <div style="color: #64748b; font-size: 0.9rem;">Actif</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align: center; background: #f8fafc; border-radius: 16px; padding: 1.5rem; border: 1px solid #e5e7eb;">
        <div style="font-size: 2rem; color: #10b981; margin-bottom: 0.5rem;">⚡</div>
        <div style="font-weight: 600; color: #1e293b;">Performance</div>
        <div style="color: #64748b; font-size: 0.9rem;">Optimale</div>
    </div>
    """, unsafe_allow_html=True)

# ----------------------
# SECTION 1 : PRÉDICTION
# ----------------------
st.markdown("""
<div class="section-card">
    <div class="section-icon">🔮</div>
    <h2 class="section-title">Prédiction Avancée</h2>
    <p class="section-description">
    Prédisez les tendances futures, la demande de trajets, les revenus et les comportements clients 
    avec nos algorithmes de machine learning avancés.
    </p>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <h3 class="feature-title">Intelligence Prédictive des Réservations</h3>
        <p class="feature-description">
        Prédiction des réservations futures avec XGBoost avancé. 
        Optimisez votre flotte et anticipez la demande.
        </p>
        <div style="margin-top: 1rem;">
            <span class="badge badge-new">Nouveau</span>
            <span class="badge badge-advanced">XGBoost</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Lancer", key="xgboost_reservation_btn", use_container_width=True):
     st.session_state.selected_model = "xgboost_reservation"
     st.switch_page("pages/XGB_R.py")



with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🚫</div>
        <h3 class="feature-title">Prédiction d'Annulation de Trajet</h3>
        <p class="feature-description">
        Modèle KNN pour prédire la probabilité d’annulation d’un trajet 
        en fonction du comportement client, du chauffeur et du contexte du trajet.
        </p>
        <div style="margin-top: 1rem;">
            <span class="badge badge-popular">KNN</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Lancer", key="knn_cancel_pred_btn", use_container_width=True):
        st.session_state.selected_model = "knn_cancel_prediction"
        st.switch_page("pages/KNN_R.py")  


with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🌳</div>
        <h3 class="feature-title">Prédiction du Booking Status</h3>
        <p class="feature-description">
        Modèle Decision Tree pour prédire le statut de réservation 
        (Confirmée, Annulée, Incomplète) à partir des caractéristiques du trajet.
        </p>
        <div style="margin-top: 1rem;">
            <span class="badge badge-advanced">Decision Tree</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Lancer", key="booking_status_dt_btn", use_container_width=True):
        st.session_state.selected_model = "booking_status_decision_tree"
        st.switch_page("DT_S.py")  

with col4:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🚗</div>
        <h3 class="feature-title">Prédiction du Meilleur Véhicule</h3>
        <p class="feature-description">
        Modèle de classification pour recommander le type de véhicule 
        le plus adapté en fonction de la distance, du revenu, du trafic 
        et des préférences client.
        </p>
        <div style="margin-top: 1rem;">
            <span class="badge badge-new">SVM</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Lancer", key="best_vehicle_btn", use_container_width=True):
        st.session_state.selected_model = "best_vehicle_prediction"
        st.switch_page("pages/SVM_L.py")   # fichier dans pages/


st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

# ----------------------
# SECTION 2 : RÉDUCTION DE DIMENSION
# ----------------------
st.markdown("""
<div class="section-card">
    <div class="feature-icon">📉</div>
    <h2 class="section-title">Réduction de Dimension</h2>
    <p class="section-description">
    Simplifiez vos données complexes, visualisez les patterns cachés et améliorez les performances 
    de vos modèles avec des techniques de réduction dimensionnelle avancées.
    </p>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="algorithm-card">
        <div class="algorithm-header">
            <div class="algorithm-icon">📊</div>
            <div class="algorithm-name">ACP / PCA</div>
        </div>
        <p style="color: #64748b; line-height: 1.6;">
        Analyse en Composantes Principales (PCA) pour réduire la dimensionnalité, 
        éliminer le bruit et préparer les données pour une meilleure classification.
        </p>
                <div style="margin-top: 1rem;">
            <span class="badge badge-new">ACP</span>
        </div>
        
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔍 Analyser", key="pca_btn", use_container_width=True):
        st.session_state.selected_model = "pca_classification"
        st.switch_page("pages/ACP_H.py")  # fichier dans pages/






st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="styled-divider"></div>', unsafe_allow_html=True)

# ----------------------
# SECTION 3 : SEGMENTATION DES TRAJETS
# ----------------------
st.markdown("""
<div class="section-card">
    <div class="feature-icon">🗺️</div>
    <h2 class="section-title">Segmentation des Trajets</h2>
    <p class="section-description">
    Découvrez des patterns cachés dans vos données de trajets, segmentez vos clients et chauffeurs,
    et optimisez vos opérations avec des algorithmes de clustering avancés.
    </p>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🚌</div>
        <h3 class="feature-title">Segmentation des Trajets</h3>
        <p class="feature-description">
        Analyse et segmentation des comportements de trajets 
        à l'aide de KMeans et DBSCAN pour identifier les patterns de mobilité.
        </p>
        <div class="progress-container" style="margin-top: 1rem;">
            <div class="progress-bar" style="width: 80%"></div>
        </div>
           <div style="margin-top: 1rem;">
            <span class="badge badge-new">K-means</span> <span class="badge badge-new"> DBSCAN</span>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("🎯 Segmenter", key="trajet_seg_btn", use_container_width=True):
        st.session_state.selected_model = "trajet_segmentation"
        st.switch_page("pages/KM_N.py")  


with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🚌</div>
        <h3 class="feature-title">Segmentation des Trajets</h3>
        <p class="feature-description">
        Analyse et segmentation des comportements de trajets 
        à l'aide de KMeans et DBSCAN pour identifier les patterns de mobilité.
        </p>
        <div class="progress-container" style="margin-top: 1rem;">
            <div class="progress-bar" style="width: 80%"></div>
        </div>
           <div style="margin-top: 1rem;">
            <span class="badge badge-new">K-means</span> <span class="badge badge-new">ACP</span>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("🎯 Segmenter", key="trajet_seg_btn2", use_container_width=True):
        st.session_state.selected_model = "trajet_segmentation2"
        st.switch_page("pages/K_SA.py")  



st.markdown("</div>", unsafe_allow_html=True)




# ----------------------
# FOOTER
# ----------------------
st.markdown("""
<div style="text-align: center; color: #64748b; padding: 3rem 0; font-size: 0.9rem;">
    <div style="display: flex; justify-content: center; gap: 2rem; margin-bottom: 1rem;">
        <div>📞 Support: support@uber-analytics.com</div>
        <div>📚 Documentation</div>
        <div>🎓 Tutoriels</div>
    </div>
    <p>📈 <strong>Uber Analytics Modeling Center v2.0</strong> | Powered by Advanced ML Algorithms</p>
    <p style="margin-top: 0.5rem; font-size: 0.8rem;">
    💡 <strong>Tip:</strong> Sélectionnez un modèle et téléchargez vos données pour commencer l'analyse
    </p>
</div>
""", unsafe_allow_html=True)