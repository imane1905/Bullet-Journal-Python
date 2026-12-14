"""Tests du Daily Log et du Monthly Log."""

from datetime import date

from bullet_journal.affichage import (
    afficher_daily_log,
    afficher_monthly_log,
    entrees_du_jour,
    entrees_du_mois,
)
from bullet_journal.entrees import Note, Tache
from bullet_journal.journal import Journal


# DAILY LOG
def test_entrees_du_jour():
    mon_journal = Journal()
    tache1 = Tache("Courses", "Pain", date(2026, 12, 1))
    tache2 = Tache("Sport", "Courir", date(2026, 12, 2))
    mon_journal.ajouter_entree(tache1)
    mon_journal.ajouter_entree(tache2)
    # que la tache du 1er dec
    resultat = entrees_du_jour(mon_journal, date(2026, 12, 1))
    assert resultat == [tache1]


def test_afficher_daily_log():
    mon_journal = Journal()
    tache = Tache("Courses", "Pain", date(2026, 12, 1))
    note = Note("Idée", "Faire un gâteau", date(2026, 12, 1))
    tache.ajouter_signifiant("*")
    mon_journal.ajouter_entree(tache)
    mon_journal.ajouter_entree(note)
    texte = afficher_daily_log(mon_journal, date(2026, 12, 1))
    assert "01/12/2026" in texte
    assert "* • Courses : Pain" in texte
    assert "– Idée : Faire un gâteau" in texte


# MONTH LOG


def test_entrees_du_mois():
    mon_journal = Journal()
    tache1 = Tache("Courses", "Pain", date(2026, 12, 1))
    tache2 = Tache("Sport", "Courir", date(2026, 12, 20))
    tache3 = Tache("Vacances", "Réserver", date(2027, 1, 5))
    mon_journal.ajouter_entree(tache1)
    mon_journal.ajouter_entree(tache2)
    mon_journal.ajouter_entree(tache3)
    # decembre contient 2 taches et janvier 1
    resultat = entrees_du_mois(mon_journal, 2026, 12)
    assert resultat == [tache1, tache2]


def test_afficher_monthly_log():
    mon_journal = Journal()
    tache = Tache("Courses", "Pain", date(2026, 12, 2))
    mon_journal.ajouter_entree(tache)
    texte = afficher_monthly_log(mon_journal, 2026, 12)
    assert "12/2026" in texte
    assert "2 | • Courses : Pain" in texte
