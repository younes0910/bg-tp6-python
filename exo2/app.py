# TP6 - Exo2 : gestion des comptes bancaires
# Fichier : exo2/app.py
#
# Le code est commente avec le numero de diapositive du cours
# (PRAVAN_Cours_ch4-2_PYTHON.pdf) pour chaque concept utilise.

# ----------------------------------------------------------------------
# C : liste de comptes. Chaque compte est un dictionnaire avec les
# entrees "nom" et "solde" (enonces 1 et 2 du TP).
# Liste (slide 26), dictionnaire (slide 29), liste de dictionnaires
# (slide 30).
# ----------------------------------------------------------------------
C = [
    {"nom": "compte1", "solde": 3000},
    {"nom": "compte2", "solde": 750},
    {"nom": "compte3", "solde": 1000},
]


# ----------------------------------------------------------------------
# Validation d'un montant.
# Un montant doit etre un nombre (int ou float, slide 24), pas un bool
# (bool est un sous-type d'int en Python) et doit etre strictement
# positif (operateur > , slide 31 ; condition , slide 32).
# ----------------------------------------------------------------------
def _montant_valide(somme) -> bool:
    return (
        isinstance(somme, (int, float))
        and not isinstance(somme, bool)
        and somme > 0
    )


# ----------------------------------------------------------------------
# deposer(c: dict, somme: float) -> dict
# Ajoute somme au solde du compte c. La validation se fait avant la
# modification (slide 32). Le dictionnaire c est modifie en place
# (slide 29). La fonction retourne un dictionnaire JSON avec les cles
# "compte" et "solde", comme dans l'enonce (slide 29).
# ----------------------------------------------------------------------
def deposer(c: dict, somme: float) -> dict:
    if not _montant_valide(somme):
        return {"erreur": "montant invalide", "compte": c["nom"], "solde": c["solde"]}
    c["solde"] = c["solde"] + somme
    return {"compte": c["nom"], "solde": c["solde"]}


# ----------------------------------------------------------------------
# retirer(c: dict, somme: float) -> dict
# Retire somme du solde de c apres avoir valide le montant et verifie
# que le solde est suffisant (slides 31 et 32). Retourne le compte
# mis a jour au format JSON (slide 29).
# ----------------------------------------------------------------------
def retirer(c: dict, somme: float) -> dict:
    if not _montant_valide(somme):
        return {"erreur": "montant invalide", "compte": c["nom"], "solde": c["solde"]}
    if somme > c["solde"]:
        return {"erreur": "solde insuffisant", "compte": c["nom"], "solde": c["solde"]}
    c["solde"] = c["solde"] - somme
    return {"compte": c["nom"], "solde": c["solde"]}


# ----------------------------------------------------------------------
# afficher(c: list) -> dict
# Parcourt la liste c avec une boucle for (slide 33) et additionne les
# soldes (operateur + , slide 31). Affiche le total avec print() (slide
# 16) et retourne le JSON demandé : {"total": ...}.
# ----------------------------------------------------------------------
def afficher(c: list) -> dict:
    total = 0
    for compte in c:
        total = total + compte["solde"]
    print(f"Solde total : {total}")
    return {"total": total}


# ----------------------------------------------------------------------
# filtre1000(c: list) -> list
# Liste en comprehension (slide 26) avec une condition >= 1000
# (slide 31). Chaque compte retourne est un dictionnaire JSON avec les
# cles "compte" et "solde" (forme de l'exemple de l'enonce).
# ----------------------------------------------------------------------
def filtre1000(c: list) -> list:
    return [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in c
        if compte["solde"] >= 1000
    ]


# ----------------------------------------------------------------------
# trier_par_solde(c: list) -> list
# Trie une copie de la liste par solde decroissant avec sorted() et
# reverse=True (slide 31 ; fonction avec parametre et retour , slide 34).
# La comprehension convertit chaque compte au format JSON "compte"/
# "solde". La liste d'origine n'est pas modifiee.
# ----------------------------------------------------------------------
def trier_par_solde(c: list) -> list:
    comptes_tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)
    return [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in comptes_tries
    ]


# Alias plus court : certains enonces parlent simplement de "trier".
trier = trier_par_solde


# ----------------------------------------------------------------------
# Demonstration : on appelle les fonctions et on affiche leurs resultats
# JSON avec print() (slide 16). Les fonctions de deposer/retirer
# modifient le compte passe en parametre, comme précise par l'enonce.
# ----------------------------------------------------------------------
if __name__ == "__main__":
    print(deposer(C[0], 500))
    print(retirer(C[1], 100))
    print(retirer(C[1], 99999))  # solde insuffisant
    print(deposer(C[1], -5))     # montant invalide
    print(afficher(C))
    print(filtre1000(C))
    print(trier_par_solde(C))