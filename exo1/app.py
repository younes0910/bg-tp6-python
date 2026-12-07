# TP6 - Exo1 : etudiants et statut ADMIS / AJOURNE
# Fichier : exo1/app.py
#
# Le code est commente avec le numero de diapositive du cours
# (PRAVAN_Cours_ch4-2_PYTHON.pdf) pour chaque concept utilise.

# ----------------------------------------------------------------------
# Donnees de l'etalon : une liste de tuples.
# Chaque tuple represente un etudiant :
#   (matricule, prenom, nom, note, coefficient)
# Le type list est vu au slide 26 et le type tuple au slide 27.
# Une liste de tuples est une structure composee voir slide 30.
# ----------------------------------------------------------------------
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]


# ----------------------------------------------------------------------
# B(note: float) -> bool
# Fonction avec un parametre type et une valeur de retour booleene (slide 34).
# L'operation >= est un operateur rationnel (slide 31).
# Le type bool contient les valeurs de verite True/False (slide 24).
# ----------------------------------------------------------------------
def B(note: float) -> bool:
    # Une note superieure ou egale a 10 correspond a l'admission.
    return note >= 10


# ----------------------------------------------------------------------
# A(students: list) -> list
# Parcourt la liste des etudiants avec une boucle for (slide 33),
# construit un dictionnaire par etudiant (slide 29) et une liste de
# dictionnaires (slide 30). A appelle B (slide 34).
# A ne contient aucun print (comme exige l'enonce).
# Remarque : l'image du slide affiche "ADMIS" pour 2000, mais la regle
# B(note) >= 10 et l'exemple de C donnent "AJOURNE" pour la note 7.
# On suit ici la regle et l'exemple C, qui sont coherents entre eux.
# ----------------------------------------------------------------------
def A(students: list) -> list:
    resultats = []  # liste vide (slide 26)
    # Decomposition du tuple en variables (slide 27).
    for matricule, prenom, nom, note, coefficient in students:
        # Operateur conditionnel if/else en une ligne (slide 32).
        statut = "ADMIS" if B(note) else "AJOURNE"
        # Creation d'un dictionnaire (slide 29) ajoute a la liste.
        resultats.append({"mat": matricule, "result": statut})
    return resultats


# ----------------------------------------------------------------------
# C(students: list) -> None
# Appelle B directement (slide 34) puis affiche chaque resultat avec
# print() et une f-string (slide 16) au format "mat: ADMIS/AJOURNE".
# ----------------------------------------------------------------------
def C(students: list) -> None:
    for matricule, prenom, nom, note, coefficient in students:
        # Nouvelle lecture de B (slide 34) et condition (slide 32).
        statut = "ADMIS" if B(note) else "AJOURNE"
        # Affichage avec print et f-string (slide 16).
        print(f"{matricule}: {statut}")


# Point d'entrée du programme : on execute C pour afficher les resultats.
# L'instruction if __name__ == "__main__" est un garde d'execution (slide 16).
if __name__ == "__main__":
    C(students)