# [BRIEF 6 bis] : Les lycées d'une région privés et publics
```
L'objectif du projet est de répondre à la question : dans la région Grand-Est , les lycées privés font-ils mieux que les lycées publics ?
```
## Les données
```
Résultats des lycées généraux et technologiques au bac 2025 et IPS des lycées, rentrée 2024-2025 (DEPP)
Deux fichiers au format CSV à copier dans `data`: 
- ips-lycées : un lycée, une session (secteur, taux de mentions, valeur ajoutée)
- resultats-lycées : un lycée, une rentrée (IPS de la voie générale et technologique)
Source des données : DEPP, data.education.gouv.fr 
```
## Installer
```
Installer pandas et matplotlib 
Activer l'environnement virtuel 
```
## Lancer
```
Lancer le main.py depuis VS Code
Sortie attendue: 
Population = 197 établissements
                    nb_lycees  tx_mention  ips_moyen
secteur
privé sous contrat         57        70.7      125.9
public                    140        58.8      107.9
Population : 182 établissements
secteur
privé sous contrat    2.1
public                0.3
Name: va_men_total, dtype: float64
Le taux de corrélation entre l'IPS et le taux de mention est de 0.73
![alt text](image.png)
![alt text](image-1.png)

```
## Résultats 





