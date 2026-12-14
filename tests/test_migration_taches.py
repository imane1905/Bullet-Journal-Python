"""Tests de la migration de fin de journée et de fin de mois."""

from datetime import date

from bullet_journal.entrees import Note, Tache
from bullet_journal.journal import Journal
from bullet_journal.migration_taches import (
    migrer_fin_de_journee,
    migrer_fin_de_mois,
)


def test_migrer_fin_de_journee():
    mon_journal = Journal()
    a_faire = Tache("Courses", "Pain", date(2026, 12, 1))
    finie = Tache("Sport", "Courir", date(2026, 12, 1))
    note = Note("Idée", "Faire un gâteau", date(2026, 12, 1))
    mon_journal.ajouter_entree(a_faire)
    mon_journal.ajouter_entree(finie)
    mon_journal.ajouter_entree(note)
    finie.terminer()

    nouvelles = migrer_fin_de_journee(
        mon_journal, date(2026, 12, 1), date(2026, 12, 2)
    )

    # la tache a faire est migree (pas la terminee)
    assert len(nouvelles) == 1
    assert a_faire.etat == "migrée"
    assert finie.etat == "terminée"
    assert nouvelles[0].date_prevue == date(2026, 12, 2)


def test_migrer_fin_de_mois():
    mon_journal = Journal()
    tache = Tache("Courses", "Pain", date(2026, 11, 15))
    mon_journal.ajouter_entree(tache)
    nouvelles = migrer_fin_de_mois(mon_journal, 2026, 11)
    # la tache part au 1er decembre
    assert tache.etat == "migrée"
    assert nouvelles[0].date_prevue == date(2026, 12, 1)


def test_migrer_fin_decembre():
    mon_journal = Journal()
    tache = Tache("Courses", "Pain", date(2026, 12, 15))
    mon_journal.ajouter_entree(tache)
    nouvelles = migrer_fin_de_mois(mon_journal, 2026, 12)
    # en decembre on passe au 1er janvier de l'annee suivante
    assert nouvelles[0].date_prevue == date(2027, 1, 1)
