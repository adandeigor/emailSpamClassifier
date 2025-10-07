# Email Spam Classifier

Ce projet est un système de classification d'emails (spam/ham) utilisant le machine learning avec une API RESTful construite avec Node.js/Express.

## Structure du projet

```
emailSpamClassifier/
├── backend/              # Serveur Node.js/Express
│   ├── models/           # Modèles de données
│   ├── routes/           # Routes de l'API
│   ├── utils/            # Utilitaires
│   ├── app.js            # Point d'entrée du serveur
│   └── package.json
│
├── ml_model/             # Modèle de machine learning
│   ├── train_model.py    # Script d'entraînement
│   ├── predict.py        # Script de prédiction
│   ├── requirements.txt  # Dépendances Python
│   └── model/            # Modèle sauvegardé
│
└── README.md
```

## Prérequis

- Python 3.7+
- Node.js 14+
- npm ou yarn

## Installation

### 1. Configuration de l'environnement Python

```bash
# Se déplacer dans le dossier du modèle
cd ml_model

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
# Sur Windows:
.\venv\Scripts\activate
# Sur macOS/Linux:
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Télécharger les ressources NLTK
python -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

### 2. Configuration du backend Node.js

```bash
# Se déplacer dans le dossier backend
cd backend

# Installer les dépendances
npm install

# Créer un fichier .env
cp .env.example .env
```

## Utilisation

### 1. Entraînement du modèle

```bash
# Depuis le dossier ml_model
python train_model.py
```

### 2. Démarrer le serveur d'API

```bash
# Depuis le dossier backend
npm start
# ou en mode développement
npm run dev
```

L'API sera disponible à l'adresse : `http://localhost:5000`

## API Endpoints

- `GET /api/health` - Vérifier l'état de l'API
- `POST /api/predict` - Faire une prédiction sur un email
  - Body: `{ "email": "Votre texte d'email ici..." }`
- `GET /api/model/stats` - Obtenir les statistiques du modèle

## Exemple de requête

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"email": "Gagnez 1000€ maintenant! Cliquez ici!"}'
```

## Déploiement sur Render

Consultez le guide détaillé dans [DEPLOYMENT.md](DEPLOYMENT.md)

**Résumé rapide :**

1. Poussez votre code sur GitHub
2. Connectez votre dépôt à Render
3. Render détectera automatiquement le fichier `render.yaml`
4. Votre API sera déployée et accessible via une URL publique

**URL de l'API déployée :** `https://votre-app.onrender.com`

## Améliorations possibles

- Ajouter une interface utilisateur avec React/Vue.js
- Implémenter l'authentification pour sécuriser l'API
- Ajouter des tests unitaires et d'intégration
- Mettre en place un système de suivi des performances du modèle
- Implémenter un système de rétroaction pour améliorer le modèle avec de nouvelles données

## Licence

Ce projet est sous licence MIT.
# emailSpamClassifier
# emailSpamClassifier
