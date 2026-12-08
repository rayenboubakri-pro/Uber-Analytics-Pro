# KNN_R.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                             f1_score, confusion_matrix, classification_report,
                             roc_curve, auc)
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
import joblib
from datetime import datetime
warnings.filterwarnings('ignore')

# Configuration de la page
st.set_page_config(
    page_title="🚗 KNN - Prédiction d'Annulation",
    page_icon="",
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
        background: #ffffff;
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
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
    
    /* Analysis Cards */
    .analysis-card {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 18px;
        padding: 2rem;
        border: 1px solid #e5e7eb;
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .analysis-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        border-color: #d1d5db;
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
    
    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
        margin: 2rem 0;
    }
    
    /* KNN Specific Cards */
    .knn-card {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid #e2e8f0;
        margin: 1rem 0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    
    .prediction-high {
        background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
        border-radius: 16px;
        padding: 2rem;
        border: 1px solid #fca5a5;
        color: #991b1b;
        text-align: center;
        margin: 1rem 0;
    }
    
    .prediction-low {
        background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%);
        border-radius: 16px;
        padding: 2rem;
        border: 1px solid #86efac;
        color: #166534;
        text-align: center;
        margin: 1rem 0;
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #f8fafc;
        padding: 8px;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #3b82f6;
        color: white;
    }
    
    /* Input Section */
    .input-section {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        padding: 1.5rem;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        margin: 1rem 0;
    }
    
    /* Plot containers */
    .js-plotly-plot {
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        padding: 1rem;
        background: white;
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
        'role': 'Analyste Data',
        'created_at': datetime.now().strftime("%Y-%m-%d")
    }

# ----------------------
# Sidebar Personnalisée
# ----------------------
with st.sidebar:
    # Logo et header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem; padding: 1.5rem 0;">
        <div style="font-size: 2.5rem; color: #3b82f6; margin-bottom: 0.5rem;">🤖</div>
        <h2 style="color: #1e293b; margin-bottom: 0.2rem; font-size: 1.5rem;">KNN Prédiction</h2>
        <p style="color: #64748b; font-size: 0.85rem;">Classification Uber</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Carte utilisateur
    st.markdown('<div class="user-info-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown('<div class="user-avatar">👨‍💼</div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="user-name">{user_info.get("full_name", "Analyste")}</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="color: #64748b; font-size: 0.9rem;">{user_info.get("email", "analyste@uber.com")}</div>', unsafe_allow_html=True)
        st.markdown(f'<span class="status-indicator status-online"></span><span style="color: #10b981; font-size: 0.8rem;">En ligne</span>', unsafe_allow_html=True)
    
    st.markdown('<div style="margin-top: 1rem;">', unsafe_allow_html=True)
    st.markdown(f'<span class="user-role">{user_info.get("role", "Analyste Data")}</span>', unsafe_allow_html=True)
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
        ("📊 ACP & Clustering", "ACP_H.py"),
        ("🧠 Modeling","modeling.py"),
        ("🤖 AI Assistant", "Ai_assistance.py"),
        ("⚙️ Paramètres", "settings.py")
    ]
    
    for option, page in menu_options:
        if st.button(f"{option}", use_container_width=True, key=f"nav_{page}"):
            st.switch_page(f"pages/{page}")
    
    st.markdown("---")
    
    # Métriques rapides dans la sidebar
    st.markdown("### 📊 Métriques du Modèle")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.markdown('<div class="metric-value">K</div>', unsafe_allow_html=True)
        st.markdown('<div class="metric-label">Voisins</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.markdown('<div class="metric-value">2</div>', unsafe_allow_html=True)
        st.markdown('<div class="metric-label">Classes</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# Titre principal
st.markdown('<h1 class="main-header">🚗 KNN - Prédiction d\'Annulation de Trajet</h1>', unsafe_allow_html=True)

# Description
st.markdown("""
<div class="analysis-card">
    <h4 style="color: #1E293B; margin-top: 0;">📖 Aperçu du Modèle KNN</h4>
    <p style="color: #475569; line-height: 1.6;">
    Cette application utilise l'algorithme <strong>K-Nearest Neighbors (KNN)</strong> pour prédire le risque d'annulation des trajets Uber.
    Le modèle analyse divers facteurs comme le type de véhicule, la distance, le temps d'attente et les méthodes de paiement.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# -------------------------------
# 1. CHARGEMENT ET PRÉTRAITEMENT DES DONNÉES
# -------------------------------
@st.cache_data
def load_and_preprocess_data():
    """Charge et prétraite les données avec focus sur les features spécifiées"""
    try:
        df = pd.read_excel("Data/DATA.xlsx")
        # Limiter pour accélérer
        if len(df) > 1500:
            df = df.sample(n=1500, random_state=42)
            st.info(f"🔢 Dataset limité à 1500 lignes ")
    except Exception as e:
        st.warning(f"⚠️ Erreur lors du chargement: {e}")
        st.info("Utilisation de données simulées...")
        np.random.seed(42)
        n_samples = 1500
        
        # Données simulées avec vos valeurs spécifiques
        df = pd.DataFrame({
            'Booking ID': [f'UBR{str(i).zfill(6)}' for i in range(1000, 1000+n_samples)],
            'Customer ID': [f'CUST{np.random.randint(10000, 99999)}' for _ in range(n_samples)],
            'Date': pd.date_range('2024-01-01', periods=n_samples),
            'Time': [f"{np.random.randint(0,24):02d}:{np.random.randint(0,60):02d}" for _ in range(n_samples)],
            'Booking Status': np.random.choice(['Cancelled by Customer', 'Cancelled by Driver', 'Completed', 'Incomplete', 'No Driver Found'], 
                                              n_samples, p=[0.15, 0.05, 0.65, 0.1, 0.05]),
            'Vehicle Type': np.random.choice(['Auto', 'Bike', 'eBike', 'Go Mini', 'Go Sedan', 'Premier Sedan', 'Uber XL'], n_samples),
            'Reason for cancelling by Customer': np.random.choice([
                'AC is not working', 'Change of plans', 'Driver asked to cancel',
                'Driver is not moving towards pickup', 'No Cancellation', 'Wrong Address'
            ], n_samples),
            'Ride Distance': np.random.uniform(1, 50, n_samples).round(1),
            'Payment Method': np.random.choice(['Cash', 'Credit Card', 'Debit Card', 'Not Paid', 'Uber Wallet', 'UPI'], n_samples),
            'Avg VTAT': np.random.uniform(5, 30, n_samples).round(1),
            'Avg CTAT': np.random.uniform(3, 25, n_samples).round(1),
            'Booking Value': np.random.uniform(10, 100, n_samples).round(2)
        })
    
    st.info(f"📊 Données chargées: {len(df):,} lignes, {len(df.columns)} colonnes")
    
    # Afficher les premières lignes
    with st.expander("👁️ Aperçu des données brutes"):
        st.dataframe(df.head(), use_container_width=True)
    
    # 🔹 PRÉTRAITEMENT COMPLET AVEC VOS TRANSFORMATIONS
    with st.spinner("🔧 Application de vos transformations spécifiques..."):
        
        # 1. 🔹 Suppression des colonnes non pertinentes
        df = df.drop(columns=["Booking ID", "Customer ID"], errors='ignore')
        
        # 2. 🔹 Nettoyage de la colonne 'Time' avant conversion
        if 'Time' in df.columns:
            df["Time"] = df["Time"].astype(str).str.replace("h", ":", regex=False)
            
            # 🔹 Conversion avec format le plus courant
            try:
                df["hour"] = pd.to_datetime(df["Time"], format="%H:%M", errors='coerce').dt.hour
                # Remplacement des NaN par 0
                df["hour"] = df["hour"].fillna(0).astype(int)
            except Exception as e:
                st.warning(f"Erreur lors de la conversion de l'heure: {e}")
                df["hour"] = 0
        
        # 3. 🔹 NOUVELLES VARIABLES TEMPORELLES
        if 'Date' in df.columns:
            try:
                df["Date"] = pd.to_datetime(df["Date"], errors='coerce')
                df["day_of_week"] = df["Date"].dt.dayofweek
                df["month"] = df["Date"].dt.month
                df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)
            except Exception as e:
                st.warning(f"Erreur lors de la création des variables temporelles: {e}")
                df["day_of_week"] = 0
                df["month"] = 1
                df["is_weekend"] = 0
        
        # 4. 🔹 NOUVELLES VARIABLES DE PERFORMANCE
        if all(col in df.columns for col in ['Avg VTAT', 'Avg CTAT']):
            try:
                # Remplacer les 0 par une petite valeur
                avg_ctat_safe = df["Avg CTAT"].replace(0, 0.001)
                df["vtat_ctat_ratio"] = df["Avg VTAT"] / avg_ctat_safe
                df["total_wait_time"] = df["Avg VTAT"] + df["Avg CTAT"]
            except Exception as e:
                st.warning(f"Erreur lors de la création des variables de performance: {e}")
                df["vtat_ctat_ratio"] = 1.0
                df["total_wait_time"] = 0.0
        
        # 5. 🔹 NOUVELLES VARIABLES ÉCONOMIQUES
        if all(col in df.columns for col in ['Booking Value', 'Ride Distance']):
            try:
                # Remplacer les 0 par une petite valeur
                ride_distance_safe = df["Ride Distance"].replace(0, 0.001)
                df["price_per_km"] = df["Booking Value"] / ride_distance_safe
                
                # Créer des catégories de prix
                df["price_category"] = pd.cut(
                    df["Booking Value"], 
                    bins=3, 
                    labels=[0, 1, 2]
                ).astype(int)
            except Exception as e:
                st.warning(f"Erreur lors de la création des variables économiques: {e}")
                df["price_per_km"] = 0.0
                df["price_category"] = 0
        
        # 6. 🔹 GESTION DE LA VARIABLE CIBLE 'Booking Status'
        if 'Booking Status' in df.columns:
            # Afficher les valeurs uniques
            unique_values = df['Booking Status'].dropna().unique()
            st.info(f"📝 Valeurs uniques dans 'Booking Status': {list(unique_values)}")
            
            # Mapping selon vos valeurs
            status_mapping = {
                'Cancelled by Customer': 1,
                'Cancelled by Driver': 1,
                'Incomplete': 1,
                'No Driver Found': 1,
                'Completed': 0
            }
            
            # Convertir
            df['Booking Status'] = df['Booking Status'].map(status_mapping)
            
            # Remplacer les NaN
            if df['Booking Status'].isna().any():
                most_frequent = df['Booking Status'].mode()[0]
                df['Booking Status'] = df['Booking Status'].fillna(most_frequent)
                st.warning(f"⚠️ Valeurs NaN remplacées par {most_frequent}")
            
            df['Booking Status'] = df['Booking Status'].astype(int)
        else:
            st.warning("⚠️ Colonne 'Booking Status' non trouvée")
            df['Booking Status'] = np.random.choice([0, 1], len(df), p=[0.7, 0.3])
        
        # 7. 🔹 ENCODAGE DES VARIABLES CATÉGORIELLES (selon vos préférences)
        # On garde les valeurs originales pour l'affichage dans l'interface
        # mais on les encode numériquement pour le modèle
        
        # Créer des copies des colonnes originales pour l'affichage
        if 'Vehicle Type' in df.columns:
            df['Vehicle Type_original'] = df['Vehicle Type']
            vehicle_mapping = {
                'Auto': 0, 'Bike': 1, 'eBike': 2, 'Go Mini': 3,
                'Go Sedan': 4, 'Premier Sedan': 5, 'Uber XL': 6
            }
            df['Vehicle Type'] = df['Vehicle Type'].map(vehicle_mapping).fillna(0).astype(int)
        
        if 'Reason for cancelling by Customer' in df.columns:
            df['Reason for cancelling by Customer_original'] = df['Reason for cancelling by Customer']
            cancel_mapping = {
                'AC is not working': 0,
                'Change of plans': 1,
                'Driver asked to cancel': 2,
                'Driver is not moving towards pickup': 3,
                'No Cancellation': 4,
                'Wrong Address': 5
            }
            df['Reason for cancelling by Customer'] = df['Reason for cancelling by Customer'].map(cancel_mapping).fillna(4).astype(int)
        
        if 'Payment Method' in df.columns:
            df['Payment Method_original'] = df['Payment Method']
            payment_mapping = {
                'Cash': 0,
                'Credit Card': 1,
                'Debit Card': 2,
                'Not Paid': 3,
                'Uber Wallet': 4,
                'UPI': 5
            }
            df['Payment Method'] = df['Payment Method'].map(payment_mapping).fillna(0).astype(int)
        
        # 8. 🔹 SUPPRESSION DES COLONNES DATETIME
        datetime_cols = df.select_dtypes(include=['datetime64[ns]']).columns
        if len(datetime_cols) > 0:
            df = df.drop(columns=datetime_cols)
            st.info(f"Supprimé {len(datetime_cols)} colonnes datetime")
        
        # 9. 🔹 SUPPRESSION SIMPLE DES NaN
        initial_len = len(df)
        df = df.dropna()
        if len(df) < initial_len:
            st.info(f"Supprimé {initial_len - len(df)} lignes avec NaN")
        
        st.success(f"✅ Transformations appliquées! Dataset final: {df.shape[0]} lignes, {df.shape[1]} colonnes")
        
        # Afficher un aperçu final
        with st.expander("👁️ Aperçu des données transformées"):
            st.dataframe(df.head(), use_container_width=True)
            
            # Afficher la distribution de la variable cible
            if 'Booking Status' in df.columns:
                class_counts = df['Booking Status'].value_counts()
                if len(class_counts) >= 2:
                    fig = px.pie(
                        values=class_counts.values,
                        names=['Complété', 'Annulé'],
                        title='Distribution Booking Status',
                        color_discrete_sequence=['#10B981', '#EF4444']
                    )
                    st.plotly_chart(fig, use_container_width=True)
    
    return df

# Charger les données
st.markdown('<div class="section-header">📋 Sélection des Features</div>', unsafe_allow_html=True)
df = load_and_preprocess_data()

# Features disponibles (exclure la cible)
available_features = [col for col in df.columns if col != 'Booking Status' 
                     and not col.endswith('_original')]

if len(available_features) == 0:
    st.error("❌ Aucune feature disponible!")
    st.stop()

# Catégoriser les features
base_features = ['Vehicle Type', 'Reason for cancelling by Customer', 
                 'Ride Distance', 'Payment Method', 'Avg VTAT', 'Avg CTAT', 'Booking Value']

new_features = ['hour', 'day_of_week', 'month', 'is_weekend', 
                'vtat_ctat_ratio', 'total_wait_time', 'price_per_km', 'price_category']

# Sélection par défaut
default_features = []
for feature in base_features:
    if feature in available_features:
        default_features.append(feature)

# Ajouter quelques nouvelles features
for feature in new_features:
    if feature in available_features and len(default_features) < 8:
        default_features.append(feature)

selected_features = st.multiselect(
    "Choisissez les features pour KNN:",
    options=available_features,
    default=default_features[:8],
    help="Sélectionnez les features pertinentes pour prédire l'annulation"
)

if len(selected_features) < 2:
    st.warning("⚠️ Sélectionnez au moins 2 features")
    st.stop()

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Onglets
tabs = st.tabs(["⚡ Sélection de K", "🤖 Entraînement", "🎯 Prédiction", "📈 Performances"])

# -------------------------------
# 2. TAB 1: SÉLECTION RAPIDE DE K
# -------------------------------
with tabs[0]:
    st.markdown('<div class="section-header">⚡ Sélection Rapide de K</div>', unsafe_allow_html=True)
    
    # Préparer les données
    X = df[selected_features].values
    y = df['Booking Status'].values
    
    # Normalisation
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Sauvegarder pour les autres onglets
    st.session_state.update({
        'X_scaled': X_scaled,
        'y': y,
        'selected_features': selected_features,
        'scaler': scaler,
        'df': df,
        'X_raw': X
    })
    
    # Interface simplifiée
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
        st.markdown("### 🎯 Choisissez K rapidement")
        k_choice = st.radio(
            "Option K:",
            ["⚡ K=3 (Très rapide)", "⚡ K=5 (Rapide et efficace)", "⚡ K=7 (Équilibré)", 
             "🔢 Personnalisé"]
        )
        
        if k_choice == "🔢 Personnalisé":
            # Version avec slider standard (valeurs de 3 à 11, pas de 2)
            k_value = st.slider(
                "Valeur de K:",
                min_value=3,
                max_value=11,
                value=5,
                step=2,
                help="Valeurs impaires recommandées de 3 à 11"
            )
        else:
            k_map = {
                "⚡ K=3 (Très rapide)": 3,
                "⚡ K=5 (Rapide et efficace)": 5,
                "⚡ K=7 (Équilibré)": 7
            }
            k_value = k_map[k_choice]
        
        st.info(f"**K sélectionné:** {k_value}")
        
        # Validation rapide
        if st.button("✅ Valider ce K", type="primary", use_container_width=True):
            with st.spinner("Validation rapide..."):
                # Validation croisée simple
                knn_test = KNeighborsClassifier(n_neighbors=k_value, n_jobs=-1)
                cv_score = np.mean(cross_val_score(knn_test, X_scaled, y, cv=3, scoring='accuracy'))
                
                # Sauvegarder
                st.session_state['best_k'] = k_value
                st.session_state['best_score'] = cv_score
                
                # Afficher résultat
                st.markdown(f"""
                <div class="knn-card">
                    <h3>🎯 K validé: {k_value}</h3>
                    <p>Score de validation: <strong>{cv_score:.3f}</strong></p>
                    <p>Dataset: {len(df)} lignes</p>
                    <p>Features: {len(selected_features)}</p>
                </div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
        st.markdown("### 📊 Distribution des classes")
        class_counts = pd.Series(y).value_counts()
        
        if len(class_counts) >= 2:
            fig = px.pie(
                values=class_counts.values,
                names=['Complété', 'Annulé'],
                title=f'Taux d\'annulation: {class_counts[1]/len(y)*100:.1f}%',
                color_discrete_sequence=['#10B981', '#EF4444'],
                hole=0.3
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Statistiques rapides
        st.metric("Trajets complétés", f"{class_counts.get(0, 0):,}")
        st.metric("Trajets annulés", f"{class_counts.get(1, 0):,}")
        st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# 3. TAB 2: ENTRAÎNEMENT KNN
# -------------------------------
with tabs[1]:
    st.markdown('<div class="section-header">🤖 Entraînement du Modèle KNN</div>', unsafe_allow_html=True)
    
    if 'best_k' not in st.session_state:
        st.warning("⚠️ Sélectionnez d'abord un K dans l'onglet '⚡ Sélection de K'")
    else:
        # Configuration simple
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
            k_value = st.session_state['best_k']
            st.metric("K utilisé", k_value)
            
            weights = st.selectbox(
                "Pondération des voisins",
                ['uniform', 'distance'],
                help="'distance': les voisins proches ont plus de poids"
            )
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
            test_size = st.slider(
                "Pourcentage de test",
                0.1, 0.3, 0.2, 0.05,
                help="20% recommandé pour garder assez de données d'entraînement"
            )
            st.markdown('</div>', unsafe_allow_html=True)
        
        if st.button("🚀 Entraîner le modèle", type="primary", use_container_width=True):
            with st.spinner("Entraînement en cours..."):
                # Données
                X_scaled = st.session_state['X_scaled']
                y = st.session_state['y']
                
                # Split avec stratification
                X_train, X_test, y_train, y_test = train_test_split(
                    X_scaled, y, test_size=test_size, random_state=42, stratify=y
                )
                
                # Modèle KNN optimisé
                knn = KNeighborsClassifier(
                    n_neighbors=k_value,
                    weights=weights,
                    leaf_size=30,
                    p=2,
                    metric='minkowski',
                    n_jobs=-1
                )
                
                # Entraînement
                knn.fit(X_train, y_train)
                
                # Prédictions
                y_pred = knn.predict(X_test)
                y_pred_proba = knn.predict_proba(X_test)[:, 1]
                
                # Métriques
                accuracy = accuracy_score(y_test, y_pred)
                precision = precision_score(y_test, y_pred, zero_division=0)
                recall = recall_score(y_test, y_pred, zero_division=0)
                f1 = f1_score(y_test, y_pred, zero_division=0)
                
                # Sauvegarder
                st.session_state.update({
                    'knn_model': knn,
                    'X_train': X_train, 'X_test': X_test,
                    'y_train': y_train, 'y_test': y_test,
                    'y_pred': y_pred, 'y_pred_proba': y_pred_proba,
                    'metrics': {
                        'accuracy': accuracy,
                        'precision': precision,
                        'recall': recall,
                        'f1': f1
                    }
                })
                
                st.success("✅ Modèle entraîné avec succès!")
                
                # Métriques principales
                st.markdown("### 📊 Performances du modèle")
                
                cols = st.columns(4)
                cols[0].metric("Accuracy", f"{accuracy:.1%}")
                cols[1].metric("Precision", f"{precision:.1%}")
                cols[2].metric("Recall", f"{recall:.1%}")
                cols[3].metric("F1-Score", f"{f1:.1%}")
                
                # Matrice de confusion
                st.markdown("### 🎯 Matrice de confusion")
                cm = confusion_matrix(y_test, y_pred)
                
                fig, ax = plt.subplots(figsize=(6, 5))
                sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax,
                          xticklabels=['Complété', 'Annulé'],
                          yticklabels=['Complété', 'Annulé'],
                          cbar_kws={'label': 'Nombre'})
                
                ax.set_xlabel('Prédit', fontsize=12)
                ax.set_ylabel('Réel', fontsize=12)
                ax.set_title(f'Matrice de Confusion (K={k_value})', fontsize=14)
                
                st.pyplot(fig)

# -------------------------------
# 4. TAB 3: PRÉDICTION AVEC INTERFACE SPÉCIFIQUE
# -------------------------------
with tabs[2]:
    st.markdown('<div class="section-header">🎯 Prédiction d\'Annulation</div>', unsafe_allow_html=True)
    
    if 'knn_model' not in st.session_state:
        st.warning("⚠️ Entraînez d'abord le modèle dans l'onglet '🤖 Entraînement'")
    else:
        st.markdown("### 📝 Renseignez les informations du trajet")
        
        knn_model = st.session_state['knn_model']
        scaler = st.session_state['scaler']
        selected_features = st.session_state['selected_features']
        df_ref = st.session_state['df']
        
        # Mode de saisie
        mode = st.radio("Mode de saisie:", ["🎲 Exemple aléatoire", "🔢 Saisie manuelle"], horizontal=True)
        
        input_values = {}
        input_values_original = {}
        
        if mode == "🎲 Exemple aléatoire":
            # Sélectionner un exemple aléatoire
            random_idx = np.random.randint(0, len(df_ref))
            sample = df_ref.iloc[random_idx]
            
            st.info(f"Exemple aléatoire #{random_idx}")
            
            # Afficher les valeurs
            cols = st.columns(3)
            for idx, feature in enumerate(selected_features):
                with cols[idx % 3]:
                    value = sample[feature]
                    
                    # Afficher la valeur originale si disponible
                    original_feature = f"{feature}_original"
                    if original_feature in df_ref.columns:
                        display_value = sample[original_feature]
                        if pd.isna(display_value):
                            display_value = f"{float(value):.2f}"
                    else:
                        display_value = f"{float(value):.2f}"
                    
                    # Format spécial pour certaines features
                    if feature == 'Ride Distance':
                        display_value = f"{float(value):.1f} km"
                    elif feature in ['Vehicle Type', 'Reason for cancelling by Customer', 'Payment Method']:
                        # Essayer de récupérer la valeur originale
                        if original_feature in df_ref.columns:
                            display_value = str(sample[original_feature])
                        else:
                            display_value = f"Type {int(value)}"
                    
                    st.metric(feature, display_value)
                    input_values[feature] = float(value)
                    
                    # Sauvegarder la valeur originale
                    if original_feature in df_ref.columns:
                        input_values_original[feature] = str(sample[original_feature])
                    else:
                        input_values_original[feature] = str(value)
        else:
            # SAISIE MANUELLE AVEC VOS VALEURS SPÉCIFIQUES
            st.markdown('<div class="input-section">', unsafe_allow_html=True)
            
            # Liste des catégories selon vos spécifications
            vehicle_options = ["Auto", "Bike", "eBike", "Go Mini", "Go Sedan", "Premier Sedan", "Uber XL"]
            cancel_options = ["AC is not working", "Change of plans", "Driver asked to cancel", 
                             "Driver is not moving towards pickup", "No Cancellation", "Wrong Address"]
            payment_options = ["Cash", "Credit Card", "Debit Card", "Not Paid", "Uber Wallet", "UPI"]
            
            # Mappings pour la conversion
            vehicle_mapping = {v: i for i, v in enumerate(vehicle_options)}
            cancel_mapping = {v: i for i, v in enumerate(cancel_options)}
            payment_mapping = {v: i for i, v in enumerate(payment_options)}
            
            # Layout en colonnes
            col1, col2 = st.columns(2)
            
            with col1:
                # 1. VEHICLE TYPE
                if 'Vehicle Type' in selected_features:
                    st.markdown("#### 🚗 Type de Véhicule")
                    vehicle_choice = st.selectbox(
                        "Sélectionnez le type de véhicule:",
                        options=vehicle_options,
                        index=6  # Uber XL par défaut
                    )
                    input_values_original['Vehicle Type'] = vehicle_choice
                    input_values['Vehicle Type'] = vehicle_mapping[vehicle_choice]
                
                # 2. RIDE DISTANCE
                if 'Ride Distance' in selected_features:
                    st.markdown("#### 📏 Distance du Trajet (km)")
                    ride_distance = st.slider(
                        "Distance en kilomètres:",
                        min_value=0.1,
                        max_value=100.0,
                        value=24.16,  # Valeur par défaut selon vos données
                        step=0.5,
                        format="%.1f km"
                    )
                    input_values_original['Ride Distance'] = f"{ride_distance} km"
                    input_values['Ride Distance'] = ride_distance
                
                # 3. AVG VTAT
                if 'Avg VTAT' in selected_features:
                    st.markdown("#### ⏱️ Temps d'Attente Moyen du Véhicule (min)")
                    avg_vtat = st.slider(
                        "Temps d'attente du véhicule:",
                        min_value=0.0,
                        max_value=60.0,
                        value=8.31,  # Valeur par défaut
                        step=0.1,
                        format="%.1f min"
                    )
                    input_values_original['Avg VTAT'] = f"{avg_vtat} min"
                    input_values['Avg VTAT'] = avg_vtat
            
            with col2:
                # 4. REASON FOR CANCELLING
                if 'Reason for cancelling by Customer' in selected_features:
                    st.markdown("#### ❌ Raison d'Annulation (si applicable)")
                    cancel_choice = st.selectbox(
                        "Sélectionnez la raison:",
                        options=cancel_options,
                        index=5  # Wrong Address par défaut
                    )
                    input_values_original['Reason for cancelling by Customer'] = cancel_choice
                    input_values['Reason for cancelling by Customer'] = cancel_mapping[cancel_choice]
                
                # 5. PAYMENT METHOD
                if 'Payment Method' in selected_features:
                    st.markdown("#### 💳 Méthode de Paiement")
                    payment_choice = st.selectbox(
                        "Sélectionnez la méthode:",
                        options=payment_options,
                        index=0  # Cash par défaut
                    )
                    input_values_original['Payment Method'] = payment_choice
                    input_values['Payment Method'] = payment_mapping[payment_choice]
                
                # 6. NOUVELLES FEATURES
                if 'vtat_ctat_ratio' in selected_features:
                    st.markdown("#### 📊 Ratio VTAT/CTAT")
                    ratio = st.slider(
                        "Ratio VTAT/CTAT:",
                        min_value=0.1,
                        max_value=5.0,
                        value=0.8,
                        step=0.1,
                        format="%.1f"
                    )
                    input_values['vtat_ctat_ratio'] = ratio
                
                if 'total_wait_time' in selected_features:
                    st.markdown("#### ⏳ Temps d'Attente Total (min)")
                    total_wait = st.slider(
                        "Temps total d'attente:",
                        min_value=0.0,
                        max_value=100.0,
                        value=20.0,
                        step=1.0,
                        format="%.0f min"
                    )
                    input_values['total_wait_time'] = total_wait
            
            # Deuxième ligne pour les autres features
            st.markdown("---")
            st.markdown("#### 📅 Autres Caractéristiques")
            
            col3, col4, col5 = st.columns(3)
            
            with col3:
                if 'hour' in selected_features:
                    hour = st.slider("Heure du jour:", 0, 23, 12)
                    input_values['hour'] = hour
                
                if 'day_of_week' in selected_features:
                    day_names = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
                    day_index = st.select_slider("Jour de la semaine:", options=range(7), 
                                               format_func=lambda x: day_names[x])
                    input_values['day_of_week'] = day_index
            
            with col4:
                if 'month' in selected_features:
                    month = st.slider("Mois:", 1, 12, 6)
                    input_values['month'] = month
                
                if 'is_weekend' in selected_features:
                    is_weekend = st.radio("Weekend?", ["Non", "Oui"])
                    input_values['is_weekend'] = 1 if is_weekend == "Oui" else 0
            
            with col5:
                if 'price_category' in selected_features:
                    price_cat = st.select_slider("Catégorie de prix:", options=[0, 1, 2], 
                                               format_func=lambda x: ["Bas", "Moyen", "Élevé"][x])
                    input_values['price_category'] = price_cat
                
                if 'Avg CTAT' in selected_features:
                    avg_ctat = st.slider("Avg CTAT (min):", 0.0, 30.0, 12.5, 0.1)
                    input_values['Avg CTAT'] = avg_ctat
                
                if 'Booking Value' in selected_features:
                    booking_val = st.slider("Valeur de réservation ($):", 0.0, 200.0, 45.0, 1.0)
                    input_values['Booking Value'] = booking_val
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Bouton de prédiction
        if st.button("🔮 Prédire le risque d'annulation", type="primary", use_container_width=True):
            # Vérifier que toutes les features sélectionnées ont des valeurs
            missing_features = [f for f in selected_features if f not in input_values]
            if missing_features:
                st.error(f"⚠️ Features manquantes: {missing_features}")
                st.stop()
            
            # Préparation des données
            X_new = np.array([[input_values[f] for f in selected_features]])
            X_new_scaled = scaler.transform(X_new)
            
            # Prédiction
            prediction = knn_model.predict(X_new_scaled)[0]
            probabilities = knn_model.predict_proba(X_new_scaled)[0]
            
            # Affichage des résultats
            st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
            
            if prediction == 1:
                st.markdown(f"""
                <div class="prediction-high">
                    <h2>⚠️ TRAJET À RISQUE D'ANNULATION</h2>
                    <h3>Probabilité d'annulation: {probabilities[1]:.1%}</h3>
                    <p>Confiance du modèle: {st.session_state['metrics']['accuracy']:.1%}</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="prediction-low">
                    <h2>✅ TRAJET PROBABLEMENT SÛR</h2>
                    <h3>Probabilité de complétion: {probabilities[0]:.1%}</h3>
                    <p>Confiance du modèle: {st.session_state['metrics']['accuracy']:.1%}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Jauge de risque
            risk_level = probabilities[1] * 100
            
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=risk_level,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "NIVEAU DE RISQUE", 'font': {'size': 20}},
                gauge={
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 30], 'color': '#dcfce7'},
                        {'range': [30, 70], 'color': '#fef08a'},
                        {'range': [70, 100], 'color': '#fecaca'}]
                }))
            
            fig_gauge.update_layout(height=300, margin=dict(t=50, b=10))
            st.plotly_chart(fig_gauge, use_container_width=True)
            
            # Détails techniques
            with st.expander("📊 Détails de la prédiction"):
                col1, col2 = st.columns(2)
                
                with col1:
                    # Graphique des probabilités
                    fig_proba = px.bar(
                        x=['Complété', 'Annulé'],
                        y=probabilities,
                        color=['Complété', 'Annulé'],
                        color_discrete_map={'Complété': '#10B981', 'Annulé': '#EF4444'},
                        title='Probabilités de prédiction',
                        text=[f"{p:.1%}" for p in probabilities]
                    )
                    fig_proba.update_layout(showlegend=False)
                    fig_proba.update_traces(texttemplate='%{text}', textposition='outside')
                    st.plotly_chart(fig_proba, use_container_width=True)
                
                with col2:
                    # Analyse des facteurs
                    st.markdown("#### 🔍 Facteurs influents:")
                    
                    # Analyser les valeurs saisies
                    risky_factors = []
                    safe_factors = []
                    
                    for feature, value in input_values.items():
                        if feature in df_ref.columns:
                            avg_value = df_ref[feature].mean()
                            
                            if feature == 'Ride Distance' and value > 30:
                                risky_factors.append(f"Distance élevée ({value:.1f} km)")
                            elif feature == 'Ride Distance' and value < 10:
                                safe_factors.append(f"Distance courte ({value:.1f} km)")
                            
                            if feature == 'Vehicle Type' and value == 6:  # Uber XL
                                safe_factors.append("Véhicule premium (Uber XL)")
                            
                            if feature == 'Reason for cancelling by Customer' and value == 5:  # Wrong Address
                                risky_factors.append("Adresse incorrecte (historique)")
                    
                    if risky_factors:
                        st.markdown("**Facteurs à risque:**")
                        for factor in risky_factors:
                            st.markdown(f"• {factor}")
                    
                    if safe_factors:
                        st.markdown("**Facteurs favorables:**")
                        for factor in safe_factors:
                            st.markdown(f"• {factor}")

# -------------------------------
# 5. TAB 4: PERFORMANCES
# -------------------------------
with tabs[3]:
    st.markdown('<div class="section-header">📈 Analyse des Performances</div>', unsafe_allow_html=True)
    
    if 'metrics' not in st.session_state:
        st.warning("⚠️ Entraînez d'abord le modèle")
    else:
        metrics = st.session_state['metrics']
        
        # Vue d'ensemble
        st.markdown("### 📊 Performances Globales")
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Accuracy", f"{metrics['accuracy']:.1%}")
        col2.metric("Precision", f"{metrics['precision']:.1%}")
        col3.metric("Recall", f"{metrics['recall']:.1%}")
        col4.metric("F1-Score", f"{metrics['f1']:.1%}")
        
        # Rapport de classification
        st.markdown("### 📋 Rapport Détaillé")
        y_test = st.session_state['y_test']
        y_pred = st.session_state['y_pred']
        
        report = classification_report(y_test, y_pred, output_dict=True)
        report_df = pd.DataFrame(report).transpose()
        
        st.dataframe(report_df.style.set_properties(**{
            'background-color': '#f8fafc',
            'border': '1px solid #e2e8f0'
        }), use_container_width=True)

# -------------------------------
# FOOTER
# -------------------------------
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="analysis-card">
    <p style="font-size: 1.1rem; font-weight: 600; color: #1e293b; text-align: center;">🚗 Système KNN - Prédiction d'Annulation Uber</p>
    <p style="color: #64748b; text-align: center;">Features utilisées: {', '.join(selected_features[:5])}...</p>
</div>
""", unsafe_allow_html=True)