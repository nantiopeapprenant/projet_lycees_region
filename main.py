import matplotlib.pyplot as plt
import pandas as pd

resultats_lycees = pd.read_csv("data/resultats-lycees.csv", sep=";", dtype=str)
ips_lycees = pd.read_csv("data/ips-lycees.csv", sep=";", dtype=str)

# print(resultats_lycees)


print("\n0. PREPARATION DES DONNEES\n")

## PREPARATION DE LA TABLE

# Je filtre mes 2 tables sur la Region Grand- Est et l'année 2025

colonnes = [
    "uai",
    "libelle_uai",
    "secteur",
    "code_region",
    "libelle_region",
    "taux_men_total",
    "taux_reu_total",
    "presents_total",
    "va_men_total",
]

resultats_ge_2025 = resultats_lycees.loc[
    (resultats_lycees["annee"] == "2025") & (resultats_lycees["code_region"] == "44"),
    colonnes,
]

print(
    "Le fichier résultats 2025 pour le Grand Est contient :",
    len(resultats_ge_2025),
    "lignes",
)

colonnes = ["uai", "ips_voie_gt"]

ips_ge_2025 = ips_lycees.loc[
    (ips_lycees["rentree_scolaire"] == "2024-2025")
    & (ips_lycees["code_region_insee"] == "44"),
    colonnes,
]

print(
    "Le fichiers IPS pour le millésime 2025 pour le Grand Est contient :",
    len(ips_ge_2025),
    "établissements",
)

# Je merge mes tables resultats et ips | une ligne par lycée
stats_ge_2025 = pd.merge(resultats_ge_2025, ips_ge_2025, on="uai")
print("Nombre d'établissements dans la table mergée stats:", len(stats_ge_2025))

# je vérifie les valeurs manquantes | 15 valeurs manquantes sur les valeurs ajoutées
val_manquantes = stats_ge_2025.isna().sum()
print("Les colonnes qui contiennent les valeurs manquantes:", val_manquantes)


print(
    "\n1. CALCUL DES STATISTIQUES : TAUX DE MENTION, IPS MOYEN ET VALEUR AJOUTEE MOYENNE\n"
)


## CALCUL DES STATISTIQUES
colonnes_num = [
    "taux_men_total",
    "va_men_total",
    "ips_voie_gt",
    "taux_reu_total",
    "presents_total",
]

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

# Valeur ajoutée sans mes individus pour lesquels j'ai des valeurs manquantes
va_moyenne = va_moyenne_sans_na.groupby("secteur")["va_men_total"].mean().round(1)

print("Population =", len(stats_ge_2025), "établissements")
print(resume)

print("Population :", len(va_moyenne_sans_na), "établissements")
print(va_moyenne)


print(
    "\nRECHERCHE DES VALEURS REMARQUABLES : LES 3 LYCEES PRIVES AVEC DE FAIBLES TX DE MENTION\n"
)

# je recherche les lycees privés avec les taux de mention les plus faibles

prives = stats_ge_2025[stats_ge_2025["secteur"] == "privé sous contrat"]
print(prives["secteur"].value_counts())

tx_mention_faibles = prives.sort_values(by="taux_men_total", ascending=True).head(3)
print(
    tx_mention_faibles[
        [
            "libelle_uai",
            "taux_men_total",
            "ips_voie_gt",
            "taux_reu_total",
            "presents_total",
        ]
    ]
)


print("\n2. CALCUL DE LA CORRELATION ENTRE TAUX DE MENTION ET IPS MOYEN\n")


# Calcul de la corrélation
corr_ips_mention = stats_ge_2025["ips_voie_gt"].corr(stats_ge_2025["taux_men_total"])
print(
    "Le taux de corrélation entre l'IPS et le taux de mention est de",
    corr_ips_mention.round(2),
)


## VISUALISATION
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
    color="teal",
    label="Privé sous contrat",
    alpha=0.8,
)

plt.xlabel("IPS lycées")
plt.ylabel("taux de mention en %")
plt.title("Lien entre IPS et taux de mention | Grand-Est 2025")
plt.legend()
plt.savefig("figures/Lien entre IPS et taux de mention.png")
plt.show()


# Par tranche d'IPS
# 1. Créer une colonne de tranches d'IPS
stats_ge_2025["tranche_ips"] = pd.cut(
    stats_ge_2025["ips_voie_gt"],
    bins=[0, 90, 110, 130, 140, 150],
    labels=["moins de 90", "90 à 110", "110 à 130", "130 à 150", "Plus de 150"],
)

# print(stats_ge_2025)

# 2. Calculer le taux de mention moyen par tranche
moyennes = (
    stats_ge_2025.groupby(["tranche_ips", "secteur"], observed=False)["taux_men_total"]
    .mean()
    .round(1)
    .unstack()
)

# print(moyennes)

effectifs = (
    stats_ge_2025.groupby(["tranche_ips", "secteur"], observed=False)["taux_men_total"]
    .count()
    .unstack()
)

# 3. Tracer le diagramme en barres en récupérant l'objet 'ax'
ax = moyennes.plot.bar(rot=0, width=0.7, color=["teal", "royalblue"])

# Ajouter les effectifs (n=...) au-dessus de chaque barre
for i, container in enumerate(ax.containers):
    etiquettes = [f"n={int(n)}" if n > 0 else "" for n in effectifs.iloc[:, i]]
    ax.bar_label(container, labels=etiquettes, padding=3, fontsize=9)

plt.title("Taux de mentions moyen par tranche d'IPS et secteur | Grand-Est 2025")
plt.xlabel("IPS de la voie générale et technologique")
plt.ylabel("Taux de mentions moyen (%)")
plt.ylim(0, 105)  # Légèrement augmenté à 105 pour que n=... ne touche pas le haut
plt.legend(title="Secteur")
plt.tight_layout()
plt.savefig("figures/Taux de mentions moyen par tranche d'IPS et secteur.png")
plt.show()
# 3. Tracer le diagramme en barres
moyennes.plot.bar(rot=0, width=0.7, color=["teal", "royalblue"])

effectifs = (
    stats_ge_2025.groupby(["tranche_ips", "secteur"], observed=False)["taux_men_total"]
    .count()
    .unstack()
)

# 3. Tracer le diagramme en barres en récupérant l'objet 'ax'
ax = moyennes.plot.bar(rot=0, width=0.7, color=["teal", "royalblue"])

# Ajouter les effectifs (n=...) au-dessus de chaque barre
for i, container in enumerate(ax.containers):
    etiquettes = [f"n={int(n)}" if n > 0 else "" for n in effectifs.iloc[:, i]]
    ax.bar_label(container, labels=etiquettes, padding=3, fontsize=9)

plt.title("Taux de mentions moyen par tranche d'IPS et secteur | Grand-Est 2025")
plt.xlabel("IPS de la voie générale et technologique")
plt.ylabel("Taux de mentions moyen (%)")
plt.ylim(0, 105)  # Légèrement augmenté à 105 pour que n=... ne touche pas le haut
plt.legend(title="Secteur")
plt.tight_layout()
plt.savefig("figures/Taux de mentions moyen par tranche d'IPS et secteur.png")
plt.show()
