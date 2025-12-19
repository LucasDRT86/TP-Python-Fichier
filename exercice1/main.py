import csv
from unittest import case

chemin = "../titanic_survival.csv"

age_total = 0
nb_passagers_with_age = 0

nb_class1 = 0
nb_class2 = 0
nb_class3 = 0

survive_classe1 =0
survive_classe2 =0
survive_classe3 =0

boats = {}

with open(chemin, "r") as fichier:
    lecteur = csv.DictReader(fichier)
    for ligne in lecteur:
        if ligne["age"] != "":
            age_total += float(ligne["age"])
            nb_passagers_with_age += 1

        survived = ligne["survived"] == "1"

        match ligne["pclass"]:

            case "1":
                nb_class1 += 1
                if survived:
                    survive_classe1 += 1

            case "2":
                nb_class2 += 1
                if survived:
                    survive_classe2 += 1

            case "3":
                nb_class3 += 1
                if survived:
                    survive_classe3 += 1

        boat = ligne["boat"]

        if boat != "":
            if boat not in boats:
                boats[boat] = 1
            else:
                boats[boat] += 1

print(f"nb  passagers :{nb_passagers_with_age}")
print(f"age total :{age_total}")
print(f"age moyen = : {age_total / nb_passagers_with_age}")


print("------ Classe ------")
print(f"nb passagers classe 1 : {survive_classe1}")
print(f"nb passagers classe 2 : {survive_classe2}")
print(f"nb passagers classe 3 : {survive_classe3}")

print("------ Survivant ------")
print(f"pourcentage survivant classe1 : {survive_classe1 / nb_class1}")
print(f"pourcentage survivant classe2 : {survive_classe2 / nb_class2}")
print(f"pourcentage survivant classe3 : {survive_classe3 / nb_class3}")

bateau_max = max(boats, key=boats.get)
nb_sauves = boats[bateau_max]
print(f"Le bateau de sauvetage ayant sauvé le plus de passagers est le n°{bateau_max} avec {nb_sauves} passagers sauvés.")
