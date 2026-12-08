# pages/user_database.py
import streamlit as st
import hashlib
from datetime import datetime
import pandas as pd
import os
from pathlib import Path

class UserDatabase:
    def __init__(self):
        self.excel_file = "users_data.xlsx"
        self.init_database()
    
    def init_database(self):
        """Initialise la base de données depuis Excel ou crée un nouveau fichier"""
        if not os.path.exists(self.excel_file):
            # Créer un DataFrame initial avec l'admin
            admin_data = {
                'username': ['admin'],
                'password': [self.hash_password('admin123')],
                'full_name': ['Administrator'],
                'email': ['admin@uberanalytics.com'],
                'created_at': [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
                'last_login': [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
                'role': ['admin']
            }
            df = pd.DataFrame(admin_data)
            df.to_excel(self.excel_file, index=False)
        
        # Charger dans session_state
        if 'users_db' not in st.session_state:
            self.load_from_excel()
    
    def load_from_excel(self):
        """Charge les utilisateurs depuis Excel vers session_state"""
        try:
            df = pd.read_excel(self.excel_file)
            users_dict = {}
            for _, row in df.iterrows():
                users_dict[row['username']] = {
                    'password': row['password'],
                    'full_name': row['full_name'],
                    'email': row['email'],
                    'created_at': row['created_at'],
                    'last_login': row['last_login'],
                    'role': row['role']
                }
            st.session_state.users_db = users_dict
        except Exception as e:
            st.error(f"Erreur lors du chargement des utilisateurs: {e}")
            # Base de données par défaut
            st.session_state.users_db = {
                'admin': {
                    'password': self.hash_password('admin123'),
                    'full_name': 'Administrator',
                    'email': 'admin@uberanalytics.com',
                    'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'last_login': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'role': 'admin'
                }
            }
    
    def save_to_excel(self):
        """Sauvegarde session_state vers Excel"""
        try:
            users_list = []
            for username, data in st.session_state.users_db.items():
                user_data = {
                    'username': username,
                    'password': data['password'],
                    'full_name': data['full_name'],
                    'email': data['email'],
                    'created_at': data['created_at'],
                    'last_login': data['last_login'],
                    'role': data['role']
                }
                users_list.append(user_data)
            
            df = pd.DataFrame(users_list)
            df.to_excel(self.excel_file, index=False)
            return True
        except Exception as e:
            st.error(f"Erreur lors de la sauvegarde: {e}")
            return False
    
    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username, password, full_name, email):
        # Validation des entrées
        if username in st.session_state.users_db:
            return False, "Ce nom d'utilisateur existe déjà"
        
        if len(password) < 6:
            return False, "Le mot de passe doit contenir au moins 6 caractères"
        
        if '@' not in email or '.' not in email:
            return False, "Email invalide"
        
        # Ajouter l'utilisateur
        hashed_password = self.hash_password(password)
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        st.session_state.users_db[username] = {
            'password': hashed_password,
            'full_name': full_name,
            'email': email,
            'created_at': current_time,
            'last_login': current_time,
            'role': 'user'
        }
        
        # Sauvegarder dans Excel
        if self.save_to_excel():
            return True, "Compte créé avec succès !"
        else:
            return False, "Erreur lors de la sauvegarde du compte"
    
    def login_user(self, username, password):
        if username not in st.session_state.users_db:
            return False, "Nom d'utilisateur ou mot de passe incorrect"
        
        user = st.session_state.users_db[username]
        hashed_password = self.hash_password(password)
        
        if user['password'] != hashed_password:
            return False, "Nom d'utilisateur ou mot de passe incorrect"
        
        # Mettre à jour la dernière connexion
        user['last_login'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Sauvegarder
        self.save_to_excel()
        return True, "Connexion réussie !"
    
    def get_user_info(self, username):
        if username in st.session_state.users_db:
            user = st.session_state.users_db[username].copy()
            user.pop('password', None)
            return user
        return None
    
    def get_all_users(self):
        """Retourne tous les utilisateurs (pour l'admin)"""
        users = []
        for username, data in st.session_state.users_db.items():
            user_info = {
                'username': username,
                'full_name': data['full_name'],
                'email': data['email'],
                'created_at': data['created_at'],
                'last_login': data['last_login'],
                'role': data['role']
            }
            users.append(user_info)
        return users