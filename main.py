# 1. Demander les informations au sportif
nom = input("Nom du sportif : ")

distance = float(input("Distance parcourue (km) : "))
duree = float(input("Durée de l'effort (minutes) : "))
rpe = float(input("Score RPE (0 à 10) : "))
fc_moyenne = float(input("Fréquence cardiaque moyenne (bpm) : "))
fc_max = float(input("Fréquence cardiaque maximale (bpm) : "))

# 2. Calculer la vitesse moyenne
vitesse = distance / (duree / 60)

# 3. Calculer l'allure moyenne
allure = duree / distance

# 4. Calculer la charge interne
charge = rpe * duree

# 5. Calculer le pourcentage de FCmax
pourcentage_fc = (fc_moyenne / fc_max) * 100

# 6. Classer la charge interne
if charge < 200:
    classification = "Faible"
elif charge < 400:
    classification = "Modérée"
else:
    classification = "Élevée"

# 7. Afficher les résultats
print("\n===== RÉSULTATS DU SPORTIF =====")
print("Nom :", nom)
print("Vitesse moyenne :", round(vitesse, 2), "km/h")
print("Allure moyenne :", round(allure, 2), "min/km")
print("Charge interne :", charge)
print("Pourcentage FCmax :", round(pourcentage_fc, 2), "%")
print("Classification :", classification)