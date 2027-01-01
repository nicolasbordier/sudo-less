---
weight: 1100
title: "4.11 - Information über erwartete Dateigrößen und -formate"
description: "Kriterium 4.11 des RGESN: warum und wie Größe und Format herunterzuladender Dateien angezeigt und hochgeladene Dateien angemessen begrenzt werden, bevor etwas übertragen wird."
icon: "upload_file"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## Informiert der digitale Dienst die Nutzenden vor der Übertragung über die erwarteten Dateigrößen und -formate?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.11/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.11 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf einer Dateiübertragung zwischen Client und Server im Rahmen eines Formulars beruht |
| **Betroffene Rollen** | UX/UI-Design, Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.11/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Den Austausch großer Dateien zwischen Client und Server begrenzen, indem die Nutzenden über die erwarteten Voraussetzungen informiert werden.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

- **Heruntergeladene Dateien**: Die Nutzenden vor der Übertragung, mindestens bei Dateien über 10 MB, klar über die erwarteten Dateigrößen und -formate informieren: einen Dateityp, eine maximale Bildgröße usw.
- **Hochgeladene Dateien (Upload)**: Das Formular lässt sich nicht absenden, wenn die angegebenen Voraussetzungen zu Dateigröße und -format nicht erfüllt sind. Die festgelegte Grenze muss jedoch alle Nutzungen berücksichtigen, auch solche, die das Senden großer Dateien erfordern, denn die Nutzenden bei ihrem digitalen Vorgang zu blockieren, wäre kontraproduktiv. Wichtig ist auch, neue Dateiformate zu unterstützen (Beispiel: WebP- und AVIF-Bilder zusätzlich zu JPEG- und PNG-Bildern), damit die Nutzenden keinen kontraproduktiven Umwandlungsschritt einlegen müssen.

Hinweis: Die Begrenzungen sind verhältnismäßig festzulegen, damit sie sich nicht negativ auf die Zugänglichkeit des Dienstes auswirken, und die Zielgruppen sind zu berücksichtigen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn:

- **Heruntergeladene Dateien**: die Informationen über die für den Dienst erwarteten Dateigrößen und -formate den Nutzenden vor der Übertragung richtig angezeigt werden, mindestens bei Dateien über 10 MB. Eine Prüfmethode kann darin bestehen, diese Anzeige vor der Dateiübertragung mit verschiedenen Dateitypen und -größen zu prüfen.
- **Hochgeladene Dateien (Upload)**: Begrenzungen von Dateigröße und -format eingerichtet sind und den Nutzenden des digitalen Dienstes klar angezeigt werden (außer in besonderen Situationen, in denen solche Begrenzungen die Nutzung des Dienstes beeinträchtigen würden).

Die Umsetzung kontrollieren und dabei prüfen, dass die Grenzen für Dateigröße und -format angegeben und beim Absenden des Formulars richtig angewendet werden.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Die ausgetauschten Dateien erfassen**, in beide Richtungen. Ein Beispiel für einen fiktiven Dienst:

| Datei | Richtung | Größe | Vor der Übertragung angezeigte Information |
|---|---|---|---|
| Jahresbericht | Download | 4,2 MB | „PDF – 4,2 MB“ im Link |
| Datenexport | Download | bis zu 85 MB | geschätzte Größe ([Kriterium 4.12](../4-12_impacts-fonctionnalites/)) |
| Adressnachweis | Upload | höchstens 5 MB | zulässige Formate und maximale Größe unter dem Feld |

**2. Download: Größe und Format in den Link schreiben**, ohne zusätzliche Anfrage (siehe den Tab [DSFR](#sources-systeme-de-design-de-letat-dsfr)):

```html
<a href="/docs/jahresbericht-2025.pdf" download>
  Jahresbericht 2025 herunterladen
  <span>PDF – 4,2 MB</span>
</a>
```

**3. Upload: die Grenzen angeben und dann die Datei prüfen, sobald sie ausgewählt ist**, vor jedem Senden:

```html
<label for="adressnachweis">Adressnachweis</label>
<p id="adressnachweis-hilfe">
  Zulässige Formate: PDF, JPEG, PNG, WebP oder AVIF. Maximale Größe: 5 MB.
</p>
<input id="adressnachweis" name="adressnachweis" type="file" required
       accept=".pdf,.jpg,.jpeg,.png,.webp,.avif"
       aria-describedby="adressnachweis-hilfe adressnachweis-fehler">
<p id="adressnachweis-fehler"></p>
```

```js
const MAX_GROESSE = 5 * 1024 * 1024; // 5 MB
const ERWEITERUNGEN = ['pdf', 'jpg', 'jpeg', 'png', 'webp', 'avif'];

const feld = document.querySelector('#adressnachweis');
const fehler = document.querySelector('#adressnachweis-fehler');

feld.addEventListener('change', () => {
  const datei = feld.files[0];
  let meldung = '';

  if (datei) {
    const erweiterung = datei.name.split('.').pop().toLowerCase();
    if (!ERWEITERUNGEN.includes(erweiterung)) {
      meldung = 'Dieses Format ist nicht zulässig. Zulässige Formate: PDF, JPEG, PNG, WebP oder AVIF.';
    } else if (datei.size > MAX_GROESSE) {
      const groesse = (datei.size / 1024 / 1024).toFixed(1).replace('.', ',');
      meldung = `Diese Datei ist ${groesse} MB groß. Zulässig sind höchstens 5 MB.`;
    }
  }

  feld.setCustomValidity(meldung);
  feld.setAttribute('aria-invalid', String(meldung !== ''));
  fehler.textContent = meldung;
});
```

- Der Hilfetext ist vor der Auswahl der Datei sichtbar, wie es die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt („den Nutzenden klar angezeigt“), und mit `aria-describedby` mit dem Feld verknüpft, wie bei [Kriterium 4.10](../4-10_format-saisie/).
- `accept` filtert nur die Dateiauswahl: Die Nutzenden können „Alle Dateien“ wählen. Die Prüfung per JavaScript bleibt nötig.
- `datei.size` ist schon bei der Auswahl bekannt: Eine zu große Datei wird gemeldet, **bevor** sie gesendet wird.
- `setCustomValidity()` macht das Feld ungültig, sodass der Browser das Absenden blockiert: „Das Formular lässt sich nicht absenden, wenn die [...] Voraussetzungen [...] nicht erfüllt sind“. Mit `novalidate`, wie im Merkblatt [4.10](../4-10_format-saisie/#complement-mise-en-oeuvre), blockiert er nichts mehr: Dann das Skript aus diesem Merkblatt ergänzen, das beim Absenden jedes Feld prüft und diese Meldung anzeigt.
- WebP und AVIF stehen auf der Liste: Das ist die vom RGESN verlangte Unterstützung der „neuen Formate“.

**4. Eine verhältnismäßige Grenze wählen und sie auch auf dem Server anwenden.** Ein mit dem Smartphone aufgenommenes Foto ist oft mehrere Megabyte groß: Eine Grenze von 1 MB würde viele Nutzende zwingen, ihr Foto zu verkleinern, der „kontraproduktive“ Schritt, der nach dem RGESN zu vermeiden ist. Wird das Bild anschließend klein angezeigt, ist es besser, es automatisch zu verkleinern, als es abzulehnen. Der Server wendet dieselbe Grenze an, da sich die Prüfung des Browsers umgehen lässt, zum Beispiel mit Nginx:

```nginx
client_max_body_size 5m;
```

Er prüft auch den **tatsächlichen Typ** der Datei anhand ihres Inhalts statt ihrer Erweiterung.

**5. In der Erklärung dokumentieren**: die betroffenen Dateien und die angezeigte Information. Zum Beispiel: „Die herunterladbaren Dokumente geben Format und Größe im Link an. Beim Hochladen eines Nachweises werden die zulässigen Formate und die Grenze von 5 MB genannt, die vor dem Senden geprüft wird.“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Kriterium 4.11 hat eine direkte Entsprechung in der [Empfehlung Nr. 7 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) des [GR491](https://gr491.isit-europe.org/en/) (INR), deren drei Kriterien der Kategorie „Übertragungen“ den Upload-Teil abdecken:

- [„Informieren Sie die Nutzenden über die Vorgaben zu Größe und Format zulässiger Dateien?“](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-front-end-operations-may-require-file-transfers-between-f3484f), mit Priorität **High** und den Tests: „Sind Größe und Format der Dateien begrenzt und für die Nutzenden ersichtlich?“ und „Wie groß ist die zulässige Höchstgröße?“;
- [„Lassen die Uploads nur die Liste der erlaubten Dateitypen zu?“](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-files-transferred-by-the-user-generate-f0aaa8);
- [„Werden hochzuladende Bilder vor der Übertragung clientseitig verkleinert und in ein leichtes Format umgewandelt?“](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-image-transfers-introduce-peculiarities-related-to-the-1a93df)

Die zulässigen Typen und Größen offenzulegen, hilft, „Übertragungslasten, Speicherungen und Verarbeitungen zu vermeiden, die zum Scheitern verurteilt wären“. Und die Kosten einer hochgeladenen Datei enden nicht mit ihrer Übertragung: Sie „verursacht Verarbeitungen, Datenströme, Speicherplatz, Redundanz zur Sicherung der Daten und Backups“.

Das dritte Kriterium geht weiter als das RGESN: Statt ein zu großes Bild abzulehnen, soll es vor dem Senden **im Browser verkleinert und umgewandelt** werden. Das GR491 weist selbst auf die Grenze hin: Diese Verarbeitungen „erfordern Rechenressourcen und Zwischenspeicher und erzeugen neue Dateien“.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 4.11 **ausdrücklich** in seinem Abschnitt [**7.9 Dokumente**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger) und behandelt beide Richtungen:

- **Download**: „Vor jedem Download durch die Nutzenden Größe und Format des Dokuments angeben.“ Bei einem erzeugten Dokument, dessen Größe vor dem Export nicht bekannt ist, schlägt der Leitfaden vor, „eine ungefähre Größe anzugeben (zum Beispiel den Durchschnitt der Exporte)“, ein Fall, den das RGESN nicht behandelt.
- **Upload**: „die zulässigen Formate und die erlaubte Höchstgröße deutlich angeben“ und „das Absenden des Formulars nicht ermöglichen, wenn die Dateien nicht den Voraussetzungen entsprechen“.

Der Leitfaden schlägt auch vor, falls WebP nicht unterstützt wird, „die Nutzenden im Voraus zu informieren, dass nur JPEG und PNG zulässig sind“. Das RGESN geht weiter: Es verlangt, WebP und AVIF zu **unterstützen**, um den Nutzenden eine Umwandlung zu ersparen.

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), die auch die Kriterien [4.9](../4-9_requetes-saisie-utilisateur/) und [4.10](../4-10_format-saisie/) nennen, gibt in ihrer Rubrik **Dokumente** eine konkrete Größenordnung an: „Die Größe hochgeladener Dateien begrenzen: zum Beispiel auf 300 KB für ein online gestelltes Foto.“

{{% /tab %}}

{{% tab tabName="Designsystem des französischen Staates (DSFR)" id="Système de design de l'État (DSFR)" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Für französische öffentliche Dienste schreibt das [Designsystem des Staates](https://www.systeme-de-design.gouv.fr/) (DSFR, auf Französisch) die Anzeige von Größe und Format vor. Seine [Variante „Download-Link“](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/component/link/_part/doc/design/index.md) verlangt, „Format und Größe der Datei stets anzugeben“, außerdem „dem Namen des Dokuments den Hinweis ‚Herunterladen‘ voranzustellen“ und „die Sprache des Dokuments anzugeben, wenn sie von der Sprache der aktuellen Seite abweicht“.

Das DSFR geht also weiter als das RGESN: Es legt keinen Schwellenwert fest, während das RGESN die Angabe nur „mindestens bei Dateien über 10 MB“ verlangt. Sein Code sieht so aus:

```html
<a download="true" href="image.jpg" class="fr-link fr-link--download">
  Dokument lorem ipsum herunterladen
  <span class="fr-link__detail">JPG – 61,88 KB</span>
</a>
```

Das DSFR bietet auch an, diese Angabe mit dem Attribut `data-fr-assess-file` automatisch auszufüllen. **Achtung**: Laut [seinem Quellcode](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/core/script/assess/assess-file.js) sendet das Skript bei jeder Anzeige der Seite eine `HEAD`-Anfrage an jede Datei, für eine Information, die sich nicht ändert. Besser ist es, die Größe bei der Veröffentlichung in die Seite zu schreiben. Die alte Komponente „Dateidownload“ des DSFR ist außerdem [veraltet](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/component/download/_part/doc/index.md) und durch diese Variante der Link-Komponente ersetzt.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Der [Ökodesign-Leitfaden, den Gauthier Roussilhe und Team für die ADEME verfasst haben](https://gauthierroussilhe.com/book/ademe/DOCS.html) und den auch [Kriterium 4.8](../4-8_polices-caracteres/) nennt, widmet dem **Umgang mit hochgeladenen Dokumenten** ein ganzes Blatt, ausgehend vom Fall „Territoires en Transitions“. Die Beratenden laden dort „Nachweisdokumente“ hoch, zu 90 % PDF. Das Blatt geht von einer Feststellung aus: „Die Speicherung der Nachweisdokumente kann auf Dauer das größte Gewicht des Dienstes ausmachen“.

Es stellt eine Regel auf: „Alle online gestellten (hochgeladenen) Dateien müssen komprimiert werden (ohne an Lesbarkeit zu verlieren)“. Das Team hat die Wirkung an allen Dokumenten gemessen, die eine Gebietskörperschaft in 4 Jahren hochgeladen hat (66 Dokumente):

| | Vor der Komprimierung | Nach der Komprimierung | Gewinn |
|---|---:|---:|---:|
| PDF (44 Dokumente) | 132 101 KB | 58 764 KB | 56 % |
| Insgesamt (66 Dokumente) | 143 490 KB | 70 153 KB | 51 % |

Nur die PDFs wurden komprimiert: Die übrigen Formate (XLSX, DOCX, PPTX, JPEG) blieben gleich, der gesamte Gewinn stammt also von den PDFs. Bleibt die Komprimierung den Nutzenden überlassen, empfiehlt das Blatt, das Vorgehen „im Upload-Bereich des Dienstes“ zu erklären. Das ist genau die Stelle, an der nach Kriterium 4.11 die Grenzen für Größe und Format anzuzeigen sind.

**Achtung**: Die im Blatt genannten Werkzeuge (I Love PDF, AvePDF, SmallPDF) sind Onlinedienste. Verwaltungsdokumente dorthin zu senden, wirft eine Datenschutzfrage auf. Eine lokale Komprimierung (Ghostscript, `qpdf`) oder eine auf dem Server vermeidet es, diese Dokumente Dritten anzuvertrauen.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken den Download-Teil im Blatt [**„{{< lang en >}}Reduce the impact of downloadable and physical documents{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-impact-of-downloadable-and-physical-documents) ab, Erfolgskriterium „{{< lang en >}}Labels and choice{{< /lang >}}“:

- „{{< lang en >}}Show users the document name, format, size, and a short summary before download.{{< /lang >}}“
- „{{< lang en >}}Let users choose the most suitable format and language.{{< /lang >}}“

Das W3C ergänzt den **Namen** des Dokuments und eine **kurze Zusammenfassung**, die oft schon vor dem Download erkennen lässt, ob das Dokument gebraucht wird. Es empfiehlt auch, mehrere Formate anzubieten, zum Beispiel eine HTML-Version neben dem PDF.

Für den Upload verlangt das Blatt [**„{{< lang en >}}Reduce data transfer with compression{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression): „{{< lang en >}}Compress media files such as images, video, and audio before uploading anywhere{{< /lang >}}“, im selben Sinne wie das dritte im Tab [GR491](#sources-inr-gr491) genannte Kriterium.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt dieses Kriterium für den Download-Teil als **„Erfüllt“**: „Die Nutzenden können die Word-Datei zur Anordnung herunterladen. Maximale Größe und Format sind angegeben.“ Die Anordnung wird auf Anfrage erzeugt, ihre genaue Größe ist vorab nicht bekannt: Eine **maximale** Größe anzugeben, löst den Fall erzeugter Dokumente, für den die Designers Éthiques eine ungefähre Größe vorschlagen.

Auch [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt es als **„Erfüllt“** und räumt eine Einschränkung ein: „Der digitale Dienst begrenzt clientseitig die Formate für das Hochladen von Anhängen. Die Nutzenden werden aber nicht direkt im Formular informiert.“ Die Größe ist auf 3 MB begrenzt, und die Nutzenden werden gewarnt, wenn ihre Datei zu groß ist. Sie erfahren die Grenzen also erst, nachdem sie ihre Datei ausgewählt haben, obwohl sie nach der Prüfmethode vor der Übertragung „klar angezeigt“ werden müssen. Eine Zeile Hilfetext unter dem Feld würde genügen, um das zu beheben.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als erfüllt: „Wir haben uns angewöhnt, Größe und Format aller Dateien anzugeben, die heruntergeladen werden könnten“ (Bewertung vom 28. Mai 2024). Die Begründung betrifft nur den Download-Teil, ohne überprüfbares Beispiel.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„In Prüfung“**, mit der einzigen Begründung: „Auf Seiten zu testen, die den Nutzenden das Übertragen oder Herunterladen von Dateien anbieten.“ Die Bewertung steht also noch aus.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

- [Kriterium 4.10](../4-10_format-saisie/) (erwartetes Eingabeformat): dieselbe Logik, auf Dateien angewendet. Ein abgelehnter Text kostet einige Kilobyte, eine nach dem Senden abgelehnte Datei mehrere Megabyte;
- [Kriterium 4.7](../4-7_choix-sobre-format/) (sparsamstes Format): 4.7 wählt das Format, 4.11 gibt dessen Größe an;
- [Kriterium 4.12](../4-12_impacts-fonctionnalites/) (Funktionen mit hohen Auswirkungen): dieselbe Information, für einen Export oder ein Video in hoher Qualität;
- [Kriterium 5.7](../../contenus/5-7_format-documents/) (Dokumentformat): die Komprimierung der Dokumente selbst, mit dem Blatt [RWEB 0109 – „PDFs optimieren“](https://rweb.greenit.fr/fr/fiches/RWEB_0109-optimiser-les-pdf) (auf Französisch).

{{% /tab %}}
{{< /tabs >}}
