
import random
import math


#fonction qui calcule le score de chaque objet selon le critere choisi
def qualites(objets, critere):

    scores = []

    for objet in objets:
        poids = objet[0]
        valeur = objet[1]

        if critere == "valeur":
            score = valeur

        elif critere == "densite":
            if poids == 0:
                score = 0
            else:
                score = valeur / poids

        else:
            raise ValueError("Critère inconnu : " + critere)

        scores.append(score)

    return scores


#fonction qui ramene les scores entre 0 et 1
def normaliser(scores):

    if not scores:
        return []

    minimum = min(scores)
    maximum = max(scores)

    #si tous les scores sont identiques
    if maximum == minimum:
        return [0.0 for _ in scores]

    scores_normalises = []

    for score in scores:
        score_normalise = (score - minimum) / (maximum - minimum)
        scores_normalises.append(score_normalise)

    return scores_normalises



#fonction qui choisit un candidat selon la temperature T
def choisir(candidats, rng, scores=None, T=None):

    """T=None : tirage uniforme.
    T=0    : choix glouton.
    T>0    : choix selon la methode softmax. """

    #verifier qu'il existe des candidats
    if not candidats:
        raise ValueError("La liste des candidats est vide.")

    #strategie 1 : tirage uniforme
    if T is None:
        u = rng.random()
        return candidats[int(u * len(candidats))]

    #verifier que les scores sont disponibles
    if scores is None:
        raise ValueError("Les scores sont nécessaires.")

    #strategie 2 : glouton
    if T == 0:
        meilleur_score = max(scores[i] for i in candidats)

        meilleurs = [
            i for i in candidats
            if scores[i] == meilleur_score
        ]

        #en cas d'egalite, choisir parmi les meilleurs
        return rng.choice(meilleurs)

    #verifier que la temperature est positive
    if T < 0:
        raise ValueError("La température doit être positive.")

    #strategie 3 : softmax
    meilleur_score = max(scores[i] for i in candidats)

    poids = [
        math.exp((scores[i] - meilleur_score) / T)
        for i in candidats
    ]

    somme_poids = sum(poids)

    probabilites = [
        p / somme_poids for p in poids
    ]

    #effectuer un tirage selon les probabilités calculees
    u = rng.random()
    cumul = 0

    for i, probabilite in zip(candidats, probabilites):
        cumul += probabilite

        if u < cumul:
            return i

    #securite contre les petites erreurs d'arrondi
    return candidats[-1]





