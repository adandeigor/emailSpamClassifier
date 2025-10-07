# Guide de déploiement sur Render

## Prérequis

- Un compte GitHub
- Un compte Render (gratuit) : https://render.com

## Étapes de déploiement

### 1. Préparer le dépôt Git

```bash
# Initialiser le dépôt Git (si ce n'est pas déjà fait)
git init

# Ajouter tous les fichiers
git add .

# Créer le premier commit
git commit -m "Initial commit: Email spam classifier with ML model and API"

# Créer un dépôt sur GitHub et le lier
git remote add origin https://github.com/VOTRE_USERNAME/email-spam-classifier.git
git branch -M main
git push -u origin main
```

### 2. Déployer sur Render

#### Option A : Déploiement automatique avec render.yaml

1. Connectez-vous à [Render](https://render.com)
2. Cliquez sur "New +" → "Blueprint"
3. Connectez votre dépôt GitHub
4. Render détectera automatiquement le fichier `render.yaml`
5. Cliquez sur "Apply" pour déployer

#### Option B : Déploiement manuel

1. Connectez-vous à [Render](https://render.com)
2. Cliquez sur "New +" → "Web Service"
3. Connectez votre dépôt GitHub
4. Configurez les paramètres :

   **Build & Deploy:**
   - **Name:** `email-spam-classifier-api`
   - **Region:** Choisissez la région la plus proche
   - **Branch:** `main`
   - **Root Directory:** Laissez vide
   - **Runtime:** `Node`
   - **Build Command:**
     ```bash
     cd backend && npm install && cd ../ml_model && pip install -r requirements.txt && python3 -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
     ```
   - **Start Command:**
     ```bash
     cd backend && node app.js
     ```

   **Environment Variables:**
   - `NODE_ENV` = `production`
   - `PORT` = `5000` (ou laissez Render le définir automatiquement)
   - `PYTHON_PATH` = `python3`

5. Cliquez sur "Create Web Service"

### 3. Vérifier le déploiement

Une fois le déploiement terminé, Render vous fournira une URL (ex: `https://email-spam-classifier-api.onrender.com`).

Testez les endpoints :

```bash
# Vérifier l'état de l'API
curl https://votre-app.onrender.com/api/health

# Faire une prédiction
curl -X POST https://votre-app.onrender.com/api/predict \
  -H "Content-Type: application/json" \
  -d '{"email": "Congratulations! You won $1000!"}'

# Récupérer les statistiques du modèle
curl https://votre-app.onrender.com/api/model/stats
```

## Notes importantes

### Plan gratuit de Render

- Le service s'endort après 15 minutes d'inactivité
- Le premier démarrage après inactivité peut prendre 30-60 secondes
- 750 heures gratuites par mois

### Optimisations pour la production

1. **Ajouter un système de cache** pour les prédictions fréquentes
2. **Implémenter une limitation de débit** (rate limiting)
3. **Ajouter une authentification** pour sécuriser l'API
4. **Monitorer les performances** avec des outils comme Sentry
5. **Mettre en place des logs structurés**

### Mise à jour du modèle

Pour mettre à jour le modèle en production :

1. Réentraînez le modèle localement
2. Committez les nouveaux fichiers du modèle
3. Poussez vers GitHub
4. Render redéploiera automatiquement

```bash
cd ml_model
python3 train_model.py
git add model/
git commit -m "Update ML model"
git push
```

## Dépannage

### Le build échoue

- Vérifiez que toutes les dépendances sont listées dans `requirements.txt` et `package.json`
- Vérifiez les logs de build dans le dashboard Render

### Le service ne démarre pas

- Vérifiez les logs de runtime dans le dashboard Render
- Assurez-vous que le port est correctement configuré
- Vérifiez que le modèle est bien présent dans le dossier `ml_model/model/`

### Erreurs de prédiction

- Vérifiez que les ressources NLTK sont bien téléchargées
- Vérifiez que le modèle est correctement chargé au démarrage

## Support

Pour toute question ou problème, consultez :
- Documentation Render : https://render.com/docs
- Documentation du projet : README.md
