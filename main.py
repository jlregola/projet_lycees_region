import matplotlib.pyplot as plt
import pandas as pd

colonnes_en_texte = {"uai": str}
#     ce dictionnaire indique à pandas que "Ces colonnes doivent être lues comme du texte."
#
#


####
resultat = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    dtype=colonnes_en_texte,
    sep=";",
)


####
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", dtype=colonnes_en_texte, sep=";")


masque_2025_region_resultat = (resultat["code_region"] == 84) & (
    resultat["annee"] == 2025
)
resultat_aura = resultat[masque_2025_region_resultat]
resultat_aura = resultat_aura[["uai", "secteur", "taux_men_total", "va_men_total"]]
print("RESULTAT")
print("RESULTAT")
print(resultat_aura.shape)
print(len(resultat_aura))
print(resultat_aura["uai"].isna().sum())
print(resultat_aura["secteur"].isna().sum())
print(resultat_aura["taux_men_total"].isna().sum())
print(resultat_aura["va_men_total"].isna().sum())
###


###
masque_2025_region_ips = (ips["code_region_insee"] == 84) & (
    ips["rentree_scolaire"] == "2024-2025"
)
ips_aura = ips[masque_2025_region_ips]
ips_aura = ips_aura[["uai", "ips_voie_gt"]]
print("IPS")
print("IPS")
print(ips_aura.shape)
print(ips_aura["uai"].isna().sum())
print(ips_aura["ips_voie_gt"].isna().sum())
###

###
print(ips_aura.isna().sum())
###
###
###
# fusion des deux df
stat_lycee = pd.merge(resultat_aura, ips_aura, on="uai")
print("STAT_LYCEE")
print("STAT_LYCEE")
print("STAT_LYCEE")
print(stat_lycee.shape)
print(stat_lycee.columns)

resultat = stat_lycee.groupby("secteur").agg(
    nb_lycees=("uai", "count"),
    taux_mentions_moyen=("taux_men_total", "mean"),
    ips_moyen=("ips_voie_gt", "mean"),
    va_moyenne=("va_men_total", "mean"),
)

print(resultat)

correlation = stat_lycee["ips_voie_gt"].corr(stat_lycee["taux_men_total"])
# « Le coefficient de corrélation entre l'IPS et le taux de mentions est de 0,77. »
print(round(correlation, 2))

public = stat_lycee[stat_lycee["secteur"] == "public"]
prive = stat_lycee[stat_lycee["secteur"] == "privé sous contrat"]

plt.scatter(
    public["ips_voie_gt"], public["taux_men_total"], color="blue", label="public"
)

plt.scatter(prive["ips_voie_gt"], prive["taux_men_total"], color="red", label="prive")

plt.xlabel("IPS")
plt.ylabel("Taux de mentions")
plt.legend()
plt.show()

print("Total :", len(stat_lycee))
print("Public :", len(public))
print("Prive :", len(prive))
