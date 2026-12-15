"""Configuration de Sphinx pour la documentation du Bullet Journal."""

import os
import sys

# on ajoute la racine du projet pour que sphinx trouve bullet_journal
sys.path.insert(0, os.path.abspath("../.."))

project = "Bullet Journal"
author = "Charmelle, Shahd et Imane"
release = "1.0"
language = "fr"

# autodoc lit les docstrings du code pour faire la doc tout seul
extensions = ["sphinx.ext.autodoc", "sphinx.ext.viewcode"]

html_theme = "alabaster"
