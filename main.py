import matplotlib.pyplot as plt
import pandas as pd

resultats_lycees = pd.read_csv("data/resultats-lycees.csv", sep=";", dtype=str)
ips_lycees = pd.read_csv("data/ips-lycees.csv", sep=";", dtype=str)

print(resultats_lycees)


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

colonnes = ["uai", "ips_voie_gt"]

ips_ge_2025 = ips_lycees.loc[
    (ips_lycees["rentree_scolaire"] == "2024-2025")
    & (ips_lycees["code_region_insee"] == "44"),
    colonnes,
]

print(ips_ge_2025)  # 312 lignes

# Je merge mes tables resultats et ips | 197 lignes 6 colonnes
stats_ge_2025 = pd.merge(resultats_ge_2025, ips_ge_2025, on="uai")
print(stats_ge_2025)

# je vérifie les valeurs manquantes | 15 valeurs manquantes sur les valeurs ajoutées
# val_manquantes = stats_ge_2025.isna().sum()
# print(val_manquantes)

## Calcul des stats

colonnes_num = ["taux_men_total", "va_men_total", "ips_voie_gt"]

for col in colonnes_num:
    stats_ge_2025[col] = pd.to_numeric(stats_ge_2025[col], errors="coerce")

# je retire les valeurs manquantes pour la stat valeur ajoutée
va_moyenne_sans_na = stats_ge_2025.dropna(subset=["va_men_total"])

# Je calcule les stats par secteur
resume = (
    stats_ge_2025.groupby("secteur")
    .agg(
        nb_lycees=("secteur", "size"),
        tx_mention=("taux_men_total", "mean"),
        ips_moyen=("ips_voie_gt", "mean"),
    )
    .round(1)
)

# Valeur ajoutée sans mes 15 individus pour lesquels j'ai des valeurs manquantes
va_moyenne = va_moyenne_sans_na.groupby("secteur")["va_men_total"].mean().round(1)

print("Population =", len(stats_ge_2025), "établissements")
print(resume)  # sur mes 197 individus

print("Population :", len(va_moyenne_sans_na), "établissements")
print(va_moyenne)  # sur mes 182 individus

# Calcul de la corrélation
corr_ips_mention = stats_ge_2025["ips_voie_gt"].corr(stats_ge_2025["taux_men_total"])
print(
    "Le taux de corrélation entre l'IPS et le taux de mention est de",
    corr_ips_mention.round(2),
)


# Nuage de points

public = stats_ge_2025[stats_ge_2025["secteur"] == "public"]
prive = stats_ge_2025[stats_ge_2025["secteur"] == "privé sous contrat"]

plt.scatter(
    public["ips_voie_gt"],
    public["taux_men_total"],
    color="royalblue",
    label="Public",
    alpha=0.7,
)
plt.scatter(
    prive["ips_voie_gt"],
    prive["taux_men_total"],
    color="crimson",
    label="Privé sous contrat",
    alpha=0.7,
)

# plt.scatter(stats_ge_2025["ips_voie_gt"], stats_ge_2025["taux_men_total"])
plt.xlabel("IPS lycées")
plt.ylabel("taux de mention en %")
plt.title("Lien entre IPS et taux de mention (Grand Est 2025)")
plt.legend()
plt.show()
