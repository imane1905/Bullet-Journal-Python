"""Tests du journal : ajout, recherche, suppression et migration."""

from datetime import date

import pytest

from bullet_journal.entrees import Note, Tache
from bullet_journal.exceptions import (
    DateInvalideErreur,
    EntreeIntrouvableErreur,
    TransitionInterditeErreur,
)
from bullet_journal.journal import Journal


def test_lister_taches_actives():
    mon_journal = Journal()
    # creation entrees
    tache1 = Tache("Examen maths", "Réviser Proba")
    tache2 = Tache("Finir oral", "Faire Powerpoint")
    note1 = Note("Idée", "Faire un gâteau")
    # ajout au journal
    mon_journal.ajouter_entree(tache1)
    mon_journal.ajouter_entree(tache2)
    mon_journal.ajouter_entree(note1)
    assert len(mon_journal.lister_taches_actives()) == 2
    # on termine la premiere tache
    tache1.terminer()
    # il en reste qu'une
    taches_actives_apres = mon_journal.lister_taches_actives()
    assert len(taches_actives_apres) == 1
    assert taches_actives_apres[0].nom == "Finir oral"


def test_recuperer_entree():
    mon_journal = Journal()
    tache2 = Tache("Finir oral", "Faire Powerpoint")
    mon_journal.ajouter_entree(tache2)
    recup = mon_journal.recuperer_entree(tache2.id)
    assert recup.nom == "Finir oral"


def test_recuperer_id_inconnu():
    mon_journal = Journal()
    # pytest.raises verifie que l'erreur est bien declenchee
    with pytest.raises(EntreeIntrouvableErreur):
        mon_journal.recuperer_entree("id-inconnu-123")


def test_supprimer_entree():
    mon_journal = Journal()
    note1 = Note("idee", "faire un gâteau")
    mon_journal.ajouter_entree(note1)
    mon_journal.supprimer_entree(note1.id)
    with pytest.raises(EntreeIntrouvableErreur):
        mon_journal.recuperer_entree(note1.id)


def test_supprimer_id_inconnu():
    mon_journal = Journal()
    with pytest.raises(EntreeIntrouvableErreur):
        mon_journal.supprimer_entree("id-inconnu-123")


def test_terminer_tache_abandonnee():
    tache = Tache("Sport", "Courir")
    tache.abandonner()
    with pytest.raises(TransitionInterditeErreur):
        tache.terminer()


def test_migrer_tache():
    mon_journal = Journal()
    tache = Tache("Courses", "Pain", date(2026, 12, 1))
    mon_journal.ajouter_entree(tache)
    nouvelle = mon_journal.migrer_tache(tache.id, date(2026, 12, 2))
    assert tache.etat == "migrée"
    assert nouvelle.etat == "à faire"
    assert nouvelle.date_prevue == date(2026, 12, 2)
    # la nouvelle tache a un autre id
    assert nouvelle.id != tache.id


def test_migrer_vers_date_passee():
    mon_journal = Journal()
    tache = Tache("Courses", "Pain", date(2026, 12, 1))
    mon_journal.ajouter_entree(tache)
    with pytest.raises(DateInvalideErreur):
        mon_journal.migrer_tache(tache.id, date(2026, 11, 30))


def test_migrer_tache_terminee():
    mon_journal = Journal()
    tache = Tache("Courses", "Pain", date(2026, 12, 1))
    mon_journal.ajouter_entree(tache)
    tache.terminer()
    with pytest.raises(TransitionInterditeErreur):
        mon_journal.migrer_tache(tache.id, date(2026, 12, 2))


def test_migrer_une_note():
    mon_journal = Journal()
    note1 = Note("Idée", "Faire un gâteau")
    mon_journal.ajouter_entree(note1)
    with pytest.raises(TransitionInterditeErreur):
        mon_journal.migrer_tache(note1.id, date(2026, 12, 2))


def test_ajouter_tache():
    mon_journal = Journal()
    tache = mon_journal.ajouter_tache("Courses", "Pain")
    # la tache est dans le journal et prevue aujourd'hui
    assert tache.id in mon_journal.entrees
    assert tache.date_prevue == date.today()


def test_terminer_tache():
    mon_journal = Journal()
    tache = mon_journal.ajouter_tache("Courses", "Pain")
    mon_journal.terminer_tache(tache.id)
    assert tache.etat == "terminée"


def test_terminer_une_note():
    mon_journal = Journal()
    note1 = Note("Idée", "Faire un gâteau")
    mon_journal.ajouter_entree(note1)
    # on ne peut pas terminer une note
    with pytest.raises(TransitionInterditeErreur):
        mon_journal.terminer_tache(note1.id)
