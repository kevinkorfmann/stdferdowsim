# -*- coding: utf-8 -*-
#
# Configuration file for the Sphinx documentation builder.

import datetime
import os
import sys
from setuptools_scm import get_version

sys.path.insert(0, os.path.abspath(".."))
sys.path.append(os.path.abspath("./_ext"))

# -- Project information -----------------------------------------------------

project = "stdferdowsim"
copyright = f"2026-{datetime.datetime.now().year}, Kevin Korfmann"
author = "Kevin Korfmann"

try:
    release = get_version(root="..", relative_to=__file__)
    version = ".".join(release.split(".")[:2])
except Exception:
    release = "unknown"
    version = "unknown"


# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.intersphinx",
    "sphinx.ext.todo",
    "sphinx.ext.mathjax",
    "sphinx.ext.ifconfig",
    "sphinx.ext.viewcode",
    "sphinx_copybutton",
    "speciescatalog",
    "sphinxarg.ext",
    "sphinxcontrib.programoutput",
    "sphinx_issues",
]

templates_path = ["_templates"]
source_suffix = ".rst"
index_doc = "index"
language = "en"
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
pygments_style = None


# -- Options for HTML output -------------------------------------------------

html_theme = "furo"

# Furo theme options: Persian miniature / Shahnameh palette
# Inspired by illuminated manuscript golds, lapis lazuli blues,
# and the warm terracotta of Isfahan tilework
html_context = {
    "display_github": True,
    "version": version,
    "release": release,
}
html_theme_options = {
    "sidebar_hide_name": False,
    "light_css_variables": {
        "color-brand-primary": "#B8860B",       # dark goldenrod
        "color-brand-content": "#8B6914",        # deep gold
        "color-admonition-background": "#FFF8E7", # warm cream
        "color-highlighted-background": "#DAA520", # goldenrod
        "color-guide-background": "#FFFAF0",     # floral white
    },
    "dark_css_variables": {
        "color-brand-primary": "#DAA520",        # goldenrod
        "color-brand-content": "#F0C75E",        # light gold
        "color-background-primary": "#1A1408",   # deep brown-black
        "color-background-secondary": "#2A2010", # warm dark brown
        "color-admonition-background": "#2E2410", # dark amber
        "color-highlighted-background": "#3D2E0F", # deep gold shadow
    },
}

# Logo and favicon — placeholder for Ferdowsi portrait
html_logo = "_static/logo.png"
html_favicon = "_static/logo.png"

html_show_sphinx = False
html_static_path = ["_static"]

html_css_files = [
    "custom.css",
]


# -- Options for HTMLHelp output ---------------------------------------------

htmlhelp_basename = "stdferdowsimdoc"


# -- Options for LaTeX output ------------------------------------------------

latex_elements = {}
latex_documents = [
    (
        index_doc,
        "stdferdowsim.tex",
        "stdferdowsim Documentation",
        "Kevin Korfmann",
        "manual",
    ),
]


# -- Options for manual page output ------------------------------------------

man_pages = [(index_doc, "stdferdowsim", "stdferdowsim Documentation", [author], 1)]


# -- Options for Texinfo output ----------------------------------------------

texinfo_documents = [
    (
        index_doc,
        "stdferdowsim",
        "stdferdowsim Documentation",
        author,
        "stdferdowsim",
        "Population genetic simulations for Persian mythology.",
        "Miscellaneous",
    ),
]


# -- Options for Epub output -------------------------------------------------

epub_title = project
epub_exclude_files = ["search.html"]


# -- Extension configuration -------------------------------------------------

copybutton_prompt_text = r"\$ |# "
copybutton_only_copy_prompt_lines = False

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "tskit": ("https://tskit.dev/tskit/docs/stable", None),
    "msprime": ("https://tskit.dev/msprime/docs/stable", None),
    "pyslim": ("https://tskit.dev/pyslim/docs/latest", None),
}

todo_include_todos = True

# Github repo
issues_github_path = "kevinkorfmann/stdferdowsim"
