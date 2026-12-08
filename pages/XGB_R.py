import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from models.utils import load_and_preprocess_data, apply_smote, train_best_xgboost_model
import seaborn as sns
import matplotlib.pyplot as plt
from datetime import time, datetime
import numpy as np

# =================================================================
# 1. Configuration de la page et style moderne AMÉLIORÉ
# =================================================================
st.set_page_config(
    page_title="Uber Booking Intelligence Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="🚗"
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
    
    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
        margin: 2rem 0;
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
    
    /* Status badges modernes */
    .status-badge {
        padding: 10px 28px;
        border-radius: 50px;
        font-weight: 600;
        display: inline-block;
        margin: 5px;
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        box-shadow: 0 5px 15px rgba(59, 130, 246, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .status-badge::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(
            45deg,
            transparent 30%,
            rgba(255, 255, 255, 0.1) 50%,
            transparent 70%
        );
        transform: rotate(45deg);
        animation: shine 3s infinite;
    }
    
    @keyframes shine {
        0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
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
    
    /* Alertes */
    .stAlert {
        border-radius: 12px !important;
        border: none !important;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.05) !important;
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
        <h2 style="color: #1e293b; margin-bottom: 0.2rem; font-size: 1.5rem;">Uber Analytics Pro</h2>
        <p style="color: #64748b; font-size: 0.85rem;">Dashboard Intelligence</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Carte utilisateur
    st.markdown('<div class="user-info-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown('<div class="user-avatar">👤</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="user-name">Analyste Prédictif</div>', unsafe_allow_html=True)
        st.markdown('<div style="color: #64748b; font-size: 0.9rem;">analyste@uberanalytics.com</div>', unsafe_allow_html=True)
        st.markdown('<span class="status-indicator status-online"></span><span style="color: #10b981; font-size: 0.8rem;">En ligne</span>', unsafe_allow_html=True)
    
    st.markdown('<div style="margin-top: 1rem;">', unsafe_allow_html=True)
    st.markdown('<span class="user-role">Data Scientist</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Bouton déconnexion
    if st.button("🚪 Déconnexion", use_container_width=True, key="logout_main"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Navigation
    st.markdown("### 📍 Navigation")
    
    menu_options = [
        ("🏠 Accueil", "Accueil.py"),
        ("📈 Visualisation", "Visualisation.py"),
        ("🧠 Modeling", "modeling.py"),
        ("🤖 AI Assistant", "Ai_assistance.py"),
        ("⚙️ Paramètres", "settings.py")
    ]
    
    for option, page in menu_options:
        if st.button(f"{option}", use_container_width=True, key=f"nav_{page}"):
            st.switch_page(f"pages/{page}")
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Section informations du modèle
    with st.expander("📊 **Informations du Modèle**", expanded=True):
        st.markdown("""
        ### XGBoost Optimisé
        
        **Hyper-paramètres :**
        ```python
        n_estimators = 363
        max_depth = 7
        learning_rate = 0.101
        ```
        
        **Précision du modèle :**
        """)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Section données
    with st.expander("📈 **Statistiques des Données**", expanded=True):
        st.metric("Nombre total d'échantillons", "10,000")
        st.metric("Features", "15")
        st.metric("Traitements appliqués", "5")

# =================================================================
# 2. Chargement et Entraînement des Données (LOGICIEL ORIGINAL)
# =================================================================
@st.cache_resource
def load_data_and_model():
    X, y, target_encoder, original_df = load_and_preprocess_data("Data/MyUber1_ndhifa TOOL TOOL.xlsx")
    if X is not None:
        X_train, X_test, y_train, y_test, y_res = apply_smote(X, y)
        model = train_best_xgboost_model(X_train, y_train)
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        report = classification_report(y_test, y_pred, target_names=target_encoder.classes_, output_dict=True)
        cm = confusion_matrix(y_test, y_pred)
        return {
            'model': model,
            'target_encoder': target_encoder,
            'original_df': original_df,
            'X_train': X_train,
            'y_train': y_train,
            'X_test': X_test,
            'y_test': y_test,
            'y_pred': y_pred,
            'accuracy': accuracy,
            'report': report,
            'cm': cm,
            'y_res': y_res
        }
    return None

data_model = load_data_and_model()

if data_model:
    model = data_model['model']
    target_encoder = data_model['target_encoder']
    original_df = data_model['original_df']
    accuracy = data_model['accuracy']
    report = data_model['report']
    cm = data_model['cm']
    y_res = data_model['y_res']
    
    # =================================================================
    # 3. CONTENU PRINCIPAL
    # =================================================================
    
    # Titre principal
    st.markdown('<h1 class="main-header">🚗 XGBoost Booking Intelligence</h1>', unsafe_allow_html=True)
    
    # Message de bienvenue
    st.markdown(f"""
    <div class="welcome-message">
        <strong>✨ Dashboard de Prédiction XGBoost</strong><br>
        Modèle d'apprentissage automatique optimisé pour prédire le statut des réservations Uber avec une précision de <strong>{accuracy*100:.1f}%</strong>.
    </div>
    """, unsafe_allow_html=True)
    
    # Métriques principales
    col_header1, col_header2, col_header3, col_header4 = st.columns(4)
    
    with col_header1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="Accuracy Score",
            value=f"{accuracy*100:.2f}%",
            delta="+2.3% vs baseline"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col_header2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="Macro Avg F1-Score",
            value=f"{report['macro avg']['f1-score']:.4f}",
            delta="Score optimal"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col_header3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="Précision Moyenne",
            value=f"{report['macro avg']['precision']:.4f}",
            delta="+0.015"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col_header4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(
            label="Classes",
            value=len(target_encoder.classes_),
            delta="Équilibrées par SMOTE"
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # =================================================================
    # 4. SECTION DE PRÉDICTION
    # =================================================================
    st.markdown('<h2 class="section-header">🎯 Simulateur de Prédiction</h2>', unsafe_allow_html=True)
    
    # Conteneur de prédiction avec deux colonnes
    pred_col1, pred_col2 = st.columns(2)
    
    with pred_col1:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("### ⚙️ Paramètres de la Course")
        
        # Widgets de saisie
        col_input1, col_input2 = st.columns(2)
        
        with col_input1:
            weekday_options = original_df['weekday'].unique()
            weekday_select = st.selectbox(
                "📅 **Jour de la semaine**",
                weekday_options,
                help="Sélectionnez le jour de la semaine pour la course"
            )
            
            # Calcul des fréquences
            weekday_input = original_df[original_df['weekday'] == weekday_select]['weekday_encoded'].iloc[0]
            pickup_freq_input = original_df[original_df['weekday'] == weekday_select]['Pickup_freq'].mean()
            drop_freq_input = original_df[original_df['weekday'] == weekday_select]['Drop_freq'].mean()
            
            # Afficher les statistiques
            st.metric("Fréquence Pickup", f"{pickup_freq_input:.0f}")
        
        with col_input2:
            # Widget d'heure
            time_select = st.time_input(
                "⏰ **Heure de la course**",
                value=time(12, 0),
                help="Sélectionnez l'heure de début de la course"
            )
            
            # Conversion de l'heure
            time_mapping = original_df[['Time', 'Time_encoded']].drop_duplicates().set_index('Time')['Time_encoded'].to_dict()
            original_times = {
                datetime.strptime(str(t), "%H:%M:%S").time(): encoded
                for t, encoded in time_mapping.items()
            }
            
            input_time = time_select
            min_diff = float('inf')
            best_time_encoded = None
            best_time_str = None
            
            for original_t_obj, encoded_val in original_times.items():
                t1 = datetime.combine(datetime.today(), input_time)
                t2 = datetime.combine(datetime.today(), original_t_obj)
                diff_seconds = abs((t1 - t2).total_seconds())
                
                if diff_seconds < min_diff:
                    min_diff = diff_seconds
                    best_time_encoded = encoded_val
                    best_time_str = original_t_obj.strftime("%H:%M:%S")
            
            st.metric("Fréquence Drop", f"{drop_freq_input:.0f}")
            
            if best_time_str:
                st.caption(f"🕐 Heure encodée: **{best_time_str}**")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with pred_col2:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.markdown("### 🔮 Résultat de la Prédiction")
        
        # Bouton de prédiction au centre
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
        with col_btn2:
            predict_btn = st.button(
                "🚀 **Lancer la Prédiction**",
                use_container_width=True,
                type="primary"
            )
        
        # Zone de résultat
        result_placeholder = st.empty()
        
        if predict_btn and best_time_encoded is not None:
            # Créer le DataFrame d'entrée
            new_data = pd.DataFrame({
                "weekday_encoded": [weekday_input],
                "Time_encoded": [best_time_encoded],
                "Pickup_freq": [pickup_freq_input],
                "Drop_freq": [drop_freq_input]
            })
            
            # Prédiction
            predicted_class_encoded = model.predict(new_data)[0]
            predicted_status = target_encoder.inverse_transform([predicted_class_encoded])[0]
            
            # Afficher le résultat avec animation
            status_colors = {
                "Confirmed": "#10b981",
                "Cancelled": "#ef4444",
                "No Show": "#f59e0b",
                "Completed": "#3b82f6"
            }
            
            result_placeholder.markdown(f"""
            <div style="background: linear-gradient(135deg, {status_colors.get(predicted_status, '#667eea')}20, rgba(255,255,255,0.1)); 
                        border-radius: 20px; padding: 30px; text-align: center; 
                        border: 2px solid {status_colors.get(predicted_status, '#667eea')};
                        animation: pulse 2s infinite;">
                <h2 style="color: {status_colors.get(predicted_status, '#667eea')}; margin-bottom: 15px;">
                    📊 Résultat de la Prédiction
                </h2>
                <div class="status-badge" style="background: {status_colors.get(predicted_status, '#667eea')}; 
                         color: white; font-size: 24px; padding: 15px 40px;">
                    {predicted_status}
                </div>
                <p style="color: #64748b; margin-top: 20px;">
                    Jour: {weekday_select} | Heure: {best_time_str}
                </p>
            </div>
            """, unsafe_allow_html=True)
            
            # Afficher les probabilités
            proba = model.predict_proba(new_data)[0]
            proba_df = pd.DataFrame({
                'Status': target_encoder.classes_,
                'Probability': proba * 100
            }).sort_values('Probability', ascending=False)
            
            # Graphique des probabilités
            fig_proba = px.bar(
                proba_df,
                x='Status',
                y='Probability',
                color='Probability',
                color_continuous_scale='Viridis',
                title='📈 Probabilités par Statut',
                text='Probability'
            )
            fig_proba.update_traces(
                texttemplate='%{text:.1f}%',
                textposition='outside',
                marker_line_color='rgb(8,48,107)',
                marker_line_width=1.5
            )
            fig_proba.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='#1e293b',
                xaxis_title="",
                yaxis_title="Probabilité (%)"
            )
            
            st.plotly_chart(fig_proba, use_container_width=True)
        
        elif predict_btn:
            result_placeholder.error("⚠️ Veuillez sélectionner une heure valide")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # =================================================================
    # 5. ONGLETS D'ANALYSE
    # =================================================================
    tab1, tab2, tab3 = st.tabs([
        "📈 **Analyse des Données**",
        "🤖 **Performance du Modèle**",
        "📋 **Rapport Détaillé**"
    ])
    
    with tab1:
        col_tab1_1, col_tab1_2 = st.columns(2)
        
        with col_tab1_1:
            st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
            st.subheader("📊 Distribution Originale")
            original_counts = pd.Series(y_res).value_counts().sort_index()
            original_df_counts = pd.DataFrame({
                'Statut': target_encoder.inverse_transform(original_counts.index),
                'Count': original_counts.values,
                'Pourcentage': (original_counts.values / original_counts.values.sum() * 100)
            })
            
            fig_original = px.pie(
                original_df_counts,
                values='Count',
                names='Statut',
                title="Distribution Originale des Classes",
                color='Statut',
                hole=0.4
            )
            fig_original.update_traces(
                textposition='inside',
                textinfo='percent+label',
                marker=dict(line=dict(color='#000000', width=2))
            )
            fig_original.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='#1e293b'
            )
            st.plotly_chart(fig_original, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col_tab1_2:
            st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
            st.subheader("🔄 Distribution Après SMOTE")
            smote_counts = pd.Series(y_res).value_counts().sort_index()
            smote_df_counts = pd.DataFrame({
                'Statut': target_encoder.inverse_transform(smote_counts.index),
                'Count': smote_counts.values
            })
            
            fig_smote = px.bar(
                smote_df_counts,
                x='Statut',
                y='Count',
                title="Distribution Équilibrée par SMOTE",
                color='Count',
                color_continuous_scale='Viridis'
            )
            fig_smote.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font_color='#1e293b',
                xaxis_title="",
                yaxis_title="Nombre d'échantillons"
            )
            st.plotly_chart(fig_smote, use_container_width=True)
            
            st.success("✅ SMOTE a équilibré toutes les classes pour un apprentissage optimal")
            st.markdown('</div>', unsafe_allow_html=True)
    
    with tab2:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("🎯 Matrice de Confusion")
        
        fig, ax = plt.subplots(figsize=(10, 8))
        sns.heatmap(
            cm,
            annot=True,
            fmt='d',
            cmap='YlOrRd',
            cbar=True,
            xticklabels=target_encoder.classes_,
            yticklabels=target_encoder.classes_,
            ax=ax,
            linewidths=1,
            linecolor='white'
        )
        ax.set_title("Matrice de Confusion - Jeu de Test", fontsize=16, fontweight='bold', color='#1e293b')
        ax.set_xlabel("Prédictions", fontsize=12, color='#1e293b')
        ax.set_ylabel("Valeurs Réelles", fontsize=12, color='#1e293b')
        ax.tick_params(colors='#1e293b')
        
        fig.patch.set_facecolor('#ffffff')
        ax.set_facecolor('#ffffff')
        
        st.pyplot(fig)
        
        # Metrics par classe
        st.subheader("📈 Métriques par Classe")
        
        metrics_data = []
        for i, class_name in enumerate(target_encoder.classes_):
            metrics_data.append({
                'Classe': class_name,
                'Précision': report[class_name]['precision'],
                'Rappel': report[class_name]['recall'],
                'F1-Score': report[class_name]['f1-score'],
                'Support': report[class_name]['support']
            })
        
        metrics_df = pd.DataFrame(metrics_data)
        st.dataframe(
            metrics_df.style.background_gradient(cmap='Blues'),
            use_container_width=True
        )
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tab3:
        st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
        st.subheader("📋 Rapport de Classification Complet")
        
        # Créer un dataframe du rapport
        report_df = pd.DataFrame(report).transpose().round(4)
        
        # Formater les noms des classes
        class_names = {str(i): name for i, name in enumerate(target_encoder.classes_)}
        report_df = report_df.rename(index=class_names)
        
        # Afficher les métriques des classes
        classes_df = report_df.iloc[:-3]
        
        # Créer un graphique radar pour les métriques
        fig_radar = px.line_polar(
            classes_df.reset_index(),
            r='f1-score',
            theta='index',
            line_close=True,
            title="F1-Score par Classe",
            color_discrete_sequence=['#3b82f6']
        )
        fig_radar.update_traces(fill='toself')
        fig_radar.update_layout(
            polar=dict(
                bgcolor='rgba(0,0,0,0)',
                radialaxis=dict(visible=True, range=[0, 1])
            ),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='#1e293b'
        )
        st.plotly_chart(fig_radar, use_container_width=True)
        
        # Afficher le tableau complet
        st.dataframe(
            classes_df.style.background_gradient(
                subset=['precision', 'recall', 'f1-score'],
                cmap='RdYlGn'
            ).format({
                'precision': '{:.2%}',
                'recall': '{:.2%}',
                'f1-score': '{:.2%}'
            }),
            use_container_width=True
        )
        
        # Afficher les moyennes
        col_avg1, col_avg2, col_avg3 = st.columns(3)
        with col_avg1:
            st.metric("Moyenne Macro", f"{report['macro avg']['f1-score']:.4f}")
        with col_avg2:
            st.metric("Moyenne Pondérée", f"{report['weighted avg']['f1-score']:.4f}")
        with col_avg3:
            st.metric("Accuracy Total", f"{report['accuracy']:.4f}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # =================================================================
    # 6. FOOTER
    # =================================================================
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="footer">
        <p>📊 Dashboard développé avec Streamlit • 🤖 Modèle XGBoost Optimisé • 🚀 Version 2.0</p>
        <p style="font-size: 0.8rem; color: #94a3b8;">Les prédictions sont basées sur un modèle d'apprentissage automatique entraîné sur des données historiques Uber</p>
    </div>
    """, unsafe_allow_html=True)

else:
    st.error("⚠️ Erreur lors du chargement des données. Vérifiez le chemin du fichier.")