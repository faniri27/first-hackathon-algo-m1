
import random
import math

#fonction qui choisit un candidat : un seul tirage de u par choix
def choisir(candidats, rng, scores=None, T=None):

    p = probabilites(candidats, scores, T)
    u = rng.random()
    return candidats[position_cumul(p, u)]





