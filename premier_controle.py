"""Premier contrôle (Partie 1) : mesure du tirage uniforme sur cours_3,
puis solveur à budget sur cours_3 et impossible_3.

Lancer depuis la racine du dépôt :  python premier_controle.py
"""
import random

from sac_a_dos import charger_instance, tentative, solveur
from experiences import ecrire_csv

GRAINES = [101, 202, 303]   # graines imposées par l'énoncé
N = 300                     # tentatives par graine
BUDGET = 300                # budget du solveur


def compter_succes(objets, K, V, graine, n):
    """Lance n tentatives uniformes avec UN générateur créé à partir de la graine.
    Renvoie le nombre de tentatives réussies."""
    rng = random.Random(graine)          # créé une seule fois pour les n tentatives
    succes = 0
    for _ in range(n):
        if tentative(objets, K, V, rng) is not None:
            succes += 1
    return succes


if __name__ == "__main__":
    # ---------- 1. Mesure du taux de succès sur cours_3 ----------
    inst = charger_instance("instances/cours_3.json")
    objets, K, V = inst["objets"], inst["capacite"], inst["cible"]

    print("Mesure sur cours_3 (tirage uniforme)")
    print("Graine | Tentatives | Succès | Taux")
    lignes = []
    total_succes = 0
    for graine in GRAINES:
        succes = compter_succes(objets, K, V, graine, N)
        total_succes += succes
        print(f"{graine:6} | {N:10} | {succes:6} | {succes / N:.3f}")
        lignes.append({
            "instance": "cours_3",
            "regle": "uniforme",
            "critere": "aucun",
            "temperature": "",
            "graine": graine,
            "tentatives": N,
            "succes": succes,
            "taux": round(succes / N, 4),
        })

    total = N * len(GRAINES)
    print(f" Total | {total:10} | {total_succes:6} | {total_succes / total:.3f}")

    chemin = ecrire_csv("premier_controle.csv", lignes)
    print("Mesures enregistrées dans", chemin)

    # ---------- 2. Solveur à budget sur cours_3 et impossible_3 ----------
    print()
    print(f"Solveur à budget ({BUDGET} tentatives au plus, graine 101)")
    for nom in ["cours_3", "impossible_3"]:
        inst = charger_instance(f"instances/{nom}.json")
        rng = random.Random(101)
        reponse, temoin, essais = solveur(inst["objets"], inst["capacite"],
                                          inst["cible"], BUDGET, rng)
        print(f"  {nom:13} : {reponse:8} témoin = {temoin}, tentatives utilisées = {essais}")
