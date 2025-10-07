#!/bin/bash

# Script de test pour l'API de classification d'emails

API_URL="${1:-http://localhost:5000}"

echo "🧪 Test de l'API Email Spam Classifier"
echo "URL de l'API: $API_URL"
echo ""

# Test 1: Health check
echo "📋 Test 1: Health Check"
echo "GET $API_URL/api/health"
curl -s "$API_URL/api/health" | python3 -m json.tool
echo -e "\n"

# Test 2: Prédiction - Email spam
echo "📋 Test 2: Prédiction - Email SPAM"
echo "POST $API_URL/api/predict"
curl -s -X POST "$API_URL/api/predict" \
  -H "Content-Type: application/json" \
  -d '{"email": "Congratulations! You have won $1000. Click here to claim your prize now!"}' \
  | python3 -m json.tool
echo -e "\n"

# Test 3: Prédiction - Email légitime
echo "📋 Test 3: Prédiction - Email LÉGITIME"
echo "POST $API_URL/api/predict"
curl -s -X POST "$API_URL/api/predict" \
  -H "Content-Type: application/json" \
  -d '{"email": "Hey, are we still meeting for coffee tomorrow at 3pm?"}' \
  | python3 -m json.tool
echo -e "\n"

# Test 4: Statistiques du modèle
echo "📋 Test 4: Statistiques du modèle"
echo "GET $API_URL/api/model/stats"
curl -s "$API_URL/api/model/stats" | python3 -m json.tool
echo -e "\n"

# Test 5: Erreur - Email manquant
echo "📋 Test 5: Test d'erreur - Email manquant"
echo "POST $API_URL/api/predict"
curl -s -X POST "$API_URL/api/predict" \
  -H "Content-Type: application/json" \
  -d '{}' \
  | python3 -m json.tool
echo -e "\n"

echo "✅ Tests terminés!"
