#!/bin/bash

# Script de déploiement pour Render

echo "🚀 Démarrage du processus de déploiement..."

# Vérifier si Python est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé. Veuillez installer Python 3.7 ou supérieur."
    exit 1
fi

# Vérifier si Node.js est installé
if ! command -v node &> /dev/null; then
    echo "❌ Node.js n'est pas installé. Veuillez installer Node.js 14 ou supérieur."
    exit 1
fi

# Vérifier si npm est installé
if ! command -v npm &> /dev/null; then
    echo "❌ npm n'est pas installé. Veuillez installer npm."
    exit 1
fi

# Vérifier si les dossiers nécessaires existent
if [ ! -d "ml_model" ] || [ ! -d "backend" ]; then
    echo "❌ La structure du projet est incorrecte. Assurez-vous que les dossiers 'ml_model' et 'backend' existent."
    exit 1
fi

echo "🔍 Vérification de l'environnement Python..."
cd ml_model

# Créer un environnement virtuel s'il n'existe pas
if [ ! -d "venv" ]; then
    echo "🧠 Création d'un environnement virtuel Python..."
    python3 -m venv venv
fi

# Activer l'environnement virtuel
echo "🔌 Activation de l'environnement virtuel..."
source venv/bin/activate  # Sur Linux/macOS
# Sur Windows, utilisez: .\venv\Scripts\activate

# Installer les dépendances Python
echo "📦 Installation des dépendances Python..."
pip install --upgrade pip
pip install -r requirements.txt

# Télécharger les ressources NLTK
echo "🔍 Téléchargement des ressources NLTK..."
python -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"

# Entraîner le modèle s'il n'existe pas
if [ ! -f "model/email_classifier.joblib" ]; then
    echo "🤖 Entraînement du modèle de classification..."
    python train_model.py
else
    echo "✅ Modèle déjà entraîné. Pour le réentraîner, supprimez le dossier 'model'."
fi

# Désactiver l'environnement virtuel
deactivate

# Installer les dépendances Node.js
echo "📦 Installation des dépendances Node.js..."
cd ../backend
npm install

# Créer le fichier .env s'il n'existe pas
if [ ! -f ".env" ]; then
    echo "⚙️  Création du fichier .env..."
    cp .env.example .env
    echo "ℹ️  Veuillez configurer le fichier .env avec vos paramètres."
fi

echo "🚀 Démarrage du serveur en mode développement..."
npm run dev

echo "✅ Déploiement terminé ! Le serveur est en cours d'exécution."
echo "🌐 Accédez à l'API à l'adresse: http://localhost:5000"
echo "📚 Consultez la documentation de l'API à: http://localhost:5000/api-docs"
