"""Écrit dans les pages le poids transféré de la recherche, annoncé avant son téléchargement.

Usage : python3 scripts/search-weight.py public

À lancer après `hugo build`. À l'ouverture de la recherche, chaque page annonce le poids de
l'index et de la bibliothèque FlexSearch, téléchargés à la première saisie (critère RGESN 4.12).
Chaque langue a son index. Hugo ne connaît que leur poids non compressé : le script remplace l'attribut data-search-weight
par leur poids une fois compressés en gzip, comme les sert GitHub Pages.
"""
import gzip
import os
import re
import sys

# Niveau de compression de GitHub Pages (mêmes tailles à l'octet près, voir check-budget.py)
GZIP_LEVEL = 5
INDEX = re.compile(r"search-index\.[0-9a-f]+\.json")
LIBRARY = re.compile(r"flexsearch\.bundle\.min\.[0-9a-f]+\.js$")
ATTRIBUTE = re.compile(r'data-search-weight="?\d+"?')


def site_files(root, ext):
    for dirpath, _, files in os.walk(root):
        for name in files:
            if name.endswith(ext):
                yield os.path.join(dirpath, name)


def transferred(path):
    with open(path, "rb") as f:
        return len(gzip.compress(f.read(), GZIP_LEVEL))


def main(root):
    files = list(site_files(root, ""))
    library = [p for p in files if LIBRARY.search(os.path.basename(p))]
    if len(library) != 1:
        sys.exit(f"Recherche : {len(library)} fichier(s) de bibliothèque trouvé(s) au lieu d'un")
    indexes = {os.path.basename(p): p for p in files if INDEX.fullmatch(os.path.basename(p))}
    if not indexes:
        sys.exit("Recherche : aucun index trouvé")
    weights = {name: transferred(path) + transferred(library[0]) for name, path in indexes.items()}

    pages = dict.fromkeys(indexes, 0)
    for path in site_files(root, ".html"):
        with open(path, encoding="utf-8") as f:
            html = f.read()
        if not ATTRIBUTE.search(html):
            continue
        index = INDEX.search(html)
        if not index or index.group() not in weights:
            sys.exit(f"Recherche : index introuvable pour {path}")
        updated = ATTRIBUTE.sub(f'data-search-weight="{weights[index.group()]}"', html)
        pages[index.group()] += 1
        if updated != html:
            with open(path, "w", encoding="utf-8") as f:
                f.write(updated)
    for name, weight in weights.items():
        print(f"Recherche : {weight / 1024:.0f} Ko transférés, annoncés dans {pages[name]} pages ({name[:20]}…)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "public")
