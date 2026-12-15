"""Migration des tâches non terminées en fin de journée ou de mois."""

import logging
from datetime import date

from bullet_journal.affichage import entrees_du_jour, entrees_du_mois
from bullet_journal.entrees import Tache
from bullet_journal.journal import Journal

logger = logging.getLogger(__name__)


def migrer_fin_de_journee(
    journal: Journal, jour: date, nouveau_jour: date
) -> list[Tache]:
    """Migre toutes les tâches à faire d'un jour vers un autre jour.

    :return: la liste des nouvelles tâches créées
    """
    nouvelles_taches = []
    for entree in entrees_du_jour(journal, jour):
        # on migre que les taches qui sont encore a faire
        if isinstance(entree, Tache) and entree.etat == "à faire":
            nouvelle = journal.migrer_tache(entree.id, nouveau_jour)
            nouvelles_taches.append(nouvelle)
    # on ecrit dans les logs combien de taches ont ete migrees
    logger.info("Fin de journée : %d tâche(s) migrée(s) du %s au %s",
                len(nouvelles_taches), jour, nouveau_jour)
    return nouvelles_taches


def migrer_fin_de_mois(journal: Journal, annee: int, mois: int) -> list[Tache]:
    """Migre les tâches à faire d'un mois vers le 1er du mois suivant.

    :return: la liste des nouvelles tâches créées
    """
    # on calcule le 1er jour du mois suivant
    # si on est en decembre on passe a janvier donc 1
    if mois == 12:
        premier_jour_suivant = date(annee + 1, 1, 1)
    else:
        premier_jour_suivant = date(annee, mois + 1, 1)

    nouvelles_taches = []
    for entree in entrees_du_mois(journal, annee, mois):
        if isinstance(entree, Tache) and entree.etat == "à faire":
            nouvelle = journal.migrer_tache(entree.id, premier_jour_suivant)
            nouvelles_taches.append(nouvelle)
    # on ecrit dans les logs combien de taches ont ete migrees
    logger.info("Fin de mois : %d tâche(s) migrée(s) au %s",
                len(nouvelles_taches), premier_jour_suivant)
    return nouvelles_taches
