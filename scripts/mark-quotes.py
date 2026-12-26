"""Balise en <q> le texte entre guillemets des pages générées (critère RGAA 9.4).

Usage : python3 scripts/mark-quotes.py public

À lancer après `hugo build` et avant purge-css.py, qui ne garderait pas la règle CSS de <q>
si aucune page n'en contenait encore. Les fiches s'écrivent avec des guillemets « » ; le
script remplace, dans le corps de chaque page, « texte » par <q>texte</q>. Les guillemets
et leurs espaces insécables sont retirés : la feuille de style les fait afficher par le
navigateur autour de chaque <q> (assets/scss/custom/_a11y.scss), comme le prévoit HTML.
Les pages en anglais s'écrivent avec des guillemets “ ”, celles en espagnol avec des
guillemets «» sans espace et celles en allemand avec des guillemets „ “, traités de la
même façon.

Une paire n'est balisée que si les deux guillemets sont dans le même élément et si le texte
cité ne contient que des balises de texte (lien, gras, code, span…) bien fermées : une
citation qui s'étend sur plusieurs paragraphes ou cellules reste telle quelle. Rien n'est
modifié dans le code (pre, code, kbd, samp), les scripts, les styles et les attributs.
Si le texte cité est entièrement un <span lang="…">, la langue passe sur le <q>.

Sans dépendance.
"""
import os
import re
import sys

# Guillemets de chaque langue, d'après l'attribut lang de la page
QUOTES = {"fr": "«»", "en": "“”", "es": "«»", "de": "„“"}
PAGE_LANG = re.compile(r"<html\b[^>]*\blang=[\"']?([a-z]+)", re.I)
# Espaces placées par la typographie française entre les guillemets et le texte
SPACE = r"(?: | |&nbsp;|&#160;|&#xa0;| )"
# Éléments de texte que peut contenir une citation
INLINE = {
    "a", "abbr", "b", "bdi", "bdo", "cite", "code", "data", "dfn", "em", "i", "kbd", "mark",
    "q", "s", "samp", "small", "span", "strong", "sub", "sup", "time", "u", "var",
    "svg", "path", "g", "circle", "rect", "line", "polyline", "polygon", "use",
}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# Éléments dont le texte n'est pas examiné (leur balise de fin n'est jamais omise)
SKIP = {"pre", "code", "kbd", "samp"}
RAW = re.compile(r"<(script|style|textarea|title)\b[^>]*>.*?</\1\s*>", re.S | re.I)
TOKEN = re.compile(
    r"<!--.*?-->"
    r"|<(?:script|style|textarea|title)\b[^>]*>.*?</(?:script|style|textarea|title)\s*>"
    r"|<[/!?]?[a-zA-Z][^>\"']*(?:(?:\"[^\"]*\"|'[^']*')[^>\"']*)*>"
    r"|[^<]+|<",
    re.S | re.I,
)
TAG = re.compile(r"<(/?)([a-zA-Z][\w:-]*)")
LANG_SPAN = re.compile(r'^<span lang=("?)([\w-]+)\1>((?:(?!<span\b).)*)</span>$', re.S)


def mark(html, quotes):
    """Retourne le HTML balisé et le nombre de citations."""
    opening, closing = quotes
    body = re.search(r"<body\b", html, re.I)
    start = body.start() if body else 0
    tokens = [(m.start(), m.group()) for m in TOKEN.finditer(html, start)]
    skip = 0
    pending = []  # citations ouvertes : [position du «, balises ouvertes depuis]
    pairs = []
    for pos, tok in tokens:
        if tok.startswith("<!--") or RAW.match(tok):
            continue
        if tok.startswith("<") and len(tok) > 1:
            m = TAG.match(tok)
            if not m:
                continue
            end, name = m.group(1) == "/", m.group(2).lower()
            if name in SKIP:
                skip += -1 if end else 1
            if name not in INLINE:
                if name not in VOID:
                    pending = []  # une citation ne franchit pas un bloc
                continue
            if tok.endswith("/>"):
                continue
            for p in pending:
                if p[1] is None:
                    continue
                if not end:
                    p[1].append(name)
                elif p[1] and p[1][-1] == name:
                    p[1].pop()
                else:
                    p[1] = None  # balise fermée qui avait été ouverte avant le «
            pending = [p for p in pending if p[1] is not None]
            continue
        if skip:
            continue
        for i, ch in enumerate(tok):
            if ch == opening:
                pending.append([pos + i, []])
            elif ch == closing and pending:
                p = pending.pop()
                if not p[1]:
                    pairs.append((p[0], pos + i))
                else:
                    pending.clear()
    if not pairs:
        return html, 0
    # Remplacements de la fin vers le début, pour garder les positions valables
    edits = []
    for o, c in pairs:
        inner_start = o + 1
        m = re.match(SPACE, html[inner_start:])
        if m:
            inner_start += m.end()
        inner_end = c
        m = re.search(SPACE + r"$", html[:inner_end][-8:])
        if m:
            inner_end -= len(m.group())
        edits.append((o, c + 1, inner_start, inner_end))
    out = []
    last = 0
    for o, c_end, i_start, i_end in sorted(edits):
        if o < last:  # citations imbriquées : seule l'extérieure est balisée
            continue
        inner = html[i_start:i_end]
        inner, _ = mark_inner(inner, quotes)
        lang = LANG_SPAN.match(inner)
        if lang:
            q = f"<q lang={lang.group(2)}>{lang.group(3)}</q>"
        else:
            q = f"<q>{inner}</q>"
        out.append(html[last:o])
        out.append(q)
        last = c_end
    out.append(html[last:])
    return "".join(out), len(edits)


def mark_inner(fragment, quotes):
    """Balise les citations imbriquées dans une citation."""
    marked, n = mark("<body>" + fragment, quotes)
    return marked[len("<body>"):], n


def main(root):
    total = pages = 0
    for dirpath, _, files in os.walk(root):
        for name in files:
            if not name.endswith(".html"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as f:
                html = f.read()
            lang = PAGE_LANG.search(html)
            if not lang or lang.group(1) not in QUOTES:
                continue
            marked, n = mark(html, QUOTES[lang.group(1)])
            if n:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(marked)
                total += n
                pages += 1
    print(f"Citations balisées en <q> : {total} dans {pages} pages")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
