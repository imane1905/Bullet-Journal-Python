"""Configuration des fichiers de logs (debug et erreurs)."""

import logging
import os


def configurer_logs(dossier: str = "logs") -> None:
    """Crée les fichiers debug.log et erreurs.log dans le dossier donné.

    debug.log garde tout l'historique, erreurs.log garde seulement
    les messages ERROR et CRITICAL.
    """
    # creer dossier logs s'il existe pas encore
    os.makedirs(dossier, exist_ok=True)

    # on crée deux fichiers un pour historique complet et un pour les erreurs
    journal = logging.getLogger()
    journal.setLevel(logging.DEBUG)

    # on fait le fichier qui enregistre tout
    fichier_debug = logging.FileHandler(dossier + "/debug.log")
    fichier_debug.setLevel(logging.DEBUG)

    # on fait le fichier qui enregistre que les grosses erreurs
    # mtn dans dossier logs
    fichier_erreurs = logging.FileHandler(dossier + "/erreurs.log")
    fichier_erreurs.setLevel(logging.ERROR)

    # on choisit comment on affiche le texte
    # date - type de log - message
    format_log = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )
    fichier_debug.setFormatter(format_log)
    fichier_erreurs.setFormatter(format_log)

    # on donne nos fichiers au logger
    journal.addHandler(fichier_debug)
    journal.addHandler(fichier_erreurs)
