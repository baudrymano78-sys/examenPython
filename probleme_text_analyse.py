
def analyser_et_transformer():
    # Demande à l'utilisateur d'entrer une phrase
    phrase = input("Veuillez entrer une phrase : ")

    # Convertit la phrase en minuscules
    phrase_min = phrase.lower()

    # Découpe la phrase en une liste de mots
    mots = phrase_min.split()

    # Variables pour les statistiques
    nb_mots = len(mots)
    mot_le_plus_long = ""
    total_voyelles = 0
    voyelles = "aeiouy"
    mots_transformes = []

    # Utilisation d'une boucle for pour le traitement
    for mot in mots:
        # Déterminer le mot le plus long
        if len(mot) > len(mot_le_plus_long):
            mot_le_plus_long = mot

        # Compter les voyelles dans le mot
        for lettre in mot:
            if lettre in voyelles:
                total_voyelles += 1

        # Construire la nouvelle phrase selon la longueur
        if len(mot) % 2 == 0:
            # Longueur paire : converti en majuscules
            mots_transformes.append(mot.upper())
        else:
            # Longueur impaire : reste inchangé
            mots_transformes.append(mot)

    # Affichage des résultats
    print(f"\nNombre total de mots : {nb_mots}")
    print(f"Le mot le plus long : {mot_le_plus_long}")
    print(f"Nombre total de voyelles : {total_voyelles}")
    
    # Reconstitution de la phrase avec join (méthode de chaîne)
    resultat_final = " ".join(mots_transformes)
    print(f"Nouvelle phrase : {resultat_final}")

# Appel de la fonction définie par l'étudiant
analyser_et_transformer()