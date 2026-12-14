"""Affichage du Daily Log et du Monthly Log avec le rapid logging."""

from datetime import date

from bullet_journal.entrees import Entree
from bullet_journal.journal import Journal


def entrees_du_jour(journal: Journal, jour: date) -> list[Entree]:
    """Retourne les entrées prévues pour un jour donné."""
    resultat = []
    for entree in journal.entrees.values():
        if entree.date_prevue == jour:
            resultat.append(entree)
    return resultat


def afficher_daily_log(journal: Journal, jour: date) -> str:
    """Retourne le Daily Log d'un jour, avec la date en titre."""
    # on met la date en titre pour savoir ce qu'on a a faire ce jour la
    texte = jour.strftime("%d/%m/%Y") + "\n"
    for entree in entrees_du_jour(journal, jour):
        texte = texte + entree.afficher() + "\n"
    return texte


# month log


def entrees_du_mois(journal: Journal, annee: int, mois: int) -> list[Entree]:
    """Retourne les entrées prévues pendant un mois donné."""
    resultat = []
    for entree in journal.entrees.values():
        if (
            entree.date_prevue.year == annee
            and entree.date_prevue.month == mois
        ):
            resultat.append(entree)
    return resultat


def afficher_monthly_log(journal: Journal, annee: int, mois: int) -> str:
    """Retourne le Monthly Log, les entrées sont triées par jour."""
    # date comme titre comme daily log mais que mois/annee ici
    texte = f"{mois}/{annee}\n"
    entrees = entrees_du_mois(journal, annee, mois)
    # on passe sur les jours du mois dans l'ordre pour afficher entrees
    for numero in range(1, 32):
        for entree in entrees:
            if entree.date_prevue.day == numero:
                # affichage du jour devant l'entree
                texte = texte + f"{numero} | {entree.afficher()}\n"
    return texte
