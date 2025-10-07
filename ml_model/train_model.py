import pandas as pd
import numpy as np
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import (
    accuracy_score, classification_report, 
    confusion_matrix, roc_auc_score, roc_curve
)
import joblib
import os
import json
import matplotlib.pyplot as plt
import seaborn as sns

# Téléchargement des ressources NLTK (silencieux si déjà présentes)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

try:
    nltk.data.find('corpora/omw-1.4')
except LookupError:
    nltk.download('omw-1.4', quiet=True)

class EmailClassifier:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=5000, 
            stop_words=stopwords.words('english'),
            ngram_range=(1, 2)
        )
        self.model = MultinomialNB(alpha=0.1)
        self.lemmatizer = WordNetLemmatizer()
        
    def preprocess_text(self, text):
        # Convertir en minuscules
        text = str(text).lower()
        # Supprimer les caractères spéciaux et les chiffres
        text = re.sub(r'[^a-zA-Z\s]', '', text, re.I|re.A)
        # Tokenization
        tokens = text.split()
        # Suppression des stopwords et lemmatisation
        tokens = [self.lemmatizer.lemmatize(word) for word in tokens 
                 if word not in stopwords.words('english') and len(word) > 2]
        return ' '.join(tokens)
    
    def train(self, X, y):
        # Prétraitement des données
        print("Preprocessing data...")
        X_processed = [self.preprocess_text(text) for text in X]
        
        # Vectorisation
        print("Vectorizing data...")
        X_vec = self.vectorizer.fit_transform(X_processed)
        
        # Entraînement du modèle
        print("Training model...")
        self.model.fit(X_vec, y)
        
        # Évaluation
        y_pred = self.model.predict(X_vec)
        y_pred_proba = self.model.predict_proba(X_vec)[:, 1]
        
        # Métriques d'évaluation
        accuracy = accuracy_score(y, y_pred)
        roc_auc = roc_auc_score(y, y_pred_proba)
        cm = confusion_matrix(y, y_pred)
        fpr, tpr, thresholds = roc_curve(y, y_pred_proba)
        
        print(f"Training Accuracy: {accuracy:.4f}")
        print(f"ROC AUC Score: {roc_auc:.4f}")
        print("\nClassification Report:")
        print(classification_report(y, y_pred))
        print("\nConfusion Matrix:")
        print(cm)
        
        # Sauvegarde des métriques
        metrics = {
            'accuracy': float(accuracy),
            'roc_auc': float(roc_auc),
            'confusion_matrix': cm.tolist(),
            'fpr': fpr.tolist(),
            'tpr': tpr.tolist(),
            'classification_report': classification_report(y, y_pred, output_dict=True)
        }
        
        return metrics
    
    def save_model(self, model_dir='model'):
        """Sauvegarde le modèle et le vectoriseur"""
        if not os.path.exists(model_dir):
            os.makedirs(model_dir)
            
        joblib.dump(self.model, os.path.join(model_dir, 'email_classifier.joblib'))
        joblib.dump(self.vectorizer, os.path.join(model_dir, 'tfidf_vectorizer.joblib'))
        
        print(f"Model and vectorizer saved to {model_dir}")
    
    @classmethod
    def load_model(cls, model_dir='model'):
        """Charge un modèle sauvegardé"""
        classifier = cls()
        classifier.model = joblib.load(os.path.join(model_dir, 'email_classifier.joblib'))
        classifier.vectorizer = joblib.load(os.path.join(model_dir, 'tfidf_vectorizer.joblib'))
        return classifier
    
    def predict(self, emails):
        """Fait des prédictions sur de nouveaux emails"""
        if isinstance(emails, str):
            emails = [emails]
            
        emails_processed = [self.preprocess_text(email) for email in emails]
        emails_vec = self.vectorizer.transform(emails_processed)
        predictions = self.model.predict(emails_vec)
        probabilities = self.model.predict_proba(emails_vec)
        
        results = []
        for email, pred, prob in zip(emails, predictions, probabilities):
            results.append({
                'email': email,
                'is_spam': bool(pred),
                'spam_probability': float(prob[1]),
                'ham_probability': float(prob[0])
            })
            
        return results[0] if len(results) == 1 else results

def train_and_save_model(data_path='../data/email.csv', model_dir='model'):
    # Chargement des données
    print(f"Loading data from {data_path}...")
    df = pd.read_csv(data_path, encoding='latin-1')
    
    # Afficher les colonnes pour déboguer
    print(f"Colonnes trouvées: {df.columns.tolist()}")
    
    # Nettoyage des données - adapter selon les colonnes réelles
    if 'Category' in df.columns and 'Message' in df.columns:
        df = df[['Category', 'Message']].rename(columns={'Category': 'label', 'Message': 'text'})
    elif 'v1' in df.columns and 'v2' in df.columns:
        df = df[['v1', 'v2']].rename(columns={'v1': 'label', 'v2': 'text'})
    else:
        raise ValueError(f"Colonnes attendues non trouvées. Colonnes disponibles: {df.columns.tolist()}")
    
    # Supprimer les lignes avec des valeurs manquantes
    print(f"Nombre de lignes avant nettoyage: {len(df)}")
    df = df.dropna(subset=['label', 'text'])
    print(f"Nombre de lignes après suppression des NaN: {len(df)}")
    
    # Normaliser les labels (minuscules et strip)
    df['label'] = df['label'].str.lower().str.strip()
    
    # Afficher les valeurs uniques de label pour déboguer
    print(f"Valeurs uniques dans 'label': {df['label'].unique()}")
    
    # Mapper les labels
    df['label'] = df['label'].map({'ham': 0, 'spam': 1})
    
    # Vérifier s'il reste des NaN après le mapping
    nan_count = df['label'].isna().sum()
    if nan_count > 0:
        print(f"⚠️  Attention: {nan_count} lignes avec des labels non reconnus seront supprimées")
        df = df.dropna(subset=['label'])
        print(f"Nombre de lignes après nettoyage final: {len(df)}")
    
    # Convertir les labels en entiers
    df['label'] = df['label'].astype(int)
    
    # Initialisation et entraînement du modèle
    classifier = EmailClassifier()
    metrics = classifier.train(df['text'], df['label'])
    
    # Sauvegarde du modèle
    classifier.save_model(model_dir)
    
    # Sauvegarde des métriques
    with open(os.path.join(model_dir, 'metrics.json'), 'w') as f:
        json.dump(metrics, f, indent=4)
    
    # Visualisation des performances
    plot_metrics(metrics, model_dir)
    
    return classifier

def plot_metrics(metrics, output_dir):
    """Crée des visualisations des métriques du modèle"""
    # Création du répertoire de sortie s'il n'existe pas
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Courbe ROC
    plt.figure(figsize=(10, 6))
    plt.plot([0, 1], [0, 1], 'k--')
    plt.plot(metrics['fpr'], metrics['tpr'], label='ROC curve (area = %0.2f)' % metrics['roc_auc'])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Receiver Operating Characteristic (ROC) Curve')
    plt.legend(loc='lower right')
    plt.savefig(os.path.join(output_dir, 'roc_curve.png'))
    plt.close()
    
    # Matrice de confusion
    cm = metrics['confusion_matrix']
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Ham', 'Spam'], 
                yticklabels=['Ham', 'Spam'])
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.title('Confusion Matrix')
    plt.savefig(os.path.join(output_dir, 'confusion_matrix.png'))
    plt.close()

if __name__ == "__main__":
    # Chemin vers les données (à ajuster selon votre structure de projet)
    data_path = os.path.join('..', 'data', 'email.csv')
    
    # Entraînement et sauvegarde du modèle
    classifier = train_and_save_model(data_path)
    
    # Exemple de prédiction
    test_emails = [
        "Free entry in 2 a wkly comp to win FA Cup final tkts 21st May 2005.",
        "Hey, how about a coffee tomorrow?"
    ]
    
    print("\nTest Predictions:")
    for email in test_emails:
        result = classifier.predict(email)
        print(f"\nEmail: {email[:100]}...")
        print(f"Is Spam: {result['is_spam']} (Confidence: {result['spam_probability']*100:.2f}%)")
