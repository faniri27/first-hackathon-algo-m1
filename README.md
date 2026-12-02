<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** … (5 étudiants au plus) · **Mention et niveau :** …

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| … | @… |
| … | @… |
| … | @… |

| | |
|---|---|
| **Dépôt** | https://github.com/… |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui / Non |
| **Date du dernier commit** | … |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | … |
| **Bibliothèques utilisées** (et pourquoi) | … |
| **Générateur pseudo-aléatoire** | … (lequel, comment il est initialisé) |
| **Graines** | … |
| **Tentatives par graine et par réglage** | … |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
…
```

Organisation du dépôt (un mot par fichier ou dossier) :

```
…
```

Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

…

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | 4 + 3 = 7 | 7 + 5 = 12 | Refusé : 7 > 6, le sac déborde. La valeur suffirait, mais pas le poids. |
| (1, 0, 0) | {A} | 4 | 7 | Refusé : le poids passe, mais 7 < 10, la cible n'est pas atteinte. |
| (0, 1, 1) | {B, C} | 3 + 3 = 6 | 5 + 5 = 10 | Accepté, c'est un témoin : 6 ≤ 6 et 10 ≥ 10. Les deux limites sont atteintes pile, d'où l'importance d'écrire ≤ et ≥ dans le code. |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

On a fait l'arbre des tirages. Au départ le sac est vide et les trois objets tiennent, donc chacun sort avec une chance sur 3.

- **A en premier** : il reste 6 − 4 = 2 de place. B et C pèsent 3, plus rien ne rentre. On s'arrête avec une valeur de 7 : échec.
- **B en premier** : il reste 3. A (poids 4) ne rentre plus, C (poids 3) oui. C est le seul candidat, il est donc pris à coup sûr. {B, C} vaut 10 : succès.
- **C en premier** : même chose avec B à la place de C : succès.

P(succès) = 1/3 × 1 + 1/3 × 1 = **2/3 ≈ 66,7 %**.

En fait, tout se joue au premier tirage : si A sort en premier, la tentative est perdue.

### Questions 2 et 3 — nos choix d'implémentation

- **Représentation des objets, d'une décision x et d'un témoin.** Les objets sont lus directement dans le fichier JSON (`charger_instance`). C'est une liste de couples `[poids, valeur]`, et l'objet i est `objets[i]`. Une décision x est représentée par la liste des indices des objets pris : x = (0, 1, 1) devient `[1, 2]`. Un témoin est simplement une liste d'indices acceptée par `valider`.
- **Ce que vérifie notre fonction de validation, dans quel ordre.** `valider(objets, K, V, indices)` fait quatre vérifications, dans cet ordre, et renvoie `False` dès que l'une d'elles échoue :
  1. chaque indice est un entier compris entre 0 et n − 1. Sans ce test, `[-1]` passerait sans erreur, car en Python `objets[-1]` désigne le dernier objet ;
  2. il n'y a pas de doublon (on compare `len(set(indices))` et `len(indices)`). Sans ce test, `[1, 1]`, c'est-à-dire B pris deux fois, pèserait 6, vaudrait 10 et serait accepté ;
  3. le poids total est ≤ K ;
  4. la valeur totale est ≥ V.

  On vérifie les indices en premier pour ne jamais lire `objets[i]` avec un indice faux. Sur `cours_3`, on retrouve les verdicts de la question 1, et `[1, 1]`, `[5]`, `[-1]` et `[]` sont bien refusés.
- **Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête.** On part d'un sac vide (poids 0, valeur 0). À chaque tour :
  1. si la valeur atteint V, on fait vérifier le sac par `valider`, puis on le renvoie ;
  2. sinon, on construit la liste des candidats : les indices j qui ne sont pas encore dans le sac et tels que poids actuel + wⱼ ≤ K ;
  3. si cette liste est vide, plus rien ne rentre, et on renvoie `None` (absence de témoin) ;
  4. sinon, `choisir` (dans `tirage.py`) tire un seul candidat, on l'ajoute, et on met à jour le poids et la valeur.

  Les variables sont créées dans la fonction, donc chaque tentative repart du sac vide. Sur `cours_3`, les seules issues possibles sont `[1, 2]`, `[2, 1]` (le même sac rempli dans l'autre ordre) ou `None`, ce qui correspond bien aux trois branches de l'arbre.

### Premier contrôle

Mesures lancées avec `python premier_controle.py`. Les données brutes sont dans `resultats/premier_controle.csv`.

| Instance | Graine | Tentatives | Succès | Taux |
|---|---|---|---|---|
| `cours_3` | 101 | 300 | 188 | 0,627 |
| `cours_3` | 202 | 300 | 206 | 0,687 |
| `cours_3` | 303 | 300 | 208 | 0,693 |
| **Total** | | 900 | 602 | **0,669** |

Écart entre notre prédiction et notre mesure, et explication :

On avait prédit 2/3 ≈ 0,667, et on mesure 602/900 ≈ 0,669 : l'écart n'est que de 0,2 point. D'une graine à l'autre, le taux bouge davantage (de 0,627 à 0,693). C'est le hasard de l'échantillonnage.

Avec 300 tentatives, l'écart-type d'une proportion vaut √(p(1 − p)/n) = √(0,667 × 0,333 / 300) ≈ 0,027, soit environ 2,7 points. La graine 101 est 4 points en dessous, soit à peu près 1,5 écart-type : rien d'anormal. Sur les 900 tentatives, l'écart-type descend à environ 0,016, ce qui explique que le total soit beaucoup plus proche de la prédiction que chaque graine prise seule.

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :

Budget de 300 tentatives, graine 101 :

| Instance | Réponse | Témoin | Tentatives utilisées |
|---|---|---|---|
| `cours_3` | OUI | `[1, 2]`, soit {B, C} | 1 |
| `impossible_3` | INCONNU | aucun | 300 (tout le budget) |

Sur `cours_3`, la toute première tentative a suffi. Sur `impossible_3`, les 300 tentatives ont échoué.

**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

Le solveur ne répond OUI que lorsqu'il a un témoin validé en main : un OUI est donc une preuve. En revanche, quand les 300 tentatives échouent, il a seulement essayé quelques sacs au hasard, parfois les mêmes plusieurs fois. Il n'a pas parcouru tous les sous-ensembles. Ne rien trouver ne prouve donc pas qu'il n'y a rien à trouver, et c'est pour ça qu'il répond INCONNU et pas NON.

Ce qu'on peut conclure : avec cette règle de choix et ce budget, aucun témoin n'a été trouvé. Ce qu'on ne peut pas conclure : que le problème n'a pas de solution.

Pour `impossible_3`, on sait que la vraie réponse est NON, mais pour une autre raison : l'optimum indiqué dans le fichier vaut 10 < 11, et avec 3 objets, on peut vérifier les 2³ = 8 sacs à la main. Pour qu'un programme réponde NON avec certitude, il faudrait une recherche exhaustive, comme le backtracking du cours. Elle coûte de l'ordre de 2ⁿ, ce qui devient impossible à faire pour n = 48.

---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

- Premier choix du glouton par valeur : … ; conséquence sur le remplissage : …
- Premier choix du glouton par densité : … ; conséquence sur le remplissage : …

### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :

…

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ | Pᵢ | Cumul |
|---|---|---|---|---|
| A | … | … | … | … |
| B | … | … | … | … |
| C | … | … | … | … |

Somme des probabilités : … · Objet tiré pour u = 0,60 : …

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

| Objet | Probabilité attendue | Fréquence observée |
|---|---|---|
| A | … | … |
| B | … | … |
| C | … | … |

Mesures sur `qualite_6` (scores normalisés) :

| Politique | Succès / tentatives | Taux |
|---|---|---|
| Uniforme | … | … |
| Glouton par valeur | … | … |
| Glouton par densité | … | … |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

…

---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

…

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| Uniforme | … | … |
| Glouton par densité (T = 0) | … | … |
| T = 0,05 | … | … |
| T = 0,15 | … | … |
| T = 0,30 | … | … |
| T = 0,70 | … | … |
| T = 2 | … | … |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](chemin/vers/notre_courbe.png)

**Meilleur réglage essayé :** …

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

…

---

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : …

1. Deux cibles sur la même instance : …
2. Les trois tailles à fraction d'optimum fixée : …
3. Comparaison des deux familles : …
4. Effet de la taille, conclusion : …
5. Comment interpréter un taux mesuré de 0 % : …

---

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

…

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

…

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| @faniri27 (M1) | Claude (Anthropic), modèle Claude Opus 5.5, utilisé via Claude Code | Comprendre l'énoncé et le cours ; organiser le travail et le répartir entre nous trois ; écrire du code à notre demande ; expliquer ce code ligne par ligne ; rédiger | `sac_a_dos.py` (`charger_instance`, `valider`, `tentative`, `solveur`), `premier_controle.py`, première version de `choisir` (uniforme) transmise à M2, section 1 de ce README |
| … | … | … | … |

### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. M1 : « je veux que tu me guides vraiment etape par etape du debut jusqu a la fin en python »
2. M1 : « nous sommes 3 personnes divise tout les question et explication en 3 even »
3. M1 : « code ces petits programmes d abord et explique moi ensuite, juste ce que tu as ecris »
4. M1 : « oui et pendant que tu code , montre ici aussi le code et explique d'une facon simple et limpide »
5. M1 : « ecris le readme , et fait que ça soit vraiment comme si c'etait un humain qui l'a ecrit , ensuite c'est quoi la prochaine etape »
6. …

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| Question 1 (calculs à la main) | — | Calculs faits par M1, puis corrigés avec l'IA (sur la branche B, M1 avait confondu le poids et la valeur) | — |
| `charger_instance`, `valider`, `solveur`, `premier_controle.py` | Oui, après relecture et tests | M1 a ajouté ses propres commentaires pour expliquer chaque vérification de `valider` | — |
| `tentative` | La fonction elle-même | L'affichage des tests a été changé à la demande de M1 (voir ci-dessous) ; le `choisir` provisoire a été remplacé par celui de M2 | — |
| Section 1 du README | Texte rédigé par l'IA à partir de nos propres résultats | Relu par M1 | — |
| … | … | … | … |

### Comment nous avons vérifié

Tests, calculs à la main, comparaison avec la théorie… Indiquez au moins une erreur ou limite repérée dans une réponse d'IA, ou dites qu'il n'y en a pas eu.

Partie 1 (M1) :

- Le bloc de test de `sac_a_dos.py` vérifie `valider` sur les trois décisions de la question 1, puis sur `[1, 1]`, `[5]`, `[-1]` et `[]`. Il vérifie aussi que `tentative` ne renvoie que `[1, 2]`, `[2, 1]` ou `None` sur `cours_3`, que la même graine redonne les mêmes résultats, et qu'il n'y a aucun succès sur `impossible_3`.
- Le taux mesuré (0,669) a été comparé à notre calcul à la main (2/3), puis à la diapo 4 du cours.
- Erreur repérée : dans la première version des tests, les résultats de `tentative` étaient affichés bruts (`[1, 2]`, `None`). M1 a fait remarquer que l'énoncé parle de « témoin validé » et d'« absence de témoin », et l'affichage a été corrigé.
- Limite repérée : `solveur` renvoie trois valeurs (réponse, témoin, nombre de tentatives), alors que notre contrat de départ en prévoyait deux. On l'a gardé ainsi, parce que ce README demande le budget utilisé. Seul `premier_controle.py` appelle `solveur`.

…

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| … | … |
| … | … |
| … | … |

---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

…

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| … | … |
| … | … |
| … | … |
