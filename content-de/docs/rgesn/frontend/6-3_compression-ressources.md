---
weight: 300
title: "6.3 - Komprimierung der übertragenen Ressourcen"
description: "Kriterium 6.3 des RGESN: alle Textdateien komprimieren (HTML, CSS, JavaScript, SVG, JSON), je nach Zeitpunkt der Komprimierung zwischen gzip, Brotli und Zstandard wählen, den Code minifizieren und das Ergebnis Dateityp für Dateityp prüfen."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Hat der digitale Dienst Komprimierungstechniken für die übertragenen Ressourcen eingerichtet, die er unter seiner Kontrolle hat?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Frontend |
| **Kriterium** | 6.3 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Internetverbindung nutzt |
| **Betroffene Rollen** | Entwicklung, Systemadministration, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.3/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Menge der über das Netz übertragenen Ressourcen durch Datenkomprimierung verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die Komprimierung und Minifizierung (Verringerung der Codegröße) der Skriptdateien einrichten. Dabei ist jedoch darauf zu achten, keinen Ressourcenverbrauch zu erzeugen, wenn Rechenleistung zum „Dekomprimieren“ der Dateien nötig ist: Eine systematische Komprimierung zum Beispiel vom Typ „.tgz“ kann bei kleinen Dateien kontraproduktiv sein. Dieses Kriterium gilt nur für Textdateien (zum Beispiel HTML, CSS, JavaScript).

Darauf achten, eine Ende-zu-Ende-Komprimierung einzurichten (Beispiel: [Mozilla-Dokumentation zur Komprimierung in HTTP](https://developer.mozilla.org/de/docs/Web/HTTP/Guides/Compression)). Dafür sind Mechanismen zur Komprimierung von Datenströmen nötig, um das Volumen des ausgetauschten Datenverkehrs zu minimieren. Wenn möglich, den effizientesten Komprimierungsmechanismus bevorzugen.

Für HTTP gibt es zum Beispiel mehrere Komprimierungsprotokolle, insbesondere Brotli und GZIP.

Nicht zu verwechseln mit Kriterium 5.2 zur Komprimierung von Bildern (das die Komprimierung bei der Übertragung nicht behandelt).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn die Anfragen des digitalen Dienstes auf Ebene des Frontends einen Mechanismus zur Datenkomprimierung verwenden. Für das HTTP-Protokoll und die HTML-Komprimierung werden die Komprimierungsmechanismen Brotli oder GZIP empfohlen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Systemadministration

**1. Auflisten, was zu komprimieren ist**: alle Textdateien (HTML, CSS, JavaScript, **SVG**, JSON, XML, WebAssembly), nicht die bereits komprimierten Formate (JPEG, PNG, WebP, AVIF, MP4, WOFF2).

**2. Beim Build minifizieren** mit [esbuild](https://esbuild.github.io/), [Terser](https://terser.org/), [Lightning CSS](https://lightningcss.dev/) oder [cssnano](https://cssnano.github.io/cssnano/); `hugo build --minify` für das HTML einer Hugo-Website; [SVGO](https://svgo.dev/) für SVGs. Danach prüfen, dass der Dienst weiterhin funktioniert.

**3. Die statischen Dateien beim Deployment vorkomprimieren**, auf der höchsten Stufe, und das Original behalten:

```sh
# Textdateien ab 256 Byte: .gz (gzip 9) und .br (Brotli 11) neben dem Original
find public -type f -size +255c \
  \( -name '*.html' -o -name '*.css' -o -name '*.js' -o -name '*.svg' -o -name '*.json' -o -name '*.xml' \) \
  -exec gzip -k -n -9 {} \; -exec brotli -k -q 11 {} \;
```

Manche Werkzeuge erledigen das selbst, etwa [Symfony AssetMapper](https://symfony.com/doc/current/frontend/asset_mapper.html) mit seiner Option `precompress`.

**4. Den Server so konfigurieren**, dass er die vorkomprimierten Dateien ausliefert und den Rest bei der Auslieferung komprimiert. Mit Nginx:

```nginx
# Beim Deployment vorkomprimierte Dateien (.gz, .br), ohne Neuberechnung ausgeliefert
gzip_static on;          # Modul gzip_static, nicht im Standard-Build, aber in den gängigen Paketen enthalten
brotli_static on;        # Modul ngx_brotli

# Bei jeder Anfrage erzeugte Seiten und API-Antworten
gzip on;
gzip_comp_level 5;       # Standardwert: 1
brotli on;               # Modul ngx_brotli
brotli_comp_level 5;     # Standardwert: 6

# text/html wird immer komprimiert; die anderen Typen sind aufzuführen
gzip_types   text/css application/javascript text/javascript application/json image/svg+xml text/xml text/plain application/wasm;
brotli_types text/css application/javascript text/javascript application/json image/svg+xml text/xml text/plain application/wasm;

gzip_min_length 256;     # Standardwert: 20 Byte
brotli_min_length 256;
gzip_vary on;            # fügt Vary: Accept-Encoding hinzu
gzip_proxied any;        # komprimiert auch Antworten auf Anfragen über einen Proxy oder ein CDN
```

Ohne `gzip_types` wird nur HTML komprimiert ([Dokumentation von Nginx](https://nginx.org/en/docs/http/ngx_http_gzip_module.html)). Bei Apache sind es die Module `mod_deflate` und `mod_brotli`; bei Caddy `encode` und die Option `precompressed` von `file_server`. Der Header `Vary: Accept-Encoding` teilt den Caches mit, dass die Antwort davon abhängt, was der Client akzeptiert (siehe [Kriterium 6.2](../6-2_cache-navigateur/)).

**5. Ende zu Ende prüfen**, von außen, denn ein CDN oder ein Proxy kann das Ergebnis verändern. Im Tab **Netzwerk** die Spalte `Content-Encoding` hinzufügen und für jeden Dateityp die übertragene Größe mit der Größe der Ressource vergleichen. Auf der Kommandozeile:

```sh
for f in / /build/app.css /build/app.js /images/logo.svg; do
  for ae in br gzip; do
    printf '%-20s %-5s ' "$f" "$ae"
    curl -s -o /dev/null -D - -H "Accept-Encoding: $ae" "https://beispiel.de$f" | grep -i '^content-encoding' || echo 'nicht komprimiert'
  done
done
```

Lighthouse genügt nicht mehr: Seit Version 13 prüft es nur noch die Komprimierung des HTML-Hauptdokuments.

**6. Die Sicherheit im Blick behalten.** Bei HTTPS kann eine komprimierte Antwort, die sowohl ein Geheimnis (ein CSRF-Token) als auch einen von den Nutzenden eingegebenen Text enthält, dem BREACH-Angriff ausgesetzt sein. Gängige Frameworks schützen sich davor, etwa [Django](https://docs.djangoproject.com/en/stable/ref/csrf/): Das ist kein Grund, die Komprimierung statischer Dateien abzuschalten.

**7. In der Ökodesign-Erklärung dokumentieren.** Zum Beispiel: „Statische Dateien minifiziert und beim Deployment in Brotli 11 und gzip 9 vorkomprimiert. HTML-Seiten und API-Antworten ab 256 Byte bei der Auslieferung komprimiert (Brotli 5, gzip 5). Kontrolle nach Dateityp bei jedem Release.“

{{% /tab %}}

{{% tab tabName="Gzip, Brotli, Zstandard" %}}

Betroffene Rollen: Entwicklung, Systemadministration

Das RGESN warnt vor der Rechenleistung, die zum „Dekomprimieren“ nötig ist. Um das zu beurteilen, wurden das minifizierte Stylesheet und das minifizierte JavaScript des [Designsystems des französischen Staates](https://www.systeme-de-design.gouv.fr/) (DSFR 1.15.4, auf Französisch) mit jedem Algorithmus komprimiert:

| Algorithmus und Stufe | CSS (728 KB) | JavaScript (115 KB) | Komprimierung des CSS | Dekomprimierung des CSS |
|---|---:|---:|---:|---:|
| gzip 1 (Standard von Nginx) | 125,3 KB | 36,4 KB | 3 ms | 1,2 ms |
| gzip 6 | 94,1 KB | 30,0 KB | 10 ms | 1,0 ms |
| gzip 9 | 93,6 KB | 29,9 KB | 21 ms | 1,0 ms |
| Brotli 5 | 79,2 KB | 28,5 KB | 6 ms | 0,6 ms |
| Brotli 11 | 62,2 KB | 25,9 KB | 774 ms | 0,6 ms |
| Zstandard 3 | 98,9 KB | 32,0 KB | 1 ms | 0,4 ms |

**Die Dekomprimierung kostet fast nichts**: höchstens 1,2 ms. Die Übertragung dagegen dauert Sekunden: Bei 512 kbit/s (der Bandbreite aus [Kriterium 2.3](../../specifications/2-3_connexion-bas-debit/)) braucht dieses Stylesheet unkomprimiert 11,4 s, mit gzip 6 1,5 s und mit Brotli 11 1 s.

**Die Komprimierung kostet den Server auf hohen Stufen**: 774 ms bei Brotli 11. Daraus ergeben sich zwei Einstellungen:

- bei einer **statischen Datei** einmal auf der höchsten Stufe komprimieren (Brotli 11, gzip 9) und die vorkomprimierte Datei ausliefern;
- bei einer **für jede Anfrage erzeugten Antwort** eine mittlere Stufe: Brotli 5 ist schneller und effizienter als gzip 6. Gzip 1, der Standard von Nginx, ergibt eine um ein Drittel schwerere Datei.

**Zstandard komprimiert schnell**: um ein Mehrfaches schneller als gzip 6, bei einer 5 bis 7 % schwereren Datei. Es wird nur bei 84 % der Nutzenden verstanden, gegenüber 97 % bei Brotli ([Can I Use](https://caniuse.com/zstd), abgerufen am 13. Dezember 2026): gzip bleibt als Ausweichlösung nötig.

**Kleine Dateien.** Die Warnung des RGESN bestätigt sich unterhalb einiger Hundert Byte:

| Datei | Größe | gzip 9 | Brotli 11 |
|---|---:|---:|---:|
| JSON-Antwort für eine Gemeinde ([API der französischen Verwaltungsgliederung](https://geo.api.gouv.fr/decoupage-administratif), auf Französisch) | 51 B | 68 B | 50 B |
| SVG-Icon des DSFR (`arrow-right-line`) | 89 B | 97 B | 76 B |
| SVG-Icon des DSFR (`account-pin-circle-line`) | 575 B | 340 B | 320 B |
| Liste der Gemeinden des Departements Loire-Atlantique (JSON) | 8039 B | 2095 B | 1734 B |

Unter etwa hundert Byte macht gzip die Datei **schwerer**, und Brotli gewinnt fast nichts. Server legen daher einen Schwellenwert fest: standardmäßig 20 Byte bei Nginx, 512 bei [Caddy](https://caddyserver.com/docs/caddyfile/directives/encode), 256 bei GitHub Pages.

{{% /tab %}}

{{% tab tabName="Minifizieren und komprimieren" id="Minifier et compresser" %}}

Betroffene Rollen: Entwicklung

Das RGESN verlangt Komprimierung **und** Minifizierung. Messungen vom 21. Oktober 2026 an den von den Projekten selbst veröffentlichten Versionen:

| Datei | Rohgröße | gzip 6 | Brotli 11 |
|---|---:|---:|---:|
| jQuery 3.7.1, Quelle | 285,3 KB | 84,1 KB | 69,5 KB |
| jQuery 3.7.1, minifiziert | 87,5 KB | 30,4 KB | 27,4 KB |
| DSFR 1.15.4, CSS-Quelle | 868,6 KB | 102,8 KB | 68,4 KB |
| DSFR 1.15.4, CSS minifiziert | 728,0 KB | 94,1 KB | 62,2 KB |

**Die Komprimierung leistet das meiste**: Sie verkleinert jede Datei um den Faktor 3 bis 13. Sind die Dateien mit gzip komprimiert, bringt die Minifizierung bei jQuery noch 64 %, beim Stylesheet des DSFR aber weniger als 10 %. Sie entfernt, was die Komprimierung nicht entfernen kann: die Kommentare und beim JavaScript die langen Variablennamen.

**In der Praxis** ist es unverzichtbar, JavaScript zu minifizieren; CSS und HTML zu minifizieren, ist eine kostengünstige Ergänzung. Ein komprimiertes Stylesheet bleibt schwer, wenn die Seite nur einen Teil davon verwendet: Das ist das Thema von [Kriterium 6.5](../6-5_chargement-ressources/).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Systemadministration

Die [Empfehlung Nr. 7 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) des [GR491](https://gr491.isit-europe.org/en/) (INR) fragt mit Priorität **High**: [„Sind die ausgetauschten Dateien komprimiert?“](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-volume-of-data-transferred-increases-the-daf76e) Ihr Test geht weiter als das RGESN: „Ist die Komprimierung wirksam?“ Ein Dienst kann seine Seiten komprimieren und seine SVGs vergessen (siehe die Praxisbeispiele). Sie rät auch, dass die Daten „in komprimierter Form verfügbar“ sind: die statischen Dateien **einmal** komprimieren, beim Deployment, statt bei jeder Anfrage.

Die [Empfehlung Nr. 6](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) greift die Warnung des RGESN auf: Ihr Kriterium zu den [ausgetauschten Datenmengen](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-essential-exchanges-must-make-it-possible-f67021) weist darauf hin, dass Komprimierung und Dekomprimierung „den Nutzen der Komprimierung des Austauschs aufheben können“. Die Messungen aus dem Tab [„Gzip, Brotli, Zstandard“](#complement-gzip-brotli-zstandard) ordnen dieses Risiko ein: Es betrifft die Komprimierung auf hohen Stufen, nicht die Dekomprimierung.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet Kriterium 6.3 zwei Blätter zu, mit demselben strengen Validierungsprinzip: **keine** unbehandelte Datei.

- [**RWEB 0076 – „Textdateien komprimieren: CSS, JS, HTML und SVG“**](https://rweb.greenit.fr/en/fiches/RWEB_0076-compressing-text-files-css-js-html-and-svg) ergänzt die Beispiele des RGESN um **SVG**: Das ist eine Textdatei, die sich wie ein Stylesheet komprimieren lässt. Sein Nginx-Beispiel verlangt zwei Klarstellungen. Die Brotli-Module gehören nicht zu Nginx: Sie stammen aus dem Projekt [ngx_brotli](https://github.com/google/ngx_brotli), das unter Debian als Paket vorliegt. Und `brotli on` allein komprimiert nur HTML, denn `brotli_types` hat den Standardwert `text/html`;
- [**RWEB 0077 – „CSS-, JavaScript-, HTML- und SVG-Dateien minifizieren“**](https://rweb.greenit.fr/en/fiches/RWEB_0077-minifying-text-files-css-js-html-and-svg): Von den genannten Werkzeugen hat Babel-minify, das nie über die Beta hinauskam, seit 2022 keine neue Version mehr. [HTMLMinifier](https://github.com/j9t/html-minifier), 2019 aufgegeben, wird seit Version 5 (November 2026) wieder gepflegt. [Terser](https://terser.org/), [cssnano](https://cssnano.github.io/cssnano/), [htmlnano](https://github.com/maltsev/htmlnano) und [SVGO](https://svgo.dev/) werden es weiterhin.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Systemadministration

Das Blatt [**„{{< lang en >}}Reduce data transfer with compression{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangt, die Antworten des Servers zu komprimieren, „{{< lang en >}}while balancing processing costs{{< /lang >}}“. Es lohnt sich, sein Apache-Beispiel genau zu lesen:

- Es führt die zu komprimierenden Typen auf, darunter `image/svg+xml` und `application/json`, und lässt die bereits komprimierten Formate weg (JPEG, PNG, WOFF2);
- Es stellt den Header `Accept-Encoding` wieder her, den manche Proxys oder Virenschutzprogramme verändern: ein konkreter Fall der „Ende-zu-Ende“-Komprimierung des RGESN;
- Es aktiviert nur gzip. Brotli verlangt das Modul [`mod_brotli`](https://httpd.apache.org/docs/2.4/mod/mod_brotli.html).

Das Blatt [**„{{< lang en >}}Minify and remove unused code{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#minify-and-remove-unused-code) knüpft die Minifizierung an eine Bedingung: „{{< lang en >}}Ensure that minification does not introduce any errors{{< /lang >}}“.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Vier Startseiten wurden am 21. Oktober 2026 in Chromium 155 erfasst. Jede von der Website gehostete Textdatei wurde dann mit curl erneut angefordert, einmal nur mit gzip, einmal nur mit Brotli, einmal nur mit Zstandard, und anschließend in Brotli komprimiert, um den möglichen Gewinn abzuschätzen.

| Website | Angebotene Komprimierung | Textdateien: roh → übertragen | Nicht komprimierte Dateien | Schätzung, alles in Brotli |
|---|---|---:|---|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | gzip | 2638 KB → 553 KB | 11 SVG-Icons (3,4 KB) | 435 KB (−21 %) |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/) (auf Französisch) | Brotli und gzip | 1581 KB → 309 KB | 9 SVGs (8,1 KB) | 278 KB (−10 %) |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | gzip | 2253 KB → 416 KB | 24 SVGs (61 KB) | 287 KB (−31 %) |
| [Website des RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (GitHub Pages, auf Französisch) | gzip | 1648 KB → 247 KB | 8 SVG-Icons unter 256 Byte (1,7 KB) | 180 KB (−27 %) |

**Alle erfüllen das Kriterium, so wie es formuliert ist**: Ihre Seiten, Stylesheets und Skripte kommen komprimiert an. Keine bietet Zstandard an. Der Test des GR491, „Ist die Komprimierung wirksam?“, zeigt drei Verbesserungsmöglichkeiten:

- **die vergessenen SVGs**: DiaLog und SPOTE komprimieren keines davon. Bei SPOTE sind es Piktogramme von 3 bis 15 KB, die gzip halbieren würde. Das passiert, wenn `image/svg+xml` in der Liste der komprimierten Typen fehlt;
- **Brotli, wenig genutzt**: Nur das Kunstmuseum Nantes setzt es ein, aber nicht für seine HTML-Seite. Und sein wichtigstes Stylesheet wird nur in Brotli angeboten: Ein Client, der nur gzip akzeptiert, erhält es unkomprimiert (492 KB). Bei den anderen würde Brotli die Textdateien um weitere 21 bis 31 % verkleinern;
- **GitHub Pages lässt sich nicht einstellen**: Die Website des RGESN hat nur gzip, und Dateien unter 256 Byte werden dort nicht komprimiert, ein vernünftiger Schwellenwert.

**Was die Erklärungen sagen.** [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt das Kriterium als „Erfüllt“. Die in seiner Erklärung vorgesehene Weiterentwicklung, „die Logos der Organisationen stärker zu komprimieren“, gehört eigentlich zu [Kriterium 5.2](../../contenus/5-2_compression-images/). Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) führt das Kriterium als „In Prüfung“: „Manche Dateien (insbesondere JS) sind nicht komprimiert.“ Alle seine Skripte kommen jedoch komprimiert an. Was fehlt, ist die **Minifizierung** seiner Einwilligungsverwaltung: `tarteaucitron.services.js` (220 KB) und `tarteaucitron.js` (112 KB) werden in ihrer Quellversion ausgeliefert. SPOTE wiederum begnügt sich damit, sein wichtigstes JavaScript (540 KB) mit SPIP zu „kompaktieren“, das die Variablennamen beibehält.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

- [Kriterium 6.1](../6-1_poids-requetes-ecran/) (maximales Gewicht und Anfragelimit pro Bildschirm): Die Komprimierung ist der kostengünstigste Hebel dieses Budgets; sie verkleinert die Textdateien auf den gemessenen Websites um den Faktor fünf bis sieben, ohne den Code anzutasten;
- [Kriterium 5.2](../../contenus/5-2_compression-images/) (Komprimierung von Bildern), nicht mit diesem zu verwechseln: Ein JPEG- oder WebP-Bild gewinnt nichts, wenn es mit gzip komprimiert wird;
- [Kriterium 6.2](../6-2_cache-navigateur/) (Cache): Eine vorkomprimierte und versionierte Datei kommt für ein Jahr in den Cache;
- [Kriterium 4.8](../../ux-ui/4-8_polices-caracteres/) (Schriftarten): Das Format WOFF2 enthält bereits die Brotli-Komprimierung;
- [Kriterium 3.3](../../architecture/3-3_evolution-protocoles/) (Weiterentwicklung der Protokolle): Gegenüber komprimiertem JSON gewinnen schemalose Binärformate nur noch etwa 8 %;
- [Kriterium 6.5](../6-5_chargement-ressources/) (nur nützliche Ressourcen laden): Es setzt danach an, indem unnützer Code gar nicht erst gesendet wird.

{{% /tab %}}
{{< /tabs >}}
