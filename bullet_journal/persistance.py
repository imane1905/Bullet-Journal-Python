"""Sauvegarde et rechargement du journal au format JSON"""

import logging
import json
from datetime import date, datetime, time

from bullet_journal.entrees import Evenement, Note, Tache

logger = logging.getLogger(__name__)


def transformer(objet):
    """Transforme une entrée en dictionnaire que json peut écrire"""
    # on cree notre dictionnaire avec les infos de toutes les entrees
    dictionnaire = {
        # on obtient le nom avec .__name__ pour que json puisse lire
        "type": type(objet).__name__,
        "id": objet.id,
        "nom": objet.nom,
        "description": objet.description,
        # on transforme les dates en texte pour json
        "date_prevue": str(objet.date_prevue),
        "date_creation": str(objet.date_creation),
        # json ne connait pas les set donc on le met en liste
        "signifiants": list(objet.signifiants),
    }

    # on ajoute l'etat si c'est une tache
    if type(objet).__name__ == "Tache":
        dictionnaire["etat"] = objet.etat

    # on ajoute l'heure si c'est un evenement
    # si il n'y a pas d'heure on met None
    if type(objet).__name__ == "Evenement":
        if objet.heure is None:
            dictionnaire["heure"] = None
        else:
            dictionnaire["heure"] = str(objet.heure)

    return dictionnaire


def sauvegarder(liste_entrees: list, nom_fichier: str) -> None:
    """Sauvegarde une liste d'entrées dans un fichier JSON"""
    liste_dictionnaire = []

    for entree in liste_entrees:
        # on traduit l'objet avec la fonction transformer
        dictionnaire = transformer(entree)
        # on ajoute ce dictionnaire a la liste qu'on a cree avant
        liste_dictionnaire.append(dictionnaire)

    # on ouvre le fichier en ecriture avec utf-8 pour les accents
    with open(nom_fichier, "w", encoding="utf-8") as fichier:
        # json ecrit la liste dans le fichier
        json.dump(liste_dictionnaire, fichier)
    logger.info("%d entrée(s) sauvegardée(s) dans %s",
                len(liste_dictionnaire), nom_fichier)


def charger(nom_fichier: str) -> list:
     """Recharge les entrées sauvegardées dans un fichier JSON"""
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        # on recupere la liste
        liste_dictionnaire = json.load(fichier)
    logger.debug("%d entrée(s) lue(s) dans %s",
                 len(liste_dictionnaire), nom_fichier)
    liste_entrees = []

    for dictionnaire in liste_dictionnaire:
        # on retransforme en python
        date_p = date.fromisoformat(dictionnaire["date_prevue"])

        # on recree l'objet selon son type
        if dictionnaire["type"] == "Tache":
            objet = Tache(dictionnaire["nom"], dictionnaire["description"],
                          date_p)
            objet.etat = dictionnaire["etat"]

        elif dictionnaire["type"] == "Evenement":
            objet = Evenement(dictionnaire["nom"],
                              dictionnaire["description"], date_p)
            # on retransforme le texte en vraie heure
            if dictionnaire["heure"] is not None:
                objet.heure = time.fromisoformat(dictionnaire["heure"])

        elif dictionnaire["type"] == "Note":
            objet = Note(dictionnaire["nom"], dictionnaire["description"],
                         date_p)

        else:
            # type inconnu : on arrete avec une erreur
            logger.error("Type d'entrée inconnu dans %s : %s",
                         nom_fichier, dictionnaire["type"])
            raise ValueError("type d'entree inconnu")

        # on remet les infos d'origine
        objet.id = dictionnaire["id"]
        objet.date_creation = datetime.fromisoformat(
            dictionnaire["date_creation"])
        objet.signifiants = set(dictionnaire["signifiants"])

        # on met l'objet recréé dans notre liste entrees
        liste_entrees.append(objet)

    logger.info("Journal rechargé depuis %s", nom_fichier)
    # on renvoie la liste d'objets
    return liste_entrees
