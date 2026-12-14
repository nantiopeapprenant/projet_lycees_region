# [BRIEF 6 bis] | Les lycées privés et publics de la Région Grand-Est en 2025

L'objectif du projet est d'apporter des éléments de réponse à la question suivante : dans la région Grand-Est, pour l'année 2025, les lycées privés font-ils mieux que les lycées publics ?

## Données

Résultats des lycées généraux et technologiques au bac 2025 et IPS des lycées, rentrée 2024-2025 (DEPP)
Deux fichiers au format CSV à copier dans (`data`): 
- (`ips-colleges-rhone.csv`): un lycée, une session (secteur, taux de mentions, valeur ajoutée)
- (`ips-lycees-rhone.csv`) : un lycée, une rentrée (IPS de la voie générale et technologique)
Source des données : DEPP, data.education.gouv.fr 

## Installer

Installer (`pandas`) et (`matplotlib`)
Activer l'environnement virtuel 

## Lancer

Lancer le (`main.py`) depuis (`VS Code`)

```powershell
uv venv
uv pip install -r requirements.txt
uv run python main.py
```

Sortie attendue: 
```
Population = 197 établissements pour le nb de lycées total, le tx de mention et l'ips moyen 
                    nb_lycees  tx_mention  ips_moyen
secteur
privé sous contrat         57        70.7      125.9
public                    140        58.8      107.9

Population : 182 établissements pour la valeur ajoutée moyenne 

secteur
privé sous contrat    2.1
public                0.3
Name: va_men_total, dtype: float64

Le taux de corrélation entre l'IPS et le taux de mention est de 0.73
```

2 graphes : 
- Nuage de points : Lien entre IPS et taux de mention (Grand-Est 2025)
- Histogramme en bâton : Taux de mentions moyen par tranche d'IPS et secteur
![Nuage de points : Lien entre IPS et taux de mention](figures/Lien%20entre%20IPS%20et%20taux%20de%20mention.png)

![Histogramme : Taux de mentions moyen par tranche d'IPS](figures/Taux%20de%20mentions%20moyen%20par%20tranche%20d'IPS%20et%20secteur.png)

## Résultats 

### Indicateurs globaux

**Population :** 197 établissements (pour le nombre de lycées total, le taux de mention et l'IPS moyen).

| Secteur | Nombre de lycées | Taux de mention (%) | IPS moyen |
| :--- | :---: | :---: | :---: |
| **Privé sous contrat** | 57 | 70,7 | 125,9 |
| **Public** | 140 | 58,8 | 107,9 |

---

### Valeur ajoutée moyenne

**Population :** 182 établissements.

| Secteur | Valeur ajoutée moyenne |
| :--- | :---: |
| **Privé sous contrat** | 2,1 |
| **Public** | 0,3 |

---

### Analyse et visualisations

* **Corrélation :** Le taux de corrélation entre l'IPS et le taux de mention est de **0,73**.
* **Graphiques :**
  * *Nuage de points :* Lien entre IPS et taux de mention (Grand-Est 2025)
  * *Histogramme en bâtons :* Taux de mentions moyen par tranche d'IPS et secteur


### Conclusion : Analyse des lycées du Grand-Est (2025)

* **Répartition des établissements : ** 3 lycées sur 4 (71 %)** sont des lycées publics, ce qui est cohérent avec la moyenne nationale (environ 75 % de lycées publics contre 25 % relevant du secteur privé).
* **Taux de mention :** Il est meilleur dans le secteur privé que dans le public (**70,7 %** contre **58,8 %**, soit un écart de **11,9 points**), ce dernier se situant exactement dans la moyenne nationale qui est de 58,8 % *(source : Ministère de l'Éducation)* A noter cependant : 3 lycées privés avec des taux de mention inférieurs à 40% (soit plus de 30 pts en dessous du taux moyen) malgré des taux de réussite au bac entre 93% et 100%. Ce sont des lycées à orientation technologique avec peu d'effectifs (entre 20 et 45 élèves). 
* **Profil social (IPS) :** Le profil social moyen est plus favorable dans les lycées privés que dans le public, avec **18 points d'écart** (**125,9** contre **107,9**). A noter: 3 lycées publics ont des IPS élevés (entre 130 et 150). 
* **Valeur ajoutée :** Elle est positive dans les deux cas (**2,1** dans le privé contre **0,3** dans le public) et traduit la capacité des deux secteurs à faire progresser les élèves au-delà de leur profil socio-économique de départ.

> **À retenir :** Après l'analyse de ces principaux indicateurs de réussite au baccalauréat, on peut conclure que, à profil social équivalent, **les lycées privés ne font pas mieux que les lycées publics**.


