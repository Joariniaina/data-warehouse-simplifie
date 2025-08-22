import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Charger les données
utilisateurs = pd.read_csv("../data/utilisateurs.csv")
produits = pd.read_csv("../data/produits.csv")
commandes = pd.read_csv("../data/commandes.csv")

# Fusionner pour calculer les ventes
df = commandes.merge(utilisateurs, left_on="utilisateur_id", right_on="id") \
              .merge(produits, left_on="produit_id", right_on="id", suffixes=('_user','_prod'))

# KPI 1: Ventes totales
ventes_totales = (df['quantite'] * df['prix']).sum()
print("Ventes totales:", ventes_totales)

# KPI 2: Commandes par utilisateur
commandes_par_user = df.groupby('nom').size().reset_index(name='nb_commandes')
print(commandes_par_user)

# KPI 3: Produits les plus vendus
produits_vendus = df.groupby('nom_prod')['quantite'].sum().reset_index().sort_values(by='quantite', ascending=False)
print(produits_vendus)

# Visualisation
sns.barplot(data=commandes_par_user, x='nom', y='nb_commandes')
plt.title("Commandes par utilisateur")
plt.show()
