{{- /* sudo-less : version Markdown d'une fiche RGESN, pour les outils et les agents IA, à l'adresse
       de la fiche suivie de index.md (réglage [[cascade]] de hugo.toml).
       - En-tête YAML : les données de la fiche, à la place du tableau qui l'ouvre.
       - Les onglets deviennent des titres, les shortcodes disparaissent.
       - Les liens relatifs reçoivent leur adresse complète : ils restent valables une fois le
         fichier copié ailleurs. */ -}}
{{- $sansEchappement := dict "noHTMLEscape" true -}}
{{- $texte := .RawContent
    | replaceRE `(?s)\{\{< table .*?\{\{< /table >\}\}` ""
    | replaceRE `\{\{% tab tabName="([^"]*)".*?%\}\}` "#### $1"
    | replaceRE `\{\{< /?(?:tabs|lang)\b.*?>\}\}` ""
    | replaceRE `\{\{% /tab %\}\}` ""
    | replaceRE `(?m)^\{\.[^}]*\}$` ""
    | replaceRE `(^\n*|\n\n)---\n` "\n" -}}
{{- with findRE `\{\{[<%].*` $texte 1 -}}
    {{- errorf "%s : shortcode à convertir dans layouts/docs/single.md : %s" $.File.Path (index . 0) -}}
{{- end -}}
{{- range findRESubmatch `\]\((\.\.?/[^)#\s]*)` $texte | uniq -}}
    {{- $texte = replace $texte (index . 0) (printf "](%s" (urls.JoinPath $.Permalink (index . 1))) -}}
{{- end -}}
{{- $texte = replace $texte "](#" (printf "](%s#" .Permalink) -}}
---
{{ range $cle, $valeur := partial "docs/fiche.html" . -}}
{{ $cle }}: {{ $valeur | jsonify $sansEchappement }}
{{ end -}}
lang: {{ site.Language.Lang }}
licence: {{ i18n "fiche_licence" (dict "adresse" (absLangURL "docs/a-propos/contribuer/#licences")) | jsonify $sansEchappement }}
---

# {{ .Title }}

{{ $texte | replaceRE `\n{3,}` "\n\n" | strings.TrimSpace }}
