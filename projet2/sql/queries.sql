-- Total des ventes
SELECT SUM(p.prix * c.quantite) AS ventes_totales
FROM commandes c
JOIN produits p ON c.produit_id = p.id;

-- Commandes par utilisateur
SELECT u.nom, COUNT(*) AS nb_commandes
FROM commandes c
JOIN utilisateurs u ON c.utilisateur_id = u.id
GROUP BY u.nom;

-- Produits les plus vendus
SELECT p.nom, SUM(c.quantite) AS total_vendu
FROM commandes c
JOIN produits p ON c.produit_id = p.id
GROUP BY p.nom
ORDER BY total_vendu DESC;
