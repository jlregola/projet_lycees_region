# Projet IPS	

```
[Brief 6 bis] Les lycées d'une région : privés et publics
```


## Les données

```
fr-en-ips-lycees-ap2023.csv
fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv

```
## Installer

```
uv venv
.\.venv\Scripts\activate
uv add pandas matplotlib
uv pip install -r requirements.txt
uv run python main.py
```



## Lancer

```
création des maques et df filtrés
Selection des colonnes dans les df
affichage du nb de colonnes de lignes et de valeurs manquantes par df et colonnes
fusion des deux df par la colonne commune "uai" et affichage du nb lignes et colonnes
affichage de la df resultat
codage et affichage à 2 décimales du coefficient de corrélation
Codage enregistrement et affichage du nuage de points
Codage enregistrement et affichage du graph en tranches
```


## Résultats
```
| secteur            |   nb_lycees |   taux_mentions_moyen |   ips_moyen |   va_moyenne |
|:-------------------|------------:|----------------------:|------------:|-------------:|
| privé sous contrat |         102 |                  71.8 |       128.7 |         -1.4 |
| public             |         175 |                  60.6 |       114.1 |         -2.2 |

Correlation = 0.77  
```
![Figures](figures/nuage-ips-mentions.png)
![Figures](figures/tranches-ips.png)

## Commentaire
```
Le coefficient de corrélation entre l'IPS et le taux de mentions est de 0,77.

L'étude porte sur 277 établissements 36.8% dans le secteur privé soit(102 lycées) contre 63.2% (175 lycées) dans le public de l'académie AURA. Le secteur privé à en moyenne un IPS plus fort (128.7% contre 114.1%) et un taux de mentions plus important (71,8ù contre 60.6%).
La valeur ajoutée négative pour les deux secteur mais le secteur privé fait légèrement mieux que le secteur public avec -1.4 contre -2.2.
Le coefficient de corrélation à 0.77 entre IPS et taux de mentions indique qu'il y a une assez forte relation entre le nombre de mentions et un IPS plus élevé.
```
