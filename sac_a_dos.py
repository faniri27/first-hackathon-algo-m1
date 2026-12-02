import json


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
