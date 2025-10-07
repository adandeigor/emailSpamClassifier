import sys
import json
import os

# Debug: Log de démarrage
print("DEBUG: Script predict.py démarré", file=sys.stderr)

# Ajouter le répertoire courant au path pour les imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
print("DEBUG: Path configuré", file=sys.stderr)

try:
    print("DEBUG: Tentative d'import de EmailClassifier", file=sys.stderr)
    from train_model import EmailClassifier
    print("DEBUG: EmailClassifier importé avec succès", file=sys.stderr)
except ImportError as e:
    print(f"DEBUG: Erreur d'import: {str(e)}", file=sys.stderr)
    error_result = {
        'error': f'Import error: {str(e)}',
        'message': 'Failed to import EmailClassifier. Make sure all dependencies are installed.'
    }
    print(json.dumps(error_result), file=sys.stderr)
    sys.exit(1)

if __name__ == "__main__":
    try:
        print("DEBUG: Entrée dans __main__", file=sys.stderr)
        # Lire l'email depuis les arguments de ligne de commande
        if len(sys.argv) < 2:
            print("DEBUG: Arguments manquants", file=sys.stderr)
            error_result = {
                'error': 'Missing argument',
                'message': 'Usage: python predict.py <email_text>'
            }
            print(json.dumps(error_result), file=sys.stderr)
            sys.exit(1)
        
        email_text = ' '.join(sys.argv[1:])
        print(f"DEBUG: Email reçu: {email_text[:50]}...", file=sys.stderr)
        
        # Charger le modèle
        model_dir = os.path.join(os.path.dirname(__file__), 'model')
        print(f"DEBUG: Répertoire du modèle: {model_dir}", file=sys.stderr)
        
        if not os.path.exists(model_dir):
            print("DEBUG: Modèle non trouvé", file=sys.stderr)
            error_result = {
                'error': 'Model not found',
                'message': f'Model directory not found at {model_dir}. Please train the model first.'
            }
            print(json.dumps(error_result), file=sys.stderr)
            sys.exit(1)
        
        print("DEBUG: Chargement du modèle...", file=sys.stderr)
        model = EmailClassifier.load_model(model_dir)
        print("DEBUG: Modèle chargé", file=sys.stderr)
        
        # Faire la prédiction
        print("DEBUG: Prédiction en cours...", file=sys.stderr)
        result = model.predict(email_text)
        print("DEBUG: Prédiction terminée", file=sys.stderr)
        
        # Afficher le résultat au format JSON
        print(json.dumps(result))
        
    except Exception as e:
        error_result = {
            'error': str(e),
            'message': 'An error occurred during prediction',
            'type': type(e).__name__
        }
        print(json.dumps(error_result), file=sys.stderr)
        sys.exit(1)
