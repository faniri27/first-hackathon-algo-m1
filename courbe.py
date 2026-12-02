
import csv
from pathlib import Path
import matplotlib.pyplot as plt


#Lire les résultats de la question 7
chemin_csv = Path("resultats/q7_compromis_10.csv")

groupes = {}

with open(chemin_csv, "r", encoding="utf-8") as fichier:
    lecteur = csv.DictReader(fichier)

    for ligne in lecteur:
        regle = ligne["regle"]
        temperature = ligne["temperature"].strip()

        cle = (regle, temperature)

        if cle not in groupes:
            groupes[cle] = {
                "succes": 0,
                "tentatives": 0
            }

        groupes[cle]["succes"] += int(ligne["succes"])
        groupes[cle]["tentatives"] += int(ligne["tentatives"])


#Calculer les taux de réussite
taux_uniforme = (
    groupes[("uniforme", "")]["succes"]
    / groupes[("uniforme", "")]["tentatives"]
) * 100

taux_glouton = (
    groupes[("glouton", "0")]["succes"]
    / groupes[("glouton", "0")]["tentatives"]
) * 100


#Récupérer les résultats du softmax
temperatures = []
taux_softmax = []

for (regle, temperature), donnees in groupes.items():
    if regle == "softmax":
        taux = (
            donnees["succes"] / donnees["tentatives"]
        ) * 100

        temperatures.append(float(temperature))
        taux_softmax.append(taux)


#Trier les températures dans l'ordre croissant
resultats_tries = sorted(zip(temperatures, taux_softmax))

temperatures = [element[0] for element in resultats_tries]
taux_softmax = [element[1] for element in resultats_tries]


#Afficher les taux de réussite
print("Taux de réussite globaux :")
print(f"Uniforme : {taux_uniforme:.2f} %")
print(f"Glouton : {taux_glouton:.2f} %")

for temperature, taux in zip(temperatures, taux_softmax):
    print(f"Softmax T={temperature} : {taux:.2f} %")


#Construire le graphique
plt.figure(figsize=(10, 6))

plt.plot(
    temperatures,
    taux_softmax,
    marker="o",
    label="Softmax"
)

#Référence du tirage uniforme
plt.axhline(
    y=taux_uniforme,
    linestyle="--",
    label=f"Uniforme ({taux_uniforme:.2f} %)"
)

#Référence de la stratégie gloutonne
plt.axhline(
    y=taux_glouton,
    linestyle=":",
    label=f"Glouton T=0 ({taux_glouton:.2f} %)"
)

plt.xscale("log")
plt.xlabel("Température (échelle logarithmique)")
plt.ylabel("Taux de réussite (%)")
plt.title("Influence de la température sur le taux de réussite")

plt.ylim(0, 100)
plt.xticks(temperatures, [str(t) for t in temperatures])
plt.grid(True)
plt.legend()
plt.tight_layout()


#Enregistrer le graphique
dossier = Path("figures")
dossier.mkdir(exist_ok=True)

chemin_image = dossier / "q8_compromis_10.png"

plt.savefig(chemin_image, dpi=300)

print("\nGraphique enregistré :", chemin_image)

