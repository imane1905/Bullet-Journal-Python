# PROJET Bullet Journal


## Table des matières

- [Introduction](#introduction-)
- [Fonctionnalités](#fonctionnalités-)
- [Pré-requis](#pré-requis)
- [Guide d'installation](#guide-dinstallation-)
- [Guide d'utilisation](#guide-dutilisation-)
- [Tests et qualité du code](#tests-et-qualité-du-code-)
- [Structure du projet](#structure-du-projet)
- [Auteurs](#auteurs-)

## Introduction 📝

Notre projet consiste à créer une bibliothèque en Python pour gérer un Bullet Journal. On peut y noter des tâches, des événements et des notes avec les symboles du rapid logging, et les afficher sous forme de Daily Log (une journée) ou de Monthly Log (un mois).
Les tâches qui ne sont pas terminées peuvent être migrées vers un autre jour. Le journal peut être sauvegardé dans un fichier JSON, et les actions et erreurs sont enregistrées dans des fichiers de logs.

## Fonctionnalités ✨

- Trois types d'entrées : **tâches**, **événements** et **notes**
- Signifiants : `*` pour une priorité, `!` pour une idée
- Plusieurs états pour une tâche : à faire, terminée, migrée, planifiée, abandonnée
- Affichage du Daily Log** et du Monthly Log
- Migration des tâches non terminées en fin de journée ou en fin de mois
- Sauvegarde et rechargement du journal au format JSON
- Logs : `debug.log` garde tout l'historique, `erreurs.log` garde seulement les erreurs

## Pré-requis

- Python 3.10 ou plus
- pip

## Guide d'installation 📔

```bash
### Clonez le dépôt
git clone https://github.com/imane1905/Bullet-Journal-Python.git

### Accédez au répertoire du projet
cd Bullet-Journal-Python

### Installez les dépendances
pip install -r requirements.txt
```

## Guide d'utilisation 📋

### Exécuter le programme de démonstration
```bash
python main.py
```

<img src="docs/images/demo.svg" alt="Exemple d'exécution" width="600"/>

### Utiliser la bibliothèque dans son code
```python
from datetime import date

from bullet_journal.affichage import afficher_daily_log
from bullet_journal.entrees import Tache
from bullet_journal.journal import Journal

journal = Journal()
tache = Tache("Réviser", "Data Exploration", date(2026, 12, 1))
tache.ajouter_signifiant("*")
journal.ajouter_entree(tache)
journal.terminer_tache(tache.id)

print(afficher_daily_log(journal, date(2026, 12, 1)))
```

### Symboles utilisés

| Symbole | Signification |
|:---:|---|
| `•` | tâche à faire |
| `×` | tâche terminée |
| `>` | tâche migrée |
| `<` | tâche planifiée |
| `~` | tâche abandonnée |
| `○` | événement |
| `–` | note |
| `*` | priorité |
| `!` | idée |

## Tests du code ✅

```bash
### Lancer les tests
python -m pytest

### Vérifier le style PEP 8
flake8 bullet_journal tests main.py

### Générer la documentation Sphinx
python -m sphinx -b html docs/source docs/build/html
```

## Structure du projet

La structure de notre projet est la suivante :

<pre>├── bullet_journal/
│   ├── affichage.py          # Daily Log et Monthly Log
│   ├── entrees.py            # Tache, Evenement, Note
│   ├── exceptions.py         # exceptions personnalisées
│   ├── gestion_logs.py       # fichiers de logs
│   ├── journal.py            # classe Journal
│   ├── migration_taches.py   # migration des tâches
│   └── persistance.py        # sauvegarde JSON
├── docs/                     # documentation Sphinx
├── logs/                     # debug.log et erreurs.log
├── tests/                    # tests pytest
├── main.py                   # programme de démonstration
├── requirements.txt
└── README.md</pre>

## Auteurs 👤

👤 BATEOUI Imane

👤 EISH Shahd

👤 NJANKOU NANA Charmelle
