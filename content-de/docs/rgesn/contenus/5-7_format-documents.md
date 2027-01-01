---
weight: 700
title: "5.7 - Passendes Dateiformat für jedes Dokument"
description: "Kriterium 5.7 des RGESN: das zur Nutzung passende Format wählen (HTML, PDF, Vektorformat), Dokumente an der Quelle komprimieren, ohne ihre Barrierefreiheit zu verlieren, und die eigene Komprimierungsstrategie dokumentieren."
icon: "description"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst für jedes Dokument ein Dateiformat, das an Inhalt und Nutzungskontext angepasst ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Inhalte |
| **Kriterium** | 5.7 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf der Nutzung von Dateien beruht |
| **Betroffene Rollen** | Entwicklung, IT-Leitung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.7/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Das Gewicht der von den Nutzenden heruntergeladenen Dateien verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die Komprimierungseinstellungen der Dokumente festlegen, um kleinere Dateien zu erzeugen.

Die besonderen Anforderungen von Inhalt und Nutzungskontext berücksichtigen, um das am besten geeignete Dateiformat zu bestimmen. Zum Beispiel ein Vektorbild verwenden, wenn es sinnvoller ist als ein aus Pixeln bestehendes Rasterbild (oder Bitmap-Bild).

Insbesondere ein für die Online-Ansicht optimiertes Dateiformat verwenden, wenn das Dokument online gelesen werden soll.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Gewicht des Dokuments im Verhältnis zu seinem Inhalt bewerten. Das Kriterium ist erfüllt, wenn die für den Betrieb des digitalen Dienstes verwendeten Dokumente so komprimiert sind, dass ihr Gewicht sinkt und sie an den Betrachtungs- und Nutzungskontext sowie an ihren Inhalt angepasst sind. Die Strategie zur Komprimierung der Dokumente muss dokumentiert und von Dritten auditierbar sein, zum Beispiel indem sie in der Ökodesign-Erklärung des digitalen Dienstes beschrieben wird.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung

**1. Das Format nach der Nutzung wählen**, noch vor dem Komprimieren:

| Nutzung des Dokuments | Zu bevorzugendes Format | Warum |
|---|---|---|
| Online gelesen (Leitfaden, Nachricht, Bericht) | HTML-Seite, PDF als Option | Responsive, barrierefrei, in Suchmaschinen auffindbar, ohne neue Datei aktualisierbar |
| Gedruckt, ausgefüllt oder unterschrieben (Formular, Vertrag) | Getaggtes und linearisiertes PDF | Festes Layout, barrierefrei, wenn getaggt |
| Daten (Zahlentabelle) | CSV oder ODS | Weiterverwendbar, deutlich leichter als eine Tabelle im PDF |
| Schema, Logo, einfache Illustration | Vektorformat (SVG, Formen der Textverarbeitung) | Einige Hundert Byte, in jeder Größe scharf |

**2. Die Komprimierung beim Export einstellen**, in dem Werkzeug, das das Dokument erzeugt. Mit LibreOffice auf der Kommandozeile (getestet mit LibreOffice 26.2):

```bash
soffice --headless --convert-to 'pdf:writer_pdf_Export:{
  "UseTaggedPDF":{"type":"boolean","value":"true"},
  "ReduceImageResolution":{"type":"boolean","value":"true"},
  "MaxImageResolution":{"type":"long","value":"150"},
  "Quality":{"type":"long","value":"75"}}' bericht.odt
```

- **`UseTaggedPDF`** erzeugt ein getaggtes, also barrierefreies PDF. Das ist in LibreOffice 26.2 bereits der Standardwert.
- **`MaxImageResolution`** verringert die Bilder auf 150 ppi statt standardmäßig 300. 150 ppi genügen am Bildschirm und für einen gewöhnlichen Ausdruck; 300 ppi sind nur bei einem hochwertigen Druck gerechtfertigt.
- **`Quality`** stellt die JPEG-Komprimierung der Fotos ein (standardmäßig 90).

Bei einem Testdokument mit einem ganzseitigen Bild verkleinern diese Einstellungen das PDF von 136 KB auf 63 KB, und es bleibt getaggt. In der Oberfläche finden sich dieselben Optionen unter **Datei > Als PDF exportieren**. In Word wird die Auflösung der Bilder unter **Datei > Optionen > Erweitert**, Abschnitt „Bildgröße und -qualität“, eingestellt; laut [Microsoft](https://support.microsoft.com/fr-fr/office/r%C3%A9duire-la-taille-de-fichier-de-vos-images-dans-microsoft-office-8db7211c-d958-457c-babd-194109eb9535) liegt die Standardbildauflösung in Microsoft 365 bei „220 ppi“.

**3. Verlustfrei optimieren und linearisieren** mit der freien Software [qpdf](https://qpdf.readthedocs.io/):

```bash
qpdf --linearize --object-streams=generate --recompress-flate bericht.pdf bericht-web.pdf
```

`--linearize` ordnet die Datei für die Online-Anzeige; `--object-streams=generate` und `--recompress-flate` komprimieren ihre interne Struktur besser. Bilder, Text und Tags ändern sich nicht (−16 % beim PDF des RGESN).

**4. Kontrollieren** mit `pdfinfo` und `pdfimages` aus der freien Programmsammlung Poppler:

```bash
pdfinfo bericht-web.pdf | grep -E 'Tagged|Optimized|File size'
pdfimages -list bericht-web.pdf
```

`Tagged: yes` bestätigt, dass die Tags erhalten sind, `Optimized: yes`, dass die Datei linearisiert ist. Die Spalte `x-ppi` von `pdfimages` weist auf Bilder mit zu hoher Auflösung hin; erscheint dasselbe Bild in mehreren Zeilen mit derselben Objektnummer, ist es nur einmal gespeichert.

**5. Einen Link statt eines eingebetteten Dokuments anbieten** (Blatt [RWEB 0033](#sources-rweb-greenit), [W3C](#sources-w3c-web-sustainability-guidelines)): weder `<iframe>` noch `<embed>`, die das PDF bei jeder Anzeige der Seite herunterladen. Der Link gibt Format und Größe an (siehe [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/)), und der Browser öffnet das PDF in seinem eigenen Viewer, wenn die Nutzenden klicken.

**6. In der Erklärung dokumentieren**: die Strategie, wie es die Prüfmethode verlangt („dokumentiert und von Dritten auditierbar“). Zum Beispiel: „Zum Online-Lesen bestimmte Inhalte werden in HTML veröffentlicht. PDFs werden aus LibreOffice exportiert, getaggt, mit Bildern von höchstens 150 ppi und einer JPEG-Qualität von 75, und dann mit qpdf linearisiert. Zahlendaten werden als CSV angeboten.“

{{% /tab %}}

{{% tab tabName="Komprimierung und Barrierefreiheit" id="Compression et accessibilité" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Um die Werkzeuge zu vergleichen, wurde das PDF des RGESN selbst ([Fassung vom Mai 2024](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf), 131 Seiten, mit Word 2019 erstellt, auf Französisch) am 20. Oktober 2026 mit Ghostscript 10.06 und qpdf 12.4 verarbeitet:

| Verarbeitung | Gewicht | Gewinn | Getaggt (barrierefrei) | Linearisiert (schnelle Anzeige) |
|---|---:|---:|---|---|
| Original | 4,18 MB | — | Ja | Nein |
| Ghostscript, Einstellung `/printer` | 3,85 MB | 8 % | **Nein** | Ja |
| Ghostscript, Einstellung `/ebook` | 3,82 MB | 9 % | **Nein** | Ja |
| Ghostscript, Einstellung `/screen` | 1,84 MB | 56 % | **Nein** | Ja |
| qpdf, verlustfrei | 3,49 MB | 16 % | Ja | Ja |

Drei Feststellungen:

- **Ghostscript entfernt die Tags.** Alle drei Einstellungen erzeugen ein PDF ohne Tags: Die Struktur, mit der ein Screenreader Überschriften, Listen und Tabellen in der richtigen Reihenfolge vorliest, verschwindet. Für einen öffentlichen Dienst, der dem RGAA unterliegt, ist das ein Rückschritt.
- **Starke Komprimierung verschlechtert die Bilder.** Die Einstellung `/screen` halbiert das Gewicht, indem sie die Bilder auf 72 ppi verringert: Sie werden unscharf und verrauscht, sobald man hineinzoomt. Die Einstellungen `/ebook` und `/printer` bringen wenig, denn die Bilder dieses Dokuments liegen mit 200 ppi bereits nahe an ihrem Zielwert.
- **qpdf optimiert verlustfrei.** Es ordnet die Datei neu, komprimiert ihre interne Struktur besser und linearisiert sie, ohne Bilder oder Tags anzutasten.

Die Lehre daraus: Die Komprimierung der Bilder wird **an der Quelle** eingestellt, beim Export aus der Textverarbeitung, die ein getaggtes PDF erzeugt. Ein Werkzeug, das das gesamte PDF neu schreibt, kommt nur bei einem Dokument infrage, dessen Barrierefreiheit danach geprüft wird.

**Linearisiert** bezeichnet ein für die Online-Anzeige geordnetes PDF („{{< lang en >}}Fast Web View{{< /lang >}}“, „Für schnelle Webanzeige optimiert“): Die erste Seite kann vor dem Ende des Downloads erscheinen. Das ist die Bedeutung des „für die Online-Ansicht optimierten Dateiformats“ im RGESN, wenn das Dokument ein PDF bleibt.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Das [GR491](https://gr491.isit-europe.org/en/) (INR) widmet dem Thema ein **unverzichtbares** Kriterium der [Empfehlung Nr. 5 des Themenbereichs Inhalte](https://gr491.isit-europe.org/en/?famille=contents&num_reco=5), mit Priorität **High**: [„Sind die herunterzuladenden Dokumente komprimiert, optimiert und barrierefrei?“](https://gr491.isit-europe.org/en/crit.php?id=5-contents-the-documents-available-to-the-user-in-f4269e) Seine Tests: „Sind alle Ihre Dokumente komprimiert?“ und „Kennen die Nutzenden Größen und Formate der Dateien vor dem Download?“ Seine Bewertungsregel ergibt einen einfachen Indikator: „Komprimierte Dokumente / Verfügbare Dokumente“.

Das Wort **barrierefrei** zählt. Eine schlecht gewählte Komprimierung kann die Tags entfernen, die ein PDF für einen Screenreader lesbar machen (siehe den Tab [„Komprimierung und Barrierefreiheit“](#complement-compression-et-accessibilite)).

Der Ratschlag [„Ist es bei einem langen Dokument vom Typ PDF möglich, es kapitelweise herunterzuladen?“](https://gr491.isit-europe.org/en/crit.php?id=5-contents-large-documents-are-rarely-read-completely-by-5e881c) geht von einer Feststellung aus: „Umfangreiche Dokumente werden von den Nutzenden selten vollständig gelesen, zumindest nicht auf einmal.“ Seine Tests stellen die richtigen Fragen, bevor eine Datei erzeugt wird:

- „Ab welchem Volumen bieten Sie ein segmentiertes Laden an?“
- „Ist eine herunterzuladende Datei unverzichtbar und die beste Lösung für die Nutzenden, verglichen mit einer Onlineversion?“
- „Ist eine Vorschaufunktion oder eine Ansicht im Browser verfügbar?“

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat zwei ausdrücklich mit „RGESN 5.7“ gekennzeichnete Blätter.

[**RWEB 0109 – „PDFs optimieren“**](https://rweb.greenit.fr/fr/fiches/RWEB_0109-optimiser-les-pdf) (auf Französisch) verlangt, vor der Veröffentlichung „Abtast- und Komprimierungsrate der Bilder, eingebettete Schriften, Auflösung“ zu prüfen. Für einen Jahresbericht empfiehlt das Blatt Bilder, die „stark komprimiert und mit einer Auflösung von höchstens 72 dpi“ vorliegen, „nur die wichtigsten Schriften einzubetten“ und den Bericht in Kapitel zu teilen. Der Wert von 72 dpi gilt für ein am Bildschirm gelesenes Dokument. Für ein zum Druck bestimmtes Dokument ist er zu niedrig: Hier verlangt das RGESN die Anpassung an den „Nutzungskontext“ (siehe den Tab [„Komprimierung und Barrierefreiheit“](#complement-compression-et-accessibilite)).

[**RWEB 0033 – „Dokumente nicht innerhalb der Seiten anzeigen“**](https://rweb.greenit.fr/en/fiches/RWEB_0033-do-not-display-documents-within-pages) geht von einer einfachen Feststellung aus: „Bei jedem Aufruf der Seite wird die Datei heruntergeladen, um angezeigt zu werden“. Das Blatt empfiehlt einen Download-Link, „damit nur die betroffenen Nutzenden sie herunterladen“. Sein Validierungsprinzip: **kein** Dokument innerhalb eines Inhalts angezeigt.

Das Blatt [**RWEB 0108 – „Dokumente komprimieren“**](https://rweb.greenit.fr/fr/fiches/RWEB_0108-compresser-les-documents) (auf Französisch), das auch [Kriterium 5.4](../5-4_compression-videos/) nennt, schlägt vor, Dokumente als ZIP zu komprimieren, „außer wenn die Komprimierung keinen klaren Gewinn bringt“. Es ist den Kriterien [5.2](../5-2_compression-images/), 5.4 und [5.6](../5-6_compression-audio/) zugeordnet, nicht 5.7. Beim PDF des RGESN selbst spart ein ZIP-Archiv 32 %; die Nutzenden müssen es dann aber entpacken, bevor sie das Dokument lesen, das der Browser nicht mehr direkt anzeigt. Das PDF selbst zu optimieren, bleibt vorzuziehen.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 5.7 **ausdrücklich** in seinem Abschnitt [**7.9 Dokumente**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger), den auch [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/) zur Anzeige der Größe nennt: „Dokumente zu komprimieren und das zur Nutzung passende Dateiformat zu wählen, erfüllt Kriterium 5.7“.

Zur Komprimierung verlangt der Leitfaden, „eine übertriebene Qualität der herunterzuladenden Dokumente“ zu vermeiden, und erinnert daran, dass es „in PowerPoint oder Keynote eine Option gibt, um die Größe der Bilder und der Datei zu komprimieren und zu verringern“. Er nennt auch den Onlinedienst iLovePDF, um PDFs zu komprimieren. Wie Kriterium 4.11 anmerkt, wirft das Senden eines Dokuments an einen Onlinedienst eine Datenschutzfrage auf; die lokalen Werkzeuge aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre) vermeiden sie.

Zum Format greift der Leitfaden die Analyse von [Praticable](https://praticable.fr/publications/le-probleme-des-etudes) (auf Französisch) zum PDF als „Format aus Pappe“ auf: Ein PDF ist „nicht responsive und daher auf Mobilgeräten unbequem zu lesen“, „wenig barrierefrei“, „nicht in Suchmaschinen auffindbar“ und „schwer zu aktualisieren“. Daraus ergeben sich zwei Ratschläge:

- **Eine Zusammenfassung** auf der Seite **bereitstellen**, um einen unnötigen Download zu vermeiden;
- **Mehrere Versionen** desselben Dokuments **anbieten**. Der Leitfaden nennt als Beispiel einen Bericht von GreenIT.fr, der als vollständiges PDF, als HTML-Seite, als Kurzfassung und als Infografik angeboten wird.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung

Das Blatt [**„{{< lang en >}}Reduce the impact of downloadable and physical documents{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-impact-of-downloadable-and-physical-documents) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026), das auch [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/) zur Anzeige der Größe nennt, deckt ebenfalls den Kern von Kriterium 5.7 ab:

- **{{< lang en >}}Optimized documents{{< /lang >}}**: „{{< lang en >}}Optimize and compress downloadable documents, provide them in accessible formats that suit different user needs, and choose open, widely supported formats (such as HTML) over proprietary file formats.{{< /lang >}}“
- **{{< lang en >}}Optimized delivery{{< /lang >}}**: „{{< lang en >}}When a document is reused, generate and store it once on the server so it can be reused efficiently{{< /lang >}}“.
- **{{< lang en >}}Labels and choice{{< /lang >}}**: „{{< lang en >}}Avoid embedding documents directly in pages; instead provide download or browser-view links.{{< /lang >}}“

Der erste Punkt verbindet wie das GR491 Komprimierung und **Barrierefreiheit** und nennt HTML als Referenzformat: Das ist das „für die Online-Ansicht optimierte Dateiformat“ des RGESN. Der zweite betrifft auf Anfrage erzeugte Dokumente (Bescheinigungen, Exporte): sie einmal erzeugen und aufbewahren, statt sie bei jedem Download neu zu erzeugen. Der dritte entspricht Schritt 5 im Tab [„Umsetzung“](#complement-mise-en-oeuvre).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

**Der Referenzrahmen selbst.** Das PDF des RGESN (Mai 2024, 4,18 MB) veranschaulicht die [„Umsetzung“](#rgesn-mise-en-oeuvre) seines Kriteriums 5.7. Laut `pdfimages` machen seine 11 ganzseitigen Bilder mit 200 ppi allein 2,19 MB aus, also **mehr als die Hälfte der Datei**. Die Kapitelseiten, ein Dreieck mit Farbverlauf und ein kurzer Text, sind wie JPEG-Fotos mit 1654 × 2338 Pixeln gespeichert (146 KB für die Seite „Inhalte“). Dasselbe Dreieck, als SVG gezeichnet, passt in **420 Byte**, und der Text bleibt Text. Das ist genau das Beispiel des RGESN: „ein Vektorbild verwenden, wenn es sinnvoller ist als ein [...] Rasterbild“.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt das Kriterium als **„Erfüllt“**: „Strategie zur Komprimierung der Dokumente: Die Word-Datei, die die Nutzenden exportieren können, ist leicht (unter 100 KB)“. Die Erklärung nennt das Ergebnis, nicht die Strategie selbst (Format, Einstellungen, Werkzeuge), die nach der Prüfmethode „von Dritten auditierbar“ sein muss. Das PDF der Erklärung, laut seinen Metadaten mit iLovePDF komprimiert, ist bei 13 Seiten 185 KB groß, aber nicht getaggt.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt es als **„Nicht erfüllt“**: „Das Produkt erzeugt Berichte im PDF-Format mit geringem Gewicht. Aber es wurde noch keine Strategie festgelegt.“ Leichte Dateien genügen nicht: Die Prüfmethode verlangt eine dokumentierte Strategie.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als **„Nicht anwendbar“** (Bewertung vom 28. Mai 2024), obwohl sie [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/#plus-loin-retours-dexperience) erfüllen, indem sie die Größe ihrer herunterladbaren Dateien anzeigen. Das Kriterium wäre nur dann „N/A“, wenn der Dienst keine Datei anböte.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung

- [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (Dateigrößen und -formate): 4.11 verlangt, Größe und Format **anzugeben**, 5.7, sie zu **verringern**. 4.11 stellt auch die Komprimierung der von den Nutzenden **hochgeladenen** PDFs vor, mit dem gemessenen Fall von Territoires en Transitions;
- [Kriterium 4.7](../../ux-ui/4-7_choix-sobre-format/) (Wahl des sparsamsten Formats): sich vor der Wahl des Dateiformats fragen, ob eine Datei nötig ist;
- die Kriterien [5.1](../5-1_format-images/) und [5.2](../5-2_compression-images/) (Format und Komprimierung der Bilder): Für die Bilder eines Dokuments gelten dieselben Regeln wie für die einer Seite, Vektorformat, wenn möglich, und eine an die Anzeige angepasste Auflösung;
- [Kriterium 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (Funktionen mit hohen Auswirkungen): Ein auf Anfrage erzeugter Dokumentexport gehört dazu;
- [Kriterium 5.8](../5-8_archivage-suppression/) (Archivierung und Löschung veralteter Inhalte): Das leichteste Dokument bleibt das, das entfernt wurde, als es nicht mehr nützlich war.

{{% /tab %}}
{{< /tabs >}}
