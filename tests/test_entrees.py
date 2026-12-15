"""Tests de création des entrées."""

import pytest
from datetime import date

from bullet_journal.entrees import Entree, Evenement, Note, Tache
from bullet_journal.exceptions import (
    DateInvalideErreur,
    NomVideErreur,
    TransitionInterditeErreur,
)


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


def test_nom_vide():
    # nom vide refuse
    with pytest.raises(NomVideErreur):
        Tache("   ", "description")


def test_ajouter_signifiant():
    tache_test = Tache("Réviser", "Chap 3")
    tache_test.ajouter_signifiant("*")
    tache_test.ajouter_signifiant("!")
    assert tache_test.signifiants == {"*", "!"}


def test_signifiant_inconnu():
    tache_test = Tache("Réviser", "Chapitre 3")
    # que * et ! qui sont acceptes
    with pytest.raises(ValueError):
        tache_test.ajouter_signifiant("#")


def test_retirer_signifiant():
    tache_test = Tache("Réviser", "Chapitre 3")
    tache_test.ajouter_signifiant("*")
    tache_test.retirer_signifiant("*")
    assert tache_test.signifiants == set()


def test_abandonner_tache():
    tache_test = Tache("Sport", "Courir")
    tache_test.abandonner()
    assert tache_test.etat == "abandonnée"


def test_abandonner_tache_terminee():
    tache_test = Tache("Sport", "Courir")
    tache_test.terminer()
    # on ne peut pas abandonner une tache deja terminee
    with pytest.raises(TransitionInterditeErreur):
        tache_test.abandonner()


def test_planifier_tache():
    tache_test = Tache("Vacances", "Réserver", date(2026, 12, 1))
    tache_test.planifier(date(2027, 1, 5))
    assert tache_test.etat == "planifiée"
    assert tache_test.date_prevue == date(2027, 1, 5)


def test_planifier_date_passee():
    tache_test = Tache("Vacances", "Réserver", date(2026, 12, 1))
    with pytest.raises(DateInvalideErreur):
        tache_test.planifier(date(2026, 11, 30))


def test_planifier_tache_terminee():
    tache_test = Tache("Vacances", "Réserver", date(2026, 12, 1))
    tache_test.terminer()
    with pytest.raises(TransitionInterditeErreur):
        tache_test.planifier(date(2027, 1, 5))


def test_migrer_tache_abandonnee():
    tache_test = Tache("Courses", "Pain", date(2026, 12, 1))
    tache_test.abandonner()
    with pytest.raises(TransitionInterditeErreur):
        tache_test.migrer(date(2026, 12, 2))


def test_afficher_les_symboles():
    # chaque type d'entree et chaque etat a son symbole
    tache_test = Tache("Courses", "Pain")
    tache_test.ajouter_signifiant("*")
    assert tache_test.afficher() == "* • Courses : Pain"
    tache_test.terminer()
    assert tache_test.afficher() == "* × Courses : Pain"
    assert Evenement("RDV", "Médecin").afficher() == "○ RDV : Médecin"
    assert Note("Idée", "Gâteau").afficher() == "– Idée : Gâteau"


def test_symbole_entree_de_base():
    # la classe mere n'a pas de vrai symbole donc elle renvoie ?
    mon_entree = Entree("Test", "classe de base")
    assert mon_entree.symbole() == "?"
