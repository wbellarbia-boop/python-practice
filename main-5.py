

cycliste_1 = {
    "nom": "Yassine",
    "distance_km": 60,
    "duree_minutes": 150,
    "vitesse_max": 48,
    "pauses": 5,
    "objectif_km": 50,
    "identifiant_capteur": 1234
}

cycliste_2 = {
    "nom": "Salma",
    "distance_km": 55,
    "duree_minutes": 140,
    "vitesse_max": 45,
    "pauses": 2,
    "objectif_km": 60,
    "identifiant_capteur": 5678
}

cycliste_3 = {
    "nom": "Amine",
    "distance_km": 50,
    "duree_minutes": 160,
    "vitesse_max": 42,
    "pauses": 3,
    "objectif_km": 50,
    "identifiant_capteur": 9012
}


# ==========================================
# 1. AFFICHER LE NOM ET LA DISTANCE
# ==========================================

print("\n--- QUESTION 1 ---")

print(cycliste_1["nom"], cycliste_1["distance_km"])
print(cycliste_2["nom"], cycliste_2["distance_km"])
print(cycliste_3["nom"], cycliste_3["distance_km"])


# ==========================================
# 2. VERIFIER LA PRESENCE DE CALORIES
# ==========================================

print("\n--- QUESTION 2 ---")

if "calories" in cycliste_1.keys():
    print("Yassine : presente")
else:
    print("Yassine : absente")

if "calories" in cycliste_2.keys():
    print("Salma : presente")
else:
    print("Salma : absente")

if "calories" in cycliste_3.keys():
    print("Amine : presente")
else:
    print("Amine : absente")


# ==========================================
# 3. MODIFIER LES DONNEES DE YASSINE
# ==========================================

print("\n--- QUESTION 3 ---")

cycliste_1["distance_km"] = 60
cycliste_1["pauses"] = 2

print("Distance :", cycliste_1["distance_km"])
print("Pauses :", cycliste_1["pauses"])


# ==========================================
# 4. AJOUTER LES CALORIES
# ==========================================

print("\n--- QUESTION 4 ---")

if "calories" not in cycliste_1.keys():
    cycliste_1["calories"] = 900

if "calories" not in cycliste_2.keys():
    cycliste_2["calories"] = 850

if "calories" not in cycliste_3.keys():
    cycliste_3["calories"] = 780

print("Calories ajoutees")


# ==========================================
# 5. SUPPRIMER LES IDENTIFIANTS
# ==========================================

print("\n--- QUESTION 5 ---")

cycliste_1.pop("identifiant_capteur")
cycliste_2.pop("identifiant_capteur")
cycliste_3.pop("identifiant_capteur")


# ==========================================
# 6. VERIFIER LA SUPPRESSION
# ==========================================

print("\n--- QUESTION 6 ---")

if "identifiant_capteur" not in cycliste_1.keys():
    print("Yassine : absent")
else:
    print("Yassine : present")

if "identifiant_capteur" not in cycliste_2.keys():
    print("Salma : absent")
else:
    print("Salma : present")

if "identifiant_capteur" not in cycliste_3.keys():
    print("Amine : absent")
else:
    print("Amine : present")


# ==========================================
# 7. RECHERCHER LA VALEUR 50
# ==========================================

print("\n--- QUESTION 7 ---")

if 50 in cycliste_1.values():
    print("Yassine : 50 existe")
else:
    print("Yassine : 50 n'existe pas")

if 50 in cycliste_2.values():
    print("Salma : 50 existe")
else:
    print("Salma : 50 n'existe pas")

if 50 in cycliste_3.values():
    print("Amine : 50 existe")
else:
    print("Amine : 50 n'existe pas")


# ==========================================
# 8. AFFICHER LES CLES DE SALMA
# ==========================================

print("\n--- QUESTION 8 ---")

for cle in cycliste_2.keys():
    print(cle)


# ==========================================
# 9. AFFICHER LES VALEURS D'AMINE
# ==========================================

print("\n--- QUESTION 9 ---")

for valeur in cycliste_3.values():
    print(valeur)


# ==========================================
# 10. AFFICHER LA FICHE DE YASSINE
# ==========================================

print("\n--- QUESTION 10 ---")

for cle, valeur in cycliste_1.items():
    print(cle, ":", valeur)


# ==========================================
# 11. NOMBRE D'INFORMATIONS
# ==========================================

print("\n--- QUESTION 11 ---")

print("Yassine :", len(cycliste_1))
print("Salma :", len(cycliste_2))
print("Amine :", len(cycliste_3))


# ==========================================
# 12. DISTANCE TOTALE
# ==========================================

print("\n--- QUESTION 12 ---")

distance_totale = (
    cycliste_1["distance_km"]
    + cycliste_2["distance_km"]
    + cycliste_3["distance_km"]
)

print("Distance totale :", distance_totale, "km")


# ==========================================
# 13. DUREE TOTALE
# ==========================================

print("\n--- QUESTION 13 ---")

duree_totale = (
    cycliste_1["duree_minutes"]
    + cycliste_2["duree_minutes"]
    + cycliste_3["duree_minutes"]
)

print("Duree totale :", duree_totale, "minutes")


# ==========================================
# 14. DISTANCE MOYENNE ENTIERE
# ==========================================

print("\n--- QUESTION 14 ---")

distance_moyenne = distance_totale // 3

print("Distance moyenne :", distance_moyenne, "km")


# ==========================================
# 15. VITESSE MOYENNE DE CHAQUE CYCLISTE
# ==========================================

print("\n--- QUESTION 15 ---")

vitesse_1 = cycliste_1["distance_km"] * 60 // cycliste_1["duree_minutes"]
vitesse_2 = cycliste_2["distance_km"] * 60 // cycliste_2["duree_minutes"]
vitesse_3 = cycliste_3["distance_km"] * 60 // cycliste_3["duree_minutes"]

print("Yassine :", vitesse_1, "km/h")
print("Salma :", vitesse_2, "km/h")
print("Amine :", vitesse_3, "km/h")


# ==========================================
# 16. PLUS GRANDE DISTANCE
# ==========================================

print("\n--- QUESTION 16 ---")

if cycliste_1["distance_km"] > cycliste_2["distance_km"] and cycliste_1["distance_km"] > cycliste_3["distance_km"]:
    print("Yassine a parcouru la plus grande distance")

elif cycliste_2["distance_km"] > cycliste_1["distance_km"] and cycliste_2["distance_km"] > cycliste_3["distance_km"]:
    print("Salma a parcouru la plus grande distance")

else:
    print("Amine a parcouru la plus grande distance")


# ==========================================
# 17. MOINS DE PAUSES
# ==========================================

print("\n--- QUESTION 17 ---")

minimum_pauses = min(
    cycliste_1["pauses"],
    cycliste_2["pauses"],
    cycliste_3["pauses"]
)

if cycliste_1["pauses"] == minimum_pauses:
    print("Yassine a effectue le moins de pauses")

if cycliste_2["pauses"] == minimum_pauses:
    print("Salma a effectue le moins de pauses")

if cycliste_3["pauses"] == minimum_pauses:
    print("Amine a effectue le moins de pauses")


# ==========================================
# 18. POURCENTAGE DE REALISATION
# ==========================================

print("\n--- QUESTION 18 ---")

pourcentage_1 = cycliste_1["distance_km"] * 100 // cycliste_1["objectif_km"]
pourcentage_2 = cycliste_2["distance_km"] * 100 // cycliste_2["objectif_km"]
pourcentage_3 = cycliste_3["distance_km"] * 100 // cycliste_3["objectif_km"]

print("Yassine :", pourcentage_1, "%")
print("Salma :", pourcentage_2, "%")
print("Amine :", pourcentage_3, "%")


# ==========================================
# 19. APPRECIATION DE CHAQUE CYCLISTE
# ==========================================

print("\n--- QUESTION 19 ---")

if pourcentage_1 > 100:
    appreciation_1 = "Objectif depasse"
elif pourcentage_1 == 100:
    appreciation_1 = "Objectif atteint"
else:
    appreciation_1 = "Objectif non atteint"

if pourcentage_2 > 100:
    appreciation_2 = "Objectif depasse"
elif pourcentage_2 == 100:
    appreciation_2 = "Objectif atteint"
else:
    appreciation_2 = "Objectif non atteint"

if pourcentage_3 > 100:
    appreciation_3 = "Objectif depasse"
elif pourcentage_3 == 100:
    appreciation_3 = "Objectif atteint"
else:
    appreciation_3 = "Objectif non atteint"

print("Yassine :", appreciation_1)
print("Salma :", appreciation_2)
print("Amine :", appreciation_3)


# ==========================================
# 20. BILAN GENERAL
# ==========================================

print("\n--- QUESTION 20 ---")

print("Distance totale :", distance_totale, "km")
print("Distance moyenne :", distance_moyenne, "km")
print("Duree totale :", duree_totale, "minutes")
print("Plus grande distance : Yassine")
print("Moins de pauses : Yassine et Salma")


# ==========================================
# 21. BILAN INDIVIDUEL
# ==========================================

print("\n--- QUESTION 21 ---")

print("\nFICHE DE YASSINE")
print("Nom :", cycliste_1["nom"])
print("Distance :", cycliste_1["distance_km"], "km")
print("Vitesse moyenne :", vitesse_1, "km/h")
print("Pourcentage :", pourcentage_1, "%")
print("Calories :", cycliste_1["calories"])
print("Appreciation :", appreciation_1)

print("\nFICHE DE SALMA")
print("Nom :", cycliste_2["nom"])
print("Distance :", cycliste_2["distance_km"], "km")
print("Vitesse moyenne :", vitesse_2, "km/h")
print("Pourcentage :", pourcentage_2, "%")
print("Calories :", cycliste_2["calories"])
print("Appreciation :", appreciation_2)

print("\nFICHE D'AMINE")
print("Nom :", cycliste_3["nom"])
print("Distance :", cycliste_3["distance_km"], "km")
print("Vitesse moyenne :", vitesse_3, "km/h")
print("Pourcentage :", pourcentage_3, "%")
print("Calories :", cycliste_3["calories"])
print("Appreciation :", appreciation_3)