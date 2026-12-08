import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.svm import SVC
from sklearn.cluster import KMeans
from sklearn.metrics import classification_report
import warnings
warnings.filterwarnings('ignore')

# Configuration de la page
st.set_page_config(
    page_title="🚗 AI Vehicle Recommendation System",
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
        padding: 1.5rem;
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
        letter-spacing: 1px;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    /* Prediction Card */
    .prediction-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 20px;
        padding: 2.5rem;
        text-align: center;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        animation: pulse 2s infinite;
        margin: 1rem 0;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.02); }
        100% { transform: scale(1); }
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
    
    /* Input Fields */
    .feature-input {
        background: #f8fafc;
        border-radius: 12px;
        padding: 1.5rem;
        border: 1px solid #e5e7eb;
        margin-bottom: 1rem;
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
    
    /* Sub Headers */
    .sub-header {
        font-size: 1.4rem;
        color: #374151;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    /* User Info Card */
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
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        border-radius: 8px 8px 0 0;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        color: #64748b;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #f8fafc;
        color: #3b82f6;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: transparent;
        color: #3b82f6;
        border-bottom: 3px solid #3b82f6;
    }
    
    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
        margin: 2rem 0;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: #64748b;
        padding: 2rem 0;
        font-size: 0.9rem;
        border-top: 1px solid #e5e7eb;
        margin-top: 3rem;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------
# Sidebar Personnalisée
# ----------------------
with st.sidebar:
    # Logo et header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem; padding: 1.5rem 0;">
        <div style="font-size: 2.5rem; color: #3b82f6; margin-bottom: 0.5rem;">🚗</div>
        <h2 style="color: #1e293b; margin-bottom: 0.2rem; font-size: 1.5rem;">AI Vehicle System</h2>
        <p style="color: #64748b; font-size: 0.85rem;">Smart Recommendations</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Carte utilisateur simplifiée
    st.markdown('<div class="user-info-card">', unsafe_allow_html=True)
    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown('<div class="user-avatar">👤</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="user-name">Analyste Véhicules</div>', unsafe_allow_html=True)
        st.markdown('<span class="status-indicator status-online"></span><span style="color: #10b981; font-size: 0.8rem;">Système actif</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Configuration du modèle
    st.markdown('<div class="section-header">⚙️ Configuration</div>', unsafe_allow_html=True)
    
    # Upload de fichier personnalisé
    uploaded_file = st.file_uploader("📁 Télécharger vos données", type=['xlsx', 'csv'])
    
    # Paramètres avancés
    n_clusters = st.slider("Nombre de clusters", 2, 5, 3)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Navigation
    st.markdown("### 📍 Navigation")
    
    menu_options = [
        ("🏠 Accueil", "Accueil.py"),
        ("📈 Statistiques", "Visualisation.py"),
        ("🧠 Modélisation", "modeling.py"),
        ("🤖 Assistant IA", "Ai_assistance.py"),
        ("⚙️ Paramètres", "settings.py")
    ]
    
    for option, page in menu_options:
        if st.button(f"{option}", use_container_width=True, key=f"nav_{page}"):
            st.switch_page(f"pages/{page}")
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Information sur le modèle
    st.markdown("### ℹ️ À propos")
    with st.expander("Détails techniques"):
        st.info("""
        **Technologies utilisées:**
        - KMeans pour le clustering des véhicules
        - SVM pour la prédiction
        - StandardScaler pour la normalisation
        - Streamlit pour l'interface
        - Plotly pour la visualisation
        """)

# ----------------------
# Contenu principal
# ----------------------
# Titre principal
st.markdown('<h1 class="main-header">🚗 AI Vehicle Recommendation System</h1>', unsafe_allow_html=True)

# Message de bienvenue
st.markdown("""
<div class="welcome-message">
    <strong>✨ Système intelligent de recommandation de véhicules</strong><br>
    Entrez les paramètres de votre course pour obtenir la recommandation optimale basée sur l'intelligence artificielle.
</div>
""", unsafe_allow_html=True)

# -------------------------------
# Chargement des données (LOGIQUE SVM ORIGINALE)
# -------------------------------
@st.cache_data
def load_data(uploaded_file=None):
    if uploaded_file is not None:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file, nrows=500)
        else:
            df = pd.read_excel(uploaded_file, nrows=500)
    else:
        # Charger le fichier par défaut
        try:
            df = pd.read_excel("Data/MyUber1_ndhifa TOOL TOOL.xlsx", nrows=500)
        except:
            # Créer des données de démonstration
            np.random.seed(42)
            n_samples = 200
            df = pd.DataFrame({
                'Vehicle Type': np.random.choice(['Sedan', 'SUV', 'Van', 'Truck', 'Compact'], n_samples),
                'Avg CTAT': np.random.uniform(5, 30, n_samples),
                'Avg VTAT': np.random.uniform(3, 15, n_samples),
                'Booking Value': np.random.uniform(10, 100, n_samples),
                'Ride Distance': np.random.uniform(1, 50, n_samples)
            })
    return df

if 'uploaded_file' in locals():
    df = load_data(uploaded_file)
else:
    df = load_data()

features = ['Avg CTAT', 'Avg VTAT', 'Booking Value', 'Ride Distance']

# -------------------------------
# Création des classes de véhicules (LOGIQUE SVM ORIGINALE)
# -------------------------------
group_stats = df.groupby('Vehicle Type')[features].mean().fillna(0)
scaler_grp = StandardScaler()
group_stats_scaled = scaler_grp.fit_transform(group_stats)

kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=20)
clusters = kmeans.fit_predict(group_stats_scaled)
group_stats['cluster'] = clusters

cluster_order = group_stats.groupby('cluster')['Booking Value'].mean().sort_values().index.tolist()
cluster_labels = ['Basic', 'Standard', 'Premium', 'Luxury', 'Ultra'][:n_clusters]
cluster_to_label = {cl: label for cl, label in zip(cluster_order, cluster_labels)}
auto_mapping = group_stats['cluster'].map(cluster_to_label).to_dict()
df['Vehicle_Class'] = df['Vehicle Type'].map(auto_mapping)
df['Vehicle_Class'].fillna(df['Vehicle_Class'].mode()[0], inplace=True)

# -------------------------------
# Meilleur véhicule par classe (LOGIQUE SVM ORIGINALE)
# -------------------------------
best_vehicle_per_class = df.groupby('Vehicle_Class').apply(
    lambda x: x.loc[x['Booking Value'].idxmax(), 'Vehicle Type']
).to_dict()

# -------------------------------
# Entraînement du modèle SVM (LOGIQUE SVM ORIGINALE)
# -------------------------------
X = df[features].values
y = df['Vehicle_Class'].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

le = LabelEncoder()
y_enc = le.fit_transform(y)

best_model = SVC(kernel='rbf', class_weight='balanced', random_state=42)
best_model.fit(X_scaled, y_enc)

# -------------------------------
# Section de visualisation
# -------------------------------
tab1, tab2, tab3, tab4 = st.tabs(["🎯 Prédiction", "📊 Statistiques", "🔍 Clusters", "ℹ️ Aide"])

with tab1:
    st.markdown('<h2 class="section-header">🔮 Prédiction du véhicule optimal</h2>', unsafe_allow_html=True)
    
    # Cartes de métriques rapides
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        avg_ctat = st.number_input("⏱️ CTAT (min)", 
                                  min_value=0.0, 
                                  max_value=60.0, 
                                  value=15.0, 
                                  step=0.5,
                                  help="Temps moyen d'arrivée du conducteur")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        money_input = st.number_input("💰 Booking ($)", 
                                     min_value=0.0, 
                                     max_value=500.0, 
                                     value=50.0, 
                                     step=5.0,
                                     help="Valeur totale de la réservation")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        distance_input = st.number_input("📏 Distance (km)", 
                                        min_value=0.0, 
                                        max_value=200.0, 
                                        value=10.0, 
                                        step=1.0,
                                        help="Distance totale du trajet")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        vtat_default = st.number_input("⚡ VTAT (min)", 
                                      min_value=0.0, 
                                      max_value=30.0, 
                                      value=5.0, 
                                      step=0.5,
                                      help="Temps moyen du véhicule")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Bouton de prédiction
    col_btn = st.columns([1, 2, 1])
    with col_btn[1]:
        if st.button("🚀 Prédire le meilleur véhicule", use_container_width=True, key="predict_main"):
            submit_button = True
        else:
            submit_button = False
    
    # Prédiction et affichage des résultats
    if submit_button:
        X_new = np.array([[avg_ctat, vtat_default, money_input, distance_input]])
        X_new_scaled = scaler.transform(X_new)
        y_pred_encoded = best_model.predict(X_new_scaled)
        y_pred_class = le.inverse_transform(y_pred_encoded)[0]
        best_vehicle = best_vehicle_per_class[y_pred_class]
        
        # Carte de résultat
        st.markdown(f"""
        <div class="prediction-card">
            <h2 style="color:white;">🎯 RECOMMANDATION OPTIMALE</h2>
            <h1 style="font-size: 3rem; margin: 20px 0;">🚘 {best_vehicle}</h1>
            <h3>Classe: <b>{y_pred_class}</b></h3>
            <hr style="border-color: white; margin: 20px 0;">
            <div style="display: flex; justify-content: space-around; margin-top: 20px;">
                <div>
                    <h4>📊 Détails</h4>
                    <p>CTAT: {avg_ctat} min</p>
                    <p>Distance: {distance_input} km</p>
                </div>
                <div>
                    <h4>💰 Valeur</h4>
                    <p>Booking: ${money_input}</p>
                    <p>VTAT: {vtat_default} min</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Explication
        with st.expander("📖 Pourquoi cette recommandation ?", expanded=True):
            col_exp1, col_exp2 = st.columns(2)
            with col_exp1:
                st.info(f"""
                **Analyse de la classe {y_pred_class}:**
                - Adaptée aux trajets de {distance_input} km
                - Optimisée pour un budget de ${money_input}
                - Temps d'attente: {avg_ctat} minutes
                """)
            with col_exp2:
                st.success(f"""
                **Avantages de {best_vehicle}:**
                - Meilleur rapport qualité-prix
                - Performance optimale pour cette distance
                - Confort adapté au trajet
                """)
        
        # Téléchargement
        results_df = pd.DataFrame({
            'Paramètre': ['Avg CTAT', 'Avg VTAT', 'Booking Value', 'Ride Distance', 'Vehicle Class', 'Recommended Vehicle'],
            'Valeur': [avg_ctat, vtat_default, money_input, distance_input, y_pred_class, best_vehicle]
        })
        
        csv = results_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Télécharger les résultats",
            data=csv,
            file_name="vehicle_recommendation.csv",
            mime="text/csv",
            use_container_width=True
        )

with tab2:
    st.markdown('<h2 class="section-header">📈 Analyse des données</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribution des classes
        fig1 = px.pie(df, names='Vehicle_Class', title='Distribution des classes de véhicules',
                     color_discrete_sequence=px.colors.sequential.Blues)
        fig1.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig1, use_container_width=True)
        
        # Corrélation
        corr_matrix = df[features].corr()
        fig3 = px.imshow(corr_matrix, text_auto=True, 
                        title='Matrice de corrélation',
                        color_continuous_scale='RdBu_r')
        fig3.update_layout(paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig3, use_container_width=True)
    
    with col2:
        # Box plot
        fig2 = px.box(df, x='Vehicle_Class', y='Booking Value', 
                     title='Valeurs de réservation par classe',
                     color='Vehicle_Class',
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig2.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig2, use_container_width=True)
        
        # Scatter plot
        if len(features) >= 2:
            fig4 = px.scatter(df, x='Ride Distance', y='Booking Value',
                            color='Vehicle_Class',
                            title='Distance vs Valeur de réservation',
                            hover_data=['Vehicle Type'])
            fig4.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig4, use_container_width=True)

with tab3:
    st.markdown('<h2 class="section-header">🎯 Analyse des clusters</h2>', unsafe_allow_html=True)
    
    # Visualisation 3D
    if len(features) >= 3:
        fig = px.scatter_3d(group_stats.reset_index(), 
                          x=features[0], 
                          y=features[1], 
                          z=features[2],
                          color='cluster',
                          hover_name='Vehicle Type',
                          title='Clusters de véhicules (3D)',
                          size_max=10)
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', scene=dict(bgcolor='rgba(0,0,0,0)'))
        st.plotly_chart(fig, use_container_width=True)
    
    # Tableau des clusters
    st.dataframe(group_stats[['cluster'] + features].sort_values('cluster'), 
                use_container_width=True)

with tab4:
    st.markdown('<h2 class="section-header">ℹ️ Guide d\'utilisation</h2>', unsafe_allow_html=True)
    
    col_info1, col_info2 = st.columns(2)
    
    with col_info1:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("### 📋 Comment utiliser")
        st.write("""
        1. **Entrez les paramètres** dans l'onglet Prédiction
        2. **Cliquez sur Prédire** pour obtenir la recommandation
        3. **Explorez les statistiques** dans les autres onglets
        4. **Téléchargez vos données** dans la sidebar
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col_info2:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("### 📖 Paramètres")
        st.write("""
        - **Avg CTAT**: Temps moyen d'arrivée du conducteur
        - **Avg VTAT**: Temps moyen du véhicule
        - **Booking Value**: Valeur de la réservation
        - **Ride Distance**: Distance du trajet
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Classes de véhicules
    st.markdown("### 🎯 Classes de véhicules")
    classes_data = {
        'Basic': 'Économique - Optimisé pour les petits trajets',
        'Standard': 'Confortable - Équilibre prix/performance',
        'Premium': 'Premium - Confort et performances supérieures',
        'Luxury': 'Luxe - Expérience haut de gamme'
    }
    
    for i, (class_name, desc) in enumerate(classes_data.items()):
        if i < n_clusters:  # Afficher seulement les classes actives
            with st.expander(f"🚗 {class_name}"):
                st.write(f"**Description:** {desc}")
                st.write(f"**Véhicule typique:** {best_vehicle_per_class.get(class_name, 'N/A')}")

# -------------------------------
# Footer
# -------------------------------
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="footer">
    <p>🚗 <b>AI Vehicle Recommendation System</b> v2.0 • Propulsé par SVM & KMeans</p>
    <p style="font-size: 0.8rem; color: #94a3b8;">Système intelligent de recommandation de véhicules</p>
</div>
""", unsafe_allow_html=True)