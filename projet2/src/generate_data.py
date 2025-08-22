import pandas as pd
from datetime import datetime, timedelta
import random

# Générer utilisateurs
utilisateurs = pd.DataFrame({
    "id": range(1, 6),
    "nom": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "email": ["alice@example.com", "bob@example.com", "charlie@example.com",
              "david@example.com", "eva@example.com"]
})
utilisateurs.to_csv("../data/utilisateurs.csv", index=False)

# Générer produits
produits = pd.DataFrame({
    "id": range(1, 6),
    "nom": ["Laptop", "Mouse", "Keyboard", "Smartphone", "Tablet"],
    "categorie": ["Informatique", "Informatique", "Informatique", "Electronique", "Electronique"],
    "prix": [1200, 20, 35, 800, 400]
})
produits.to_csv("../data/produits.csv", index=False)

# Générer commandes
commandes = []
for i in range(1, 11):
    commandes.append({
        "id": i,
        "utilisateur_id": random.randint(1, 5),
        "produit_id": random.randint(1, 5),
        "quantite": random.randint(1, 3),
        "date": (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
    })
pd.DataFrame(commandes).to_csv("../data/commandes.csv", index=False)
