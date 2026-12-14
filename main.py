import matplotlib.pyplot as plt
import pandas as pd

# préparation des données nécessaires au projet
colonnes_en_texte = {"uai": str}
#     ce dictionnaire indique à pandas que "Ces colonnes doivent être lues comme du texte."
####
resultat = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    dtype=colonnes_en_texte,
    sep=";",
)
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", dtype=colonnes_en_texte, sep=";")

#####################################################################################
# création des maques et df filtrés
masque_2025_region_resultat = (resultat["code_region"] == 84) & (
    resultat["annee"] == 2025
)
resultat_aura = resultat[masque_2025_region_resultat]

masque_2025_region_ips = (ips["code_region_insee"] == 84) & (
    ips["rentree_scolaire"] == "2024-2025"
)
ips_aura = ips[masque_2025_region_ips]

##########################################################################################

# Selection des colonnes dans les df
resultat_aura = resultat_aura[["uai", "secteur", "taux_men_total", "va_men_total"]]
ips_aura = ips_aura[["uai", "ips_voie_gt"]]
##########################################################################################
# affichage du nb de colonnes de lignes et de valeurs manquantes par df et colonnes
#
print("RESULTAT")
print("RESULTAT")
print(resultat_aura.shape)
print(len(resultat_aura))
print(resultat_aura["uai"].isna().sum())
print(resultat_aura["secteur"].isna().sum())
print(resultat_aura["taux_men_total"].isna().sum())
print(resultat_aura["va_men_total"].isna().sum())
print()
print()
print("IPS")
print("IPS")
print(ips_aura.shape)
print(ips_aura["uai"].isna().sum())
print(ips_aura["ips_voie_gt"].isna().sum())
#################################################################################
# fusion des deux df par la colonne commune "uai" et affichage du nb lignes et colonnes
# affichage du nom des colonnes
lycee = pd.merge(resultat_aura, ips_aura, on="uai")
print("LYCEE")
print("LYCEE")
print("LYCEE")
print("Lycée après le merge", lycee.shape)
print(lycee.columns)

# codage et affichage de la df resultat créée avec un groupby secteur et .agg",
resultat = lycee.groupby("secteur").agg(
    nb_lycees=("uai", "count"),
    taux_mentions_moyen=("taux_men_total", "mean"),
    ips_moyen=("ips_voie_gt", "mean"),
    va_moyenne=("va_men_total", "mean"),
)
# print(resultat)
print(resultat.round(1).fillna("Néant").to_markdown())
#################################################################################
# codage et affichage à 2 décimales du coefficient de corrélation
correlation = lycee["ips_voie_gt"].corr(lycee["taux_men_total"])
print("Correlation =", round(correlation, 2))
#################################################################################
# Codage enregistrement et affichage du nuage de points
# Une ligne par lycée : résultats et IPS
lycees = resultat_aura.merge(ips_aura[["uai", "ips_voie_gt"]], on="uai")

# Une couleur par secteur, la même dans les deux graphes
couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}

# 1. Nuage de points : une couleur par secteur
for secteur in ["public", "privé sous contrat"]:
    groupe = lycees[lycees["secteur"] == secteur]
    plt.scatter(
        groupe["ips_voie_gt"],
        groupe["taux_men_total"],
        label=secteur,
        color=couleurs[secteur],
    )


plt.xlabel("IPS de la voie générale et technologique")
plt.ylabel("Taux de mentions, en %")
plt.title("IPS et taux de mentions des lycées")
plt.legend()
plt.figtext(
    0.5,
    0.95,
    "Chaque point représente un lycée",
    ha="center",
    fontsize=13,
)
plt.savefig("figures/nuage-ips-mentions.png")
plt.show()

########################################################################
# Codage enregistrement et affichage du graph en tranches
# 2. Taux de mentions moyen par tranche d'IPS et par secteur
bornes = [0, 110, 125, 140, 200]
noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
lycees["tranche"] = pd.cut(lycees["ips_voie_gt"], bins=bornes, labels=noms)

moyennes = lycees.groupby(["tranche", "secteur"], observed=False)[
    "taux_men_total"
].mean()
tableau = moyennes.unstack()
print(tableau.round(1))
print(lycees.groupby(["tranche", "secteur"], observed=False).size().unstack())

tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])
plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
plt.savefig("figures/tranches-ips.png")
plt.show()
