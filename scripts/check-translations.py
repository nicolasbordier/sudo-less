"""Signale les traductions absentes ou plus anciennes que la page française.

Usage : python3 scripts/check-translations.py content content-en [content-es…]

Chaque page traduite porte le même chemin que la page française et, dans son en-tête, la date
de la version traduite : source_lastmod, copie du lastmod français (jour seul). Quand la page
française est mise à jour, la traduction est à relire, puis source_lastmod à reporter. Le script
affiche un avertissement par traduction à relire et le nombre de pages pas encore traduites, sans
faire échouer le build. Il échoue pour une traduction sans page française ou sans source_lastmod.

Il compare aussi les tableaux de la rubrique Outils, data/outils-<langue>/, à ceux de data/outils/ :
un avertissement signale un tableau dont les lignes ne sont plus les mêmes, dans le même ordre.
"""
import os
import re
import sys


def front_matter(path):
    with open(path, encoding="utf-8") as f:
        match = re.match(r"---\n(.*?)\n---(\n|$)", f.read(), re.S)
    return match.group(1) if match else ""


def day(meta, *names):
    for name in names:
        match = re.search(rf'^{name}:\s*"?(\d{{4}}-\d\d-\d\d)', meta, re.M)
        if match:
            return match.group(1)
    return None


def pages(root):
    for dirpath, _, files in os.walk(root):
        for name in files:
            if name.endswith(".md"):
                yield os.path.relpath(os.path.join(dirpath, name), root)


def say(level, path, message):
    if os.environ.get("GITHUB_ACTIONS"):
        print(f"::{level} file={path}::{message}")
    else:
        print(f"{'Erreur' if level == 'error' else 'Attention'} : {path} : {message}")


def rows(path):
    """Lignes d'un tableau d'outils : les identifiants de chacune, dans l'ordre."""
    with open(path, encoding="utf-8") as f:
        return re.findall(r"^(\w+):\s*$|^\s*- outils: *\[(.*?)\]", f.read(), re.M)


def check_tools(root):
    """Compare les tableaux d'outils de la langue de root (content-en → data/outils-en) au français."""
    french = "data/outils"
    translated = f"{french}-{root.rstrip('/').rsplit('-', 1)[-1]}"
    if not os.path.isdir(translated):
        return
    for group in ("par-metier", "par-phase-projet"):
        for name in sorted(os.listdir(os.path.join(french, group))):
            path = os.path.join(translated, group, name)
            if not os.path.exists(path):
                say("warning", path, "tableau d'outils pas encore traduit")
            elif rows(path) != rows(os.path.join(french, group, name)):
                say("warning", path, "les lignes du tableau français ont changé")


def main(source, *translations):
    french = set(pages(source))
    errors = 0
    for root in translations:
        translated = set(pages(root))
        late = 0
        for page in sorted(translated):
            path = os.path.join(root, page)
            if page not in french:
                say("error", path, "aucune page française au même chemin")
                errors += 1
                continue
            done = day(front_matter(path), "source_lastmod")
            current = day(front_matter(os.path.join(source, page)), "lastmod", "date")
            if not done:
                say("error", path, "source_lastmod absent de l'en-tête")
                errors += 1
            elif current and current > done:
                say("warning", path, f"traduit depuis la version du {done}, page française mise à jour le {current}")
                late += 1
        check_tools(root)
        print(f"{root} : {len(translated & french)} page(s) traduite(s) sur {len(french)}, dont {late} à relire")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
