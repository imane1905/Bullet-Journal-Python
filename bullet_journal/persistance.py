"""Sauvegarde et rechargement du journal au format JSON"""

import logging

logger = logging.getLogger(__name__)


def transformer(objet):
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
