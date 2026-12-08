# 🚗 Uber Analytics Pro

> Application web d'intelligence mobilité qui analyse les données de courses VTC, segmente les trajets, prédit les annulations et répond aux questions métier grâce à un assistant IA.

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?logo=googlegemini&logoColor=white)

<!-- Ajouter ici une capture du dashboard : ![Aperçu](docs/screenshots/dashboard.png) -->

---

## 📑 Sommaire

- [Aperçu](#-aperçu)
- [Fonctionnalités](#-fonctionnalités)
- [Démarrage rapide](#-démarrage-rapide)
- [Structure du projet](#-structure-du-projet)
- [Données](#-données)
- [Modules d'analyse](#-modules-danalyse)
- [Assistant IA](#-assistant-ia)
- [Design](#-design)
- [Feuille de route](#-feuille-de-route)
- [Auteurs](#-auteurs)

---

## 🔍 Aperçu

Uber Analytics Pro s'adresse à quatre publics :

| Public | Ce que l'application leur apporte |
|---|---|
| 🏢 **Entreprises de mobilité** | Suivi des revenus, de la demande et des performances par ville |
| 🚘 **Chauffeurs** | Indicateurs de performance, temps d'attente, taux d'acceptation |
| 👤 **Clients** | Analyse de la satisfaction et de l'expérience de course |
| 📋 **Gestionnaires de flotte** | Segmentation des courses et optimisation opérationnelle |

---

## ✨ Fonctionnalités

- 🔐 **Authentification** : connexion et création de compte, pages protégées par session
- 📊 **Dashboard KPI** : 8 indicateurs (trajets, revenus, clients actifs, satisfaction, chauffeurs en ligne, temps d'attente, taux d'acceptation, villes actives) avec filtre de période
- 🧮 **ACP + K-Means** : réduction de dimension et segmentation des courses en 3 profils, biplot et projection 3D interactive
- 🌳 **Classification supervisée** : arbre de décision vs Random Forest pour prédire l'origine d'une annulation (chauffeur ou client) — *en cours*
- 🤖 **Assistant IA** : chatbot Google Gemini spécialisé en analytique mobilité, avec suggestions rapides et export JSON de la conversation
- 📈 **Visualisations** : graphiques interactifs Plotly, Seaborn et Matplotlib

---

## 🚀 Démarrage rapide

### 1. Cloner le dépôt

```bash
git clone https://github.com/<utilisateur>/uber-analytics-pro.git
cd uber-analytics-pro
```

### 2. Installer les dépendances

```bash
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
```

<details>
<summary>Contenu de <code>requirements.txt</code></summary>

```text
streamlit
pandas
numpy
scikit-learn
plotly
seaborn
matplotlib
openpyxl
google-generativeai
```
</details>

### 3. Configurer la clé API Gemini

Créer le fichier `.streamlit/secrets.toml` :

```toml
GEMINI_API_KEY = "votre_cle_ici"
```

> ⚠️ Ce fichier ne doit jamais être commité : ajoutez `.streamlit/secrets.toml` à votre `.gitignore`.

### 4. Lancer l'application

```bash
streamlit run home.py
```

L'application s'ouvre sur `http://localhost:8501`.

### Compte de démonstration

| Utilisateur | Mot de passe |
|---|---|
| `admin` | `admin123` |

---

## 📁 Structure du projet

```text
uber-analytics-pro/
├── home.py                    # Point d'entrée : accueil public + connexion
├── requirements.txt
├── .streamlit/
│   └── secrets.toml           # Clé API (non versionnée)
├── Data/
│   └── MyUber1_ndhifa TOOL TOOL.xlsx
└── pages/
    ├── auth_components.py     # Formulaires de connexion / inscription
    ├── user_database.py       # Gestion des utilisateurs
    ├── Acceuil.py             # Dashboard principal (KPI, cibles, actions rapides)
    ├── Visualisation.py       # Visualisations exploratoires
    ├── ACP_H.py               # ACP + K-Means
    ├── modeling.py            # Modélisation ML
    ├── DT_S.py                # Arbre de décision vs Random Forest
    ├── Ai_assistance.py       # Assistant IA Gemini
    └── settings.py            # Paramètres
```

### Navigation

```text
home.py ──(connexion réussie)──► pages/Acceuil.py
                                     │
            ┌──────────────┬─────────┼──────────────┬──────────────┐
            ▼              ▼         ▼              ▼              ▼
     Visualisation      ACP_H      DT_S       Ai_assistance    settings
```

Toutes les pages partagent une sidebar commune (carte utilisateur, menu, déconnexion) et vérifient `st.session_state["logged_in"]` avant d'afficher leur contenu.

---

## 🗂 Données

Source : `Data/MyUber1_ndhifa TOOL TOOL.xlsx`

| Variable | Signification |
|---|---|
| `Avg VTAT` | Temps moyen d'arrivée du véhicule |
| `Avg CTAT` | Temps moyen de trajet client |
| `Booking Value` | Montant de la course |
| `Ride Distance` | Distance parcourue |
| `Driver Ratings` | Note attribuée au chauffeur |
| `Customer Rating` | Note attribuée au client |

**Prétraitement** : suppression des valeurs manquantes, standardisation (`StandardScaler`), mise en cache avec `@st.cache_data`.

---

## 🧪 Modules d'analyse

### ACP + K-Means (`ACP_H.py`)

1. Standardisation des 6 variables
2. ACP complète puis conservation de **3 composantes** (critère de Kaiser, λ ≥ 1)
3. K-Means avec **K = 3** (`random_state=42`, `n_init=10`)

| Visualisation | Description |
|---|---|
| Scree plot | Valeurs propres, variance expliquée et cumulée |
| Biplot | PC1 × PC2, points colorés par cluster + vecteurs des variables |
| Projection 3D | Nuage interactif PC1 × PC2 × PC3 |
| Profil des clusters | Moyenne, min, max par segment + interprétation métier |

### Arbre de décision vs Random Forest (`DT_S.py`)

Objectif : prédire si une annulation provient du **chauffeur** ou du **client**, puis comparer les deux modèles (accuracy, matrice de confusion, visualisation de l'arbre). *Module en cours de finalisation.*

---

## 🤖 Assistant IA

Chatbot basé sur **Google Gemini**, orienté analytique mobilité.

- Choix du modèle, de la `temperature` (défaut 0.7) et de `max_output_tokens` (défaut 1024)
- Prompt système métier : réponses structurées en 🎯 Insight · 📋 Actions · 📈 KPI
- Contexte conversationnel (6 derniers messages)
- 8 suggestions rapides : optimiser les revenus, prédire la demande, réduire l'attente…
- Gestion des erreurs : quota, clé invalide, filtres de sécurité, timeout
- Export de la conversation au format JSON

---

## 🎨 Design

- Thème blanc avec dégradé bleu → violet (`#2563eb` → `#7c3aed`)
- Police **Inter**, cartes avec effet de survol, grilles responsives
- Palette des clusters : 🔵 `#2563EB` · 🟢 `#10B981` · 🟠 `#F59E0B`

---

## 🗺 Feuille de route

- [ ] Finaliser `DT_S.py` (split train/test, entraînement, évaluation)
- [ ] Centraliser les chemins de pages dans un dictionnaire unique
- [ ] Factoriser le CSS dans un module `styles.py`
- [ ] Remplacer les `except:` nus par des exceptions nommées avec logs
- [ ] Ajouter des tests sur le prétraitement et le pipeline ACP / K-Means
- [ ] Persister l'historique du chat en base
- [ ] Internationalisation FR / EN

---

## 👥 Auteurs

- **<Nom Prénom>** — [GitHub](https://github.com/<utilisateur>)

---

<p align="center">Fait avec ❤️ et Streamlit</p>
