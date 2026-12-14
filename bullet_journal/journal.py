"""Le journal qui stocke et organise toutes les entrées."""

import logging
from datetime import date
from typing import List

from bullet_journal.entrees import Entree, Tache
from bullet_journal.exceptions import (
    EntreeIntrouvableErreur,
    TransitionInterditeErreur,
)

logger = logging.getLogger(__name__)


class Journal:
    """Journal qui contient toutes les entrées, rangées par identifiant."""

    def __init__(self) -> None:
        """Crée un journal vide."""
        # dictionnaire pour stocker les entrées avec leur id comme clé
        self.entrees: dict[str, Entree] = {}

    def ajouter_entree(self, entree: Entree) -> None:
        """Ajoute une entrée au journal."""
        self.entrees[entree.id] = entree
        logger.info(
            "Entrée ajoutée au journal : %s (id %s)", entree.nom, entree.id
        )

    def recuperer_entree(self, entree_id: str) -> Entree:
        """Retrouve une entrée par son identifiant unique.

        :raises EntreeIntrouvableErreur: si l'identifiant est inconnu
        """
        if entree_id not in self.entrees:
            logger.error("Entrée introuvable : %s", entree_id)
            raise EntreeIntrouvableErreur(
                f"Aucune entrée trouvée avec l'ID : {entree_id}"
            )
        return self.entrees[entree_id]

    def supprimer_entree(self, entree_id: str) -> None:
        """Supprime une entrée du journal.

        :raises EntreeIntrouvableErreur: si l'identifiant est inconnu
        """
        if entree_id not in self.entrees:
            logger.error(
                "Suppression impossible car ID inconnu : %s", entree_id
            )
            raise EntreeIntrouvableErreur(
                f"Impossible de supprimer : ID inconnu {entree_id}"
            )
        nom = self.entrees[entree_id].nom
        del self.entrees[entree_id]
        logger.info("Entrée supprimée : %s (id %s)", nom, entree_id)

    def lister_taches_actives(self) -> List[Tache]:
        """Retourne les tâches qui sont encore à l'état « à faire »."""
        taches_actives = []
        for entree in self.entrees.values():
            if isinstance(entree, Tache) and entree.etat == "à faire":
                taches_actives.append(entree)
        logger.debug("%d tâche(s) active(s)", len(taches_actives))
        return taches_actives

    def ajouter_tache(self, nom: str, description: str) -> Tache:
        """Crée une tâche pour aujourd'hui et l'ajoute au journal."""
        tache = Tache(nom, description)
        self.ajouter_entree(tache)
        return tache

    def terminer_tache(self, entree_id: str) -> None:
        """Termine la tâche qui a cet identifiant.

        :raises TransitionInterditeErreur: si l'entrée n'est pas une tâche
        """
        entree = self.recuperer_entree(entree_id)
        # on verifie que c'est bien une tache et pas une note ou un evenement
        if not isinstance(entree, Tache):
            logger.error(
                "%s n'est pas une tâche impossible de la terminer", entree.nom
            )
            raise TransitionInterditeErreur(
                "seule une tache peut etre terminee"
            )
        entree.terminer()

    def migrer_tache(self, entree_id: str, nouvelle_date: date) -> Tache:
        """Migre une tâche vers une autre date et ajoute la copie au journal.

        :return: la nouvelle tâche créée pour la nouvelle date
        :raises TransitionInterditeErreur: si l'entrée n'est pas une tâche
        """
        entree = self.recuperer_entree(entree_id)
        if not isinstance(entree, Tache):
            logger.error(
                "%s n'est pas une tâche impossible de la migrer", entree.nom
            )
            raise TransitionInterditeErreur("seule une tache peut etre migree")
        nouvelle_tache = entree.migrer(nouvelle_date)
        # la nouvelle tache a un nouvel id donc on l'ajoute au journal
        self.ajouter_entree(nouvelle_tache)
        return nouvelle_tache
