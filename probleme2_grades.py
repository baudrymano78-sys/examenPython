#Gestion des notes d'une classe
def calculer_statistiques(liste_etudiants):
    notes = [etu[1] for etu in liste_etudiants]
    moyenne = sum(notes) / len(notes)
    maximale = max(notes)
    minimale = min(notes)
    return moyenne, maximale, minimale

def filtrer_etudiants(liste_etudiants):
    admis = []
    ajournes = []
    noms_admis = []

    for nom, note in liste_etudiants:
        if note >= 10:
            admis.append((nom, note))
            noms_admis.append(nom)
        else:
            ajournes.append((nom, note))
    
    # Trier la liste des noms des admis par ordre alphabétique
    noms_admis.sort()
    return admis, ajournes, noms_admis

# Données fournies
students = [
    ("Ali", 12),
    ("Fatou", 17),
    ("Moussa", 9),
    ("Awa", 14),
    ("Ibrahima", 7)
]

# 1. Affiche tous les étudiants avec leurs notes
print("Liste des étudiants :")
for etudiant in students:
    print(f"- {etudiant[0]} : {etudiant[1]}")

# 2. Calcule et affiche moyenne, max, min
moy, nota_max, nota_min = calculer_statistiques(students)
print(f"\nMoyenne de la classe : {moy:.2f}")
print(f"Note maximale : {nota_max}")
print(f"Note minimale : {nota_min}")

# 3. Filtrage et affichage des listes
admis, ajournes, noms_admis_tries = filtrer_etudiants(students)

print(f"\nÉtudiants admis : {admis}")
print(f"Étudiants ajournés : {ajournes}")
print(f"Noms des admis (triés) : {noms_admis_tries}")