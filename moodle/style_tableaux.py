"""Rend les tableaux des pages Eprel lisibles : bordures, marges, en-tête grisé.

Sans cela, le thème d'Eprel affiche les tableaux sans aucune séparation.
Le script combine les classes Bootstrap du thème et des styles en ligne
(qui tiennent même si le thème change). Il est idempotent : on peut le
relancer après chaque modification d'une page.

Usage : py -3.12 moodle/style_tableaux.py
"""
import pathlib
import re

PAGES = pathlib.Path(__file__).parent / "pages"

BORD = "border:1px solid #adb5bd;"
TABLE = ('<table class="table table-bordered table-striped table-sm" '
         f'style="{BORD} border-collapse:collapse; width:auto; max-width:100%;">')
THEAD = '<thead class="thead-light">'
TH = f'<th style="{BORD} padding:6px 10px; background:#e9ecef; text-align:left; vertical-align:bottom;">'
TD = f'<td style="{BORD} padding:6px 10px; vertical-align:top;">'


def styler(html: str) -> str:
    html = re.sub(r"<table\b[^>]*>", TABLE, html)
    html = re.sub(r"<thead\b[^>]*>", THEAD, html)
    html = re.sub(r"<th\b(?!ead)[^>]*>", TH, html)
    html = re.sub(r"<td\b[^>]*>", TD, html)
    return html


if __name__ == "__main__":
    for page in sorted(PAGES.glob("*.html")):
        avant = page.read_text(encoding="utf-8")
        apres = styler(avant)
        if apres != avant:
            page.write_text(apres, encoding="utf-8", newline="\n")
        print(f"{page.name} : {apres.count('<table ')} tableaux")
