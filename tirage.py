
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


#fonction qui ramene les scores entre 0 et 1 (une fois par instance)
def normaliser(scores):

    if not scores:
        return []

    minimum = min(scores)
    maximum = max(scores)

    #si tous les scores sont identiques : meme valeur pour tous (1, comme dans l'enonce)
    if maximum == minimum:
        return [1.0 for _ in scores]

    return [(score - minimum) / (maximum - minimum) for score in scores]

#fonction sans hasard : position du premier coefficient dont le cumul depasse strictement u
def position_cumul(coefficients, u):

    cumul = 0.0

    for position, coefficient in enumerate(coefficients):
        cumul += coefficient

        if u < cumul:
            return position

    #les arrondis empechent tout depassement : dernier candidat de coefficient non nul
    for position in range(len(coefficients) - 1, -1, -1):
        if coefficients[position] > 0:
            return position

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





