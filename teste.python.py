from datetime import date

def calculer_age(date_naissance):
    aujourdhui = date.today()
    # On soustrait l'année de naissance de l'année actuelle
    age = aujourdhui.year - date_naissance.year
    
    # On vérifie si l'anniversaire est déjà passé cette année
    # (aujourdhui.month, aujourdhui.day) < (date_naissance.month, date_naissance.day)
    # Renvoie True (1) si l'anniversaire n'est pas encore passé, sinon False (0)
    anniversaire_pas_passe = (aujourdhui.month, aujourdhui.day) < (date_naissance.month, date_naissance.day)
    
    return age - anniversaire_pas_passe

# --- Test du code ---
print("--- Calculateur d'âge ---")
annee = int(input("Année de naissance (ex: 1995) : "))
mois = int(input("Mois de naissance (1-12) : "))
jour = int(input("Jour de naissance (1-31) : "))

try:
    naissance = date(annee, mois, jour)
    age_final = calculer_age(naissance)
    print(f"\nVous avez {age_final} ans.")
except ValueError:
    print("\nErreur : La date saisie est invalide.")