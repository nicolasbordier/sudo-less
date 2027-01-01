---
weight: 700
title: "4.7 - Wahl des sparsamsten Formats"
description: "Kriterium 4.7 des RGESN: warum und wie je nach Bedarf der Nutzenden das sparsamste Format unter Text, Bild, Audio oder Video gewählt wird."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Trifft der digitale Dienst je nach Bedarf der Nutzenden die sparsamste Wahl zwischen Text, Bild, Audio und Video?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.7 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Entwicklung, Design, Qualitätsmanagement |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.7/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Größe der verwendeten Ressourcen verringern, denn ein Video ist, selbst mit dem effizientesten Verfahren kodiert, in der Regel viel schwerer als ein Text mit Bildern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Hinterfragen und dokumentieren, ob ein Medium (Video, Animation oder Audioaufnahme) angezeigt werden muss. Gegebenenfalls die sparsamste Lösung wählen, die den Bedarf der Nutzenden deckt. Als Anhaltspunkt gilt im Allgemeinen: Ein Text ist leichter als ein Bild, ein Bild leichter als eine Audiodatei und eine Audiodatei leichter als ein Video.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Bewerten, ob die Entscheidung, ein Video, eine Animation oder eine Audioaufnahme anzuzeigen, sachgerecht ist.

Das Kriterium ist erfüllt, wenn der Dienst keine Video-, Audio- oder animierten Inhalte verwendet oder wenn bei der Entscheidung für Video, Audio oder Animation die sparsamste verfügbare Lösung im Hinblick auf den Bedarf und die wesentlichen Funktionen des Dienstes gewählt wurde. Die getroffenen Entscheidungen sind in einem öffentlichen Dokument (zum Beispiel in der Ökodesign-Erklärung) zu begründen. Die Begründung berücksichtigt den Bedarf der Zielgruppen (siehe Kriterium 1.2) und die Umweltauswirkungen des gewählten audiovisuellen Inhalts.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Design, Entwicklung, Qualitätsmanagement

Dieses Kriterium kommt zum Zug, sobald das Medium nach [Kriterium 4.6](../4-6_contenu-porteur-information/#complement-mise-en-oeuvre) als nützlich gilt.

**1. Mit dem leichtesten Format beginnen und nur dann zum nächsten wechseln, wenn Information verloren geht.** Für jeden Inhalt der Reihe nach Text, Bild, Audio und dann Video ausprobieren und beim ersten Format aufhören, das den Zielgruppen aus [Kriterium 1.2](../../strategie/1-2_cibles-utilisatrices/) die Information vermittelt. Einige Anhaltspunkte:

| Zu vermittelnde Information | Format, das meistens genügt | Was ein schwereres Format rechtfertigt |
|---|---|---|
| Ein Vorgang in einer Software | Text und beschriftete Screenshots | eine durchgehende Bewegung: ziehen, zeichnen |
| Ein Handgriff (Montage, Reparatur) | Fotos der Schritte | die Bewegung selbst: Geschwindigkeit, Kraft, Abfolge |
| Ein Vortrag, ein Interview | Transkription, dann nur Audio | das Sichtbare trägt die Botschaft: Vorführung, Gebärdensprache |
| Zahlen | HTML-Tabelle oder SVG-Diagramm | — |

**2. Die Größen am echten Inhalt vergleichen.** Ein Beispiel für eine zweiminütige Anleitung in sechs Schritten, mit den in den Kriterien [5.4](../../contenus/5-4_compression-videos/) und [5.6](../../contenus/5-6_compression-audio/) empfohlenen Einstellungen:

| Format | Größe | Berechnung |
|---|---|---|
| 720p-Video, Bitrate auf 1,5 Mbit/s begrenzt, Opus-Ton mit 24 kbit/s ([Kriterium 5.4](../../contenus/5-4_compression-videos/#complement-mise-en-oeuvre)) | bis zu 23 MB | 1524 kbit/s × 120 s ÷ 8 |
| Nur Audio, Opus mono mit 24 kbit/s ([Kriterium 5.6](../../contenus/5-6_compression-audio/#complement-mise-en-oeuvre)) | 0,36 MB | 24 kbit/s × 120 s ÷ 8 |
| Sechs Screenshots 1280 × 720 in WebP | 0,23 bis 0,32 MB | 39 bis 54 KB pro Screenshot, gemessen |
| Text mit 300 Wörtern | etwa 2 KB | etwa 6 Byte pro Wort |

Die Screenshots wurden am 12. Dezember 2026 auf drei öffentlichen Seiten gemessen (service-public.gouv.fr, DiaLog und die Seite des Kriteriums 4.7 auf der Website des RGESN): 100 bis 216 KB als PNG, 39 bis 54 KB als WebP. Auf der Seite mit dem meisten Text war verlustfreies WebP (39 KB) leichter als verlustbehaftetes WebP in Qualität 75 (45 KB): Bei einem Screenshot einer Oberfläche beide ausprobieren.

Text und Screenshots sind zusammen 70- bis 100-mal leichter als das Video mit seiner höchsten Bitrate. Die Begrenzung gibt einen Höchstwert an: auch die kodierte Datei messen, die bei einer Bildschirmaufnahme deutlich leichter sein kann. Audio allein ist etwa so schwer wie die Screenshots, zeigt aber nichts: Es eignet sich für diesen Inhalt nicht. Die Größenordnungen des Blatts [RWEB 0030](#sources-rweb-greenit) weisen in dieselbe Richtung.

**3. Zuerst das leichte Format anzeigen und das schwere auf Abruf.** Ist das Video für einen Teil der Nutzenden weiterhin nützlich, Text und Bilder auf der Seite zeigen und das Video mit `preload="none"` und Angabe seiner Größe anbieten (Code bei [Kriterium 4.12](../4-12_impacts-fonctionnalites/#complement-mise-en-oeuvre)). Die Transkription ist für die Barrierefreiheit ohnehin nötig: [RGAA-Kriterium 4.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#4.1) (auf Französisch) verlangt für jedes aufgezeichnete zeitbasierte Medium, falls nötig, eine Texttranskription oder eine Audiodeskription. Bei einer kurzen Animation bleibt ein Video ohne Ton deutlich leichter als ein GIF (Blatt [RWEB 0099](https://rweb.greenit.fr/en/fiches/RWEB_0099-limit-the-use-of-animated-gif), genannt in [Kriterium 4.1](../4-1_lecture-automatique/#sources-rweb-greenit)).

**4. In der Erklärung** oder einem anderen öffentlichen Dokument **die Formatentscheidungen dokumentieren**, wie es die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt, unter Berücksichtigung des Bedarfs der Zielgruppen und des Gewichts. Das `Qualitätsmanagement` kann diese Tabelle in die redaktionellen Richtlinien aufnehmen, mit einer Zeile, die vor jeder Veröffentlichung auszufüllen ist. Ein Beispiel für einen fiktiven Dienst:

| Medium | Bedarf der Zielgruppen | Geprüfte Alternativen | Gewähltes Format |
|---|---|---|---|
| Anleitung „Akku ersetzen“ | Griff zum Lösen des Clips, im Interview als schwierig genannt | Fotos der Schritte: Handgriff im Test schlecht verstanden | 720p-Video von 40 s ohne Ton, höchstens 7,5 MB, mit Fotos und Text auf der Seite |
| Monatlicher Podcast | Hören unterwegs | nur Transkription | Audio Opus mono mit 24 kbit/s, mit Transkription |

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Design, Entwicklung

Kriterium 4.7 entspricht der [Empfehlung Nr. 3 des Themenbereichs Inhalte](https://gr491.isit-europe.org/en/crit.php?id=3-contents-the-information-provided-by-video-can-often-877421) des [GR491](https://gr491.isit-europe.org/en/) (INR): „Lässt sich die im Video enthaltene Information durch eine Alternative ersetzen (Infografik …)?“. Sie behandelt nur den Wechsel vom Video zu einer statischen Alternative, während das RGESN Text, Bild, Audio und Video vergleicht.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Design

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat eine direkte, ausdrücklich mit „RGESN 4.7“ gekennzeichnete Entsprechung: das Blatt [**RWEB 0030 – „Multimediainhalte mit einer Texttranskription versehen“**](https://rweb.greenit.fr/en/fiches/RWEB_0030-provide-textual-transcription-to-multimedia-content), auf der Skala der Umweltauswirkungen mit **5/5** bewertet. Es beziffert den Abstand zwischen den Formaten, den das RGESN anspricht: Ein Video von 30 Minuten ist im Durchschnitt **500 MB** groß, ein gleichwertiger Podcast **30 MB** und der entsprechende Text **weniger als 1 MB** – ein Größenverhältnis von mehr als 500 zwischen Video und Text, um vergleichbare Informationen zu vermitteln. Das Blatt nennt außerdem einen doppelten Nutzen: Barrierefreiheit (gehörlose Menschen haben Zugang zum Inhalt, sehbehinderte ebenfalls, wenn die Transkription beschreibt, was nur zu sehen ist) und Auffindbarkeit (Suchmaschinen indexieren Text besser als Audio oder Video). Validierungsprinzip: Der Anteil der Multimediadateien ohne Texttranskription darf höchstens 10 % betragen.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Design, Entwicklung

Die Designers Éthiques haben eine eigene Ressource veröffentlicht, [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), unabhängig von ihrem Ökodesign-Leitfaden: eine Auswahl der RGESN-Kriterien, die Designer betreffen, nach Projektphasen geordnet. Der Abschnitt zu Kriterium 4.7 greift das RGESN auf und ergänzt einen Fall, den es nicht nennt, die Animation statt des Videos: „Text oder Bild statt Animation, Video oder Ton bevorzugen, wo es möglich ist. Die für den Bedarf der Nutzenden sparsamste Lösung wählen (zum Beispiel Text statt Bild, Animation statt Video).“

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Design, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) haben kein eigenes Blatt zur Wahl zwischen Text, Bild, Audio und Video. Das Blatt [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), das auch [Kriterium 4.6](../4-6_contenu-porteur-information/) nennt, behandelt zwei Aspekte davon:

- „{{< lang en >}}Only include media when it supports user experience or improves understanding and keep the number of media items to a minimum.{{< /lang >}}“
- „{{< lang en >}}Provide the option to disable data-intensive media or offer lower-bandwidth alternatives.{{< /lang >}}“

Der zweite Satz entspricht Schritt 3 des Tabs [„Umsetzung“](#complement-mise-en-oeuvre): zuerst das leichte Format anbieten und das schwere auf Abruf.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Die Inhalte des digitalen Dienstes sind im Wesentlichen Texte und Büroanhänge von mäßiger bis mittlerer Größe.“ Die Begründung beschreibt das gewählte Format, aber nicht den Bedarf der Zielgruppen, der es rechtfertigt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als erfüllt und beschreiben mehrere Entscheidungen (Bewertung vom 20. Februar 2025): Text hat Vorrang; Infografiken werden in HTML und CSS oder ersatzweise in SVG umgesetzt; eine Komponente ersetzt Screenshots von ChatGPT, „um einen leichteren Inhalt als ein Bild zu erhalten“. Die Erklärung weist selbst auf eine Einschränkung hin: Die Titelbilder sind „für die aktuelle Verwendung zu groß“.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt es als erfüllt, mit einer „gezielten und begrenzten Verwendung bestimmter Bilder auf der Startseite“, ohne anzugeben, welchem Bedarf der Zielgruppen diese Bilder entsprechen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Design

- [Kriterium 4.6](../4-6_contenu-porteur-information/) (informative Inhalte): 4.6 fragt, ob ein Medium nützlich ist, 4.7, welches leichteste Format dieselbe Information vermittelt;
- [Kriterium 4.12](../4-12_impacts-fonctionnalites/) (Funktionen mit hohen Auswirkungen): das Gewicht des schweren Formats angeben, das auf Abruf angeboten wird;
- [Kriterium 4.1](../4-1_lecture-automatique/) (Autoplay): eine kurze Animation als Video statt als GIF;
- [Kriterium 5.1](../../contenus/5-1_format-images/) (Bildformat): ist die Wahl auf ein Bild gefallen, dessen Dateiformat.

{{% /tab %}}
{{< /tabs >}}
