CREATE TABLE utilisateurs (
    id INT PRIMARY KEY,
    nom VARCHAR(50),
    email VARCHAR(50)
);

CREATE TABLE produits (
    id INT PRIMARY KEY,
    nom VARCHAR(50),
    categorie VARCHAR(50),
    prix FLOAT
);

CREATE TABLE commandes (
    id INT PRIMARY KEY,
    utilisateur_id INT,
    produit_id INT,
    quantite INT,
    date DATE,
    FOREIGN KEY(utilisateur_id) REFERENCES utilisateurs(id),
    FOREIGN KEY(produit_id) REFERENCES produits(id)
);
