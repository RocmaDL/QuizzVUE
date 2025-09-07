# Gestionnaire de Questionnaires

Une application web complète permettant de créer, gérer et organiser des questionnaires avec leurs questions associées.

## 🎯 Présentation du projet

Cette application est construite avec une architecture client-serveur moderne :

- **Backend** : API REST développée avec Flask (Python)
- **Frontend** : Interface utilisateur réactive avec Vue.js 3
- **Base de données** : SQLite pour le stockage des données

### Fonctionnalités principales

- ✅ Création et gestion de questionnaires
- ✅ Ajout, modification et suppression de questions
- ✅ Interface utilisateur intuitive et responsive
- ✅ API REST complète pour toutes les opérations CRUD
- ✅ Synchronisation temps réel entre le client et le serveur

## 🏗️ Architecture du projet

```
TP-NOTE-ARCHI-LOGICIEL-fixouille2/
├── Client/
│   └── projettodos/          # Application Vue.js
│       ├── src/
│       │   ├── App.vue       # Composant principal
│       │   ├── components/
│       │   │   ├── Question.vue      # Composant question
│       │   │   └── Questionnaire.vue # Composant questionnaire
│       │   └── main.js       # Point d'entrée
│       └── package.json
└── Serveur/
    └── todo/                 # API Flask
        ├── app.py           # Configuration Flask
        ├── models.py        # Modèles de données
        ├── views.py         # Routes API
        └── commands.py      # Commandes CLI
```

## 🚀 Installation et démarrage

### Prérequis

- Python 3.8+
- Node.js 16+
- npm ou yarn

### Backend (Flask)

1. Accédez au dossier serveur :

```bash
cd Serveur
```

2. Créez un environnement virtuel :

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

3. Installez les dépendances :

```bash
pip install flask flask-sqlalchemy flask-cors python-dotenv
```

4. Initialisez la base de données :

```bash
flask syncdb
```

5. Démarrez le serveur :

```bash
flask run
```

Le serveur sera accessible sur `http://127.0.0.1:5000`

### Frontend (Vue.js)

1. Accédez au dossier client :

```bash
cd Client/projettodos
```

2. Installez les dépendances :

```bash
npm install
```

3. Démarrez le serveur de développement :

```bash
npm run dev
```

L'application sera accessible sur `http://localhost:5173`

## 🎨 Interface utilisateur

### Vue d'ensemble

L'interface est divisée en deux colonnes principales :

#### Colonne gauche - Gestion des questionnaires

- **Liste des questionnaires** : Affichage de tous les questionnaires disponibles
- **Ajout de questionnaire** : Champ de saisie avec bouton "Ajouter Questionnaire"
- **Actions par questionnaire** :
  - 🗑️ **Supprimer** : Suppression définitive du questionnaire
  - ✏️ **Modifier** : Édition inline du nom du questionnaire
- **Sélection active** : Le questionnaire sélectionné est mis en évidence avec une bordure

#### Colonne droite - Gestion des questions

- **Liste des questions** : Questions du questionnaire sélectionné
- **Ajout de question** : Champ de saisie avec bouton "Ajouter Question"
- **Actions par question** :
  - 🗑️ **Supprimer** : Suppression de la question
  - ✏️ **Modifier** : Édition inline du titre de la question
- **Informations affichées** : Titre et type de chaque question

### Workflow utilisateur

1. **Sélection d'un questionnaire** : Cliquez sur un questionnaire dans la liste de gauche
2. **Visualisation des questions** : Les questions s'affichent automatiquement à droite
3. **Ajout de contenu** : Utilisez les champs de saisie en haut de chaque colonne
4. **Modification** : Cliquez sur "Modifier" pour éditer inline
5. **Suppression** : Utilisez les boutons "Supprimer" pour retirer des éléments

## 🔧 API Endpoints

### Questionnaires

- `GET /quiz/api/v1.0/questionnaires/` - Liste tous les questionnaires
- `POST /quiz/api/v1.0/questionnaires/` - Crée un nouveau questionnaire
- `GET /quiz/api/v1.0/questionnaires/{id}` - Récupère un questionnaire spécifique
- `PUT /quiz/api/v1.0/questionnaires/{id}` - Met à jour un questionnaire
- `DELETE /quiz/api/v1.0/questionnaires/{id}` - Supprime un questionnaire

### Questions

- `GET /quiz/api/v1.0/questionnaires/{id}/questions/` - Liste les questions d'un questionnaire
- `POST /quiz/api/v1.0/questionnaires/{id}/questions/` - Ajoute une question
- `GET /quiz/api/v1.0/questionnaires/{id}/questions/{question_id}` - Récupère une question
- `PUT /quiz/api/v1.0/questionnaires/{id}/questions/{question_id}` - Met à jour une question
- `DELETE /quiz/api/v1.0/questionnaires/{id}/questions/{question_id}` - Supprime une question

## 🗃️ Modèles de données

### Questionnaire

```python
{
  "id": int,
  "name": string,
  "uri": string
}
```

### Question

```python
{
  "id": int,
  "title": string,
  "questionType": string,
  "questionnaire_id": int,
  "uri": string
}
```

## 🛠️ Technologies utilisées

### Backend

- **Flask** - Framework web Python
- **SQLAlchemy** - ORM pour la base de données
- **Flask-CORS** - Gestion des CORS
- **SQLite** - Base de données légère

### Frontend

- **Vue.js 3** - Framework JavaScript réactif
- **Vite** - Outil de build moderne
- **Bootstrap 5** - Framework CSS pour le styling
- **Fetch API** - Communication avec l'API

## 📝 Notes de développement

- L'application utilise CORS pour permettre la communication entre le frontend (port 5173) et le backend (port 5000)
- La base de données SQLite est automatiquement créée avec des données de test via la commande `flask syncdb`
- Le projet suit une architecture RESTful avec séparation claire des responsabilités
- Interface responsive adaptée aux écrans de différentes tailles

## Auteurs

- [RocmaDL](https://www.github.com/RocmaDL)
