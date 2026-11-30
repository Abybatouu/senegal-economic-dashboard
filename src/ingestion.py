import duckdb

con = duckdb.connect("data/senegal_eco.duckdb")

# zone brute (RAW)
con.execute("CREATE SCHEMA IF NOT EXISTS raw")

# données brutes (RAW)
con.execute("""
    CREATE OR REPLACE TABLE raw.indicateurs_bruts AS
    SELECT * FROM read_csv_auto(
        'data/raw/indicateurs_senegal.csv', all_varchar = true
    )
""")

nb = con.execute("SELECT COUNT(*) FROM raw.indicateurs_bruts").fetchone()[0]
print("Lignes chargées :", nb)

con.close()