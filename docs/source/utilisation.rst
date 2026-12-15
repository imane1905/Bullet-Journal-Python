Utilisation
===========

Créer un journal et ajouter une tâche :

.. code-block:: python

   from datetime import date

   from bullet_journal.affichage import afficher_daily_log
   from bullet_journal.journal import Journal

   mon_journal = Journal()
   tache = mon_journal.ajouter_tache("Réviser", "Projet Python")
   tache.ajouter_signifiant("*")
   print(afficher_daily_log(mon_journal, date.today()))

Terminer ou migrer une tâche avec son identifiant :

.. code-block:: python

   from datetime import date, timedelta

   mon_journal.terminer_tache(tache.id)

   autre = mon_journal.ajouter_tache("Courses", "Pain")
   demain = date.today() + timedelta(days=1)
   mon_journal.migrer_tache(autre.id, demain)

Symboles du rapid logging :

* ``•`` tâche à faire
* ``×`` tâche terminée
* ``>`` tâche migrée
* ``<`` tâche planifiée
* ``~`` tâche abandonnée
* ``○`` événement
* ``–`` note
* ``*`` priorité, ``!`` idée
