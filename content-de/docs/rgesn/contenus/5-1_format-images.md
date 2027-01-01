---
weight: 100
title: "5.1 - Passendes Dateiformat für jedes Bild"
description: "Kriterium 5.1 des RGESN: das richtige Format für jedes Bild wählen (SVG, WebP, AVIF, JPEG XL), ein Ausweichformat für nicht kompatible Browser vorsehen und den Schwellenwert von 75 % der Bilder in einem effizienten Format prüfen."
icon: "image"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst für jedes Bild ein Dateiformat, das an Inhalt und Betrachtungskontext angepasst ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Inhalte |
| **Kriterium** | 5.1 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Rastergrafiken (Bitmap-Bilder) verwendet |
| **Betroffene Rollen** | Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.1/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Das mit Rasterbildern (oder Bitmap-Bildern) verbundene übertragene Datenvolumen zu verringern, ist ein Hebel, um den Internetverkehr zu optimieren und den damit verbundenen Ressourcenverbrauch zu minimieren. Ziel ist es also, das Gewicht der von den Nutzenden heruntergeladenen Dateien durch leistungsfähige Bildformate zu optimieren.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Das Bildformat passend zur Art des Bildes und zum Anzeigekontext wählen:

- Vektorformat (Beispiel: SVG): dieses Format verwenden, wenn es möglich ist (Illustrationen, Icons, Logos, Diagramme …);
- Rasterformat, verlustfreie oder „lossless“-Komprimierung (das ist die Komprimierungsart von PNG): für Illustrationen mit Farbflächen (das wenig effiziente PNG durch WebP- oder JPEG-XL-Bilder mit „verlustfreier Komprimierung“ ersetzen);
- Rasterformat, verlustbehaftete Komprimierung (das ist die Komprimierungsart von JPEG): für Fotos oder Illustrationen mit Tausenden von Farben (das wenig effiziente JPEG durch WebP-, AVIF- oder JPEG-XL-Bilder mit „verlustbehafteter Komprimierung“ ersetzen).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Regelmäßig prüfen, dass Rasterbilder nicht mehr in den Formaten JPEG, PNG oder GIF vorliegen. Für Rasterbilder WebP, AVIF, JPEG XL oder ein leistungsfähigeres Bildformat verwenden. Das Kriterium ist erfüllt, wenn mehr als 75 % der für den digitalen Dienst verwendeten Rasterbilder in einem effizienten Format vorliegen (WebP, AVIF, JPEG XL oder ein leistungsfähigeres Bildformat).

Ein digitaler Dienst, der jedes Bild in zwei Formaten anbietet (Beispiel: JPEG XL mit einem Fallback auf JPEG / PNG für nicht kompatible Browser), erfüllt das Kriterium ebenfalls, wenn eines der Formate WebP, AVIF, JPEG XL oder ein leistungsfähigeres Bildformat ist.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung

**1. Das Format nach Art des Bildes wählen**, entsprechend der [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN:

| Art des Bildes | Zu bevorzugendes Format | Ausweichformat |
|---|---|---|
| Icon, Logo, Schema, Diagramm | Optimiertes SVG (oder CSS, Glyphe) | — |
| Illustration mit Farbflächen, Screenshot | WebP, verlustfrei | PNG |
| Foto | AVIF oder WebP, verlustbehaftet | JPEG |

**2. Einmal umwandeln, bei der Veröffentlichung** (und nicht bei jeder Anzeige, siehe den Tab [GR491](#sources-inr-gr491)), zum Beispiel auf der Kommandozeile:

```bash
# Foto: AVIF und WebP, verlustbehaftet
avifenc -q 60 foto.jpg foto.avif
cwebp -q 75 foto.jpg -o foto.webp

# Illustration mit Farbflächen: WebP, verlustfrei
cwebp -lossless schema.png -o schema.webp

# SVG: überflüssige Metadaten entfernen
npx svgo logo.svg
```

Ohne Kommandozeile erledigt [Squoosh](https://squoosh.app/), eine Open-Source-Webanwendung der Google Chrome Labs, dieselbe Umwandlung im Browser: AVIF, WebP und JPEG XL sowie MozJPEG und OxiPNG für die Ausweichformate. Laut der [README des Projekts](https://github.com/GoogleChromeLabs/squoosh) werden die Bilder lokal verarbeitet, ohne an einen Server gesendet zu werden; die Website verwendet dagegen Google Analytics. Wie sich damit die Qualität Bild für Bild einstellen lässt, gehört zu [Kriterium 5.2](../5-2_compression-images/#complement-mise-en-oeuvre).

Bei einer statischen Website kann der Generator das beim Build übernehmen. Mit Hugo zum Beispiel erzeugt eine einzige Zeile eine verkleinerte WebP-Version, die zwischen zwei Builds im Cache bleibt:

```go-html-template
{{ $foto := resources.Get "images/foto.jpg" }}
{{ $webp := $foto.Resize "800x webp q75" }}
<img src="{{ $webp.RelPermalink }}" width="{{ $webp.Width }}" height="{{ $webp.Height }}" alt="…">
```

**3. Mehrere Formate mit `<picture>` anbieten.** Der Browser nimmt das erste Format, das er anzeigen kann, und lädt nur dieses herunter:

```html
<picture>
  <source srcset="foto.avif" type="image/avif">
  <source srcset="foto.webp" type="image/webp">
  <img src="foto.jpg" alt="…" width="800" height="533" loading="lazy">
</picture>
```

**4. Den Schwellenwert von 75 % prüfen**, Seite für Seite. Zuerst die Seite bis ganz nach unten scrollen: Ein verzögert geladenes Bild wird erst gezählt, wenn es geladen ist. In der Konsole der Entwicklerwerkzeuge zählt dieses Skript die tatsächlich angezeigten Rasterbilder und den Anteil, der in einem effizienten Format ausgeliefert wird:

```js
const rasterbilder = [...document.images]
  .map((img) => img.currentSrc)
  .filter((src) => src && !src.startsWith('data:') && !/\.svg(\?|$)/i.test(src));
const effiziente = rasterbilder.filter((src) => /\.(webp|avif|jxl)(\?|$)/i.test(src));
console.log(`${effiziente.length} / ${rasterbilder.length} Rasterbilder in einem effizienten Format`,
  `(${Math.round((100 * effiziente.length) / rasterbilder.length)} %)`);
```

Die Eigenschaft `currentSrc` gibt die Datei an, die der Browser in einem `<picture>` tatsächlich gewählt hat. Das Skript verlässt sich auf die Dateierweiterung. Ein Bilddienst wie der von Next.js (`/_next/image?url=photo.jpg…`) oder ein CDN, das das Format anhand des Headers `Accept` wählt, kann jedoch WebP unter einer Adresse mit .jpg ausliefern. Die Spalte **Typ** im Tab **Netzwerk**, Filter **Img**, zeigt das tatsächlich empfangene Format; sie führt auch die CSS-Hintergrundbilder auf, die das Skript nicht zählt.

**5. In der Erklärung dokumentieren**: die gewählten Formate nach Art des Bildes, das Ausweichformat und den gemessenen Anteil. Zum Beispiel: „Fotos in AVIF mit Ausweichformat JPEG, Illustrationen in verlustfreiem WebP, Icons in SVG. Auf den 5 meistbesuchten Seiten werden 46 von 50 Rasterbildern (92 %) in AVIF oder WebP ausgeliefert (Messung vom 13. Dezember 2026).“

{{% /tab %}}

{{% tab tabName="Browserkompatibilität" id="Compatibilité des navigateurs" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Die drei im RGESN genannten Formate werden nicht gleich unterstützt. Nach den am 13. Dezember 2026 abgerufenen Daten von [Can I use](https://caniuse.com/), als Anteil der weltweit verwendeten Browser:

| Format | Vollständige Unterstützung | Anmerkung |
|---|---:|---|
| [WebP](https://caniuse.com/webp) | 97,22 % | In den meisten Fällen allein verwendbar |
| [AVIF](https://caniuse.com/avif) | 96,58 % | Ausweichformat (WebP oder JPEG) für ältere Browser vorsehen |
| [JPEG XL](https://caniuse.com/jpegxl) | 62,53 % (+ 15,2 % teilweise) | Erst kürzlich in Chrome und Firefox ergänzt; noch nicht von Edge und Samsung Internet unterstützt. Ausweichformat unverzichtbar |

Das RGESN nennt JPEG XL gleichrangig mit WebP und AVIF, aber im Dezember 2026 würde ein Dienst, der nur JPEG XL verwendet, einem erheblichen Teil seiner Nutzenden fehlende Bilder zeigen. Für diesen Fall sieht die Prüfmethode ausdrücklich die Erfüllung „in zwei Formaten“ vor.

Dieses Ausweichformat knüpft an [Kriterium 2.4](../../specifications/2-4_anciennes-versions-os/) an (alte OS- und Browserversionen): Ein neues Format ohne Ausweichformat schließt genau die Nutzenden der ältesten Endgeräte aus. Mit dem Element `<picture>` lädt der Browser nur **eines** der angebotenen Formate herunter. Ein Ausweichformat vorzusehen, kostet neuere Browser also nichts bei der Übertragung, sondern nur etwas Speicherplatz auf dem Server.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Kriterium 5.1 hat eine direkte Entsprechung in der [Empfehlung Nr. 2 des Themenbereichs Inhalte](https://gr491.isit-europe.org/en/?famille=contents&num_reco=2) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Den Fußabdruck statischer Inhalte verringern“. Ihr Kriterium [„Wurden die Bilder vorab in einem für ihre Betrachtung geeigneten Format komprimiert?“](https://gr491.isit-europe.org/en/crit.php?id=2-contents-the-transmission-of-compressed-data-is-essential-8898dc) ist als **unverzichtbar** eingestuft, mit Priorität **High**. Sein erster Test deckt sich mit der Regel der zwei Formate im RGESN: „Verwendet jedes Bild ein Standardformat des Webs und bietet es eine Alternative für bestimmte optimierte Formate, die nicht in allen Umgebungen verfügbar wären?“

Seine Erläuterungen bringen eine Differenzierung, die das RGESN nicht anspricht: „Komprimierungsalgorithmen verbrauchen technische Ressourcen für Verarbeitung und Zwischenspeicherung. Werden die Komprimierungen bei jeder Anforderung durchgeführt, kann der Nutzen der Komprimierung verschwinden oder die Auswirkung sogar steigen.“ Ein Bild in AVIF oder WebP umzuwandeln, muss also **einmal** geschehen, bei der Veröffentlichung oder beim Build, und nicht bei jeder Anzeige.

Im Themenbereich Frontend schlägt das Kriterium [„Wurden die verschiedenen verfügbaren Bildformate bewertet, um nur das effizienteste zu behalten?“](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-digital-services-use-images-for-illustration-or-f902bc), ebenfalls mit Priorität **High**, einen einfach zu verfolgenden Indikator vor: „Wie groß ist das Gesamtvolumen der Bilder des Dienstes?“

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat zwei ausdrücklich mit „RGESN 5.1“ gekennzeichnete Blätter, beide mit **4/5** bei den Umweltauswirkungen und **4/5** bei der Priorität bewertet.

[**RWEB 0038 – „Rasterbilder für die Oberfläche vermeiden“**](https://rweb.greenit.fr/en/fiches/RWEB_0038-avoid-using-raster-images-for-the-interface) geht von der ersten Zeile der „Umsetzung“ des RGESN aus, dem Vektorformat, und führt sie weiter: Noch vor SVG empfiehlt das Blatt, Bilder der Oberfläche durch CSS-Stile oder Glyphen zu ersetzen, damit „keine zusätzliche Ressource heruntergeladen“ werden muss. Sein Beispiel beziffert den Unterschied für ein Bild von 198 × 198 Pixeln:

| Format | Gewicht |
|---|---:|
| Unkomprimiertes Rasterbild | 118 KB |
| JPEG (Komprimierung auf 90 %) | 6,5 KB |
| PNG | 3,8 KB |
| Minifiziertes SVG | 0,7 KB |

Validierungsprinzip: höchstens **5** Rasterbilder pro getesteter URL für die Oberfläche.

[**RWEB 0049 – „Bilder optimieren“**](https://rweb.greenit.fr/en/fiches/RWEB_0049-optimize-images) behandelt die Rasterbilder. Das Blatt gibt eine Größenordnung zwischen den Formaten an: „Im Durchschnitt ist ein .webp-Bild 30 % leichter als ein .jpg- oder .png-Bild, aber 20 % schwerer als ein .avif-Bild“. Es zeigt auch, wie sich mit dem Element `<picture>` zwei Formate anbieten lassen, zwischen denen der Browser wählt.

Ein drittes Blatt, [**RWEB 0100 – „Vektorbilder optimieren“**](https://rweb.greenit.fr/en/fiches/RWEB_0100-optimize-vector-images), das keinem RGESN-Kriterium zugeordnet ist, erinnert daran, dass SVG nicht von Natur aus leicht ist. Aus einem Zeichenprogramm exportierte Dateien enthalten oft für die Anzeige unnötige Metadaten, die Werkzeuge wie SVGO entfernen.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 5.1 **ausdrücklich** in seinem Abschnitt [**7.1 Bilder**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). Er erinnert daran, worum es geht: Nach den von ihm zitierten Daten des HTTP Archive machten Bilder 2022 „im Durchschnitt 44 % des Gewichts einer Webseite“ aus.

Der Leitfaden bringt zwei nützliche Differenzierungen zur Wahl des Formats:

- **SVG ist nicht immer das leichteste**: „Ist eine .svg-Datei sehr komplex, kann sie schwerer sein als eine .png-Datei. Es empfiehlt sich, Tests durchzuführen und die sinnvollste Entscheidung zu treffen.“
- **WebP oder AVIF?** Der Leitfaden beziffert, was ein schlecht unterstütztes Format bewirkt: „Im April 2025 hatten mindestens 1,12 % der französischen Bevölkerung keine Browserversion, die das Format AVIF unterstützt“, also „mehr als 570 000 Personen“, gegenüber „nur 0,35 %“ bei WebP. Daher seine Empfehlung, WebP zu verwenden, „wenn Sie nicht die technischen Kompetenzen haben, ein Backup für AVIF vorzusehen“.

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) leitet daraus dieselbe Regel ab: „Wenn Sie das Format AVIF oder JPEG XL wählen, muss der digitale Dienst seine Bilder in einem zweiten Format kodieren, um die Webbrowser zu berücksichtigen, die diese Formate noch nicht unterstützen (Fallback in JPEG / PNG oder WebP)“.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung

Das Blatt [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026), das auch [Kriterium 5.2](../5-2_compression-images/#sources-w3c-web-sustainability-guidelines) nennt, deckt 5.1 in seinem Erfolgskriterium **{{< lang en >}}Optimized media{{< /lang >}}** ab: „{{< lang en >}}Use widely supported, efficient formats that enable native presentation or playback where possible.{{< /lang >}}“ Sein Codebeispiel ist ein Element `<picture>`, das erst AVIF, dann WebP und als letzten Ausweg ein JPEG anbietet: das Schema aus Schritt 3 im Tab [„Umsetzung“](#complement-mise-en-oeuvre).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Die meisten Bilder liegen im Format svg und webp vor. Einige sind PNG, aber sehr leicht und zwischen 1 und 4 KB groß.“ Die Begründung verbindet die beiden Hebel des Kriteriums: das Vektorformat (SVG), wenn es möglich ist, sonst ein effizientes Rasterformat (WebP). Die wenigen verbliebenen PNGs stellen die Erfüllung nicht infrage, da sich der Schwellenwert auf den **Anteil** der Bilder bezieht (mehr als 75 %) und nicht auf ihr Gewicht.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt es als **„Nicht anwendbar“**: „Die einzigen verwendeten Bilder sind die Logos und Banner, die nur einmal geladen werden (Webprodukt vom Typ SPA) und deren übertragenes Datengewicht unter 40 KB liegt.“ Das RGESN sieht die Nichtanwendbarkeit allerdings nur vor, wenn der Dienst „keine Rasterbilder verwendet“. Sind diese Logos und Banner Rasterbilder, gilt das Kriterium streng genommen. Ihr geringes Gewicht rechtfertigt, daraus keine Priorität zu machen, nicht aber, das Kriterium für nicht anwendbar zu erklären.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„Erfüllt“**: „Standardmäßig werden die Bilder in den Formaten WebP oder SVG angeboten.“ Seine Startseite liefert jedoch 11 Bilder in JPEG aus, selbst wenn der Browser angibt, AVIF und WebP zu akzeptieren (Stand vom 13. Dezember 2026): Unter dem Schwellenwert von 75 % ist das Kriterium nicht erfüllt. Sein Kopfbild liegt in mehreren Breiten vor, aber ohne etwas zwischen 1720 und 2500 Pixeln. Ein Bildschirm mit 1920 Pixeln lädt daher das Original mit 4,7 MB statt der Variante mit 1720 Pixeln und 628 KB: Das ist der Bereich von [Kriterium 5.2](../5-2_compression-images/).

Zwei Websites, die auch [Kriterium 4.15](../../ux-ui/4-15_controle-usages/) nennt, wenden die Regel der zwei Formate an (festgestellt am 13. Dezember 2026). [Niji](https://www.niji.fr/en/) liefert seine Fotos in einem `<picture>` erst in AVIF, dann in WebP und als letzten Ausweg in JPEG aus. Das [Low-tech Lab](https://lowtechlab.org/en/news-blog) liefert die Fotos seiner Artikel in WebP mit einem Ausweichformat in JPEG aus; einer der drei aufgerufenen Artikel hat jedoch nur die WebP-Version.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung

- [Kriterium 4.7](../../ux-ui/4-7_choix-sobre-format/) (Wahl des sparsamsten Formats): Es kommt vor 5.1 und fragt, ob ein Text anstelle des Bildes genügen würde;
- [Kriterium 4.6](../../ux-ui/4-6_contenu-porteur-information/) (informative Video-, Audio- und animierte Inhalte): Bei einem animierten Bild fragt es zuerst, ob die Animation eine Information trägt;
- [Kriterium 5.2](../5-2_compression-images/) (angepasste Komprimierungsstufe): 5.1 wählt das Format, 5.2 stellt Qualität und Größe ein. Ein AVIF-Foto mit 4000 Pixeln Breite bleibt schwerer als ein auf seine Anzeigegröße verkleinertes JPEG: Das Beispiel der [Designers Éthiques](../5-2_compression-images/#sources-designers-ethiques) schrumpft von 1,4 MB auf 72 KB;
- [Kriterium 2.4](../../specifications/2-4_anciennes-versions-os/) (alte OS- und Browserversionen): Daraus ergibt sich die Regel der zwei Formate (siehe den Tab [„Browserkompatibilität“](#complement-compatibilite-des-navigateurs)).

{{% /tab %}}
{{< /tabs >}}
