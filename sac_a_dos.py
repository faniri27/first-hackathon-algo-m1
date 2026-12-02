import json
import random

from tirage import choisir   # le choisir de M2 (tirage.py)


def charger_instance(chemin):
    """Lit un fichier d'instance JSON et renvoie son contenu (un dictionnaire)."""
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def valider(objets, K, V, indices):
    """Renvoie True si les objets choisis (leurs indices) forment un témoin :
    poids total <= K et valeur totale >= V. Sinon renvoie False."""
    n = len(objets)

    # 1. Chaque indice doit être un entier entre 0 et n - 1
    # mila entier et positif ilay izy
    for i in indices:
        if not isinstance(i, int) or not 0 <= i < n:
            return False

    # 2. Pas de doublon : un objet est pris au plus une fois
    # set: fonction i garder element qu une seule fois
    if len(set(indices)) != len(indices):
        return False

    # 3. Le poids total ne doit pas dépasser la capacité
    # [A][1e element cad poids], somme wixi, wi poids
    poids_total = sum(objets[i][0] for i in indices)
    if poids_total > K:
        return False

    # 4. La valeur totale doit atteindre la cible vixi formule, vi = valeur
    valeur_totale = sum(objets[i][1] for i in indices)
    if valeur_totale < V:
        return False

    return True

#fonction qui construit une solution en ajoutant des objets au sac
def tentative(objets, K, V, generateur, scores=None, T=None):

    indices = []
    poids_total = 0
    valeur_total = 0

    while valeur_total < V:

        candidats = [
            i for i, objet in enumerate(objets)
            if i not in indices and poids_total + objet[0] <= K
        ]

        if not candidats:
            return None

        # Choisir un candidat parmi les objets disponibles
        indice = choisir(candidats, generateur, scores, T)

        # Ajouter l'objet choisi dans le sac
        indices.append(indice)

        # Mettre à jour le poids et la valeur totale
        poids_total += objets[indice][0]
        valeur_total += objets[indice][1]

    # Vérifier une dernière fois que la solution est valide
    if valider(objets, K, V, indices):
        return indices

    return None


def tentative(objets, K, V, rng, scores=None, T=None):
    """Une tentative : part du sac vide et ajoute les objets un par un.
    Renvoie la liste des indices (témoin validé) si la cible est atteinte,
    ou None si plus aucun objet ne tient."""
    sac = []      # indices des objets pris
    poids = 0     # poids actuellement dans le sac
    valeur = 0    # valeur actuellement dans le sac

    while True:
        # 1. La cible est-elle atteinte ? Si oui, on renvoie le témoin validé
        if valeur >= V:
            assert valider(objets, K, V, sac)
            return sac

        # 2. Candidats : listes des objets pas encore pris ET qui tiennent encore
        candidats = [j for j in range(len(objets))
                     if j not in sac and poids + objets[j][0] <= K]

        # 3. Plus aucun candidat : échec de la tentative
        # liste ne contient que les candidats qui peuvent encore etre contenu du coup vide le izy
        if not candidats:
            return None

        # 4. Un seul tirage, puis on ajoute l'objet au sac
        j = choisir(candidats, rng, scores, T)
        sac.append(j)
        poids += objets[j][0]
        valeur += objets[j][1]


def solveur(objets, K, V, budget, rng, scores=None, T=None):
    """Solveur à budget : enchaîne au plus `budget` tentatives.
    Renvoie ("OUI", témoin, nombre de tentatives utilisées) au premier témoin,
    ou ("INCONNU", None, budget) si toutes les tentatives ont échoué."""
    for essai in range(1, budget + 1):
        temoin = tentative(objets, K, V, rng, scores, T)
        if temoin is not None:
            return "OUI", temoin, essai
    return "INCONNU", None, budget


if __name__ == "__main__":
    inst = charger_instance("instances/cours_3.json")
    objets, K, V = inst["objets"], inst["capacite"], inst["cible"]
    print("Objets :", objets, "| K =", K, "| V =", V)
    print("{A, B}        :", valider(objets, K, V, [0, 1]))
    print("{A}           :", valider(objets, K, V, [0]))
    print("{B, C}        :", valider(objets, K, V, [1, 2]))
    print("doublon [1,1] :", valider(objets, K, V, [1, 1]))
    print("hors bornes   :", valider(objets, K, V, [5]))
    print("négatif [-1]  :", valider(objets, K, V, [-1]))
    print("sac vide      :", valider(objets, K, V, []))

    # Tests de tentative (Q3)
    print()
    print("10 tentatives sur cours_3 (graine 101) :")
    rng = random.Random(101)
    essai1 = [tentative(objets, K, V, rng) for _ in range(10)]
    for numero, resultat in enumerate(essai1, start=1):
        if resultat is None:
            print(f"  Tentative {numero:2} : absence de témoin")
        else:
            print(f"  Tentative {numero:2} : témoin validé {resultat}")

    rng = random.Random(101)
    essai2 = [tentative(objets, K, V, rng) for _ in range(10)]
    print("Même graine, mêmes résultats :", essai1 == essai2)

    imp = charger_instance("instances/impossible_3.json")
    rng = random.Random(101)
    resultats = [tentative(imp["objets"], imp["capacite"], imp["cible"], rng)
                 for _ in range(300)]
    print("impossible_3 : succès sur 300 :", sum(r is not None for r in resultats))
