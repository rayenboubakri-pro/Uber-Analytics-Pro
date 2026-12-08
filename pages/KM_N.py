import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, DBSCAN
import warnings
warnings.filterwarnings('ignore')

# Configuration de la page
st.set_page_config(
    page_title="Analyse Clusters Complet",
    page_icon="📊",
    layout="wide"
)

# Titre de l'application
st.title("📊 Analyse Complète des Clusters Empilés")
st.markdown("""
Cette application analyse l'ensemble des clusters combinés (KMeans + DBSCAN) 
pour identifier les caractéristiques et recommandations pour chaque segment client.
""")

# Sidebar pour les paramètres
st.sidebar.header("Paramètres de Clustering")
n_clusters = st.sidebar.slider("Nombre de clusters KMeans", 2, 10, 5)
eps_value = st.sidebar.slider("Valeur eps pour DBSCAN", 0.1, 3.0, 1.5, 0.1)
min_samples = st.sidebar.slider("min_samples pour DBSCAN", 2, 10, 5)

# Section 1: Chargement et traitement des données
st.header("1. Chargement et traitement des données")

# Données fournies pour tous les clusters
all_clusters_data = {
    'Stacked_Label': ['0_-1', '0_0', '0_4', '1_-1', '1_0', '1_4', '2_-1', '2_2', '2_3', '3_-1', '3_0', '3_4', '4_-1', '4_1'],
    'Avg CTAT': [28.172727, 22.625000, 33.400000, 26.517073, 25.792754, 26.850000, 28.800000, 28.800000, 28.800000, 35.820588, 32.389333, 43.000000, 28.881667, 27.995455],
    'Booking Value': [455.613636, 405.750000, 174.500000, 803.658537, 434.123188, 201.000000, 414.000000, 414.000000, 414.000000, 422.735294, 328.520000, 169.000000, 480.400000, 406.242424],
    'Driver Ratings': [3.493182, 3.875000, 3.750000, 4.519512, 4.282609, 4.000000, 4.300000, 4.300000, 4.300000, 4.482353, 4.324000, 3.900000, 4.391667, 4.293939],
    'Customer Rating': [4.322727, 4.300000, 4.900000, 4.517073, 4.489855, 4.950000, 4.400000, 4.400000, 4.400000, 3.897059, 4.412000, 4.900000, 4.351667, 4.431818],
    'VehicleType_ENCODED': [115000.750000, 28000.000000, 5050.000000, 16115.170732, 22448.369565, 50500.000000, 1000000.000000, 26641.750000, 1000000.000000, 25582.970588, 11845.720000, 1000.000000, 1000000.000000, 1000000.000000],
    'BookingStatus_ENCODED': [100.000000, 100.000000, 100.000000, 97.804878, 367.326087, 100.000000, 10000.000000, 10000.000000, 10000.000000, 100.000000, 360.400000, 100.000000, 95.500000, 447.727273],
    'Pickup_ENCODED': [100.340909, 100.750000, 87.500000, 61.926829, 73.007246, 90.000000, 27.000000, 77.083333, 67.125000, 107.588235, 105.773333, 45.000000, 90.966667, 83.212121],
    'Drop_ENCODED': [80.795455, 96.500000, 129.000000, 73.585366, 69.340580, 106.500000, 167.000000, 86.500000, 61.250000, 120.970588, 124.520000, 119.000000, 98.983333, 77.984848]
}

# Recommandations fournies
recommandations = {
    '0_-1': "Améliorer la qualité des chauffeurs pour mieux exploiter les véhicules premium.",
    '0_0': "Maintenir une bonne disponibilité des chauffeurs dans ces zones.",
    '0_4': "Conserver des options économiques pour les trajets longs à faible coût.",
    '1_-1': "Mettre en avant les services premium pour maximiser la valeur.",
    '1_0': "Renforcer la disponibilité des chauffeurs pour réduire l'attente.",
    '1_4': "Fidéliser ces clients très satisfaits avec des offres ciblées.",
    '2_-1': "Surveiller et analyser ces trajets anormaux.",
    '2_2': "Contrôler le statut des réservations pour éviter les erreurs.",
    '2_3': "Vérifier la cohérence des données et des réservations.",
    '3_-1': "Améliorer l'expérience client sur les trajets longs.",
    '3_0': "Optimiser les itinéraires pour réduire la durée.",
    '3_4': "Réajuster la tarification des trajets très longs.",
    '4_-1': "Fidéliser les clients premium à forte satisfaction.",
    '4_1': "Surveiller le statut tout en promouvant ces trajets premium."
}

# Caractéristiques textuelles fournies
caracteristiques = {
    '0_-1': "Durée : moyenne (28.17) | Prix : moyen (455) | Driver rating : bon (3.49) | Customer rating : bon (4.32) | Véhicule : élevé/premium (115k) | Zones : urbaines → périphériques | Statut : normal",
    '0_0': "Durée : moyenne (22.6) | Prix : moyen | Driver & Customer rating : bons | Véhicule : moyen | Zones : périphériques | Statut : normal",
    '0_4': "Durée : moyenne-longue (33.4) | Prix : pas cher | Driver rating : bon | Customer rating : excellent | Véhicule : basique | Drop : zone périphérique",
    '1_-1': "Durée : moyenne | Prix : cher (803) | Driver rating : excellent | Customer rating : excellent | Véhicule : basique–moyen | Zones : urbaines | Statut : normal",
    '1_0': "Durée : moyenne | Prix : moyen | Ratings : bons | Véhicule : moyen | Statut : élevé (367 → forte activité)",
    '1_4': "Durée : moyenne | Prix : pas cher | Driver rating : bon | Customer rating : excellent | Véhicule : moyen | Zones : périphériques",
    '2_-1': "Durée : moyenne | Prix : moyen | Ratings : bons | Véhicule : très élevé (anomalie) | Statut : très élevé (10000 → anomalie) | Zones : centrales → très périphériques",
    '2_2': "Durée : moyenne | Prix : moyen | Ratings : bons | Véhicule : moyen | Statut : anormal | Zones : urbaines",
    '2_3': "Durée : moyenne | Prix : moyen | Ratings : bons | Véhicule : très élevé (anomalie) | Statut : anormal",
    '3_-1': "Durée : longue (35.8) | Prix : moyen | Driver rating : excellent | Customer rating : faible (<4) | Zones : périphériques",
    '3_0': "Durée : moyenne-longue | Prix : moyen | Ratings : bons | Véhicule : basique | Zones : périphériques | Statut : élevé",
    '3_4': "Durée : très longue (43) | Prix : pas cher | Driver rating : bon | Customer rating : excellent | Véhicule : très basique",
    '4_-1': "Durée : moyenne | Prix : moyen | Ratings : excellents | Véhicule : très élevé | Zones : urbaines | Statut : normal",
    '4_1': "Durée : moyenne | Prix : moyen | Ratings : bons | Véhicule : très élevé | Statut : anormal (447)"
}

# Création du DataFrame principal
df_all = pd.DataFrame(all_clusters_data)
df_all.set_index('Stacked_Label', inplace=True)

# Simulation de données individuelles pour l'analyse
np.random.seed(42)
n_samples = 500

# Création des données avec les distributions correspondantes
data_sim = {
    'Avg CTAT': np.random.uniform(20, 45, n_samples),
    'Booking Value': np.random.uniform(100, 1000, n_samples),
    'Driver Ratings': np.random.uniform(3, 5, n_samples),
    'Customer Rating': np.random.uniform(3.5, 5, n_samples),
    'VehicleType_ENCODED': np.random.choice([1000, 5050, 10000, 50000, 100000, 1000000], n_samples, p=[0.1, 0.05, 0.2, 0.3, 0.25, 0.1]),
    'BookingStatus_ENCODED': np.random.choice([100, 360, 447, 10000], n_samples, p=[0.6, 0.2, 0.1, 0.1]),
    'Pickup_ENCODED': np.random.uniform(20, 130, n_samples),
    'Drop_ENCODED': np.random.uniform(50, 170, n_samples)
}

df_sim = pd.DataFrame(data_sim)

# Assignation des clusters basée sur les distributions
cluster_probs = {
    '0_-1': 0.07, '0_0': 0.05, '0_4': 0.02,
    '1_-1': 0.10, '1_0': 0.15, '1_4': 0.03,
    '2_-1': 0.02, '2_2': 0.04, '2_3': 0.02,
    '3_-1': 0.08, '3_0': 0.18, '3_4': 0.02,
    '4_-1': 0.10, '4_1': 0.12
}

clusters_list = list(cluster_probs.keys())
probs_list = list(cluster_probs.values())

df_sim['Stacked_Label'] = np.random.choice(clusters_list, n_samples, p=probs_list)

# Affichage des informations sur les données
col1, col2 = st.columns(2)

with col1:
    st.subheader("Aperçu des données moyennes par cluster")
    st.dataframe(df_all, use_container_width=True, height=400)

with col2:
    st.subheader("Distribution des clusters dans les données simulées")
    
    # Distribution des clusters
    stacked_counts = df_sim['Stacked_Label'].value_counts()
    st.write(f"**Nombre total de clusters:** {len(stacked_counts)}")
    st.write(f"**Top 10 clusters par taille:**")
    st.dataframe(stacked_counts.head(10), use_container_width=True)

# Section 2: Analyse complète de tous les clusters
st.header("2. Analyse Détailée de Tous les Clusters")

# Sélection d'un cluster spécifique
selected_cluster = st.selectbox(
    "Sélectionnez un cluster à analyser en détail:",
    clusters_list,
    index=4  # Par défaut cluster 1_0
)

# Affichage des détails du cluster sélectionné
st.subheader(f"🔍 Analyse du Cluster {selected_cluster}")

col_info1, col_info2 = st.columns(2)

with col_info1:
    # Caractéristiques moyennes
    st.write("**📊 Caractéristiques moyennes:**")
    cluster_data = df_all.loc[selected_cluster]
    
    metrics_data = {
        'Avg CTAT': f"{cluster_data['Avg CTAT']:.2f}",
        'Booking Value': f"{cluster_data['Booking Value']:.2f}",
        'Driver Ratings': f"{cluster_data['Driver Ratings']:.2f}",
        'Customer Rating': f"{cluster_data['Customer Rating']:.2f}",
        'VehicleType': f"{cluster_data['VehicleType_ENCODED']:.0f}",
        'Pickup Zone': f"{cluster_data['Pickup_ENCODED']:.1f}",
        'Drop Zone': f"{cluster_data['Drop_ENCODED']:.1f}"
    }
    
    for metric, value in metrics_data.items():
        st.metric(metric, value)

with col_info2:
    # Description et recommandation
    st.write("**📝 Description du cluster:**")
    st.info(caracteristiques.get(selected_cluster, "Description non disponible"))
    
    st.write("**🎯 Recommandation stratégique:**")
    st.success(recommandations.get(selected_cluster, "Recommandation non disponible"))

# Section 3: Tableau récapitulatif de tous les clusters
st.header("3. Tableau Récapitulatif des Clusters")

# Création d'un DataFrame récapitulatif
summary_df = pd.DataFrame({
    'Cluster': clusters_list,
    'Taille (échantillon)': [int(n_samples * cluster_probs[cluster]) for cluster in clusters_list],
    'Avg CTAT': [df_all.loc[cluster, 'Avg CTAT'] for cluster in clusters_list],
    'Booking Value': [df_all.loc[cluster, 'Booking Value'] for cluster in clusters_list],
    'Driver Rating': [df_all.loc[cluster, 'Driver Ratings'] for cluster in clusters_list],
    'Customer Rating': [df_all.loc[cluster, 'Customer Rating'] for cluster in clusters_list],
    'Recommandation': [recommandations[cluster] for cluster in clusters_list]
})

st.dataframe(
    summary_df.style.format({
        'Avg CTAT': '{:.2f}',
        'Booking Value': '{:.2f}',
        'Driver Rating': '{:.2f}',
        'Customer Rating': '{:.2f}'
    }),
    use_container_width=True,
    height=500
)

# Section 4: Visualisation comparative
st.header("4. Visualisation Comparative des Clusters")

# Sélection des features à comparer
features_to_compare = st.multiselect(
    "Sélectionnez les features à comparer:",
    ['Avg CTAT', 'Booking Value', 'Driver Ratings', 'Customer Rating'],
    default=['Avg CTAT', 'Booking Value']
)

if features_to_compare:
    fig, axes = plt.subplots(1, len(features_to_compare), figsize=(5*len(features_to_compare), 6))
    
    if len(features_to_compare) == 1:
        axes = [axes]
    
    for idx, feature in enumerate(features_to_compare):
        ax = axes[idx]
        
        # Trier les clusters par valeur de la feature
        sorted_clusters = df_all[feature].sort_values().index
        
        # Créer le barplot
        bars = ax.barh(range(len(sorted_clusters)), df_all.loc[sorted_clusters, feature])
        
        # Colorer le cluster sélectionné
        for i, cluster in enumerate(sorted_clusters):
            if cluster == selected_cluster:
                bars[i].set_color('red')
        
        ax.set_yticks(range(len(sorted_clusters)))
        ax.set_yticklabels(sorted_clusters)
        ax.set_xlabel(feature)
        ax.set_title(f'Comparaison des clusters: {feature}')
        ax.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    st.pyplot(fig)

# Section 5: Matrice de corrélation entre clusters
st.header("5. Similarité entre Clusters")

# Calculer la similarité (distance euclidienne) entre les clusters
from scipy.spatial.distance import pdist, squareform

# Normaliser les données pour la comparaison
scaler = StandardScaler()
df_normalized = pd.DataFrame(
    scaler.fit_transform(df_all),
    index=df_all.index,
    columns=df_all.columns
)

# Calculer les distances
distances = pdist(df_normalized.values, metric='euclidean')
distance_matrix = squareform(distances)
distance_df = pd.DataFrame(
    distance_matrix,
    index=df_all.index,
    columns=df_all.index
)

fig2, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(distance_df, 
            annot=True, 
            fmt=".2f", 
            cmap='YlOrRd',
            cbar_kws={'label': 'Distance (similarité inverse)'},
            ax=ax)
ax.set_title('Matrice de Distance entre Clusters', fontsize=14, fontweight='bold')
st.pyplot(fig2)

# Trouver les clusters les plus similaires
st.subheader("Clusters les plus similaires")
similar_clusters = {}
for cluster in clusters_list:
    # Exclure le cluster lui-même
    distances_cluster = distance_df[cluster].drop(cluster)
    most_similar = distances_cluster.idxmin()
    similar_clusters[cluster] = (most_similar, distances_cluster.min())

similar_df = pd.DataFrame([
    {'Cluster': cluster, 'Plus Similaire à': sim[0], 'Distance': f"{sim[1]:.3f}"}
    for cluster, sim in similar_clusters.items()
])

st.dataframe(similar_df, use_container_width=True)

# Section 6: Groupes stratégiques
st.header("6. Groupes Stratégiques (Clustering hiérarchique)")

from scipy.cluster.hierarchy import dendrogram, linkage

fig3, ax = plt.subplots(figsize=(12, 6))

# Créer le dendrogramme
linked = linkage(df_normalized.values, 'ward')

# Créer le dendrogramme avec les labels des clusters
dendrogram(linked,
           orientation='top',
           labels=df_normalized.index.tolist(),
           distance_sort='descending',
           show_leaf_counts=True,
           ax=ax)

ax.set_title('Dendrogramme des Clusters - Groupes Stratégiques')
ax.set_xlabel('Clusters')
ax.set_ylabel('Distance')
ax.grid(axis='y', alpha=0.3)

# Ajouter une ligne horizontale pour suggérer un nombre de groupes
ax.axhline(y=3, color='r', linestyle='--', alpha=0.5, label='Suggestion: 4 groupes')
ax.legend()

st.pyplot(fig3)

# Section 7: Recommandations par groupe
st.header("7. Recommandations Stratégiques par Groupe")

# Définir des groupes basés sur le dendrogramme (exemple)
strategic_groups = {
    'Groupe 1 (Premium)': ['0_-1', '4_-1', '4_1'],
    'Groupe 2 (Économique)': ['0_4', '1_4', '3_4'],
    'Groupe 3 (Long trajet)': ['3_-1', '3_0'],
    'Groupe 4 (Normal)': ['0_0', '1_-1', '1_0'],
    'Groupe 5 (Anomalies)': ['2_-1', '2_2', '2_3']
}

for group_name, group_clusters in strategic_groups.items():
    with st.expander(f"{group_name} ({len(group_clusters)} clusters)"):
        st.write(f"**Clusters inclus:** {', '.join(group_clusters)}")
        
        # Recommandation générale pour le groupe
        group_recos = [recommandations[cluster] for cluster in group_clusters]
        unique_recos = list(set(group_recos))
        
        st.write("**Recommandations principales:**")
        for reco in unique_recos[:3]:  # Limiter à 3 recommandations principales
            st.write(f"• {reco}")
        
        # Statistiques moyennes du groupe
        group_data = df_all.loc[group_clusters]
        avg_stats = group_data[['Avg CTAT', 'Booking Value', 'Driver Ratings', 'Customer Rating']].mean()
        
        col_stat1, col_stat2 = st.columns(2)
        with col_stat1:
            st.metric("Durée moyenne", f"{avg_stats['Avg CTAT']:.2f}")
            st.metric("Valeur moyenne", f"{avg_stats['Booking Value']:.2f}")
        with col_stat2:
            st.metric("Note chauffeur", f"{avg_stats['Driver Ratings']:.2f}")
            st.metric("Note client", f"{avg_stats['Customer Rating']:.2f}")

# Section 8: Téléchargement des résultats
st.header("8. Téléchargement des Résultats")

# Créer un DataFrame complet avec toutes les informations
complete_summary = pd.DataFrame({
    'Cluster': clusters_list,
    'Taille_Estimee': [int(n_samples * cluster_probs[cluster]) for cluster in clusters_list],
    'Avg_CTAT': [df_all.loc[cluster, 'Avg CTAT'] for cluster in clusters_list],
    'Booking_Value': [df_all.loc[cluster, 'Booking Value'] for cluster in clusters_list],
    'Driver_Ratings': [df_all.loc[cluster, 'Driver Ratings'] for cluster in clusters_list],
    'Customer_Rating': [df_all.loc[cluster, 'Customer Rating'] for cluster in clusters_list],
    'VehicleType_ENCODED': [df_all.loc[cluster, 'VehicleType_ENCODED'] for cluster in clusters_list],
    'BookingStatus_ENCODED': [df_all.loc[cluster, 'BookingStatus_ENCODED'] for cluster in clusters_list],
    'Pickup_ENCODED': [df_all.loc[cluster, 'Pickup_ENCODED'] for cluster in clusters_list],
    'Drop_ENCODED': [df_all.loc[cluster, 'Drop_ENCODED'] for cluster in clusters_list],
    'Caracteristiques': [caracteristiques[cluster] for cluster in clusters_list],
    'Recommandation': [recommandations[cluster] for cluster in clusters_list]
})

col_dl1, col_dl2 = st.columns(2)

with col_dl1:
    # Télécharger le résumé complet
    csv_complete = complete_summary.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Télécharger résumé complet (CSV)",
        data=csv_complete,
        file_name="resume_clusters_complet.csv",
        mime="text/csv",
    )

with col_dl2:
    # Télécharger les données simulées
    csv_sim = df_sim.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📊 Télécharger données simulées (CSV)",
        data=csv_sim,
        file_name="donnees_simulees_clusters.csv",
        mime="text/csv",
    )

# Section 9: Dashboard exécutif
st.header("9. Dashboard Exécutif")

col_exec1, col_exec2, col_exec3 = st.columns(3)

with col_exec1:
    # KPI global
    st.metric("Nombre total de clusters", len(clusters_list))
    avg_rating = df_all['Customer Rating'].mean()
    st.metric("Satisfaction client moyenne", f"{avg_rating:.2f}/5")

with col_exec2:
    # Distribution des groupes
    premium_count = len(strategic_groups['Groupe 1 (Premium)'])
    economic_count = len(strategic_groups['Groupe 2 (Économique)'])
    st.metric("Clients premium", premium_count)
    st.metric("Clients économiques", economic_count)

with col_exec3:
    # Performance globale
    avg_value = df_all['Booking Value'].mean()
    avg_ctat = df_all['Avg CTAT'].mean()
    st.metric("Valeur moyenne réservation", f"{avg_value:.0f}")
    st.metric("Temps d'attente moyen", f"{avg_ctat:.1f}")

# Section 10: Conclusion et perspectives
st.header("10. Conclusion et Perspectives")

st.info("""
**Insights Clés:**
1. **Segmentation riche:** 14 clusters distincts identifiés avec des profils variés
2. **Opportunités d'optimisation:** Chaque cluster présente des caractéristiques spécifiques permettant des actions ciblées
3. **Groupes stratégiques:** 5 groupes principaux identifiés pour une gestion simplifiée

**Actions Prioritaires:**
1. **Clients Premium (Groupe 1):** Fidélisation et service personnalisé
2. **Trajets Longs (Groupe 3):** Optimisation des itinéraires et amélioration de l'expérience
3. **Anomalies (Groupe 5):** Audit et correction des données
4. **Segment Économique (Groupe 2):** Offres ciblées pour fidélisation

**Perspectives:**
- Mise en place d'un système de monitoring des clusters
- Développement de campagnes marketing segmentées
- Ajustement dynamique des offres selon les clusters
""")

# Note finale
st.success("✅ Analyse complète terminée! Utilisez ces insights pour optimiser votre stratégie client segmentée.")