
import random
import math

#fonction qui calcule la probabilite de chaque candidat selon la regle
def probabilites(candidats, scores=None, T=None):

    """T=None : uniforme.
    T=0    : glouton (uniforme parmi les candidats de score maximal).
    T>0    : softmax a la temperature T."""

    if not candidats:
        raise ValueError("La liste des candidats est vide.")

    #strategie 1 : uniforme
    if T is None:
        return [1 / len(candidats)] * len(candidats)

    if scores is None:
        raise ValueError("Les scores sont nécessaires.")

    if T < 0:
        raise ValueError("La température doit être positive.")

    meilleur_score = max(scores[j] for j in candidats)

    #strategie 2 : glouton
    if T == 0:
        meilleurs = [j for j in candidats if scores[j] == meilleur_score]
        return [1 / len(meilleurs) if scores[j] == meilleur_score else 0.0
                for j in candidats]

    #strategie 3 : softmax (on soustrait le max pour eviter les exponentielles trop grandes)
    a = [math.exp((scores[j] - meilleur_score) / T) for j in candidats]
    somme = sum(a)
    return [a_i / somme for a_i in a]

#fonction qui choisit un candidat : un seul tirage de u par choix
def choisir(candidats, rng, scores=None, T=None):

    p = probabilites(candidats, scores, T)
    u = rng.random()
    return candidats[position_cumul(p, u)]





