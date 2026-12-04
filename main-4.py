# Welcome to Python Compiler! 
# Question 1
distances = [1120, 1180, 1150, 1200, 1170]

# Question 2
print(distances)

# Question 3
print("Premier lancer :", distances[0])
print("Troisième lancer :", distances[2])
print("Dernier lancer :", distances[-1])

# Question 4
print("Nombre de lancers :", len(distances))

# Question 5
distances[2] = 1160
print(distances)

# Question 6
distances.append(1210)
print(distances)

# Question 7
distances.insert(1, 1140)
print(distances)

# Question 8
distances.remove(1120)
print(distances)

# Question 9
distances.pop(1)
print(distances)

# Question 10
for distance in distances:
    print("Distance :", distance, "cm")

# Question 11
for i in range(len(distances)):
    print("Indice", i, ":", distances[i], "cm")

# Question 12
if 1200 in distances:
    print("Performance trouvée")
else:
    print("Performance absente")

# Question 13
print("Nombre de lancers de 1200 cm :", distances.count(1200))

# Question 14
somme = sum(distances)
minimum = min(distances)
maximum = max(distances)
moyenne = somme // len(distances)

print("Somme :", somme)
print("Plus petite distance :", minimum)
print("Plus grande distance :", maximum)
print("Moyenne :", moyenne)

# Question 15
compteur = 0

for distance in distances:
    if distance >= 1180:
        compteur += 1

print("Nombre de lancers >= 1180 cm :", compteur)

# Question 16
if moyenne >= 1180 and maximum >= 1200:
    print("Athlète qualifié")
else:
    print("Athlète non qualifié")

# Question 17
print("===== BILAN FINAL =====")
print("Liste finale :", distances)
print("Nombre de lancers :", len(distances))
print("Distance moyenne :", moyenne, "cm")
print("Meilleure distance :", maximum, "cm")
print("Lancers >= 1180 cm :", compteur)

if moyenne >= 1180 and maximum >= 1200:
    print("Décision : Athlète qualifié")
else:
    print("Décision : Athlète non qualifié")

# Merci ChatGPT :)    