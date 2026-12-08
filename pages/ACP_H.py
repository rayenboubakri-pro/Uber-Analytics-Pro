import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# --- CONFIGURATION ---
st.set_page_config(layout="wide", page_title="ACP et Classification des Données Uber")

# --- CSS MODERNE - THÈME BLANC ---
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
    
    /* Plotly chart containers */
    .js-plotly-plot {
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        padding: 1rem;
        background: white;
    }
    
    /* Dataframe styling */
    .dataframe {
        border-radius: 12px;
        border: 1px solid #e5e7eb;
    }
</style>
""", unsafe_allow_html=True)

# Vérifier login
if not st.session_state.get("logged_in", False):
    st.warning("🔒 Veuillez vous connecter pour accéder au dashboard")
    st.stop()

# ----------------------
# Récupérer les infos utilisateur (simulation si user_database non disponible)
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
        <div style="font-size: 2.5rem; color: #3b82f6; margin-bottom: 0.5rem;">📊</div>
        <h2 style="color: #1e293b; margin-bottom: 0.2rem; font-size: 1.5rem;">ACP & Clustering</h2>
        <p style="color: #64748b; font-size: 0.85rem;">Analyse Dimensionnelle</p>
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
        ("🧠 Modeling", "modeling.py"),
        ("🤖 AI Assistant", "Ai_assistance.py"),
        ("⚙️ Paramètres", "settings.py")
    ]
    
    for option, page in menu_options:
        if st.button(f"{option}", use_container_width=True, key=f"nav_{page}"):
            st.switch_page(f"pages/{page}")
    
    st.markdown("---")
    
    # Métriques rapides dans la sidebar
    st.markdown("### 📊 Métriques")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.markdown('<div class="metric-value">6</div>', unsafe_allow_html=True)
        st.markdown('<div class="metric-label">Features</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.markdown('<div class="metric-value">3</div>', unsafe_allow_html=True)
        st.markdown('<div class="metric-label">Clusters</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# --- DONNÉES ET CONFIGURATION ---
DATA_PATH = "Data/MyUber1_ndhifa TOOL TOOL.xlsx"
FEATURES = [
    'Avg VTAT', 
    'Avg CTAT', 
    'Booking Value', 
    'Ride Distance', 
    'Driver Ratings', 
    'Customer Rating'
]
N_COMPONENTS = 3 
N_CLUSTERS = 3

# --- FONCTIONS (inchangées) ---
@st.cache_data
def load_and_preprocess_data(data_path, features):
    """Charge les données, sélectionne les caractéristiques et les standardise."""
    try:
        df = pd.read_excel(data_path)
    except FileNotFoundError:
        st.error(f"Erreur : Le fichier de données est introuvable à l'emplacement '{data_path}'.")
        st.info("Veuillez vous assurer que le fichier 'MyUber1_ndhifa TOOL TOOL.xlsx' est dans un dossier 'Data/' au même niveau que 'app.py'.")
        st.stop()
    except Exception as e:
        st.error(f"Erreur lors du chargement du fichier Excel : {e}")
        st.stop()

    if not all(feature in df.columns for feature in features):
        missing_cols = [f for f in features if f not in df.columns]
        st.error(f"Erreur : Les colonnes suivantes sont manquantes dans le fichier Excel : {missing_cols}")
        st.stop()
    
    df_pca = df[features].copy()
    df_pca.dropna(subset=features, inplace=True)
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df_pca)
    
    df_pca.reset_index(drop=True, inplace=True)
    
    return df_pca, X_scaled, scaler

@st.cache_data
def perform_pca_and_kmeans(X_scaled, features):
    """Effectue l'ACP et la classification K-Means."""
    
    pca_full = PCA(n_components=len(features))
    pca_full.fit(X_scaled)
    
    pca = PCA(n_components=N_COMPONENTS)
    X_pca = pca.fit_transform(X_scaled)
    
    pc_cols = [f'PC{i+1}' for i in range(N_COMPONENTS)]
    df_pca_results = pd.DataFrame(data=X_pca, columns=pc_cols)
    
    kmeans = KMeans(n_clusters=N_CLUSTERS, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X_pca)
    df_pca_results['Cluster'] = clusters
    
    loadings = pd.DataFrame(
        pca.components_.T, 
        columns=[f'PC{i+1}' for i in range(len(pca.components_))], 
        index=features
    )
    
    return pca_full, pca, df_pca_results, loadings, clusters

def display_pca_metrics(pca_full):
    """Affiche les résultats de l'ACP (valeurs propres et variance) et le Scree Plot."""
    st.markdown('<div class="section-header">📊 1. Réduction de la Dimension (ACP)</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    eigenvalues = pca_full.explained_variance_
    explained_variance = pca_full.explained_variance_ratio_
    cumulative_variance = np.cumsum(explained_variance)
    
    df_metrics = pd.DataFrame({
        'Composante': [f'PC{i+1}' for i in range(len(eigenvalues))],
        'Valeur Propre (λ)': eigenvalues,
        'Variance Expliquée (%)': explained_variance * 100,
        'Variance Cumulée (%)': cumulative_variance * 100
    })

    with col1:
        st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
        st.subheader("📈 Métriques de l'ACP")
        st.dataframe(df_metrics.style.format({
            'Valeur Propre (λ)': '{:.4f}',
            'Variance Expliquée (%)': '{:.2f}%',
            'Variance Cumulée (%)': '{:.2f}%'
        }).set_properties(**{
            'background-color': '#f8fafc',
            'border': '1px solid #e2e8f0'
        }), use_container_width=True, hide_index=True)
        
        st.info(f"**Choix des composantes :** **{N_COMPONENTS} premières composantes** retenues ($\lambda \\ge 1$ - Critère de Kaiser), capturant **{cumulative_variance[N_COMPONENTS-1]*100:.2f}%** de la variance totale.")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
        st.subheader("📉 Graphique des Éboulis (Scree Plot)")
        fig_scree = go.Figure()
        fig_scree.add_trace(go.Bar(
            x=df_metrics['Composante'],
            y=df_metrics['Valeur Propre (λ)'],
            name='Valeur Propre',
            marker_color=['#2563EB' if i < N_COMPONENTS else '#94A3B8' for i in range(len(eigenvalues))]
        ))
        fig_scree.add_hline(y=1, line_dash="dot", annotation_text="Critère de Kaiser ($\lambda=1$)", 
                          annotation_position="bottom right", line_color="#EF4444")
        fig_scree.update_layout(
            title="Éboulis des Valeurs Propres",
            xaxis_title="Composante Principale",
            yaxis_title="Valeur Propre (λ)",
            height=450,
            plot_bgcolor='white',
            paper_bgcolor='white',
            font=dict(color='#1E293B'),
            margin=dict(t=50, l=50, r=50, b=50)
        )
        st.plotly_chart(fig_scree, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

def display_factor_map(df_pca_results, loadings, pca_full):
    """Affiche la Carte Factorielle (Biplot) des individus et des variables."""
    
    st.markdown('<div class="section-header">🎯 Carte Factorielle (PC1 vs PC2) & Cercle de Corrélation</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
    
    fig_ind = px.scatter(
        df_pca_results,
        x='PC1',
        y='PC2',
        color=df_pca_results['Cluster'].astype(str),
        title=f'Projection des Individus sur PC1 et PC2',
        hover_data={'PC1': ':.2f', 'PC2': ':.2f', 'Cluster': True},
        opacity=0.7,
        color_discrete_sequence=['#2563EB', '#10B981', '#F59E0B']
    )
    
    for i, feature in enumerate(loadings.index):
        x_coord = loadings.loc[feature, 'PC1'] 
        y_coord = loadings.loc[feature, 'PC2'] 
        
        fig_ind.add_trace(go.Scatter(
            x=[0, x_coord], 
            y=[0, y_coord], 
            mode='lines+markers',
            name=feature,
            marker=dict(size=8, color='#EF4444'),
            line=dict(width=2, color='#EF4444', dash='dash'),
            hoverinfo='text',
            text=[None, feature]
        ))
        
        fig_ind.add_annotation(
            x=x_coord * 1.05, 
            y=y_coord * 1.05, 
            text=feature, 
            showarrow=False, 
            font=dict(color='#EF4444', size=10)
        )
        
    fig_ind.update_layout(
        xaxis_title=f"PC1 ({pca_full.explained_variance_ratio_[0]*100:.2f}%)",
        yaxis_title=f"PC2 ({pca_full.explained_variance_ratio_[1]*100:.2f}%)",
        height=600,
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(color='#1E293B'),
        showlegend=True,
        legend_title="Cluster",
        margin=dict(t=50, l=50, r=50, b=50)
    )
    st.plotly_chart(fig_ind, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

def display_cluster_3d(df_pca_results, pca_full):
    """Affiche la projection des clusters en 3D (PC1, PC2, PC3)."""
    st.markdown('<div class="section-header">🌐 Visualisation 3D des Clusters (PC1, PC2, PC3)</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
    
    fig_3d = px.scatter_3d(
        df_pca_results, 
        x='PC1', 
        y='PC2', 
        z='PC3', 
        color=df_pca_results['Cluster'].astype(str),
        title=f"Projection des Individus K-Means (K={N_CLUSTERS}) sur les 3 Composantes Principales",
        color_discrete_sequence=['#2563EB', '#10B981', '#F59E0B'],
        opacity=0.7,
        height=650
    )
    
    fig_3d.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(color='#1E293B'),
        scene=dict(
            xaxis_title=f"PC1 ({pca_full.explained_variance_ratio_[0]*100:.2f}%)",
            yaxis_title=f"PC2 ({pca_full.explained_variance_ratio_[1]*100:.2f}%)",
            zaxis_title=f"PC3 ({pca_full.explained_variance_ratio_[2]*100:.2f}%)",
            bgcolor='white',
            xaxis=dict(gridcolor='#E2E8F0'),
            yaxis=dict(gridcolor='#E2E8F0'),
            zaxis=dict(gridcolor='#E2E8F0')
        ),
        margin=dict(t=50, l=0, r=0, b=50)
    )
    st.plotly_chart(fig_3d, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

def display_cluster_summary(df_original, clusters, features):
    """Affiche le résumé statistique de chaque cluster."""
    st.markdown('<div class="section-header">🎯 2. Préparation du Terrain pour une Meilleure Classification</div>', unsafe_allow_html=True)
    
    df_clustered = df_original.copy()
    df_clustered['Cluster'] = clusters
    
    st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
    st.subheader(f"📋 Statistiques Descriptives par Cluster (K={N_CLUSTERS})")
    
    cluster_summary = df_clustered.groupby('Cluster')[features].agg(['mean', 'min', 'max'])
    
    st.dataframe(cluster_summary.style.format('{:,.2f}').set_properties(**{
        'background-color': '#F8FAFC',
        'border': '1px solid #E2E8F0'
    }), use_container_width=True)
    
    st.markdown("""
    #### 📌 Interprétation :
    Ces statistiques définissent le profil de chaque segment. Par exemple :
    * **Cluster 0 :** Hautes 'Booking Value' et 'Ride Distance', mais faible 'Customer Rating'.
    * **Cluster 1 :** Faibles 'VTAT' et 'CTAT' (courses rapides et efficaces).
    * **Cluster 2 :** Ratings élevés mais distances courtes.
    
    Ces labels de cluster (K-Means) sont la **préparation du terrain** pour une classification supervisée ou pour des stratégies de ciblage spécifiques.
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# --- LANCEMENT DE L'APPLICATION ---
st.markdown('<div class="main-header">📊 Analyse des Données Uber - ACP & K-Means</div>', unsafe_allow_html=True)

st.markdown("""
<div class="analysis-card">
    <h4 style="color: #1E293B; margin-top: 0;">📖 Aperçu de l'Analyse</h4>
    <p style="color: #475569; line-height: 1.6;">
    Cette application effectue une <strong>Analyse en Composantes Principales (ACP)</strong> et une <strong>classification K-Means</strong> 
    sur les données Uber pour identifier des segments de clients et optimiser les opérations. 
    L'analyse réduit la dimensionnalité des données et regroupe les courses en clusters distincts.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# --- EXÉCUTION DE L'ANALYSE ---
with st.spinner('📂 Chargement et prétraitement des données...'):
    df_original, X_scaled, scaler = load_and_preprocess_data(DATA_PATH, FEATURES)

with st.spinner('⚙️ Exécution de l\'ACP et du clustering K-Means...'):
    pca_full, pca, df_pca_results, loadings, clusters = perform_pca_and_kmeans(X_scaled, FEATURES)

# --- AFFICHAGE DU CONTENU ---
display_pca_metrics(pca_full)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
display_factor_map(df_pca_results, loadings, pca_full)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
display_cluster_3d(df_pca_results, pca_full)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
display_cluster_summary(df_original, clusters, FEATURES)

# Footer
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; color: #64748B; padding: 1.5rem 0; font-size: 0.9rem;">
    <p>🔬 <strong>Analyse Data Science</strong> - ACP & Clustering K-Means</p>
    <p style="font-size: 0.8rem;">Interface moderne avec Streamlit • Visualisations interactives avec Plotly</p>
</div>
""", unsafe_allow_html=True)