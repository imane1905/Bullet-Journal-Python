"""Les différents types d'entrées du journal : tâches, événements, notes."""

import logging
import uuid
from datetime import date, datetime, time

from bullet_journal.exceptions import (
    DateInvalideErreur,
    NomVideErreur,
    TransitionInterditeErreur,
)

logger = logging.getLogger(__name__)


class Entree:
    """Classe mère de toutes les entrées du journal.

    Elle contient ce qui est commun aux tâches, événements et notes :
    un identifiant unique, un nom, une description, des dates et des
    signifiants.
    """

    def __init__(
        self, nom: str, description: str, date_prevue: date | None = None
    ) -> None:
        """Crée une entrée.

        :param nom: nom de l'entrée, ne doit pas être vide
        :param description: texte qui décrit l'entrée
        :param date_prevue: jour du log de l'entrée, aujourd'hui par défaut
        :raises NomVideErreur: si le nom est vide ou que des espaces
        """
        # si le nom est vide ou que des espaces on leve une erreur
        if nom.strip() == "":
            logger.error("Création refusée car nom vide")
            raise NomVideErreur("le nom ne peut pas etre vide")
        # on precise les types
        self.id: str = str(uuid.uuid4())
        self.nom: str = nom
        self.description: str = description
        if date_prevue is None:
            self.date_prevue: date = date.today()
        else:
            self.date_prevue: date = date_prevue
        self.date_creation: datetime = datetime.now()
        # signifiants possibles sont * (priorite) et ! (idee)
        self.signifiants: set[str] = set()
        logger.debug("Entrée créée : %s (id %s)", self.nom, self.id)

    def ajouter_signifiant(self, signifiant: str) -> None:
        """Ajoute un signifiant : * pour priorité, ! pour idée.

        :raises ValueError: si le signifiant n'est pas * ou !
        """
        # on accepte que * et !
        if signifiant not in ("*", "!"):
            logger.error("Signifiant inconnu : %s", signifiant)
            raise ValueError("signifiant inconnu, il faut * ou !")
        self.signifiants.add(signifiant)
        logger.info("Signifiant %s ajouté à %s", signifiant, self.nom)

    def retirer_signifiant(self, signifiant: str) -> None:
        """Retire un signifiant de l'entrée s'il est présent."""
        # discard ne crash pas si le signifiant n'y est pas
        self.signifiants.discard(signifiant)

    def symbole(self) -> str:
        """Retourne le symbole rapid logging de l'entrée."""
        # chaque classe fille va redefinir cette methode avec son symbole
        return "?"

    def afficher(self) -> str:
        """Retourne l'entrée sous forme de ligne de rapid logging."""
        # marche pour toutes les entrees grace a symbole()
        # sorted pour que * et ! soient toujours dans le meme ordre
        signes = "".join(sorted(self.signifiants))
        if signes != "":
            signes = signes + " "
        return f"{signes}{self.symbole()} {self.nom} : {self.description}"


class Tache(Entree):
    """Tâche du journal, avec un état qui évolue.

    États possibles : à faire, terminée, migrée, planifiée, abandonnée.
    """

    def __init__(
        self, nom: str, description: str, date_prevue: date | None = None
    ) -> None:
        """Crée une tâche à l'état « à faire »."""
        # on appelle le __init__ de la classe mère avec super()
        # pour generer les var sans les reecrire
        super().__init__(nom, description, date_prevue)
        # on ajoute l'attribut état qui est spécifique à la tache
        self.etat: str = "à faire"

    def terminer(self) -> None:
        """Passe la tâche à l'état « terminée ».

        :raises TransitionInterditeErreur: si la tâche est abandonnée
        """
        # on peut pas terminer une tache qui a ete abandonnee
        if self.etat == "abandonnée":
            logger.error(
                "Impossible de terminer %s : tâche abandonnée", self.nom
            )
            raise TransitionInterditeErreur(
                "impossible de terminer une tache abandonnee"
            )
        self.etat = "terminée"
        logger.info("Tâche terminée : %s (id %s)", self.nom, self.id)

    def abandonner(self) -> None:
        """Passe la tâche à l'état « abandonnée ».

        :raises TransitionInterditeErreur: si la tâche est déjà terminée
        """
        # une tache deja terminee na pas besoin detre abandonnee
        if self.etat == "terminée":
            logger.error(
                "Impossible d'abandonner %s : tâche terminée", self.nom
            )
            raise TransitionInterditeErreur(
                "impossible dabandonner une tache terminee"
            )
        self.etat = "abandonnée"
        logger.info("Tâche abandonnée : %s (id %s)", self.nom, self.id)

    def migrer(self, nouvelle_date: date) -> "Tache":
        """Migre la tâche vers une autre date.

        La tâche passe à « migrée » et une copie « à faire » est créée
        pour la nouvelle date, avec un nouvel identifiant.

        :param nouvelle_date: jour où la tâche est reportée
        :return: la nouvelle tâche
        :raises TransitionInterditeErreur: si la tâche n'est pas à faire
        :raises DateInvalideErreur: si la date n'est pas après la date prévue
        """
        # on migre seulement une tache qui est encore a faire
        if self.etat != "à faire":
            logger.error(
                "Migration refusée pour %s : état %s", self.nom, self.etat
            )
            raise TransitionInterditeErreur(
                "on peut migrer que une tache a faire"
            )
        if nouvelle_date <= self.date_prevue:
            logger.error(
                "Migration refusée pour %s : date %s invalide",
                self.nom,
                nouvelle_date,
            )
            raise DateInvalideErreur(
                "la nouvelle date doit etre apres la date prevue"
            )
        self.etat = "migrée"
        # on cree une nouvelle tache pour le nouveau jour, nouvel id
        nouvelle_tache = Tache(self.nom, self.description, nouvelle_date)
        logger.info(
            "Tâche migrée : %s du %s au %s",
            self.nom,
            self.date_prevue,
            nouvelle_date,
        )
        return nouvelle_tache

    def planifier(self, date_future: date) -> None:
        """Planifie la tâche à une date future (Future Log).

        :param date_future: date à laquelle la tâche est planifiée
        :raises TransitionInterditeErreur: si la tâche n'est pas à faire
        :raises DateInvalideErreur: si la date n'est pas dans le futur
        """
        # pareil on planifie seulement une tache a faire
        if self.etat != "à faire":
            logger.error(
                "Planification refusée pour %s : état %s",
                self.nom,
                self.etat,
            )
            raise TransitionInterditeErreur(
                "on peut planifier que une tache a faire"
            )
        if date_future <= self.date_prevue:
            logger.error(
                "Planification refusée pour %s : date %s invalide",
                self.nom,
                date_future,
            )
            raise DateInvalideErreur("la date doit etre dans le futur")
        self.etat = "planifiée"
        self.date_prevue = date_future
        logger.info("Tâche planifiée : %s au %s", self.nom, date_future)

    def symbole(self) -> str:
        """Retourne le symbole qui correspond à l'état de la tâche."""
        # le symbole depend de l'etat de la tache
        symboles = {
            "à faire": "•",
            "terminée": "×",
            "migrée": ">",
            "planifiée": "<",
            "abandonnée": "~",
        }
        return symboles[self.etat]


class Evenement(Entree):
    """Événement du journal, avec éventuellement une heure."""

    def __init__(
        self,
        nom: str,
        description: str,
        date_prevue: date | None = None,
        heure: time | None = None,
    ) -> None:
        """Crée un événement, l'heure est optionnelle."""
        # pareil que class tache on appelle super()
        super().__init__(nom, description, date_prevue)
        self.heure = heure

    def symbole(self) -> str:
        """Retourne le symbole d'un événement."""
        return "○"


class Note(Entree):
    """Note libre du journal (idée, remarque...)."""

    def symbole(self) -> str:
        """Retourne le symbole d'une note."""
        return "–"
