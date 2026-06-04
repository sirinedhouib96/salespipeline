# Document de spécification du produit (PRD) : Pipeline de traitement de fichiers CSV de ventes

## Contexte
Le pipeline est conçu pour traiter des fichiers CSV contenant les enregistrements de ventes. Chaque entrée du fichier comprend des informations sur la date de la vente, le produit vendu, la quantité vendue, le prix unitaire, et la région de vente. L'objectif principal est d'assurer la qualité des données, de calculer le chiffre d'affaires (CA) par produit et par région, et de détecter les anomalies dans les données de ventes.

## Description du pipeline
Le pipeline doit :
1. Nettoyer les données invalides.
2. Calculer le CA par produit et par région.
3. Détecter les anomalies dans les données de ventes.

## User Stories

### US1: Nettoyage des Données
- **En tant que** système,
- **Je veux** assurer que toutes les données des fichiers CSV sont valides et cohérentes,
- **Afin que** je puisse garantir la qualité des informations traitées.

**Critères d'acceptation**
- Les lignes avec des valeurs manquantes ou incorrectes dans les colonnes 'date', 'produit', 'quantite', 'prix_unitaire', et 'region' doivent être rejetées ou corrigées selon les règles de validation prédéfinies.

### US2: Calcul du CA
- **En tant que** analyste,
- **Je veux** obtenir le chiffre d'affaires total par produit et par région,
- **Afin que** je puisse évaluer les performances des ventes.

**Critères d'acceptation**
- Un résumé du chiffre d'affaires doit être généré et inclure le CA par produit et par région sous forme de tableau.

### US3: Détection des Anomalies
- **En tant que** gestionnaire,
- **Je veux** identifier les anomalies dans les données de ventes,
- **Afin que** je puisse investiguer et résoudre les problèmes potentiels.

**Critères d'acceptation**
- Les anomalies doivent être listées avec les détails nécessaires pour les enquêter, comme les valeurs aberrantes de quantités ou de prix unitaires.

## Règles de Gestion
- Les dates doivent être au format valide (e.g., YYYY-MM-DD).
- Les noms de produits doivent être cohérents et préexistants dans la base de données des produits.
- La quantité et le prix unitaire doivent être des valeurs numériques positives.
- Les régions doivent être conformes aux régions définies dans la base de données de l'entreprise.

## Détection des Anomalies
- Les ventes avec des quantités ou des prix unitaires supérieur à deux fois l'écart type par rapport à la moyenne historique sont considérées comme des anomalies.

Ce document servira de référence pour l'équipe de développement dans la construction et l'amélioration du pipeline de traitement de données de ventes.