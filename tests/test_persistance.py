"""Tests de la sauvegarde et du chargement en JSON"""

import os
import pytest
from datetime import date

from bullet_journal.entrees import Evenement, Tache
from bullet_journal.persistance import charger, sauvegarder


def test_sauvegarde_et_chargement():
    # on prepare une tâche qu'on met dans une liste
    ma_tache = Tache("Test de sauvegarde", "On vérifie si JSON marche")
    # on la met en terminée pour voir si ça sauvegarde bien l'état
    ma_tache.terminer()
    ma_tache.ajouter_signifiant("*")
    liste_a_sauvegarder = [ma_tache]

    # on choisit un nom de fichier temporaire pour notre test
    fichier_test = "mon_fichier_test.json"

    # sauvegarde
    sauvegarder(liste_a_sauvegarder, fichier_test)

    # fichier bien créé sur l'ordi
    assert os.path.exists(fichier_test)

    # on recharge les données depuis ce fichier
    liste_recuperee = charger(fichier_test)

    # verification de la recuperation de la tache avec bonnes infos
    assert len(liste_recuperee) == 1
    tache_recuperee = liste_recuperee[0]

    assert tache_recuperee.nom == "Test de sauvegarde"
    assert tache_recuperee.etat == "terminée"
    assert tache_recuperee.id == ma_tache.id
    assert tache_recuperee.signifiants == {"*"}
    assert type(tache_recuperee).__name__ == "Tache"

    # supprimer le fichier de test
    os.remove(fichier_test)


def test_evenement_sans_heure():
    mon_event = Evenement("Anniversaire", "Imane", date(2026, 12, 11))
    sauvegarder([mon_event], "event_test.json")
    event_recupere = charger("event_test.json")[0]
    # l'heure doit rester vide (None)
    assert event_recupere.heure is None
    os.remove("event_test.json")


def test_type_inconnu():
    # on ecrit a la main un fichier avec un type qui n'existe pas
    with open("faux_test.json", "w", encoding="utf-8") as fichier:
        fichier.write('[{"type": "Truc", "nom": "a", "description": "b",'
                      ' "date_prevue": "2026-12-01"}]')
    with pytest.raises(ValueError):
        charger("faux_test.json")
    os.remove("faux_test.json")
