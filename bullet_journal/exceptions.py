"""Exceptions personnalisées du Bullet Journal.

Toutes les erreurs héritent de ErreurDansBulletJournal, comme ça on peut
toutes les attraper avec un seul except.
"""


class ErreurDansBulletJournal(Exception):
    """Erreur de base de la bibliothèque Bullet Journal."""


class EntreeIntrouvableErreur(ErreurDansBulletJournal):
    """Aucune entrée ne correspond à l'identifiant demandé."""


class TransitionInterditeErreur(ErreurDansBulletJournal):
    """Changement d'état interdit (ex : terminer une tâche abandonnée)."""


class NomVideErreur(ErreurDansBulletJournal):
    """Le nom d'une entrée est vide ou ne contient que des espaces."""


class DateInvalideErreur(ErreurDansBulletJournal):
    """La date donnée n'est pas valide (ex : migration dans le passé)."""
