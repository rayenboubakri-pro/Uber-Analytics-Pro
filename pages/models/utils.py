import pandas as pd
import streamlit as st
from sklearn.preprocessing import LabelEncoder
from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier

# Chemin vers votre fichier de données
DATA_PATH = "Data/MyUber1_ndhifa TOOL TOOL.xlsx"

@st.cache_data
def load_and_preprocess_data(data_path):
    """Charge et prétraite les 500 premières lignes des données."""
    try:
        # 1. Charger les données (limité à 500 lignes pour cet exemple si nécessaire)
        df = pd.read_excel(data_path, engine='openpyxl').head(500)
    except FileNotFoundError:
        st.error(f"Fichier de données non trouvé à : {data_path}")
        return None, None, None, None

    # Colonnes sélectionnées pour la modélisation
    colonnes = ["weekday", "Time", "Pickup Location", "Drop Location", "Booking Status"]
    df = df[colonnes].copy()
    
    # Encoder la cible avant toute manipulation
    target_encoder = LabelEncoder()
    df['Booking_Status_Encoded'] = target_encoder.fit_transform(df["Booking Status"])
    
    # 2. TRANSFORMATIONS / ENCODING
    
    # Frequency encoding pour Pickup et Drop
    pickup_freq = df["Pickup Location"].value_counts(normalize=True)
    drop_freq   = df["Drop Location"].value_counts(normalize=True)
    df["Pickup_freq"] = df["Pickup Location"].map(pickup_freq)
    df["Drop_freq"]   = df["Drop Location"].map(drop_freq)

    # LabelEncoder pour weekday et Time
    le = LabelEncoder()
    df["weekday_encoded"] = le.fit_transform(df["weekday"].astype(str))
    df["Time_encoded"]    = le.fit_transform(df["Time"].astype(str))

    # Features et Cible
    X = df[["weekday_encoded", "Time_encoded", "Pickup_freq", "Drop_freq"]]
    y = df['Booking_Status_Encoded']

    return X, y, target_encoder, df

@st.cache_data
def apply_smote(X, y):
    """Applique SMOTE et sépare en Train/Test."""
    sm = SMOTE(random_state=42)
    X_res, y_res = sm.fit_resample(X, y)
    
    # Train/Test Split (25% pour le test)
    X_train, X_test, y_train, y_test = train_test_split(
        X_res,
        y_res,
        test_size=0.25,
        random_state=42,
        stratify=y_res
    )
    # Retourne y_res pour l'affichage de la distribution dans app.py
    return X_train, X_test, y_train, y_test, y_res 



@st.cache_resource
def train_best_xgboost_model(X_train, y_train):
    """Entraîne le modèle XGBoost avec les hyper-paramètres optimaux."""
    best_params = {
        'n_estimators': 363,
        'learning_rate': 0.101,
        'max_depth': 7,
        'subsample': 0.908,
        'colsample_bytree': 0.7,
        'gamma': 0.194,
        'min_child_weight': 1
    }

    model = XGBClassifier(
        **best_params,
        random_state=42,
        eval_metric="logloss",
        use_label_encoder=False
    )
    
    model.fit(X_train, y_train)
    
    
    return model