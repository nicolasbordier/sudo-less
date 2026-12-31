{{- /* sudo-less : version Markdown d'une fiche RGESN, pour les outils et les agents IA, à l'adresse
       de la fiche suivie de index.md (réglage [[cascade]] de hugo.toml).
       - En-tête YAML : les données de la fiche, à la place du tableau qui l'ouvre, et la licence.
       - Les onglets deviennent des titres, les shortcodes disparaissent.
       - Un lien vers une autre fiche mène à sa version Markdown, un lien vers une autre page à
         l'adresse complète de la page : ils restent valables une fois le fichier copié ailleurs.
       - Un lien vers un onglet de la même fiche ne garde que son texte, le nom de l'onglet. */ -}}
{{- $sansEchappement := dict "noHTMLEscape" true -}}
{{- $texte := .RawContent
    | replaceRE `(?s)\{\{< table .*?\{\{< /table >\}\}` ""
    | replaceRE `\{\{% tab tabName="([^"]*)".*?%\}\}` "#### $1"
    | replaceRE `\{\{< /?(?:tabs|lang)\b.*?>\}\}` ""
    | replaceRE `\{\{% /tab %\}\}` ""
    | replaceRE `(?m)^(.+)\n\{\.text-end \.small\}$` "**RGESN** — $1"
    | replaceRE `\[([^\[\]]*)\]\(#[^)\s]*\)` "$1"
    | replaceRE `(^\n*|\n\n)---\n` "\n" -}}
{{- with findRE `\{\{[<%].*|\]\(#.*|(?m)^\{\..*` $texte 1 -}}
    {{- errorf "%s : à convertir dans layouts/docs/single.md : %s" $.File.Path (index . 0) -}}
{{- end -}}
{{- range findRESubmatch `\]\((\.\.?/[^)#\s]*)(#[^)\s]*)?\)` $texte | uniq -}}
    {{- $adresse := printf "%s%s" (urls.JoinPath $.Permalink (index . 1)) (index . 2) -}}
    {{- with site.GetPage (path.Join $.Path (index . 1)) -}}
        {{- with .OutputFormats.Get "markdown" }}{{ $adresse = .Permalink }}{{ end -}}
    {{- end -}}
    {{- $texte = replace $texte (index . 0) (printf "](%s)" $adresse) -}}
{{- end -}}
---
{{ range $cle, $valeur := partial "docs/fiche.html" . -}}
{{ $cle }}: {{ $valeur | jsonify $sansEchappement }}
{{ end -}}
lang: {{ site.Language.Lang }}
{{ range partial "docs/licence.html" . -}}
{{ .cle }}: {{ .valeur | jsonify $sansEchappement }}
{{ end -}}
---

# {{ .Title }}

{{ $texte | replaceRE `\n{3,}` "\n\n" | strings.TrimSpace }}
