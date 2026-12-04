def creer_dictionnaire_etudiants(chaine):
    etudiants = {}

    lignes = chaine.strip().splitlines()

    for ligne in lignes:
        numero, nom, prenom = ligne.split(';')

        etudiants[numero] = prenom + " " + nom

    return etudiants


chaine_etudiants = """213615200;BESNIER;JEAN
213565488;DUPOND;MARC
214665555;DURAND;JULIE"""

resultat = creer_dictionnaire_etudiants(chaine_etudiants)
print(resultat)
