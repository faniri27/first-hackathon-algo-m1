import csv
from pathlib import Path

COLONNES = [
    "instance",
    "regle",
    "critere",
    "temperature",
    "graine",
    "tentatives",
    "succes",
    "taux",
]

#fonction pour enregistrer les resultats d'experiences dans un fichier CSV
def ecrire_csv(nom_fichier, lignes):
    dossier = Path("resultats")
    dossier.mkdir(exist_ok=True)
    
    chemin = dossier / nom_fichier
    with open(chemin, "w", newline="", encoding="utf-8") as fichier:
        ecrivain = csv.DictWriter(
            fichier, fieldnames=COLONNES
        )
        ecrivain.writeheader()
        ecrivain.writerows(lignes)
        
    return chemin


if __name__ == "__main__":

    resultat_test = {
        "instance": "cours_3",
        "regle": "uniforme",
        "critere": "aucun",
        "temperature": "",
        "graine": 101,
        "tentatives": 300,
        "succes": 120,
        "taux": 0.4,
    }

    chemin = ecrire_csv(
        "test_m3.csv",
        [resultat_test]
    )

    print("Fichier créé :", chemin)
