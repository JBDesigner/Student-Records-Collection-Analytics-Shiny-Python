# 🏗️ Application de suivi de projets - Génie Civil (Shiny Python)

Application web interactive pour le suivi et l'analyse de projets de Génie Civil.

## Fonctionnalités

- **Saisie de projets** : Enregistrement des informations clés (nom, localisation, type de travaux, surface, volume béton, budget, avancement, statut, responsable)
- **Tableau de bord** : Visualisation de tous les projets en cours
- **Statistiques globales** : Nombre de projets, budget total, surface totale, volume de béton, avancement moyen
- **Graphiques interactifs** :
  - Répartition par type de travaux (camembert)
  - Avancement des projets par statut (barres)

## Prérequis
- Python 3.10+ installé sur votre machine
- Pip installé

## Installation

```bash
# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

## Lancer l'application
```bash
shiny run --reload app.py
```