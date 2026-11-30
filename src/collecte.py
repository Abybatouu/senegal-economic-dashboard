from pathlib import Path

import requests
import pandas as pd

INDICATEURS = {
    "FP.CPI.TOTL.ZG": "Inflation (%)",
    "NY.GDP.MKTP.KD.ZG": "Croissance du PIB (%)",
    "FS.AST.PRVT.GD.ZS": "Crédit au secteur privé (% du PIB)",
    "SL.UEM.TOTL.ZS": "Chômage (%)",
    "SP.POP.TOTL": "Population",
    "NE.EXP.GNFS.ZS": "Exportations (% du PIB)",
    "NY.GDP.PCAP.CD": "PIB par habitant (USD)",
}

lignes = []

for code, nom in INDICATEURS.items():
    url = f"https://api.worldbank.org/v2/country/SN/indicator/{code}"
    reponse = requests.get(
        url,
        params={"format": "json", "per_page": 100, "date": "2000:2024"},
    )
    donnees = reponse.json()[1]

    for d in donnees:
        lignes.append({
            "code_indicateur": code,
            "indicateur": nom,
            "annee": d["date"],
            "valeur": d["value"],
        })

df = pd.DataFrame(lignes)
fichier_sortie = Path(__file__).resolve().parents[1] / "raw" / "indicateurs_senegal.csv"
df.to_csv(fichier_sortie, index=False)

print(df.head())
print("Nombre de lignes :", len(df))