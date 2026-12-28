MINI PROJET 3 - GESTION DES EMPLOYÉS
Module : Programmation Python - L2 IRS

COMMENT EXÉCUTER LE PROGRAMME
-----------------------------
1. Avoir Python 3 installé (python --version pour vérifier).
2. Placer dans le même dossier les fichiers :
   - projet_csv.py
   - employes.csv
   - users.csv
3. Ouvrir un terminal dans ce dossier et lancer :
       python projet_csv.py
4. Se connecter avec un identifiant et un mot de passe présents dans users.csv
   (exemple : admin / 1234). 3 essais maximum.
5. Choisir une option dans le menu en tapant son numéro.

Fichiers générés par le programme :
- high_salary.csv : employés avec salaire > 4000 DT
- report.txt      : rapport statistique et histogramme

Bibliothèques utilisées : csv, os, getpass (standard Python, aucun package externe).

LISTE DES FONCTIONS
-------------------
Fonctions utilitaires :
- saisir_texte(message)          : demande un texte non vide
- saisir_salaire(message)        : demande un salaire positif
- texte_salaire(salaire)         : formate un salaire (3500.0 -> 3500)
- trouver_par_id(employes, id)   : cherche un employé par son ID
- prochain_id(employes)          : calcule le prochain ID libre
- afficher_tableau(employes)     : affiche les employés en tableau

Lecture / écriture :
- charger_employes()             : lit employes.csv
- sauvegarder_employes(employes) : réécrit employes.csv

Fonctionnalités :
- afficher_nombre_employes(employes)   : nombre total d'employés
- calculer_moyenne_salaires(employes)  : calcule la moyenne
- afficher_moyenne_salaires(employes)  : affiche la moyenne
- filtrer_par_departement(employes)    : filtre par département
- ajouter_employe(employes)            : ajoute un employé
- exporter_high_salary(employes)       : crée high_salary.csv
- modifier_employe(employes)           : modifie les champs par ID
- supprimer_employe(employes)          : supprime par ID (avec confirmation)
- calculer_stats_departements(employes): nombre et total par département
- generer_rapport_texte(employes)      : texte du rapport
- afficher_rapport(employes)           : affiche le rapport
- generer_histogramme(employes)        : lignes de l'histogramme
- afficher_histogramme(employes)       : affiche l'histogramme
- exporter_rapport(employes)           : crée report.txt

Authentification :
- charger_utilisateurs()         : lit users.csv
- authentifier()                 : vérifie identifiant et mot de passe

Programme principal :
- afficher_menu()                : affiche le menu
- main()                         : lance l'authentification puis le menu
