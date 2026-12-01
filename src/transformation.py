import duckdb

con = duckdb.connect("data/senegal_eco.duckdb")
con.execute("CREATE SCHEMA IF NOT EXISTS clean")

# 1. Nettoyage des données brutes
con.execute("""
    CREATE OR REPLACE TABLE clean.indicateurs AS
    SELECT
        code_indicateur,
        indicateur,
        CAST(annee AS INTEGER)  AS annee,
        CAST(valeur AS DOUBLE)  AS valeur
    FROM raw.indicateurs_bruts
    WHERE valeur IS NOT NULL
""")

# 2. Dimension indicateur
con.execute("""
    CREATE OR REPLACE TABLE clean.dim_indicateur AS
    SELECT
        ROW_NUMBER() OVER (ORDER BY code_indicateur) AS id_indicateur,
        code_indicateur,
        indicateur AS nom_indicateur
    FROM (SELECT DISTINCT code_indicateur, indicateur FROM clean.indicateurs)
""")

# 3. Dimension temps
con.execute("""
    CREATE OR REPLACE TABLE clean.dim_temps AS
    SELECT DISTINCT
        annee,
        (annee // 10) * 10 AS decennie
    FROM clean.indicateurs
    ORDER BY annee
""")

# 4. Table de faits
con.execute("""
    CREATE OR REPLACE TABLE clean.fait_indicateurs AS
    SELECT
        i.annee,
        d.id_indicateur,
        i.valeur
    FROM clean.indicateurs i
    JOIN clean.dim_indicateur d USING (code_indicateur)
""")

# 5. Export CSV pour Power BI
con.execute("COPY clean.dim_indicateur   TO 'data/final/dim_indicateur.csv'   (HEADER)")
con.execute("COPY clean.dim_temps        TO 'data/final/dim_temps.csv'        (HEADER)")
con.execute("COPY clean.fait_indicateurs TO 'data/final/fait_indicateurs.csv' (HEADER)")

for t in ["dim_indicateur", "dim_temps", "fait_indicateurs"]:
    n = con.execute(f"SELECT COUNT(*) FROM clean.{t}").fetchone()[0]
    print(t, ":", n, "lignes")

con.close()