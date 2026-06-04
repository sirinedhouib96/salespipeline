# Architecture du pipeline de traitement de fichiers CSV de ventes

Cette architecture décrit les modules Python à développer pour le pipeline de traitement de fichiers CSV de ventes, ainsi que la structure des dossiers recommandée.

## Modules Python

### 1. Loader
- **Responsabilité**: Charger les fichiers CSV de ventes dans le système. Vérifier que le fichier est bien formé et peut être lu correctement.
- **Fonctionnalités clés**:
  - Ouvrir et lire des fichiers CSV
  - Valider la structure du fichier
  - Extraire les données du fichier pour traitement ultérieur

### 2. Cleaner
- **Responsabilité**: Nettoyer les données pour garantir leur qualité et conformité avant toute analyse supplémentaire.
- **Fonctionnalités clés**:
  - Corriger ou rejeter les lignes avec des valeurs manquantes ou incorrectes
  - Appliquer les règles de gestion pour garantir la cohérence et la validité des données

### 3. Aggregator
- **Responsabilité**: Agréger les ventes pour calculer le chiffre d'affaires par produit et par région.
- **Fonctionnalités clés**:
  - Calcule le chiffre d'affaires total par produit
  - Calcule le chiffre d'affaires total par région
  - Générer des tableaux récapitulatifs des ventes

### 4. Reporter
- **Responsabilité**: Générer des rapports sur les résultats des ventes et des anomalies détectées.
- **Fonctionnalités clés**:
  - Détecter et lister les anomalies dans les données
  - Produire des rapports clairs et détaillés sur le chiffre d'affaires et les anomalies

## Structure des Dossiers
```
/sales-pipeline
    /data
        - fichiers CSV brut
        - fichiers nettoyés
    /src
        /loader
            - loader.py
        /cleaner
            - cleaner.py
        /aggregator
            - aggregator.py
        /reporter
            - reporter.py
    /reports
        - rapports de ventes
        - rapports d'anomalies
    /tests
        - test_loader.py
        - test_cleaner.py
        - test_aggregator.py
        - test_reporter.py
```

Cette structure permet une séparation claire des responsabilités et facilite le développement, le test, et la maintenance du pipeline de traitement de fichiers CSV de ventes.