# Image de base légère
FROM python:3.9-slim

# Dossier de travail dans le conteneur
WORKDIR /app

# Copie des fichiers et installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Commande de démarrage
CMD ["python", "app.py"]