import pandas as pd

resultats_lycees = pd.read_csv("data/resultats-lycees.csv", sep=";", dtype="str")
ips_lycees = pd.read_csv("data/ips-lycees.csv", sep=";", dtype="str")

# print(resultats_lycees["annee"].value_counts())
# print(ips_lycees["rentree_scolaire"].value_counts())


# Je filtre mes 2 tables sur la Region Grand- Est et l'année 2025

colonnes = [
    "uai",
    "secteur",
    "code_region",
    "libelle_region",
    "taux_men_total",
    "va_men_total",
]

resultats_ge_2025 = resultats_lycees.loc[
    (resultats_lycees["annee"] == "2025") & (resultats_lycees["code_region"] == "44"),
    colonnes,
]

print(resultats_ge_2025)  # 197 lignes

colonnes = [
    "uai",
    "ips_voie_gt",
]

ips_ge_2025 = ips_lycees.loc[
    (ips_lycees["rentree_scolaire"] == "2024-2025")
    & (ips_lycees["code_region_insee"] == "44"),
    colonnes,
]

print(ips_ge_2025)  # 312 lignes

# Je merge mes tables resultats et ips | 197 lignes 6 colonnes
stats_ge_2025 = pd.merge(resultats_ge_2025, ips_ge_2025, on="uai")
print(stats_ge_2025)

# je vérifie les valeurs manquantes
stats_ge_2025 = stats_ge_2025.isna().sum()
print(stats_ge_2025)

## Calcul des stats
