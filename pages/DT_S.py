import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.preprocessing import LabelEncoder

# Configuration de la page
st.set_page_config(page_title="Prédiction des Annulations Uber", layout="wide")

st.title("🚖 Analyse des Annulations Uber : Arbre vs Random Forest")
st.markdown("""
Cette application compare les performances d'un **Arbre de Décision** et d'une **Forêt Aléatoire** pour prédire qui a annulé la course : le **Chauffeur** ou le **Client**.
""")

# --- 1. CHARGEMENT ET NETTOYAGE DES DONNÉES ---
st.sidebar.header("1. Importation des Données")

# MODIFICATION ICI : Label mis à jour et type=["xlsx"]
uploaded_file = st.sidebar.file_uploader("Chargez votre fichier Excel", type=["xlsx"])

@st.cache_data
def load_and_clean_data(file):
    try:
        # MODIFICATION ICI : Utilisation de read_excel au lieu de read_csv
        df = pd.read_excel(file)
    except Exception as e:
        st.error(f"Erreur lors de la lecture du fichier Excel : {e}")
        return None, None, None
    
    # 1. Gestion de la Date
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])
        df['Year'] = df['Date'].dt.year
        df['Month'] = df['Date'].dt.month
        df['Day'] = df['Date'].dt.day
        df['Weekday'] = df['Date'].dt.weekday
        df = df.drop('Date', axis=1)

    # 2. Suppression des colonnes "Fuite d'info" (Data Leakage)
    cols_to_drop = ['Cancelled Rides by Customer', 'Driver Cancellation Reason', 
                    'Cost of Trip', 'Ride Duration'] 
    cols_present = [c for c in cols_to_drop if c in df.columns]
    df = df.drop(columns=cols_present)

    # 3. Encodage de la Cible (Cancel_By)
    if 'Cancel_By' in df.columns:
        le_target = LabelEncoder()
        df['Cancel_By'] = le_target.fit_transform(df['Cancel_By'])
        target_names = le_target.classes_
    else:
        st.error("La colonne 'Cancel_By' est introuvable.")
        return None, None, None

    # 4. Encodage des variables catégorielles (Features)
    le = LabelEncoder()
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        df[col] = le.fit_transform(df[col])
        
    return df, target_names, categorical_cols

if uploaded_file is not None:
    df, target_names, cat_cols = load_and_clean_data(uploaded_file)
    
    if df is not None:
        st.write(f"**Aperçu des données traitées :** {df.shape[0]} lignes, {df.shape[1]} colonnes")
        st.dataframe(df.head())

        # Séparation X / y
        X = df.drop('Cancel_By', axis=1)
        y = df['Cancel_By']
        
        # Split Train/Test
        test_size = st.sidebar.slider("Taille du jeu de test (%)", 10, 50, 20) / 100
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42)

        # --- 2. PARAMÈTRES DES MODÈLES ---
        st.sidebar.header("2. Paramètres des Modèles")
        
        # Paramètres Arbre
        st.sidebar.subheader("Arbre de Décision")
        max_depth = st.sidebar.slider("Profondeur Max (Arbre)", 1, 20, 5)
        min_samples = st.sidebar.slider("Min Samples Leaf", 1, 100, 50)
        
        # Paramètres Random Forest
        st.sidebar.subheader("Random Forest")
        n_estimators = st.sidebar.slider("Nombre d'arbres (Forest)", 10, 200, 100)

        # Bouton pour lancer l'entraînement
        if st.sidebar.button("Lancer l'entraînement"):
            
            # --- MODEL 1: ARBRE DE DÉCISION ---
            dt_model = DecisionTreeClassifier(max_depth=max_depth, min_samples_leaf=min_samples, class_weight='balanced', random_state=42)
            dt_model.fit(X_train, y_train)
            y_pred_dt = dt_model.predict(X_test)
            acc_dt = accuracy_score(y_test, y_pred_dt)

            # --- MODEL 2: RANDOM FOREST ---
            rf_model = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth, class_weight='balanced', random_state=42)
            rf_model.fit(X_train, y_train)
            y_pred_rf = rf_model.predict(X_test)
            acc_rf = accuracy_score(y_test, y_pred_rf)

            # --- AFFICHAGE DES RÉSULTATS ---
            st.divider()
            
            # Métriques
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"**Arbre de Décision**\n\nAccuracy: {acc_dt:.2%}")
            with col2:
                st.success(f"**Random Forest**\n\nAccuracy: {acc_rf:.2%}")

            # Onglets pour les graphiques
            tab1, tab2, tab3 = st.tabs(["Matrices de Confusion", "Visualisation de l'Arbre", "Importance des Variables"])

            with tab1:
                st.subheader("Matrices de Confusion")
                c1, c2 = st.columns(2)
                
                # Matrice Arbre
                cm_dt = confusion_matrix(y_test, y_pred_dt)
                fig_dt, ax_dt = plt.subplots()
                sns.heatmap(cm_dt, annot=True, fmt='d', cmap='Blues', ax=ax_dt, 
                            xticklabels=target_names, yticklabels=target_names)
                ax_dt.set_title("Arbre de Décision")
                ax_dt.set_ylabel("Vrai")
                ax_dt.set_xlabel("Prédit")
                c1.pyplot(fig_dt)

                # Matrice Random Forest
                cm_rf = confusion_matrix(y_test, y_pred_rf)
                fig_rf, ax_rf = plt.subplots()
                sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Greens', ax=ax_rf,
                            xticklabels=target_names, yticklabels=target_names)
                ax_rf.set_title("Random Forest")
                ax_rf.set_ylabel("Vrai")
                ax_rf.set_xlabel("Prédit")
                c2.pyplot(fig_rf)

            with tab2:
                st.subheader("Structure de l'Arbre de Décision")
                st.write(f"Affichage de l'arbre (Profondeur: {max_depth})")
                fig_tree = plt.figure(figsize=(20,10))
                plot_tree(dt_model, feature_names=X.columns, class_names=list(target_names), filled=True, rounded=True, fontsize=10)
                st.pyplot(fig_tree)

            with tab3:
                st.subheader("Importance des Variables (Random Forest)")
                importances = rf_model.feature_importances_
                feature_df = pd.DataFrame({'Feature': X.columns, 'Importance': importances})
                feature_df = feature_df.sort_values(by='Importance', ascending=False).head(15)
                
                fig_imp, ax_imp = plt.subplots(figsize=(10, 6))
                sns.barplot(x='Importance', y='Feature', data=feature_df, palette='viridis', ax=ax_imp)
                ax_imp.set_title("Top 15 des variables les plus influentes")
                st.pyplot(fig_imp)

else:
    st.info("Veuillez charger le fichier Excel (.xlsx) pour commencer l'analyse.")