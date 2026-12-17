"""Sphinx settings the ``[tool.sphinx-skos]`` table in ``pyproject.toml`` cannot hold.

sphinx-skos reads its own settings from that table either way. This file only adds
the extensions the site needs beside it.
"""

extensions = ["sphinx_skos", "sphinxcontrib.bibtex"]

# The works the site's articles cite, as BibTeX entries. Cite one with
# :cite:p:`key` or :cite:t:`key`, and list them with .. bibliography::.
bibtex_bibfiles = ["references.bib"]
