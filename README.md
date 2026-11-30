# Tableau de bord économique du Sénégal

Pipeline BI de bout en bout : collecte de données économiques via l'API de la Banque mondiale, ingestion dans une base analytique, modélisation en étoile et visualisation avec Power BI.

## Objectif

Montrer la chaîne complète d'un projet de Business Intelligence, de la source de données au tableau de bord, sur des indicateurs économiques du Sénégal (2000-2024).

## Architecture

```
API Banque mondiale  →  Python (collecte)  →  CSV brut
                                                 ↓
                                  DuckDB, schéma raw (ingestion)
                                                 ↓
                         SQL (nettoyage + modèle en étoile, schéma clean)
                                                 ↓
                                     Power BI (tableau de bord)
```

## Indicateurs collectés

| Code | Indicateur |
|---|---|
| FP.CPI.TOTL.ZG | Inflation (%) |
| NY.GDP.MKTP.KD.ZG | Croissance du PIB (%) |
| FS.AST.PRVT.GD.ZS | Crédit au secteur privé (% du PIB) |
| SL.UEM.TOTL.ZS | Chômage (%) |
| SP.POP.TOTL | Population |
| NE.EXP.GNFS.ZS | Exportations (% du PIB) |
| NY.GDP.PCAP.CD | PIB par habitant (USD) |

Source : [API de la Banque mondiale](https://data.worldbank.org/country/senegal), période 2000-2024 (175 lignes brutes).

## Technologies

- **Python** : `requests`, `pandas`
- **DuckDB** : stockage analytique local
- **SQL** : nettoyage et modélisation
- **Power BI** : visualisation

## Structure du projet

```
senegal-economic-dashboard/
├── data/
│   ├── raw/                 # CSV brut issu de l'API
│   └── final/               # Tables du modèle en étoile (CSV pour Power BI)
├── src/
│   ├── collecte.py          # Appel de l'API et sauvegarde du CSV brut
│   ├── ingestion.py         # Chargement dans DuckDB (schéma raw)
│   └── transformation.py    # Nettoyage et modèle en étoile (schéma clean)
├── .gitignore
└── README.md
```

## Installation et exécution

```bash
# 1. Cloner le dépôt
git clone https://github.com/<votre-compte>/senegal-economic-dashboard.git
cd senegal-economic-dashboard

# 2. Installer les dépendances
pip install requests pandas duckdb

# 3. Lancer le pipeline
python src/collecte.py          # collecte -> data/raw/indicateurs_senegal.csv
python src/ingestion.py         # ingestion -> data/senegal_eco.duckdb (schéma raw)
python src/transformation.py    # modèle en étoile -> data/final/*.csv
```

## Modèle de données (schéma en étoile)

| Table | Rôle | Colonnes |
|---|---|---|
| `fait_indicateurs` | Table de faits | `annee`, `id_indicateur`, `valeur` |
| `dim_indicateur` | Dimension indicateur | `id_indicateur`, `code_indicateur`, `nom_indicateur` |
| `dim_temps` | Dimension temps | `annee`, `decennie` |

## Avancement

- [x] Collecte des données (API Banque mondiale)
- [x] Ingestion dans la zone brute (DuckDB)
- [ ] Nettoyage et modèle en étoile
- [ ] Tableau de bord Power BI
- [ ] Capture d'écran du tableau de bord

## Prochaines étapes

- Automatiser le pipeline (exécution planifiée)
- Ajouter des tests de qualité des données
- Ajouter une seconde source de données (par exemple FRED)

## Auteure

**Aby FAYE** : étudiante en Master 2 Business Intelligence (FST/UCAD, Dakar) / Apprenante en Data et IA à la Sonatel Academy (ODC).