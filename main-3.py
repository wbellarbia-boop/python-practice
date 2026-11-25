# Welcome to Python 
# 1. Créer une liste vide
points = []

# 2 et 3. Demander les points de 5 matchs et les ajouter à la liste
for i in range(5):
    p = int(input("Entrez les points du match " + str(i + 1) + " : "))
    points.append(p)

# 4. Afficher la liste complète
print("Liste des points :", points)

# 5. Afficher chaque résultat avec son indice
for i in range(len(points)):
    print("Indice", i, ":", points[i])

# 6. Afficher le nombre de matchs
print("Nombre de matchs :", len(points))

# 7. Calculer et afficher le total des points
total = sum(points)
print("Total des points :", total)

# 8. Calculer et afficher la moyenne entière
moyenne = total // len(points)
print("Moyenne entière :", moyenne)

# 9. Afficher le résultat le plus faible
print("Résultat le plus faible :", min(points))

# 10. Afficher le meilleur résultat
print("Meilleur résultat :", max(points))

# 11. Compter les matchs dont le résultat est supérieur à la moyenne
compteur = 0

for p in points:
    if p > moyenne:
        compteur += 1

print("Nombre de matchs supérieurs à la moyenne :", compteur)

# 12. Rechercher une valeur dans la liste
recherche = int(input("Entrez la valeur à rechercher : "))

if recherche in points:
    print("La valeur appartient à la liste.")
else:
    print("La valeur n'appartient pas à la liste.")
  



