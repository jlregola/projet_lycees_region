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
import pandas as pd
https://github.com/jlregola/projet_lycees_region
import matplotlib.pyplot as plt

Selection des colonnes dans les df
```



## Lancer
```
création des maques et df filtrés
affichage du nb de colonnes de lignes et de valeurs manquantes par df et colonnes
fusion des deux df par la colonne commune "uai" et affichage du nb lignes et colonnes
affichage de la df resultat
codage et affichage à 2 décimales du coefficient de corrélation
Codage enregistrement et affichage du nuage de points
Codage enregistrement et affichage du graph en tranches
```


## Résultats
```
                    nb_lycees  taux_mentions_moyen   ips_moyen  va_moyenne
secteur
privé sous contrat        102            71.803922  128.745098   -1.434783
public                    175            60.611429  114.104571   -2.183908
figures\nuage-ips-mentions.png
figures\tranches-ips.png   
```


## Commentaire

Le coefficient de corrélation entre l'IPS et le taux de mentions est de 0,77.