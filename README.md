 Documentation du Projet — Uber Analytics Pro
1. Vue d'ensemble
Uber Analytics Pro est une application web d'intelligence mobilité développée avec Streamlit, destinée à analyser les données de courses Uber (VTC), prédire les comportements et optimiser les opérations. Elle cible quatre publics : entreprises de mobilité, chauffeurs, clients et gestionnaires de flotte.

Élément	Valeur
Framework UI	Streamlit (multi-pages)
Langage	Python 3.x
Thème	Blanc pur + dégradés bleu/violet (#2563eb → #7c3aed)
IA conversationnelle	Google Gemini API (gemini-pro)
ML	Scikit-learn (PCA, K-Means, Decision Tree, Random Forest)
Visualisation	Plotly, Seaborn, Matplotlib
Source de données	Data/MyUber1_ndhifa TOOL TOOL.xlsx
2. Architecture des fichiers
text
projet/
├── home.py                     # Point d'entrée : page d'accueil + login + présentation
├── Data/
│   └── MyUber1_ndhifa TOOL TOOL.xlsx
└── pages/
    ├── auth_components.py      # Composant de login/inscription
    ├── user_database.py        # Gestion utilisateurs (SQLite probablement)
    ├── Acceuil.py              # Dashboard principal (KPIs, cibles, actions)
    ├── Visualisation.py        # (non fourni) Visualisations de données
    ├── ACP_H.py                # ACP + K-Means (segmentation)
    ├── modeling.py             # (non fourni) Modélisation ML
    ├── DT_S.py                 # Arbre de décision vs Random Forest (annulations)
    ├── Ai_assistance.py        # Chatbot Gemini
    └── settings.py             # (non fourni) Paramètres
Flux de navigation
text
home.py (non connecté)
   └─> auth_components.login_page()
         └─> si succès → session_state["logged_in"] = True
               └─> st.switch_page("pages/Acceuil.py")

pages/*.py (connecté)
   ├─> Sidebar commune : carte utilisateur, bouton déconnexion, menu navigation
   └─> Contenu spécifique à chaque page
3. Système d'authentification
3.1 Composant auth_components.py
Deux onglets Streamlit : Connexion et Création de compte.

Connexion : champs username + password → UserDatabase().login_user()

Inscription : full_name, email, username, password + confirmation, validation (champs remplis, mots de passe identiques, longueur ≥ 6) → UserDatabase().register_user()

Compte démo : admin / admin123

3.2 Session (st.session_state)
Clé	Type	Rôle
logged_in	bool	Verrou d'accès aux pages
username	str	Identifiant de session
chat_history	list[dict]	Historique du chatbot
gemini_model	str	Modèle Gemini sélectionné
thinking	bool	Indicateur de génération IA
message_count	int	Compteur de requêtes IA
Chaque page protégée commence par :

python
if not st.session_state.get("logged_in", False):
    st.warning("🔒 Veuillez vous connecter...")
    st.stop()
La déconnexion vide toutes les clés de session_state puis st.rerun().

3.3 Base utilisateurs — user_database.py (non fourni)
API utilisée par les autres modules :

UserDatabase().login_user(username, password) -> (bool, message)

UserDatabase().register_user(username, password, full_name, email) -> (bool, message)

UserDatabase().get_user_info(username) -> dict avec les clés full_name, email, role, created_at

⚠️ Tous les appels sont entourés de try/except avec un dictionnaire de secours, ce qui rend l'app fonctionnelle même sans la base.

4. Description détaillée des pages
4.1 home.py — Page d'accueil publique
Hero section : logo animé (flottement CSS), titre en dégradé, sous-titre.

Formulaire de login intégré (login_page()).

Section fonctionnalités : grille de 6 cartes glassmorphism (Analytics, IA, Visualisations, Performance, Sécurité, Cloud).

Redirection : si logged_in → st.switch_page("pages/Acceuil.py").

Style : animations @keyframes float, backdrop-filter: blur(10px).

4.2 pages/Acceuil.py — Dashboard principal
Sidebar : logo, carte utilisateur (avatar, nom, email, statut « En ligne », rôle), déconnexion, menu de navigation, mini-stats (98% dispo, 24/7 support, 99.9% uptime).

Contenu :

Header : titre dégradé, message de bienvenue personnalisé, sélecteur de période (Aujourd'hui / 7j / 30j / Trimestre), bouton actualiser.

Cibles principales (4 cartes) : Entreprises de mobilité, Chauffeurs, Clients, Gestionnaires.

KPIs temps réel (8 cartes en 2 rangées) :

Trajets quotidiens 12.8K (+12.5%), Revenue $124.8K (+8.2%), Clients actifs 4.8K (+3.7%), Satisfaction 4.8★

Chauffeurs online 1.2K, Temps d'attente 4.2min (−8.1%), Taux d'acceptation 96.7%, Villes actives 24

Fonctionnalités : Analytics avancés, AI Assistance, Performance.

Actions rapides : boutons vers pages d'analyse, visualisation, assistant IA, paramètres.

Footer : infos utilisateur, heure de session, déconnexion.

🔎 Incohérence à corriger : les boutons d'action rapide pointent vers overview.py, visualisation.py (minuscule), 3_🤖_AI_Assistance.py, 4_⚙️_Settings.py, alors que la sidebar pointe vers Visualisation.py, Ai_assistance.py, settings.py. Il faut unifier les chemins (voir §9).

4.3 pages/ACP_H.py — Analyse en Composantes Principales + K-Means
Objectif : réduire la dimensionnalité et segmenter les courses en clusters.

Variables utilisées (6 features) :
Avg VTAT, Avg CTAT, Booking Value, Ride Distance, Driver Ratings, Customer Rating

Pipeline :

load_and_preprocess_data() (mise en cache) : lecture Excel → sélection des features → suppression des NaN → StandardScaler.

perform_pca_and_kmeans() (mise en cache) :

PCA complète (6 composantes) pour les valeurs propres,

PCA à 3 composantes retenues (critère de Kaiser λ ≥ 1),

K-Means K=3 (random_state=42, n_init=10),

Calcul des loadings (corrélations variables/composantes).

Visualisations :

Section	Contenu
Métriques ACP	Tableau valeurs propres, variance expliquée et cumulée + Scree Plot (barres, ligne λ=1)
Carte factorielle	Biplot PC1 vs PC2 : nuage de points coloré par cluster + flèches des variables + annotations
Projection 3D	Scatter 3D Plotly sur PC1, PC2, PC3 coloré par cluster
Résumé clusters	Tableau descriptif (moyenne/min/max par cluster) + interprétation métier des 3 segments
Palette : #2563EB (cluster 0), #10B981 (cluster 1), #F59E0B (cluster 2).

4.4 pages/Ai_assistance.py — Assistant IA Gemini
Rôle : chatbot expert en analytique Uber.

Configuration :

Clé API codée en dur (GEMINI_API_KEY).

genai.configure() puis genai.list_models() pour peupler le sélecteur de modèle.

Paramètres avancés : temperature (0–1, défaut 0.7), max_output_tokens (100–2048, défaut 1024).

safety_settings : blocage medium+ sur harcèlement, haine, sexuel, dangereux.

Fonctions clés :

initialize_gemini_model() → GenerativeModel avec fallback sur gemini-pro.

call_gemini_api(user_message, chat_history) → construit un system prompt métier (insights, actions, KPI), injecte les 6 derniers messages d'historique, appelle model.generate_content(). Gestion d'erreurs : quota, clé API, sécurité, timeout, 404.

format_gemini_response(text) → ajoute emojis de section (🎯 Insight, 📋 Actions, 📈 KPI…).

UI :

8 suggestions rapides en grille (optimiser revenus, performance chauffeurs, prédire la demande, segmenter, réduire l'attente, satisfaction, revenue par zone, rapport analytics).

Zone de chat scrollable avec messages utilisateur (dégradé bleu) et IA (gris clair + avatar 🤖).

Indicateur de frappe animé (3 points).

Export de la conversation en JSON téléchargeable.

Statistiques : nombre de messages, compteur de session.

⚠️ Faute de frappe détectée : dans la carte « Google Gemini Pro », la balise </div> est suivie de na (caractères parasites) → à corriger.

4.5 pages/DT_S.py — Arbre de décision vs Random Forest (fichier incomplet)
Objectif annoncé : prédire si l'annulation vient du chauffeur ou du client.

Éléments présents : upload Excel via sidebar, imports (DecisionTreeClassifier, RandomForestClassifier, accuracy_score, confusion_matrix, LabelEncoder, plot_tree).

⚠️ Le fichier est tronqué : la fonction load_and_clean_data s'arrête au commentaire « MODIFICATION I ». La documentation de cette page reste donc partielle. Il faut compléter le pipeline : encodage de la cible, split train/test, entraînement, matrice de confusion, comparaison des scores, plot_tree.

4.6 Pages non fournies
Visualisation.py, modeling.py, settings.py sont référencées dans les menus mais leur code n'est pas inclus dans les fichiers transmis. À documenter une fois disponibles.

5. Design System (CSS partagé)
Chaque page réplique un bloc <style> cohérent :

Composant	Style
.main-header	Dégradé de texte bleu→violet, 2.8rem, poids 800
.section-header	Soulignement dégradé animé (pseudo-élément ::after)
.metric-card	Carte blanche, bord 1px #e5e7eb, barre colorée supérieure, hover translateY(-5px)
.user-info-card	Fond #f8fafc→#f1f5f9, radius 16px
.positive / .negative	Badges verts / rouges (KPI)
.stButton	Dégradé bleu→violet, radius 12px, ombre au hover
.divider	Ligne dégradée transparente→gris→transparente
Police : Inter avec fallbacks système.
Cohérence visuelle : toutes les pages partagent la même sidebar (logo, carte utilisateur, navigation, déconnexion).

6. Gestion des données
6.1 Source
Fichier Excel Data/MyUber1_ndhifa TOOL TOOL.xlsx (chemin relatif au dossier de l'app).

6.2 Features analytiques
Variable	Signification	Usage
Avg VTAT	Temps d'attente moyen (Vehicle Time to Arrival)	ACP, segmentation
Avg CTAT	Temps de trajet moyen (Customer Time to Arrival)	ACP, segmentation
Booking Value	Montant de la course	ACP, revenus
Ride Distance	Distance parcourue	ACP
Driver Ratings	Note chauffeur	ACP, satisfaction
Customer Rating	Note client	ACP, satisfaction
6.3 Prétraitement
Suppression des lignes avec valeurs manquantes sur les features.

StandardScaler (centrage-réduction) indispensable avant ACP.

@st.cache_data sur le chargement et le pipeline PCA/KMeans pour éviter les recalculs.

7. Bonnes pratiques observées
✅ Séparation UI / logique (fonctions dédiées par section : display_pca_metrics, display_factor_map, etc.).

✅ Mise en cache des traitements coûteux.

✅ Gestion d'erreurs robuste (imports, fichiers, API).

✅ Protection des pages par vérification de session.

✅ Design system cohérent et responsive (grilles CSS auto-fit).

✅ Feedback utilisateur (spinners, indicateur de frappe, messages d'erreur explicites).

8. Problèmes de sécurité & qualité à corriger
Priorité	Problème	Recommandation
🔴 Critique	Clé API Gemini en clair dans Ai_assistance.py	Déplacer dans .env / st.secrets, révoquer la clé exposée
🔴 Critique	Mots de passe : mécanisme de hachage inconnu (user_database.py absent)	Vérifier l'usage de bcrypt/hashlib + sel
🟠 Moyen	except: nus (sans exception nommée) dans Acceuil.py et ACP_H.py	Spécifier except Exception as e: et logger
🟠 Moyen	Chemins de pages incohérents (casse, préfixes numériques)	Unifier via une constante PAGES = {...}
🟠 Moyen	DT_S.py incomplet	Compléter le pipeline ML
🟡 Mineur	Caractères parasites na dans Ai_assistance.py	Supprimer
🟡 Mineur	CSS dupliqué sur chaque page	Factoriser dans un module styles.py importé
🟡 Mineur	setInterval(scrollToBottom, 500) en JS	Remplacer par un scroll déclenché sur événement
9. Guide d'installation et d'exécution
Prérequis
bash
pip install streamlit pandas numpy scikit-learn plotly seaborn matplotlib \
            google-generativeai openpyxl
Arborescence attendue
Placer home.py à la racine, les pages dans pages/, le fichier Excel dans Data/.

Lancement
bash
streamlit run home.py
Configuration recommandée (.streamlit/secrets.toml)
toml
GEMINI_API_KEY = "votre_cle_ici"
Puis dans le code :

python
GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
Identifiants de démonstration
Utilisateur : admin — Mot de passe : admin123

10. Feuille de route suggérée
Sécuriser : externaliser la clé API, auditer user_database.py.

Compléter DT_S.py et documenter Visualisation.py, modeling.py, settings.py.

Unifier la navigation (dictionnaire central des pages).

Factoriser le CSS dans components/styles.py.

Ajouter des tests sur les fonctions de prétraitement et le pipeline PCA/KMeans.

Persister l'historique de chat en base pour reprise de session.

Internationaliser les libellés (FR/EN) si l'outil doit être déployé au-delà du marché francophone.

11. Résumé exécutif
Uber Analytics Pro est une plateforme Streamlit complète et esthétiquement soignée qui combine :

un dashboard KPI orienté métier (4 cibles, 8 indicateurs),

une analyse non supervisée (ACP + K-Means) pour segmenter les courses en 3 profils,

un assistant IA Gemini contextualisé au domaine de la mobilité,

et un module de classification supervisée (arbre/RF) en cours de finalisation.
