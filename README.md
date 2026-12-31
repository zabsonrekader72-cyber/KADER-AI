# KADER AI

Application web de départ pour un assistant d'analyse sportive.

## Déploiement Render
- Runtime : Python
- Build command : `pip install -r requirements.txt`
- Start command : `uvicorn main:app --host 0.0.0.0 --port $PORT`

Le fichier `render.yaml` contient également cette configuration.

## Routes
- `/` : interface web
- `/api/status` : état du service
- `/api/analyze` : rapport d'analyse initial à partir du contexte fourni

## Limites actuelles
Cette version ne dispose pas encore de flux de scores/calendriers en direct, de statistiques sportives externes, ni d'un fournisseur de modèle IA. Elle ne doit pas être présentée comme une source de prédictions fiables. Les intégrations de données devront être ajoutées avec des clés API conservées dans les variables d'environnement Render, jamais dans le code source.
