---
weight: 800
title: "4.8 - Begrenzung der heruntergeladenen Schriftarten"
description: "Kriterium 4.8 des RGESN: warum und wie Zahl und Gewicht der heruntergeladenen Schriftarten begrenzt und nativ verfügbare Schriften bevorzugt werden."
icon: "font_download"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Begrenzt der digitale Dienst die Zahl der heruntergeladenen Schriftarten?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.8 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keinen Text enthält |
| **Betroffene Rollen** | Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.8/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Das Herunterladen von Schriftarten kann einen digitalen Dienst und die für seinen Betrieb nötigen IT-Ressourcen schwerer machen. Die Zahl der heruntergeladenen Schriften zu minimieren, beschleunigt das Laden des digitalen Dienstes, kann Datenübertragungen an Dritte verringern und verkleinert den ökologischen Fußabdruck des Dienstes.

Ziel ist es also, die Zahl der verwendeten Schriftarten zu begrenzen und nach Möglichkeit nativ verfügbare Schriften zu bevorzugen, damit die verwendete Schrift nicht eigens heruntergeladen werden muss. Außerdem soll die Größe der heruntergeladenen Schriften sinken.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Sich zum Ziel setzen, pro Seite oder „Anzeigeeinheit“, wenn keine Seitennummerierung verwendet wird, höchstens zwei verschiedene Schriften und insgesamt höchstens vier Schnitte zu verwenden (oder, falls eine Schwelle nach Dateigröße besser passt, höchstens 400 KB für die heruntergeladenen Schriften anstreben). Die Komprimierung der Schriften oder die Verwendung nur der nötigen Glyphen prüfen. Bei einer Website auch auf die Art des Ladens achten: blockierend, nicht blockierend …

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Zahl und Gewicht der verwendeten Schriftarten sind zu bewerten. Das Kriterium ist erfüllt, wenn die für den Dienst heruntergeladenen Schriften mindestens eine dieser Bedingungen einhalten:

- Die Zahl der heruntergeladenen Schriften ist auf zwei begrenzt (mit insgesamt höchstens vier Schnitten) pro Seite oder „Anzeigeeinheit“ (wenn der Dienst keine Seitennummerierung verwendet);
- Die Größe der heruntergeladenen Schriften überschreitet 400 KB pro Seite oder „Anzeigeeinheit“ nicht.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

**1. Die heruntergeladenen Schriften** auf jeder Seitenvorlage **erheben**: Tab **Netzwerk** der Entwicklerwerkzeuge, Cache deaktiviert, Filter **Schrift** (Font). Schriftfamilien, Schnitte (Strichstärke, kursiv) und Gesamtgewicht zählen und mit den Schwellenwerten der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) vergleichen: zwei Schriften, vier Schnitte oder 400 KB. Ein Beispiel für einen fiktiven Dienst:

| Seite | Schriften | Schnitte | Gewicht | Konform? |
|---|---:|---:|---:|---|
| Startseite | 2 | 6 | 310 KB | nein: 6 Schnitte |
| Artikel | 2 | 4 | 220 KB | ja |
| Nach der Korrektur | 1 | 3 | 95 KB | ja |

Auch eine Icon-Schrift und die Schriften eines eingebetteten Players (Video, Karte) zählen mit.

**2. Die Systemschriften verwenden**, wenn die visuelle Identität es erlaubt, wie es [RWEB](#sources-rweb-greenit) und [Gauthier Roussilhe](#sources-gauthier-roussilhe) empfehlen: Es wird nichts heruntergeladen. Das Schlüsselwort `system-ui`, seit 2021 in allen gängigen Browsern verfügbar, bezeichnet die Oberflächenschrift des Systems:

```css
body { font-family: system-ui, sans-serif; }
```

**3. Andernfalls die Schrift auf das Nötige reduzieren**: das Format WOFF2, eine variable Schrift, wenn mehrere Strichstärken verwendet werden, und eine Teilmenge mit nur den Zeichen der Sprache des Inhalts. Mit [pyftsubset](https://fonttools.readthedocs.io/en/latest/subset/) (`pip install fonttools brotli`), für Deutsch und Französisch:

```bash
pyftsubset schrift-komplett.ttf \
  --unicodes="U+0020-007E,U+00A0-00FF,U+0152-0153,U+2013-2014,U+2018-201A,U+201C-201E,U+2026,U+202F,U+20AC" \
  --flavor=woff2 --output-file="meineschrift-de.woff2"
```

Diese Bereiche umfassen ASCII, die Umlaute, das „ß“, die Buchstaben mit Akzent und die französischen Anführungszeichen (`U+00A0-00FF`), „œ“ und „Œ“ für das Französische, den Halbgeviert- und den Geviertstrich, den typografischen Apostroph, die deutschen Anführungszeichen, die Auslassungspunkte, das schmale geschützte Leerzeichen und den Euro. [glyphhanger](https://github.com/zachleat/glyphhanger) kann auch die Seiten des Dienstes analysieren, um die tatsächlich angezeigten Zeichen zu ermitteln.

**4. Die Schrift** mit einem `unicode-range`, der mit der Teilmenge übereinstimmt, und nicht blockierendem Laden **deklarieren**, wie es die [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN verlangt:

```css
@font-face {
  font-family: "MeineSchrift";
  src: url("meineschrift-de.woff2") format("woff2");
  font-display: swap;
  unicode-range: U+0020-007E, U+00A0-00FF, U+0152-0153, U+2013-2014,
                 U+2018-201A, U+201C-201E, U+2026, U+202F, U+20AC;
}
```

`font-display: swap` zeigt den Text während des Herunterladens mit der Ersatzschrift an. Der `unicode-range` muss die Bereiche der Teilmenge übernehmen: Ein Zeichen außerhalb dieser Bereiche, das in der Datei fehlt, erscheint in der Ersatzschrift.

**5. In der Erklärung dokumentieren**: die erhobenen Schriften, Schnitte und Gewichte. Zum Beispiel: „Eine Schrift (MeineSchrift) in 3 Schnitten, 95 KB auf der schwersten Seite. Der Rest der Oberfläche verwendet die Systemschrift.“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Kriterium 4.8 entspricht derselben [Empfehlung Nr. 8 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=8) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Media Engineering“, die auch [Kriterium 4.6](../4-6_contenu-porteur-information/) zitiert, mit einem ihrer Kriterien: „Sind die Zahl der Schriftarten (Fonts) und die aufgerufenen Schnitte (Strichstärke, im Projekt verwendete Zeichen) begrenzt?“

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat eine direkte Entsprechung: Das Blatt [**RWEB 0032 – „Standardschriften bevorzugen“**](https://rweb.greenit.fr/en/fiches/RWEB_0032-prefer-standard-fonts) empfiehlt, Schriften zu bevorzugen, die auf dem Endgerät bereits vorhanden sind (aufgelistet auf [systemfontstack.com](https://www.systemfontstack.com/)), um jedes Herunterladen zu vermeiden. Bleibt eine eigene Schrift nötig, empfiehlt das Blatt, sie selbst zu hosten und variable Schriften zu bevorzugen, und zeigt ein konkretes Beispiel für bedingtes Laden mit einer CSS-Media-Query:

```css
@media (prefers-reduced-data: no-preference) {
  @font-face {
    font-family: "Montserrat";
    src: url("montserrat.woff2") format("woff2");
  }
}
```

**Korrektur**: Kein Browser unterstützt `prefers-reduced-data` (siehe [Kriterium 4.15](../4-15_controle-usages/#sources-w3c-web-sustainability-guidelines)). Eine unbekannte Media Query gilt als falsch: Mit diesem Code wird die Schrift nie heruntergeladen, unabhängig von der Einstellung der Nutzenden. Validierungsprinzip von RWEB: Die Zahl der heruntergeladenen Schriften darf höchstens zwei betragen – genau der Schwellenwert des RGESN-Kriteriums.

Für WordPress behandelt die Variante [RWP](https://rwp.greenit.fr/) (auf Französisch) den Fall der Google Fonts, die von den Google-Servern geladen werden. Das Blatt [**RWP 3.14 – „Selbst gehostete Schriften CDN-Schriften vorziehen“**](https://rwp.greenit.fr/fr/fiches/RWP_3.14-preferer-l-utilisation-de-polices-auto-hebergees-aux-polices-cdn) (auf Französisch) rät, sie mit der Erweiterung OMGF auf der eigenen Website zu hosten und nur die verwendeten Schnitte zu behalten: Da der Browser-Cache nach Websites getrennt ist, bringt das CDN nichts mehr. Seit WordPress 6.5 erledigt das die Schriftbibliothek des Editors ohne Erweiterung: Eine installierte Google-Schrift wird auf den Server heruntergeladen ([Ankündigung](https://make.wordpress.org/core/2024/03/14/new-feature-font-library/)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 4.8 **ausdrücklich** in seinem Abschnitt [**7.4 Schriften**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-4-fonts), mit zwei der Schwellenwerte des RGESN: „Die Zahl der heruntergeladenen Schriften auf 2 und auf höchstens 400 KB zu begrenzen, erfüllt Kriterium 4.8 des allgemeinen Referenzrahmens für das Ökodesign digitaler Dienste.“ Das Maximum von vier Schnitten übernimmt er nicht.

Der Leitfaden empfiehlt, sich auf 1 oder 2 Schriften zu beschränken (zum Beispiel eine für Überschriften, eine für den Fließtext), und nennt eine Zahl, die die Bedeutung einordnet: **2022 war eine Webschrift im Durchschnitt 138 KB groß**, mehr als doppelt so viel wie 2010. Er empfiehlt das Format **WOFF2** (das am stärksten komprimierte verfügbare) und serifenlose Schriften für die Barrierefreiheit und erinnert daran, dass die gängigsten Systemschriften (Arial, Georgia, Times New Roman) seit Windows 7 (2009) und Mac OS X 10.7 (2011) vorinstalliert sind.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Betroffene Rollen: Entwicklung

Der [Ökodesign-Leitfaden, den Gauthier Roussilhe und Team für die ADEME verfasst haben](https://gauthierroussilhe.com/book/ademe/FONT.html) (Begleitung des staatlichen Start-ups „Territoires en Transitions“, 2020-2022), empfiehlt in seinem Blatt zu Schriften ein Trio, das in den meisten Fällen genügt: „Ein Trio aus regular + kursiv + fett, kombiniert mit einer begrenzten Auswahl an Schriftgraden und Farben, reicht völlig aus“.

Der Leitfaden stellt die Strategie des **System Font Stack** (vorrangig die vom Betriebssystem bereits installierten Schriften verwenden) als Standardwert von `font-family` heraus, empfiehlt das Format **WOFF2** und erinnert an das Prinzip der Glyphen-Teilmenge: „Je geringer die Zahl der Glyphen, desto leichter die Schriftdatei“. Er nennt eine Fallstudie von Shopify: 2017 hat allein das Vorabladen (`preload`) der Schriften die Ladegeschwindigkeit der Seiten um **50 %** verbessert.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) enthalten ein eigenes Blatt, [**„{{< lang en >}}Use optimized web typography{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-optimized-web-typography), das auch [Kriterium 2.9](../../specifications/2-9_composants-interface/) nennt: „{{< lang en >}}Limit the number and complexity of downloaded fonts. When using variable fonts, restrict supported axes and ranges to only those required by the project to reduce file size.{{< /lang >}}“

Es erläutert auch die Zeichen-Teilmenge, die das RGESN nur andeutet („die Verwendung nur der nötigen Glyphen“): „{{< lang en >}}Remove unused font styles, weights, and character sets. Subset fonts based on explicitly supported languages, scripts, and Unicode ranges required by the project.{{< /lang >}}“

Sind die Zeichen nicht im Voraus bekannt (von Nutzenden eingegebene Inhalte; Chinesisch, Japanisch oder Koreanisch mit Tausenden von Glyphen), nennt das W3C den **Incremental Font Transfer** ([IFT](https://www.w3.org/TR/IFT/)). Der Browser lädt eine Ausgangsschrift herunter und danach Patches, die die für den angezeigten Text nötigen Glyphen ergänzen. Die Spezifikation ist ein Entwurf einer Candidate Recommendation (Fassung vom 13. Oktober 2026), zu diesem Zeitpunkt ohne Implementierungsbericht: eine Technologie, die zu beobachten, aber noch nicht einzusetzen ist.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Die Analyse zeigt, dass nur zwei Schriften heruntergeladen werden, die ausschließlich Icons betreffen: Fontawesome, Prime Icons (Angular).“ Eine als Webfont ausgelieferte Icon-Schrift lädt den gesamten Icon-Satz herunter, um nur einige anzuzeigen; einzeln importierte SVG-Icons laden nur die, die gebraucht werden.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt es als **„Erfüllt“**, mit den drei Messwerten der Prüfmethode: „1 Schrift (Marianne)“, „3“ Schnitte und ein Höchstgewicht von „125 KB“.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„Nicht erfüllt“**. Ohne YouTube lädt die Website 2 Schriften, eine in 1 Schnitt und die andere in 4, mit weniger als 100 KB; die Erklärung führt das Scheitern auf die Schriften der eingebetteten YouTube-Videos zurück. Die 5 Schnitte überschreiten jedoch bereits das Maximum von 4; nur der alternative Schwellenwert von 400 KB ist eingehalten.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als erfüllt: „Wir verwenden ausschließlich Standardschriften, eigene haben wir nicht“ (Bewertung vom 28. Mai 2024). Am 13. Dezember 2026 lädt ihre Startseite jedoch 8 WOFF2-Dateien vorab: Luciole und Segoe, in jeweils 4 Schnitten, mit 140 KB. Das Gewicht bleibt unter 400 KB, aber 8 Schnitte überschreiten das Maximum von 4, und die Begründung entspricht nicht mehr der Website.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

- [Kriterium 2.9](../../specifications/2-9_composants-interface/) (Oberflächenkomponenten): die Schriften, die ein Designsystem mitbringt;
- [Kriterium 6.7](../../frontend/6-7_domaine-unique/) (einzige Domain): auf der Domain des Dienstes gehostete Schriften;
- [Kriterium 6.3](../../frontend/6-3_compression-ressources/) (Komprimierung der Ressourcen): Das Format WOFF2 ist bereits komprimiert;
- [Kriterium 6.5](../../frontend/6-5_chargement-ressources/) (nur nützliche Ressourcen laden): nur die verwendeten Schnitte und Zeichen laden.

{{% /tab %}}
{{< /tabs >}}
