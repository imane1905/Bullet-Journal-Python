"""Démonstration de la bibliothèque Bullet Journal avec notre main"""
from datetime import date

from bullet_journal.affichage import afficher_daily_log, afficher_monthly_log
from bullet_journal.entrees import Evenement, Note, Tache
from bullet_journal.exceptions import ErreurDansBulletJournal
from bullet_journal.gestion_logs import configurer_logs
from bullet_journal.journal import Journal
from bullet_journal.migration_taches import migrer_fin_de_journee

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

# revision
revision.ajouter_signifiant("*")
mon_journal.terminer_tache(revision.id)

# on affiche le Daily Log du 1er decembre
print(afficher_daily_log(mon_journal, jour1))

# on passe les taches pas faites au 2dec
migrer_fin_de_journee(mon_journal, jour1, jour2)

# on affiche le Monthly Log de decembre
print(afficher_monthly_log(mon_journal, 2026, 12))

# on provoque des erreurs exprès pour remplir erreurs.log
try:
    revision.abandonner()
except ErreurDansBulletJournal as erreur:
    print("Erreur :", erreur)

try:
    mon_journal.recuperer_entree("id-inconnu")
except ErreurDansBulletJournal as erreur:
    print("Erreur :", erreur)
