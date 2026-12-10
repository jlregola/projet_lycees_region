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
