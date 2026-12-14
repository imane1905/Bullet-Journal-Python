"""Démonstration de la bibliothèque Bullet Journal."""
from datetime import date

from bullet_journal.affichage import afficher_daily_log, afficher_monthly_log
from bullet_journal.entrees import Evenement, Note, Tache
from bullet_journal.exceptions import ErreurDansBulletJournal
from bullet_journal.gestion_logs import configurer_logs
from bullet_journal.journal import Journal
from bullet_journal.migration_taches import migrer_fin_de_journee

"""Démonstration de la bibliothèque Bullet Journal."""
configurer_logs()

# on cree le journal
mon_journal = Journal()
jour1 = date(2026, 12, 1)
jour2 = date(2026, 12, 2)

# on ajoute des entrees le 1er decembre
revision = Tache("Réviser", "Data Exploration", jour1)
courses = Tache("Courses", "Chocolat et Pain De Mie", jour1)
rdv = Evenement("Rendez-vous", "Médecin", jour1)
idee = Note("Idée", "Faire un gâteau", jour1)
mon_journal.ajouter_entree(revision)
mon_journal.ajouter_entree(courses)
mon_journal.ajouter_entree(rdv)
mon_journal.ajouter_entree(idee)
