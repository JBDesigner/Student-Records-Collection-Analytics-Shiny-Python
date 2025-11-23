# Application de collecte et d'analyse de données scolaires - Shiny Python

## Prérequis
- Python 3.10+ installé sur votre machine
- Pip installé

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt


## Lancer l'application
shiny run --reload app.py