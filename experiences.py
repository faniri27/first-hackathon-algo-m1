import csv
import random
from pathlib import Path
from sac_a_dos import tentative
from tirage import qualites, normaliser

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
    
    #Créer le dossier resultats s'il n'existe pas
    dossier = Path("resultats")
    dossier.mkdir(exist_ok=True)

    #Construire le chemin du fichier
    chemin = dossier / nom_fichier

    #Ouvrir le fichier en mode écriture
    with open(chemin, "w", newline="", encoding="utf-8") as fichier:

        #Préparer l'écriture des données sous forme de tableau
        ecrivain = csv.DictWriter(
            fichier,
            fieldnames=COLONNES
        )

        #Écrire la première ligne avec les noms des colonnes
        ecrivain.writeheader()

        #Écrire toutes les lignes de résultats
        ecrivain.writerows(lignes)

    #Retourner le chemin du fichier créé
    return chemin


#fonction qui realise plusieurs tentatives et mesure le taux de réussite
def mesurer(instance, reglage, graine, nombre_tentatives, nom_instance="instance"):

    objets = instance["objets"]
    K = instance["capacite"]
    V = instance["cible"]

    regle = reglage.get("regle", "uniforme")
    critere = reglage.get("critere", "aucun")
    temperature = reglage.get("temperature")

    #Préparer les scores et la température selon la stratégie
    if regle == "uniforme":
        scores = None
        temperature = None

    elif regle == "glouton":
        scores_bruts = qualites(objets, critere)
        scores = normaliser(scores_bruts)
        temperature = 0

    elif regle == "softmax":
        if temperature is None or temperature <= 0:
            raise ValueError("Le softmax nécessite une température positive.")

        scores_bruts = qualites(objets, critere)
        scores = normaliser(scores_bruts)

    else:
        raise ValueError("Règle inconnue : " + regle)

    #Créer le générateur aléatoire
    generateur = random.Random(graine)

    succes = 0

    #Répéter les tentatives
    for _ in range(nombre_tentatives):

        resultat = tentative(
            objets,
            K,
            V,
            generateur,
            scores=scores,
            T=temperature
        )

        if resultat is not None:
            succes += 1

    taux = succes / nombre_tentatives

    return {
        "instance": nom_instance,
        "regle": regle,
        "critere": critere,
        "temperature": "" if temperature is None else temperature,
        "graine": graine,
        "tentatives": nombre_tentatives,
        "succes": succes,
        "taux": taux
    }





if __name__ == "__main__":

    from sac_a_dos import charger_instance

    #Charger l'instance compromis_10
    instance = charger_instance("instances/compromis_10.json")

    #Définir les sept réglages à tester
    reglages = [
        {"regle": "uniforme", "critere": "aucun", "temperature": None},

        {"regle": "glouton", "critere": "densite", "temperature": 0},

        {"regle": "softmax", "critere": "densite", "temperature": 0.05},
        {"regle": "softmax", "critere": "densite", "temperature": 0.15},
        {"regle": "softmax", "critere": "densite", "temperature": 0.30},
        {"regle": "softmax", "critere": "densite", "temperature": 0.70},
        {"regle": "softmax", "critere": "densite", "temperature": 2}
    ]

    #Définir les graines aléatoires
    graines = [101, 202, 303]

    resultats = []

    #Exécuter toutes les expériences
    for reglage in reglages:
        for graine in graines:

            resultat = mesurer(
                instance,
                reglage,
                graine,
                nombre_tentatives=300,
                nom_instance="compromis_10"
            )

            resultats.append(resultat)

            print("\nRésultat obtenu :")
            print(resultat)

    #Enregistrer les résultats dans un fichier CSV
    chemin = ecrire_csv("q7_compromis_10.csv", resultats)

    print("\nToutes les expériences sont terminées !")
    print("Nombre de lignes :", len(resultats))
    print("Fichier créé :", chemin)
