# Mini projet 3 - Gestion des employés
# Niveau : L2 IRS - Programmation Python
# Bibliothèques utilisées : csv, os (standard) et getpass (standard)

import csv
import os
from getpass import getpass

# Noms des fichiers utilisés par le programme
EMPLOYES_FILE = "employes.csv"
USERS_FILE = "users.csv"
HIGH_SALARY_FILE = "high_salary.csv"
REPORT_FILE = "report.txt"

# Séparateur des colonnes dans les fichiers CSV
SEPARATEUR = ";"

# Colonnes du fichier employes.csv, dans l'ordre
CHAMPS = ["id", "nom", "prenom", "poste", "salaire", "departement"]


# ---------------------------------------------------------------
# Fonctions utilitaires (saisie et formatage)
# ---------------------------------------------------------------

def saisir_texte(message):
    # Demande un texte à l'utilisateur tant que la réponse est vide
    while True:
        valeur = input(message).strip()
        if valeur != "":
            return valeur
        print("Ce champ ne peut pas être vide.")


def saisir_salaire(message):
    # Demande un salaire positif (nombre) à l'utilisateur
    while True:
        texte = input(message).strip().replace(",", ".")
        try:
            salaire = float(texte)
            if salaire >= 0:
                return salaire
            print("Le salaire doit être positif.")
        except ValueError:
            print("Erreur : veuillez saisir un nombre.")


def texte_salaire(salaire):
    # Transforme un salaire en texte propre (3500.0 devient 3500)
    if salaire == int(salaire):
        return str(int(salaire))
    return str(salaire)


def trouver_par_id(employes, id_recherche):
    # Renvoie l'employé ayant cet ID, ou None s'il n'existe pas
    for emp in employes:
        if emp["id"] == id_recherche:
            return emp
    return None


def prochain_id(employes):
    # Calcule le prochain ID libre (le plus grand ID + 1)
    plus_grand = 0
    for emp in employes:
        try:
            if int(emp["id"]) > plus_grand:
                plus_grand = int(emp["id"])
        except ValueError:
            pass
    return plus_grand + 1


# ---------------------------------------------------------------
# 1. Lecture et écriture du fichier CSV
# ---------------------------------------------------------------

def charger_employes():
    # Lit employes.csv et renvoie une liste de dictionnaires
    employes = []

    if not os.path.exists(EMPLOYES_FILE):
        print(f"Erreur : le fichier {EMPLOYES_FILE} est introuvable.")
        return employes

    with open(EMPLOYES_FILE, "r", encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=SEPARATEUR)
        for ligne in lecteur:
            # Le salaire est converti en nombre pour pouvoir faire des calculs
            try:
                ligne["salaire"] = float(ligne["salaire"])
            except (ValueError, TypeError):
                print(f"Attention : salaire invalide pour l'ID {ligne.get('id')}, mis à 0.")
                ligne["salaire"] = 0.0
            employes.append(ligne)

    print(f"{len(employes)} employé(s) chargé(s) depuis {EMPLOYES_FILE}.")
    return employes


def sauvegarder_employes(employes):
    # Réécrit tout le fichier employes.csv avec la liste actuelle
    with open(EMPLOYES_FILE, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=CHAMPS, delimiter=SEPARATEUR)
        ecrivain.writeheader()
        for emp in employes:
            ligne = dict(emp)
            ligne["salaire"] = texte_salaire(emp["salaire"])
            ecrivain.writerow(ligne)
    print(f"Fichier {EMPLOYES_FILE} mis à jour.")


# ---------------------------------------------------------------
# 2. Nombre total d'employés
# ---------------------------------------------------------------

def afficher_nombre_employes(employes):
    # Affiche le nombre d'enregistrements
    print(f"Nombre total d'employés : {len(employes)}")


# ---------------------------------------------------------------
# 3. Moyenne des salaires
# ---------------------------------------------------------------

def calculer_moyenne_salaires(employes):
    # Renvoie la moyenne des salaires (0 si la liste est vide)
    if len(employes) == 0:
        return 0.0
    total = 0.0
    for emp in employes:
        total = total + emp["salaire"]
    return total / len(employes)


def afficher_moyenne_salaires(employes):
    # Affiche la moyenne des salaires avec 2 décimales
    moyenne = calculer_moyenne_salaires(employes)
    print(f"Moyenne des salaires : {moyenne:.2f} DT")


# ---------------------------------------------------------------
# 4. Filtrer les employés par département
# ---------------------------------------------------------------

def filtrer_par_departement(employes):
    # Demande un département et affiche les employés concernés
    dep = saisir_texte("Nom du département : ")
    resultats = []
    for emp in employes:
        # La comparaison ne tient pas compte des majuscules
        if emp["departement"].lower() == dep.lower():
            resultats.append(emp)

    if len(resultats) == 0:
        print(f"Aucun employé trouvé dans le département {dep}.")
        return

    print(f"\nEmployés du département {dep} :")
    afficher_tableau(resultats)


def afficher_tableau(employes):
    # Affiche une liste d'employés sous forme de tableau simple
    print("-" * 75)
    print(f"{'ID':<5}{'Nom':<15}{'Prénom':<12}{'Poste':<20}{'Salaire':<10}{'Département':<12}")
    print("-" * 75)
    for emp in employes:
        print(f"{emp['id']:<5}{emp['nom']:<15}{emp['prenom']:<12}{emp['poste']:<20}"
              f"{texte_salaire(emp['salaire']):<10}{emp['departement']:<12}")
    print("-" * 75)


# ---------------------------------------------------------------
# 5. Ajouter un employé
# ---------------------------------------------------------------

def ajouter_employe(employes):
    # Demande les informations d'un nouvel employé et ajoute une ligne au fichier
    print("\n--- Ajout d'un nouvel employé ---")
    nouvel_id = str(prochain_id(employes))
    nom = saisir_texte("Nom : ")
    prenom = saisir_texte("Prénom : ")
    poste = saisir_texte("Poste : ")
    salaire = saisir_salaire("Salaire : ")
    departement = saisir_texte("Département : ")

    nouvel_employe = {
        "id": nouvel_id,
        "nom": nom,
        "prenom": prenom,
        "poste": poste,
        "salaire": salaire,
        "departement": departement,
    }

    # Ajout de la nouvelle ligne à la fin du fichier (mode "a" = append)
    with open(EMPLOYES_FILE, "a", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=CHAMPS, delimiter=SEPARATEUR)
        ligne = dict(nouvel_employe)
        ligne["salaire"] = texte_salaire(salaire)
        ecrivain.writerow(ligne)

    # On ajoute aussi l'employé à la liste en mémoire
    employes.append(nouvel_employe)
    print(f"Employé ajouté avec l'ID {nouvel_id}.")


# ---------------------------------------------------------------
# 6. Exporter les employés ayant un salaire > 4000 DT
# ---------------------------------------------------------------

def exporter_high_salary(employes):
    # Crée high_salary.csv avec les employés dont le salaire est supérieur à 4000
    high = []
    for emp in employes:
        if emp["salaire"] > 4000:
            high.append(emp)

    with open(HIGH_SALARY_FILE, "w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=CHAMPS, delimiter=SEPARATEUR)
        ecrivain.writeheader()
        for emp in high:
            ligne = dict(emp)
            ligne["salaire"] = texte_salaire(emp["salaire"])
            ecrivain.writerow(ligne)

    print(f"{len(high)} employé(s) avec un salaire > 4000 DT exporté(s) dans {HIGH_SALARY_FILE}.")


# ---------------------------------------------------------------
# 7. Modifier un employé (par ID)
# ---------------------------------------------------------------

def modifier_employe(employes):
    # Modifie un ou plusieurs champs d'un employé trouvé par son ID
    id_cherche = saisir_texte("ID de l'employé à modifier : ")
    emp = trouver_par_id(employes, id_cherche)

    if emp is None:
        print(f"Aucun employé avec l'ID {id_cherche}.")
        return

    print("Appuyez sur Entrée pour garder la valeur actuelle.")
    for champ in CHAMPS:
        # L'ID ne doit pas être modifié
        if champ == "id":
            continue

        if champ == "salaire":
            actuelle = texte_salaire(emp["salaire"])
        else:
            actuelle = emp[champ]

        nouvelle = input(f"{champ} [{actuelle}] : ").strip()
        if nouvelle == "":
            continue

        if champ == "salaire":
            try:
                emp["salaire"] = float(nouvelle.replace(",", "."))
            except ValueError:
                print("Salaire invalide : champ ignoré.")
        else:
            emp[champ] = nouvelle

    sauvegarder_employes(employes)
    print("Employé mis à jour.")


# ---------------------------------------------------------------
# 8. Supprimer un employé (par ID)
# ---------------------------------------------------------------

def supprimer_employe(employes):
    # Supprime un employé à partir de son ID, après confirmation
    id_cherche = saisir_texte("ID de l'employé à supprimer : ")
    emp = trouver_par_id(employes, id_cherche)

    if emp is None:
        print(f"Aucun employé avec l'ID {id_cherche}.")
        return

    confirmation = input(f"Supprimer {emp['prenom']} {emp['nom']} ? (o/n) : ").strip().lower()
    if confirmation == "o":
        employes.remove(emp)
        sauvegarder_employes(employes)
        print("Employé supprimé.")
    else:
        print("Suppression annulée.")


# ---------------------------------------------------------------
# 9. Rapport statistique par département
# ---------------------------------------------------------------

def calculer_stats_departements(employes):
    # Renvoie un dictionnaire : département -> nombre d'employés et total des salaires
    stats = {}
    for emp in employes:
        dep = emp["departement"]
        if dep not in stats:
            stats[dep] = {"nombre": 0, "total": 0.0}
        stats[dep]["nombre"] += 1
        stats[dep]["total"] += emp["salaire"]
    return stats


def generer_rapport_texte(employes):
    # Construit le texte du rapport sous forme de liste de lignes
    stats = calculer_stats_departements(employes)
    lignes = []
    lignes.append("RAPPORT STATISTIQUE PAR DÉPARTEMENT")
    lignes.append("=" * 50)
    for dep in stats:
        nombre = stats[dep]["nombre"]
        moyenne = stats[dep]["total"] / nombre
        lignes.append(f"Département : {dep}")
        lignes.append(f"  Nombre d'employés : {nombre}")
        lignes.append(f"  Salaire moyen     : {moyenne:.2f} DT")
        lignes.append("-" * 50)
    return lignes


def afficher_rapport(employes):
    # Affiche le rapport statistique à l'écran
    for ligne in generer_rapport_texte(employes):
        print(ligne)


# ---------------------------------------------------------------
# 10. Histogramme textuel
# ---------------------------------------------------------------

def generer_histogramme(employes):
    # Construit les lignes de l'histogramme (un # par employé)
    stats = calculer_stats_departements(employes)
    lignes = []
    for dep in stats:
        barre = "#" * stats[dep]["nombre"]
        lignes.append(f"{dep} : {barre}")
    return lignes


def afficher_histogramme(employes):
    # Affiche l'histogramme à l'écran
    print("\nHistogramme des employés par département :")
    for ligne in generer_histogramme(employes):
        print(ligne)


# ---------------------------------------------------------------
# 11. Exporter le rapport dans report.txt
# ---------------------------------------------------------------

def exporter_rapport(employes):
    # Sauvegarde le rapport et l'histogramme dans report.txt
    with open(REPORT_FILE, "w", encoding="utf-8") as fichier:
        for ligne in generer_rapport_texte(employes):
            fichier.write(ligne + "\n")
        fichier.write("\nHISTOGRAMME\n")
        fichier.write("=" * 50 + "\n")
        for ligne in generer_histogramme(employes):
            fichier.write(ligne + "\n")
    print(f"Rapport sauvegardé dans {REPORT_FILE}.")


# ---------------------------------------------------------------
# 12. Authentification
# ---------------------------------------------------------------

def charger_utilisateurs():
    # Lit users.csv et renvoie un dictionnaire identifiant -> mot de passe
    utilisateurs = {}
    if not os.path.exists(USERS_FILE):
        print(f"Erreur : le fichier {USERS_FILE} est introuvable.")
        return utilisateurs

    with open(USERS_FILE, "r", encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier, delimiter=SEPARATEUR)
        for ligne in lecteur:
            utilisateurs[ligne["identifiant"]] = ligne["mot_de_passe"]
    return utilisateurs


def authentifier():
    # Demande identifiant et mot de passe (3 essais maximum)
    utilisateurs = charger_utilisateurs()
    if len(utilisateurs) == 0:
        return False

    for essai in range(3):
        login = input("Identifiant : ").strip()
        # getpass cache le mot de passe pendant la saisie
        mot_de_passe = getpass("Mot de passe : ").strip()

        if login in utilisateurs and utilisateurs[login] == mot_de_passe:
            print(f"Connexion réussie. Bienvenue {login} !")
            return True

        print("Identifiant ou mot de passe incorrect.")
        print(f"Essais restants : {2 - essai}")

    return False


# ---------------------------------------------------------------
# Menu principal
# ---------------------------------------------------------------

def afficher_menu():
    # Affiche les choix possibles
    print("\n========== MENU ==========")
    print("1. Afficher le nombre total d'employés")
    print("2. Afficher la moyenne des salaires")
    print("3. Filtrer les employés par département")
    print("4. Ajouter un employé")
    print("5. Exporter les employés avec salaire > 4000 (high_salary.csv)")
    print("6. Modifier un employé (par ID)")
    print("7. Supprimer un employé (par ID)")
    print("8. Afficher le rapport par département")
    print("9. Afficher l'histogramme par département")
    print("10. Exporter le rapport (report.txt)")
    print("0. Quitter")


def main():
    # Fonction principale : authentification puis menu en boucle
    print("=== Gestion des employés ===")

    if not authentifier():
        print("Accès refusé. Le programme va se fermer.")
        return

    employes = charger_employes()

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher_nombre_employes(employes)
        elif choix == "2":
            afficher_moyenne_salaires(employes)
        elif choix == "3":
            filtrer_par_departement(employes)
        elif choix == "4":
            ajouter_employe(employes)
        elif choix == "5":
            exporter_high_salary(employes)
        elif choix == "6":
            modifier_employe(employes)
        elif choix == "7":
            supprimer_employe(employes)
        elif choix == "8":
            afficher_rapport(employes)
        elif choix == "9":
            afficher_histogramme(employes)
        elif choix == "10":
            exporter_rapport(employes)
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, veuillez recommencer.")


# Lance le programme seulement si on exécute ce fichier directement
if __name__ == "__main__":
    main()
