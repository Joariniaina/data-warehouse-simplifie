# Data Warehouse Simplifié

Projet simulant un mini Data Warehouse pour un site e-commerce.  
Contient des tables Utilisateurs, Produits et Commandes, et permet de calculer des KPI (ventes totales, commandes par utilisateur, produits les plus vendus).

## Technologies
- Python 3.11
- pandas
- SQLite ou PostgreSQL
- matplotlib / seaborn

## Structure
- `data/` : fichiers CSV simulant les tables
- `sql/` : scripts SQL pour créer et remplir les tables
- `notebooks/` : visualisations et analyses
- `src/` : scripts Python pour ETL et analyse

## Usage
1. Charger les données avec `sql/insert_data.sql` dans votre DB.
2. Exécuter `src/main.py` pour calculer les KPI.
3. Visualiser dans `notebooks/analyse_dashboard.ipynb`.
