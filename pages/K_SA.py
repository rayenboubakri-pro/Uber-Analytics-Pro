import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import QuantileTransformer
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import io

# Configuration de la page
st.set_page_config(page_title="Analyse Uber - Clustering Temporel", layout="wide")

# Titre de l'application
st.title("📊 Analyse des Réservations Uber - Clustering des Périodes Temporelles")

# Initialisation de l'état de session
if 'df' not in st.session_state:
    st.session_state.df = None
if 'time_slots' not in st.session_state:
    st.session_state.time_slots = None
if 'clustered' not in st.session_state:
    st.session_state.clustered = False

# 1. CHARGEMENT DES DONNÉES
st.header("1. Chargement des données")
uploaded_file = st.file_uploader("Téléchargez votre fichier Excel", type=["xlsx"])

if uploaded_file is not None:
    try:
        # Charger les données
        df = pd.read_excel(uploaded_file)
        st.session_state.df = df
        
        # Afficher un aperçu
        st.subheader("Aperçu des données")
        st.write(f"Dimensions du dataset : {df.shape[0]} lignes × {df.shape[1]} colonnes")
        st.dataframe(df.head())
        
        # Afficher les informations sur les colonnes
        with st.expander("Informations sur les colonnes"):
            buffer = io.StringIO()
            df.info(buf=buffer)
            st.text(buffer.getvalue())
        
        st.success("✅ Données chargées avec succès!")
        
    except Exception as e:
        st.error(f"Erreur lors du chargement du fichier : {e}")
else:
    st.info("📁 Veuillez télécharger un fichier Excel pour commencer l'analyse")

# 2. PRÉPARATION DES DONNÉES
if st.session_state.df is not None:
    st.header("2. Préparation des données")
    
    df = st.session_state.df
    
    # Conversion des dates/heures
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Time'] = pd.to_datetime(df['Time'], errors='coerce')
    
    # Extraction des features temporelles
    df['hour'] = df['Time'].dt.hour
    df['weekday'] = df['Date'].dt.weekday
    df['is_weekend'] = (df['weekday'] >= 5).astype(int)
    
    # Afficher les nouvelles colonnes
    st.subheader("Features temporelles extraites")
    st.dataframe(df[['Date', 'Time', 'hour', 'weekday', 'is_weekend']].head())
    
    # Vérification des colonnes nécessaires
    required_columns = ['Cancelled Rides by Customer', 'Cancelled Rides by Driver', 'Payment Method']
    missing_columns = [col for col in required_columns if col not in df.columns]
    
    if missing_columns:
        st.warning(f"⚠️ Colonnes manquantes : {missing_columns}")
        st.info("Ces colonnes sont nécessaires pour le calcul des métriques. L'analyse continuera avec les colonnes disponibles.")
    
    # 3. AGRÉGATION PAR CRÉNEAUX HORAIRES
    st.header("3. Agrégation par créneaux horaires")
    
    # Préparation des fonctions d'agrégation
    def completion_rate(x):
        return (x == 'Completed').mean()
    
    def cash_payment_rate(x):
        return (x == 'Cash').mean()
    
    # Agrégation
    try:
        time_slots = df.groupby(['is_weekend', 'hour']).agg({
            'Booking ID': 'count',
            'Booking Value': 'mean',
            'Ride Distance': 'mean',
            'Booking Status': completion_rate,
            'Cancelled Rides by Customer': 'mean',
            'Cancelled Rides by Driver': 'mean',
            'Payment Method': cash_payment_rate
        }).reset_index()
        
        # Renommage des colonnes
        time_slots.columns = [
            'is_weekend', 'hour',
            'nb_trajets', 'revenue_mean', 'distance_mean',
            'taux_completion',
            'taux_ann_client', 'taux_ann_driver',
            'ratio_cash'
        ]
        
        st.session_state.time_slots = time_slots
        
        # Afficher les résultats agrégés
        st.subheader("Métriques par créneau horaire")
        st.dataframe(time_slots)
        
        # Statistiques descriptives
        with st.expander("Statistiques descriptives"):
            st.dataframe(time_slots.describe())
        
        st.success("✅ Agrégation terminée!")
        
    except Exception as e:
        st.error(f"Erreur lors de l'agrégation : {e}")

# 4. NORMALISATION ET PCA
if st.session_state.time_slots is not None:
    st.header("4. Analyse en Composantes Principales (ACP)")
    
    time_slots = st.session_state.time_slots
    
    # Sélection des features
    features = ['nb_trajets', 'revenue_mean', 'distance_mean',
                'taux_completion', 'taux_ann_client',
                'taux_ann_driver', 'ratio_cash']
    
    X = time_slots[features].copy()
    
    # Normalisation
    qt = QuantileTransformer(
        n_quantiles=len(time_slots),
        output_distribution='uniform',
        random_state=42
    )
    X_norm = qt.fit_transform(X)
    
    # PCA
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_norm)
    
    # Ajout des composantes principales au dataframe
    time_slots['PC1'] = X_pca[:, 0]
    time_slots['PC2'] = X_pca[:, 1]
    
    # Variance expliquée
    variance_explained = pca.explained_variance_ratio_.sum()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Variance expliquée par les 2 composantes", 
                 f"{variance_explained:.2%}")
    
    with col2:
        st.metric("Variance PC1", 
                 f"{pca.explained_variance_ratio_[0]:.2%}")
        st.metric("Variance PC2", 
                 f"{pca.explained_variance_ratio_[1]:.2%}")
    
    # 5. CLUSTERING K-MEANS
    st.header("5. Clustering K-Means")
    
    # Détermination du nombre optimal de clusters
    scores = {}
    for k in range(2, 7):
        km = KMeans(n_clusters=k, random_state=42)
        labels = km.fit_predict(X_pca)
        sil = silhouette_score(X_pca, labels)
        scores[k] = sil
    
    # Trouver le meilleur K
    best_k = max(scores, key=scores.get)
    
    # Afficher les scores de silhouette
    st.subheader("Scores de silhouette pour différents K")
    score_df = pd.DataFrame(list(scores.items()), columns=['K', 'Score Silhouette'])
    st.dataframe(score_df)
    
    # Visualisation des scores
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(list(scores.keys()), list(scores.values()), marker='o', linewidth=2, markersize=8)
    ax.set_xlabel('Nombre de clusters (K)')
    ax.set_ylabel('Score de silhouette')
    ax.set_title('Score de silhouette vs Nombre de clusters')
    ax.grid(True, alpha=0.3)
    ax.axvline(x=best_k, color='r', linestyle='--', alpha=0.5, label=f'Meilleur K = {best_k}')
    ax.legend()
    st.pyplot(fig)
    
    # Appliquer le clustering avec le meilleur K
    kmeans = KMeans(n_clusters=best_k, random_state=42)
    time_slots['cluster'] = kmeans.fit_predict(X_pca)
    
    # Noms des clusters
    if best_k == 3:
        cluster_names = {
            0: "Pointe semaine",
            1: "Heures creuses",
            2: "Loisirs week-end"
        }
    else:
        cluster_names = {i: f"Cluster {i}" for i in range(best_k)}
    
    time_slots['cluster_name'] = time_slots['cluster'].map(cluster_names)
    time_slots['day_type'] = time_slots['is_weekend'].map({0: "Weekday", 1: "Weekend"})
    
    st.session_state.time_slots = time_slots
    st.session_state.clustered = True
    
    st.success(f"✅ Clustering terminé avec {best_k} clusters!")
    
    # 6. VISUALISATIONS
    st.header("6. Visualisations")
    
    # Palette de couleurs
    palette = sns.color_palette("viridis", n_colors=best_k)
    
    # A. Scatter plot ACP
    st.subheader("Visualisation ACP avec Clustering")
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Scatter plot avec style selon le type de jour
    markers = {"Weekday": "o", "Weekend": "s"}
    
    for cluster_name in time_slots['cluster_name'].unique():
        for day_type in time_slots['day_type'].unique():
            subset = time_slots[(time_slots['cluster_name'] == cluster_name) & 
                              (time_slots['day_type'] == day_type)]
            
            if not subset.empty:
                ax.scatter(
                    subset['PC1'], subset['PC2'],
                    label=f"{cluster_name} ({day_type})",
                    marker=markers[day_type],
                    s=100,
                    edgecolor="black",
                    alpha=0.8
                )
    
    # Centres des clusters
    centers = kmeans.cluster_centers_
    ax.scatter(centers[:, 0], centers[:, 1], c='red', s=200, alpha=0.5, marker='X', label='Centres')
    
    ax.set_xlabel("PC1 (Activité / Revenu)")
    ax.set_ylabel("PC2 (Qualité / Annulation)")
    ax.set_title("ACP + K-means des périodes horaires")
    ax.legend(title="Cluster / Type de jour", bbox_to_anchor=(1.05, 1), loc='upper left')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # B. Distribution des clusters
    st.subheader("Distribution des clusters")
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Distribution par cluster
    cluster_counts = time_slots['cluster_name'].value_counts()
    colors = palette[:len(cluster_counts)]
    ax1.bar(cluster_counts.index, cluster_counts.values, color=colors)
    ax1.set_xlabel('Clusters')
    ax1.set_ylabel('Nombre de créneaux horaires')
    ax1.set_title('Distribution des créneaux par cluster')
    ax1.tick_params(axis='x', rotation=45)
    
    # Distribution par type de jour
    day_counts = time_slots['day_type'].value_counts()
    ax2.pie(day_counts.values, labels=day_counts.index, autopct='%1.1f%%',
            colors=['skyblue', 'lightcoral'], startangle=90)
    ax2.set_title('Distribution Weekday vs Weekend')
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # C. Caractéristiques des clusters
    st.subheader("Caractéristiques moyennes par cluster")
    
    cluster_stats = time_slots.groupby('cluster_name')[features].mean()
    st.dataframe(cluster_stats.style.background_gradient(cmap='Blues'))
    
    # Visualisation des métriques par cluster
    fig, axes = plt.subplots(2, 4, figsize=(16, 8))
    axes = axes.flatten()
    
    for idx, feature in enumerate(features):
        if idx < len(axes):
            time_slots.boxplot(column=feature, by='cluster_name', ax=axes[idx])
            axes[idx].set_title(feature)
            axes[idx].set_xlabel('')
            axes[idx].tick_params(axis='x', rotation=45)
    
    # Supprimer les axes inutilisés
    for idx in range(len(features), len(axes)):
        axes[idx].set_visible(False)
    
    plt.suptitle('Distribution des métriques par cluster')
    plt.tight_layout()
    st.pyplot(fig)
    
    # 7. ANALYSE PAR HEURE
    st.header("7. Analyse détaillée par heure")
    
    # Sélectionner un cluster à analyser
    selected_cluster = st.selectbox(
        "Sélectionnez un cluster à analyser",
        options=time_slots['cluster_name'].unique()
    )
    
    cluster_data = time_slots[time_slots['cluster_name'] == selected_cluster]
    
    # Métriques par heure
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Nombre de trajets
    axes[0, 0].plot(cluster_data['hour'], cluster_data['nb_trajets'], marker='o')
    axes[0, 0].set_xlabel('Heure')
    axes[0, 0].set_ylabel('Nombre de trajets')
    axes[0, 0].set_title('Volume de trajets par heure')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Revenu moyen
    axes[0, 1].plot(cluster_data['hour'], cluster_data['revenue_mean'], marker='o', color='green')
    axes[0, 1].set_xlabel('Heure')
    axes[0, 1].set_ylabel('Revenu moyen')
    axes[0, 1].set_title('Revenu moyen par heure')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Taux de complétion
    axes[1, 0].plot(cluster_data['hour'], cluster_data['taux_completion'], marker='o', color='orange')
    axes[1, 0].set_xlabel('Heure')
    axes[1, 0].set_ylabel('Taux de complétion')
    axes[1, 0].set_title('Taux de complétion par heure')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Taux d'annulation
    axes[1, 1].bar(cluster_data['hour'], cluster_data['taux_ann_client'], alpha=0.7, label='Client')
    axes[1, 1].bar(cluster_data['hour'], cluster_data['taux_ann_driver'], alpha=0.7, label='Chauffeur')
    axes[1, 1].set_xlabel('Heure')
    axes[1, 1].set_ylabel('Taux d\'annulation')
    axes[1, 1].set_title('Taux d\'annulation par heure')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.suptitle(f'Analyse du cluster: {selected_cluster}', fontsize=16)
    plt.tight_layout()
    st.pyplot(fig)
    
    # 8. TÉLÉCHARGEMENT DES RÉSULTATS
    st.header("8. Téléchargement des résultats")
    
    # Créer un fichier Excel avec les résultats
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        time_slots.to_excel(writer, sheet_name='Clusters', index=False)
        cluster_stats.to_excel(writer, sheet_name='Statistiques_Cluster')
    
    output.seek(0)
    
    st.download_button(
        label="📥 Télécharger les résultats (Excel)",
        data=output,
        file_name="resultats_clustering_uber.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    
    # 9. RECOMMANDATIONS
    st.header("9. Recommandations basées sur l'analyse")
    
    # Générer des recommandations basées sur les clusters
    for cluster_name in time_slots['cluster_name'].unique():
        cluster_data = time_slots[time_slots['cluster_name'] == cluster_name]
        
        with st.expander(f"Recommandations pour le cluster: {cluster_name}"):
            # Calculer les métriques moyennes
            avg_trips = cluster_data['nb_trajets'].mean()
            avg_revenue = cluster_data['revenue_mean'].mean()
            avg_completion = cluster_data['taux_completion'].mean()
            avg_cancel_client = cluster_data['taux_ann_client'].mean()
            avg_cancel_driver = cluster_data['taux_ann_driver'].mean()
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Trajets moyens", f"{avg_trips:.0f}")
                st.metric("Revenu moyen", f"{avg_revenue:.0f}€")
                st.metric("Taux complétion", f"{avg_completion:.1%}")
            
            with col2:
                st.metric("Annulations client", f"{avg_cancel_client:.1%}")
                st.metric("Annulations chauffeur", f"{avg_cancel_driver:.1%}")
            
            # Recommandations spécifiques
            st.write("**Actions recommandées:**")
            
            if cluster_name == "Pointe semaine":
                st.markdown("""
                - ✅ **Augmenter les chauffeurs disponibles** pendant ces heures
                - ✅ **Mettre en place des tarifs dynamiques** pour réguler la demande
                - ✅ **Anticiper les retards** avec des notifications proactives
                """)
            
            elif cluster_name == "Heures creuses":
                st.markdown("""
                - ✅ **Proposer des promotions** pour stimuler la demande
                - ✅ **Optimiser la répartition** des chauffeurs
                - ✅ **Fidéliser la clientèle** avec des offres personnalisées
                """)
            
            elif cluster_name == "Loisirs week-end":
                st.markdown("""
                - ✅ **Augmenter la disponibilité** des véhicules premium
                - ✅ **Cibler les zones touristiques**
                - ✅ **Proposer des forjets week-end** attractifs
                """)

# Information en bas de page
st.markdown("---")
st.markdown("""
**Notes:**
- Cette analyse identifie des patterns temporels dans les réservations Uber
- Les clusters permettent d'adapter les stratégies opérationnelles
- Les recommandations sont basées sur les caractéristiques statistiques de chaque cluster
""")