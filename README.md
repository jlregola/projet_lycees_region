# [Brief 6 bis] Les lycées d'une région : privés et publics	

```
[Brief 6 bis] Les lycées d'une région : privés et publics
Analyser la relation entre IPS et le taux de mentions au baccalauréat en distinguant les lycées publics des lycees privés
```


## Les données

Les fichiers de données sont stockés dans data : 
- `fr-en-ips-lycees-ap2023.csv`
- `fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv`

Source : 
- Indicateurs de résultat des lycées d'enseignement général et technologique, session 2025, et indices de position sociale des lycées, rentrée 2024, DEPP, data.education.gouv.fr, Licence Ouverte 2.0



## Installer

```
uv venv
.\.venv\Scripts\activate
uv add pandas matplotlib
uv pip install -r requirements.txt
```



## Lancer

```^powershell
uv run python main.py
```




## Opérations effectuées


- création des masques et df filtrés pour garder l'année 2025 et la rentrée 2024-2025 et également la région académique choisie : AURA
- Sélection des colonnes dans les df
- affichage du nb de colonnes de lignes et de valeurs manquantes par df et colonnes  Résultat(278, 4) et ips_aura(450, 2)
- fusion des deux df par la colonne commune "uai" et affichage du nb lignes et colonnes (277, 5)
- affichage de la df résultat
- codage et affichage à 2 décimales du coefficient de corrélation
- Codage enregistrement et affichage du nuage de points
- Codage enregistrement et affichage du graphique    en tranches



## Résultats

| secteur | nb_lycees | taux_mentions_moyen | ips_moyen | va_moyenne |
|:--------|----------:|--------------------:|----------:|-----------:|
| privé sous contrat | 102 | 71.8 | 128.7 | -1.4 |
| public             | 175 | 60.6 | 114.1 | -2.2 |
```
Correlation = 0.77  
```
![Figures](figures/nuage-ips-mentions.png)
![Figures](figures/tranches-ips.png)

## Commentaire
```
Le coefficient de corrélation entre l'IPS et le taux de mentions est de 0,77.

L'étude porte sur 277 établissements 36.8% dans le secteur privé soit 102 lycées 
contre 63.2 % (175 lycées) dans le public de l'académie AURA. Le secteur privé a en
 moyenne un IPS plus élevé (128.7 % contre 114.1 %) et un taux de mentions plus 
 important (71,8 % contre 60.6 %). 
La valeur ajoutée est négative pour les deux secteurs mais le secteur privé fait 
légèrement mieux que le secteur public avec -1.4 contre -2.2.
Le coefficient de corrélation de 0.77 entre IPS et taux de mentions indique 
qu'il y a une assez forte relation entre l'IPS et le taux de menbtions.
```


## Docs des libs utilisées 

- Matplotlib, "matplotlib.pyplot.savefig", https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html
