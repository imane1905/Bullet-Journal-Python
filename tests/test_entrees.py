"""Tests de création des entrées."""

from datetime import date

from bullet_journal.entrees import Evenement, Note, Tache


def test_creation_tache():
    tache_test = Tache("lire", "ecrire")

    # on verifie avec assert que les informations de base sont bonnes
    assert tache_test.nom == "lire"
    assert tache_test.description == "ecrire"
    assert tache_test.etat == "à faire"


def test_terminer_tache():
    tache_test = Tache("devoirs", "finir le projet Python")
    tache_test.terminer()
    assert tache_test.etat == "terminée"


def test_creation_evenement():
    # on verifie la creation d'un événement avec une date précise
    date_test = date(2005, 7, 19)
    mon_event = Evenement("anniversaire", "anniversaire d'imane", date_test)

    assert mon_event.nom == "anniversaire"
    assert mon_event.date_prevue == date_test
    assert mon_event.heure is None


def test_creation_note():
    ma_note = Note("Idée de cadeau", "un nouveau bracelet")
    assert ma_note.nom == "Idée de cadeau"
