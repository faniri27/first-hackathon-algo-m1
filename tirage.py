import random 
import math 

def choisir(candidats, rng, scores=None, T=None):
    """Tire UN indice uniformément parmi les candidats, avec un seul tirage de u.
    scores et T ne servent pas encore : ils serviront au glouton et au softmax (Q4)."""
    u = rng.random()                          # u dans [0, 1[
    return candidats[int(u * len(candidats))]
    