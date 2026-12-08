import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                             f1_score, confusion_matrix, classification_report,
                             mean_absolute_error, mean_squared_error, r2_score)
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.linear_model import LinearRegression
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
import joblib
from datetime import datetime
import pickle
warnings.filterwarnings('ignore')

# Configuration de la page
st.set_page_config(
    page_title="Uber Analytics Dashboard",
    page_icon="🚕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé amélioré
st.markdown("""
<style>
    /* Theme principal - Blanc moderne */
    .stApp {
        background: #ffffff;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }
    
    /* Sidebar améliorée */
    [data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e5e7eb;
        box-shadow: 2px 0 10px rgba(0, 0, 0, 0.03);
    }
    
    /* Header principal */
    .main-header {
        font-size: 2.5rem;
        background: linear-gradient(90deg, #2563eb 0%, #7c3aed 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }
    
    .sub-header {
        font-size: 1.8rem;
        color: #1e293b;
        margin-bottom: 1.5rem;
        font-weight: 700;
        border-bottom: 2px solid #f1f5f9;
        padding-bottom: 0.5rem;
    }
    
    /* Cartes de métriques */
    .metric-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        transition: all 0.3s ease;
        text-align: center;
    }
    
    .metric-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        border-color: #d1d5db;
    }
    
    .metric-value {
        font-size: 2.2rem;
        font-weight: 800;
        color: #1e293b;
        margin-bottom: 0.5rem;
        line-height: 1;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-weight: 600;
    }
    
    /* Sections sidebar */
    .upload-section {
        background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
        border-radius: 12px;
        padding: 1.5rem;
        border: 1px solid #bae6fd;
        margin-bottom: 1.5rem;
    }
    
    .filter-section {
        background: #f8fafc;
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        margin-bottom: 1.5rem;
    }
    
    /* User Info Card */
    .user-info-card {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 12px;
        padding: 1.2rem;
        border: 1px solid #e2e8f0;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }
    
    .user-avatar {
        font-size: 2rem;
        margin-right: 0.75rem;
        display: inline-block;
    }
    
    .user-name {
        font-size: 1rem;
        color: #1e293b;
        font-weight: 600;
        margin-bottom: 0.2rem;
    }
    
    .user-role {
        font-size: 0.8rem;
        color: #64748b;
        background: #e2e8f0;
        padding: 0.2rem 0.6rem;
        border-radius: 10px;
        display: inline-block;
    }
    
    /* Boutons */
    .stButton > button {
        background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.2);
    }
    
    /* Onglets */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: #f1f5f9;
        border-radius: 12px;
        padding: 4px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.75rem 1rem;
        font-weight: 600;
        color: #64748b;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: white;
        color: #3b82f6;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }
    
    /* Status indicator */
    .status-indicator {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-right: 6px;
    }
    
    .status-online {
        background: #10b981;
        box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.2);
    }
    
    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
        margin: 1.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------
# Vérification de l'authentification
# ----------------------
if not st.session_state.get("logged_in", False):
    st.warning("🔒 Veuillez vous connecter pour accéder à cette page.")
    st.markdown("""
    <div style="text-align: center; padding: 4rem;">
        <h2 style="color: #64748b;">Accès restreint</h2>
        <p style="color: #94a3b8;">Connectez-vous pour accéder au dashboard analytics</p>
        <br>
        <a href="/" target="_self">
            <button style="background: #3b82f6; color: white; border: none; padding: 0.75rem 2rem; border-radius: 10px; cursor: pointer;">
                🔐 Se connecter
            </button>
        </a>
    </div>
    """, unsafe_allow_html=True)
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
    <div style="text-align: center; margin-bottom: 1.5rem; padding: 1rem 0;">
        <div style="font-size: 2rem; color: #3b82f6; margin-bottom: 0.5rem;">📊</div>
        <h2 style="color: #1e293b; margin-bottom: 0.2rem; font-size: 1.2rem;">Analytics Dashboard</h2>
        <p style="color: #64748b; font-size: 0.8rem;">Analyse avancée des données</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Carte utilisateur
    st.markdown('<div class="user-info-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown('<div class="user-avatar">👤</div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="user-name">{user_info.get("full_name", "Utilisateur")}</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="color: #64748b; font-size: 0.8rem;">{user_info.get("email", "user@example.com")}</div>', unsafe_allow_html=True)
        st.markdown(f'<span class="status-indicator status-online"></span><span style="color: #10b981; font-size: 0.75rem;">En ligne</span>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Navigation
    st.markdown("### 📍 Navigation")
    
    menu_options = [
        ("🏠 Accueil", "Acceuil.py"),
        ("📈 Visualisation", "visualisation.py"),
        ("🤖 AI Assistant", "3_🤖_AI_Assistance.py"),
        ("⚙️ Paramètres", "4_⚙️_Settings.py")
    ]
    
    for option, page in menu_options:
        if st.button(f"{option}", use_container_width=True, key=f"nav_{page}"):
            st.switch_page(f"pages/{page}")
    
    st.markdown("---")
    
    # Bouton déconnexion
    if st.button("🚪 Déconnexion", use_container_width=True, type="secondary"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# ----------------------
# Fonctions existantes (inchangées)
# ----------------------
@st.cache_data
def load_data(uploaded_file):
    """Charge les données depuis un fichier Excel ou CSV"""
    try:
        if uploaded_file.name.endswith('.xlsx'):
            df = pd.read_excel(uploaded_file, engine='openpyxl')
        elif uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            st.error("Format de fichier non supporté. Utilisez .xlsx ou .csv")
            return None
        
        # Nettoyage des noms de colonnes
        df.columns = [col.strip() for col in df.columns]
        
        return df
    except Exception as e:
        st.error(f"Erreur lors du chargement du fichier: {str(e)}")
        return None

def preprocess_data(df):
    """Prétraite les données pour l'analyse"""
    
    # Copie pour éviter les modifications
    df_processed = df.copy()
    
    # Conversion des dates si nécessaire
    if 'Date' in df_processed.columns:
        try:
            df_processed['Date'] = pd.to_datetime(df_processed['Date'], errors='coerce')
        except:
            pass
    
    # Création de datetime combiné
    if 'Date' in df_processed.columns and 'Time' in df_processed.columns:
        try:
            df_processed['Time'] = df_processed['Time'].astype(str)
            df_processed['DateTime'] = pd.to_datetime(
                df_processed['Date'].astype(str) + ' ' + df_processed['Time'],
                errors='coerce'
            )
            df_processed['Hour'] = df_processed['DateTime'].dt.hour
            df_processed['DayOfWeek'] = df_processed['DateTime'].dt.day_name()
            df_processed['Month'] = df_processed['DateTime'].dt.month_name()
        except:
            pass
    
    # Encodage si nécessaire
    if 'BookingStatus_ENCODED' not in df_processed.columns and 'Booking Status' in df_processed.columns:
        try:
            status_map = {'Completed': 0, 'Cancelled': 1, 'Incomplete': 2}
            df_processed['BookingStatus_ENCODED'] = df_processed['Booking Status'].map(status_map).fillna(0)
        except:
            df_processed['BookingStatus_ENCODED'] = 0
    
    return df_processed

def add_trendline(x, y):
    """Ajoute une ligne de tendance linéaire sans statsmodels"""
    try:
        # Convertir en arrays numpy
        x_arr = np.array(x).reshape(-1, 1)
        y_arr = np.array(y)
        
        # Régression linéaire simple
        reg = LinearRegression()
        reg.fit(x_arr, y_arr)
        
        # Prédire les valeurs
        y_trend = reg.predict(x_arr)
        
        return y_trend
    except:
        return None

def apply_filters(df, filters):
    """Applique les filtres sélectionnés aux données"""
    df_filtered = df.copy()
    
    if filters.get('booking_status') and filters['booking_status'] != 'Tous':
        if 'Booking Status' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['Booking Status'] == filters['booking_status']]
    
    if filters.get('vehicle_type') and filters['vehicle_type'] != 'Tous':
        if 'Vehicle Type' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['Vehicle Type'] == filters['vehicle_type']]
    
    if filters.get('payment_method') and filters['payment_method'] != 'Tous':
        if 'Payment Method' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['Payment Method'] == filters['payment_method']]
    
    if filters.get('date_range') and 'Date' in df_filtered.columns:
        start_date, end_date = filters['date_range']
        if start_date and end_date:
            df_filtered = df_filtered[
                (df_filtered['Date'] >= pd.Timestamp(start_date)) & 
                (df_filtered['Date'] <= pd.Timestamp(end_date))
            ]
    
    if filters.get('min_rating') is not None:
        if 'Driver Ratings' in df_filtered.columns:
            df_filtered = df_filtered[df_filtered['Driver Ratings'] >= filters['min_rating']]
    
    return df_filtered

# ----------------------
# Header Principal avec infos utilisateur
# ----------------------
col1, col2, col3 = st.columns([3, 1, 1])

with col1:
    st.markdown('<h1 class="main-header">🚗 Uber Analytics Dashboard</h1>', unsafe_allow_html=True)
    st.markdown(f"""
    <div style="color: #64748b; font-size: 1rem; margin-bottom: 1rem;">
        👋 Bonjour <strong>{user_info.get('full_name', 'Utilisateur')}</strong> | 
        📊 Analyse avancée des données Uber
    </div>
    """, unsafe_allow_html=True)

with col2:
    if st.button("🔄 Actualiser", use_container_width=True):
        st.rerun()

with col3:
    st.markdown(f"""
    <div style="text-align: right; color: #64748b; font-size: 0.9rem;">
        <div>🎯 {user_info.get('role', 'user').title()}</div>
        <div>🕐 {datetime.now().strftime('%H:%M')}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ----------------------
# Section Upload de fichier dans la sidebar
# ----------------------
with st.sidebar:
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    st.markdown("### 📁 Upload des Données")
    st.markdown("Chargez votre fichier DATA.xlsx")
    uploaded_file = st.file_uploader(
        " ", 
        type=['xlsx', 'csv'],
        help="Sélectionnez votre fichier Excel",
        label_visibility="collapsed"
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Initialiser la session state
    if 'df' not in st.session_state:
        st.session_state.df = None
    if 'df_processed' not in st.session_state:
        st.session_state.df_processed = None
    if 'filters' not in st.session_state:
        st.session_state.filters = {}
    
    # Chargement des données
    if uploaded_file is not None:
        with st.spinner('📊 Chargement...'):
            df_raw = load_data(uploaded_file)
            
            if df_raw is not None:
                st.session_state.df = df_raw
                st.session_state.df_processed = preprocess_data(df_raw)
                
                st.success(f"✅ {len(df_raw):,} lignes")
                st.info(f"📋 {len(df_raw.columns)} colonnes")
    else:
        st.info("📂 Veuillez charger un fichier")
        st.markdown("""
        <div style="background: #f8fafc; padding: 1rem; border-radius: 8px; margin-top: 1rem; font-size: 0.9rem; color: #64748b;">
        <strong>Formats supportés:</strong><br>
        • Excel (.xlsx)<br>
        • CSV (.csv)
        </div>
        """, unsafe_allow_html=True)
    
    # Section Filtres (uniquement si des données sont chargées)
    if st.session_state.df is not None:
        st.markdown('<div class="filter-section">', unsafe_allow_html=True)
        st.markdown("### 🔍 Filtres")
        
        df = st.session_state.df
        filters = st.session_state.get('filters', {})
        
        # Filtres disponibles
        if 'Booking Status' in df.columns:
            status_options = ['Tous'] + sorted(df['Booking Status'].dropna().unique().tolist())
            selected_status = st.selectbox(
                "Statut de réservation",
                options=status_options,
                index=0
            )
            filters['booking_status'] = selected_status
        
        if 'Vehicle Type' in df.columns:
            vehicle_options = ['Tous'] + sorted(df['Vehicle Type'].dropna().unique().tolist())
            selected_vehicle = st.selectbox(
                "Type de véhicule",
                options=vehicle_options,
                index=0
            )
            filters['vehicle_type'] = selected_vehicle
        
        if 'Driver Ratings' in df.columns:
            min_rating = st.slider(
                "Rating minimum",
                min_value=0.0,
                max_value=5.0,
                value=0.0,
                step=0.5
            )
            filters['min_rating'] = min_rating
        
        # Boutons de contrôle
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔁 Appliquer", use_container_width=True):
                st.session_state.filters = filters
                st.rerun()
        with col2:
            if st.button("🔄 Reset", use_container_width=True):
                st.session_state.filters = {}
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)

# ----------------------
# Contenu Principal (uniquement si des données sont chargées)
# ----------------------
if st.session_state.df is None:
    st.markdown("""
    <div style="text-align: center; padding: 6rem 2rem; background: #f8fafc; border-radius: 16px; margin: 2rem 0;">
        <div style="font-size: 4rem; color: #cbd5e1; margin-bottom: 1rem;">📊</div>
        <h2 style="color: #475569; margin-bottom: 1rem;">Prêt à analyser vos données Uber ?</h2>
        <p style="color: #64748b; max-width: 600px; margin: 0 auto; line-height: 1.6;">
        Chargez votre fichier Excel ou CSV dans la sidebar pour commencer l'analyse.<br>
        Explorez les tendances, visualisez les performances et obtenez des insights précieux.
        </p>
        <div style="margin-top: 2rem;">
            <div style="display: inline-block; background: white; padding: 0.75rem 1.5rem; border-radius: 10px; margin: 0 0.5rem; border: 1px solid #e5e7eb;">
                <div style="font-size: 1.5rem;">📈</div>
                <div style="font-size: 0.9rem; color: #1e293b; font-weight: 600;">Analytics</div>
            </div>
            <div style="display: inline-block; background: white; padding: 0.75rem 1.5rem; border-radius: 10px; margin: 0 0.5rem; border: 1px solid #e5e7eb;">
                <div style="font-size: 1.5rem;">👥</div>
                <div style="font-size: 0.9rem; color: #1e293b; font-weight: 600;">Clients</div>
            </div>
            <div style="display: inline-block; background: white; padding: 0.75rem 1.5rem; border-radius: 10px; margin: 0 0.5rem; border: 1px solid #e5e7eb;">
                <div style="font-size: 1.5rem;">💰</div>
                <div style="font-size: 0.9rem; color: #1e293b; font-weight: 600;">Revenue</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Section d'informations
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">📊</div>
            <div class="metric-label">Données Brutes</div>
            <p style="color: #64748b; font-size: 0.85rem; margin-top: 0.5rem;">
            Visualisez et explorez vos données brutes avec filtres avancés
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">📈</div>
            <div class="metric-label">Visualisations</div>
            <p style="color: #64748b; font-size: 0.85rem; margin-top: 0.5rem;">
            Graphiques interactifs et analyses exploratoires
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">🤖</div>
            <div class="metric-label">Machine Learning</div>
            <p style="color: #64748b; font-size: 0.85rem; margin-top: 0.5rem;">
            Prédictions et clustering avec algorithmes avancés
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.stop()

# ----------------------
# Si des données sont chargées : continuer avec le reste du code
# ----------------------
df = st.session_state.df
df_processed = st.session_state.df_processed

# Appliquer les filtres
if st.session_state.filters:
    df_filtered = apply_filters(df, st.session_state.filters)
    df_processed_filtered = apply_filters(df_processed, st.session_state.filters)
    st.sidebar.info(f"📊 {len(df_filtered):,} lignes filtrées")
else:
    df_filtered = df.copy()
    df_processed_filtered = df_processed.copy()

# Afficher quelques métriques rapides en haut
if len(df_filtered) > 0:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_rows = len(df_filtered)
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{total_rows:,}</div>
            <div class="metric-label">Lignes de données</div>
            <div style="color: #10b981; font-size: 0.8rem; margin-top: 0.5rem;">📊 Données actives</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        numeric_cols = df_filtered.select_dtypes(include=[np.number]).columns.tolist()
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{len(numeric_cols)}</div>
            <div class="metric-label">Colonnes numériques</div>
            <div style="color: #3b82f6; font-size: 0.8rem; margin-top: 0.5rem;">🔢 Métriques</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        if 'Booking Value' in df_filtered.columns:
            total_rev = df_filtered['Booking Value'].sum()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">${total_rev:,.0f}</div>
                <div class="metric-label">Revenue total</div>
                <div style="color: #10b981; font-size: 0.8rem; margin-top: 0.5rem;">💰 Valeur</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-value">--</div>
                <div class="metric-label">Revenue</div>
                <div style="color: #64748b; font-size: 0.8rem; margin-top: 0.5rem;">💰 Non disponible</div>
            </div>
            """, unsafe_allow_html=True)
    
    with col4:
        if 'Customer ID' in df_filtered.columns:
            unique_customers = df_filtered['Customer ID'].nunique()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{unique_customers:,}</div>
                <div class="metric-label">Clients uniques</div>
                <div style="color: #8b5cf6; font-size: 0.8rem; margin-top: 0.5rem;">👥 Base client</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-value">--</div>
                <div class="metric-label">Clients</div>
                <div style="color: #64748b; font-size: 0.8rem; margin-top: 0.5rem;">👥 Non disponible</div>
            </div>
            """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Onglets principaux (code existant inchangé)
tabs = st.tabs([
    "📊 Overview", 
    "📈 Analytics",  
    "👥 Customers",
    "💰 Revenue",
    "🚗 Drivers"
])

# Tab 1: Overview
with tabs[0]:
    st.markdown('<h2 class="sub-header">📊 Aperçu des Données</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.dataframe(df_filtered.head(20), use_container_width=True, height=400)
        
        st.markdown("### 📋 Statistiques")
        numeric_cols = df_filtered.select_dtypes(include=[np.number]).columns.tolist()
        if numeric_cols:
            st.dataframe(df_filtered[numeric_cols].describe().round(2), use_container_width=True)
    
    with col2:
        st.markdown("### 📸 Résumé")
        st.markdown("""
        <div style="background: #f8fafc; border-radius: 12px; padding: 1.5rem; border: 1px solid #e5e7eb; margin: 1rem 0;">
        """, unsafe_allow_html=True)
        st.markdown(f"""
        **Données filtrées:**
        
        📊 **Lignes:** {len(df_filtered):,}
        📋 **Colonnes:** {len(df_filtered.columns)}
        
        **Types de données:**
        • Numérique: {len(numeric_cols)}
        • Catégoriel: {len(df_filtered.columns) - len(numeric_cols)}
        
        **Filtres actifs:**
        {len([k for k, v in st.session_state.filters.items() if v and v != 'Tous'])}
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Tab 2: Analytics
with tabs[1]:
    st.markdown('<h2 class="sub-header">📈 Analyse Exploratoire</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        viz_type = st.selectbox(
            "Type de visualisation",
            ["Distribution Status", "Revenue par Véhicule", "Distribution Heure", "Corrélations"]
        )
        
        if viz_type == "Distribution Status":
            if 'Booking Status' in df_filtered.columns:
                fig = px.pie(
                    df_filtered,
                    names='Booking Status',
                    title='Distribution des Statuts',
                    color_discrete_sequence=px.colors.sequential.Blues_r
                )
                st.plotly_chart(fig, use_container_width=True)
        
        elif viz_type == "Revenue par Véhicule":
            if 'Vehicle Type' in df_filtered.columns and 'Booking Value' in df_filtered.columns:
                revenue_data = df_filtered.groupby('Vehicle Type')['Booking Value'].sum().reset_index()
                fig = px.bar(
                    revenue_data,
                    x='Vehicle Type',
                    y='Booking Value',
                    title='Revenue par Type de Véhicule',
                    color='Booking Value',
                    color_continuous_scale='Blues'
                )
                st.plotly_chart(fig, use_container_width=True)
        
        elif viz_type == "Distribution Heure":
            if 'Hour' in df_processed_filtered.columns:
                hourly_data = df_processed_filtered['Hour'].value_counts().reset_index().sort_values('Hour')
                fig = px.line(
                    hourly_data,
                    x='Hour',
                    y='count',
                    title='Réservations par Heure',
                    markers=True,
                    line_shape='spline'
                )
                st.plotly_chart(fig, use_container_width=True)
        
        elif viz_type == "Corrélations":
            numeric_cols = df_filtered.select_dtypes(include=[np.number]).columns.tolist()
            if len(numeric_cols) > 1:
                corr_data = df_filtered[numeric_cols[:5]].corr()
                fig = px.imshow(
                    corr_data,
                    text_auto=True,
                    title='Matrice de Corrélation',
                    color_continuous_scale='RdBu'
                )
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📷 Visualisation")
        st.markdown("""
        <div style="background: #f8fafc; border-radius: 12px; padding: 1.5rem; border: 1px solid #e5e7eb; margin: 1rem 0;">
        """, unsafe_allow_html=True)
        st.markdown(f"""
        **{viz_type}**
        
        Graphique interactif montrant:
        
        • Données en temps réel
        • Filtres appliqués
        • Insights visuels
        
        **Données utilisées:**
        • Échantillons: {len(df_filtered):,}
        • Type: {viz_type}
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Tab 3: Customers (code restant inchangé...)
with tabs[2]:
    st.markdown('<h2 class="sub-header">👥 Analyse Clients</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if 'Customer ID' in df_filtered.columns:
            customer_stats = df_filtered.groupby('Customer ID').agg({
                'Booking ID': 'count',
                'Booking Value': 'sum'
            }).rename(columns={'Booking ID': 'Nbr_Trajets', 'Booking Value': 'Total_Revenue'})
            
            st.subheader("🏆 Top Clients")
            top_customers = customer_stats.nlargest(10, 'Total_Revenue')
            
            fig = px.bar(
                top_customers.reset_index(),
                x='Customer ID',
                y='Total_Revenue',
                title='Top 10 Clients par Revenue',
                color='Total_Revenue',
                color_continuous_scale='Viridis'
            )
            st.plotly_chart(fig, use_container_width=True)
            
            st.subheader("📊 Statistiques Clients")
            st.dataframe(customer_stats.describe().round(2), use_container_width=True)
        
        if 'Reason for cancelling by Customer' in df_filtered.columns:
            st.subheader("📉 Raisons d'Annulation")
            cancel_reasons = df_filtered['Reason for cancelling by Customer'].dropna().value_counts()
            if len(cancel_reasons) > 0:
                fig = px.pie(
                    values=cancel_reasons.values,
                    names=cancel_reasons.index,
                    title='Distribution des Raisons'
                )
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 👥 Insights Clients")
        st.markdown("""
        <div style="background: #f8fafc; border-radius: 12px; padding: 1.5rem; border: 1px solid #e5e7eb; margin: 1rem 0;">
        """, unsafe_allow_html=True)
        if 'Customer ID' in df_filtered.columns:
            unique = df_filtered['Customer ID'].nunique()
            if 'customer_stats' in locals():
                avg_rides = customer_stats['Nbr_Trajets'].mean()
                avg_rev = customer_stats['Total_Revenue'].mean()
                if len(top_customers) > 0:
                    top_id = str(top_customers.index[0])[:10] + "..."
                    top_rev = top_customers.iloc[0]['Total_Revenue']
                    top_rides = top_customers.iloc[0]['Nbr_Trajets']
                else:
                    top_id = 'N/A'
                    top_rev = 0
                    top_rides = 0
            else:
                avg_rides = 0
                avg_rev = 0
                top_id = 'N/A'
                top_rev = 0
                top_rides = 0
        else:
            unique = 0
            avg_rides = 0
            avg_rev = 0
            top_id = 'N/A'
            top_rev = 0
            top_rides = 0
        
        st.markdown(f"""
        **Analyse Clients:**
        
        👤 **Clients uniques:** {unique}
        🚗 **Trajets moyen:** {avg_rides:.1f}
        💰 **Revenue moyen:** ${avg_rev:.2f}
        
        **Client Top:**
        • ID: {top_id}
        • Revenue: ${top_rev:.2f}
        • Trajets: {top_rides}
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Tabs restants (Revenue et Drivers) - Code inchangé mais avec design cohérent
with tabs[3]:
    st.markdown('<h2 class="sub-header">💰 Analyse des Revenus</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if 'Booking Value' in df_filtered.columns:
            total_rev = df_filtered['Booking Value'].sum()
            avg_rev = df_filtered['Booking Value'].mean()
            max_rev = df_filtered['Booking Value'].max()
            
            rev_cols = st.columns(3)
            rev_cols[0].metric("Total", f"${total_rev:,.2f}")
            rev_cols[1].metric("Moyen", f"${avg_rev:.2f}")
            rev_cols[2].metric("Maximum", f"${max_rev:.2f}")
            
            st.subheader("📈 Distribution du Revenue")
            fig = px.histogram(
                df_filtered,
                x='Booking Value',
                nbins=50,
                title='Distribution des Valeurs de Réservation',
                color_discrete_sequence=['#3b82f6']
            )
            st.plotly_chart(fig, use_container_width=True)
            
            if 'Vehicle Type' in df_filtered.columns:
                st.subheader("🚗 Revenue par Type")
                vehicle_rev = df_filtered.groupby('Vehicle Type')['Booking Value'].sum().reset_index()
                
                fig = px.pie(
                    vehicle_rev,
                    values='Booking Value',
                    names='Vehicle Type',
                    title='Répartition du Revenue',
                    color_discrete_sequence=px.colors.sequential.Blues_r
                )
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 💰 Insights Revenue")
        st.markdown("""
        <div style="background: #f8fafc; border-radius: 12px; padding: 1.5rem; border: 1px solid #e5e7eb; margin: 1rem 0;">
        """, unsafe_allow_html=True)
        if 'Booking Value' in df_filtered.columns:
            median_val = df_filtered['Booking Value'].median()
            min_val = df_filtered['Booking Value'].min()
        else:
            total_rev = avg_rev = max_rev = median_val = min_val = 0
        
        st.markdown(f"""
        **Performance Financière:**
        
        💵 **Revenue total:** ${total_rev:,.2f}
        📊 **Trajets:** {len(df_filtered):,}
        📈 **Moyenne/trajet:** ${avg_rev:.2f}
        
        **Distribution:**
        • Min: ${min_val:.2f}
        • Max: ${max_rev:.2f}
        • Médiane: ${median_val:.2f}
        """)
        st.markdown('</div>', unsafe_allow_html=True)

with tabs[4]:
    st.markdown('<h2 class="sub-header">🚗 Performance Chauffeurs</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if 'Driver Ratings' in df_filtered.columns:
            st.subheader("⭐ Distribution des Notes")
            
            fig = px.histogram(
                df_filtered,
                x='Driver Ratings',
                nbins=20,
                title='Distribution des Notes des Chauffeurs',
                color_discrete_sequence=['#10b981']
            )
            st.plotly_chart(fig, use_container_width=True)
            
            avg_rating = df_filtered['Driver Ratings'].mean()
            median_rating = df_filtered['Driver Ratings'].median()
            
            rating_cols = st.columns(2)
            rating_cols[0].metric("Note Moyenne", f"{avg_rating:.2f}/5")
            rating_cols[1].metric("Note Médiane", f"{median_rating:.2f}/5")
            
            if 'Booking Value' in df_filtered.columns:
                st.subheader("📊 Relation Notes-Revenue")
                
                sample_df = df_filtered.sample(min(1000, len(df_filtered)))
                
                fig = px.scatter(
                    sample_df,
                    x='Driver Ratings',
                    y='Booking Value',
                    title='Notes vs Revenue',
                    opacity=0.6,
                    trendline='ols'
                )
                st.plotly_chart(fig, use_container_width=True)
        
        if 'Driver Cancellation Reason' in df_filtered.columns:
            st.subheader("📉 Annulations Chauffeurs")
            driver_cancel = df_filtered['Driver Cancellation Reason'].dropna().value_counts()
            if len(driver_cancel) > 0:
                fig = px.pie(
                    values=driver_cancel.values,
                    names=driver_cancel.index,
                    title='Raisons d\'Annulation'
                )
                st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 🚗 Performance")
        st.markdown("""
        <div style="background: #f8fafc; border-radius: 12px; padding: 1.5rem; border: 1px solid #e5e7eb; margin: 1rem 0;">
        """, unsafe_allow_html=True)
        if 'Driver Ratings' in df_filtered.columns:
            std_rating = df_filtered['Driver Ratings'].std()
            max_rating = df_filtered['Driver Ratings'].max()
            min_rating = df_filtered['Driver Ratings'].min()
            if 'Booking Value' in df_filtered.columns:
                correlation = df_filtered['Driver Ratings'].corr(df_filtered['Booking Value'])
            else:
                correlation = 0
        else:
            avg_rating = std_rating = max_rating = min_rating = correlation = 0
        
        st.markdown(f"""
        **Analyse Chauffeurs:**
        
        ⭐ **Rating moyen:** {avg_rating:.1f}/5
        📊 **Écart-type:** {std_rating:.2f}
        🏆 **Meilleur:** {max_rating:.1f}
        📉 **Pire:** {min_rating:.1f}
        
        **Corrélation:**
        Notes-Revenue: {correlation:.3f}
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# ----------------------
# Footer avec infos utilisateur
# ----------------------
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    st.markdown(f"""
    <div style="color: #64748b; font-size: 0.9rem;">
        👤 <strong>{user_info.get('full_name', 'Utilisateur')}</strong> | 
        📊 Dashboard Analytics | 
        📅 {datetime.now().strftime('%d/%m/%Y')}
    </div>
    """, unsafe_allow_html=True)

with col2:
    if uploaded_file:
        st.markdown(f"""
        <div style="color: #64748b; font-size: 0.9rem; text-align: center;">
            📁 {uploaded_file.name[:20]}...
        </div>
        """, unsafe_allow_html=True)

with col3:
    if st.button("🚪 Déconnexion", use_container_width=True, key="logout_bottom"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

st.markdown("""
<div style="text-align: center; color: #94a3b8; padding: 1.5rem 0; font-size: 0.85rem;">
    <p>🚗 <strong>Uber Analytics Pro</strong> - Plateforme d'analyse avancée • KNN Prediction System</p>
</div>
""", unsafe_allow_html=True)