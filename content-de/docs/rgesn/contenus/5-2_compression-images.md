---
weight: 200
title: "5.2 - Angepasste Komprimierungsstufe für jedes Bild"
description: "Kriterium 5.2 des RGESN: Bilder verkleinern, ihre Komprimierungsqualität nach dem Ergebnis statt mit einem festen Wert einstellen, mehrere Auflösungen anbieten und die eigene Qualitätspolitik dokumentieren."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Bietet der digitale Dienst Bilder an, deren Komprimierungsstufe an Inhalt und Betrachtungskontext angepasst ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Inhalte |
| **Kriterium** | 5.2 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Rastergrafiken (Bitmap-Bilder) verwendet |
| **Betroffene Rollen** | Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.2/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Das Gewicht der von den Nutzenden heruntergeladenen Bilder verringern, indem die Komprimierungsstufe erhöht wird (und damit die Qualität leicht sinkt) und/oder mehrere Auflösungen angeboten werden.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Beim Erzeugen eines Rasterbildes mit verlustbehafteter Komprimierung (das ist die Komprimierungsart von JPEG) kann eine Komprimierung mit einer Qualität von 70 % (JPEG), 72 % (WebP) oder 56 % (AVIF) visuell akzeptabel sein.

Tabelle zur ungefähren Umrechnung der Komprimierungsqualität (in %) zwischen JPEG, WebP und AVIF: (Quelle: [industrialempathy.com](https://www.industrialempathy.com/posts/avif-webp-quality-settings/))

| JPEG | WebP (verlustbehaftete Komprimierung) | AVIF (verlustbehaftete Komprimierung) |
|---:|---:|---:|
| 50 (niedrige Qualität) | 55 (niedrige Qualität) | 48 (niedrige Qualität) |
| 60 | 64 | 51 |
| 70 | 72 | 56 |
| 80 (hohe Qualität) | 82 (hohe Qualität) | 64 (hohe Qualität) |

Formate ohne Verlust an Bildqualität (PNG, WebP mit „verlustfreier Komprimierung“, JPEG XL mit „verlustfreier Komprimierung“) haben keine Qualitätseinstellung, da die Komprimierung die Bildqualität nicht verschlechtert. Die Größe lässt sich jedoch deutlich verringern, indem die Farbpalette des Bildes vor der Komprimierung reduziert wird.

Mehrere Auflösungen können über die Attribute „srcset“ und „sizes“ sinnvoll sein, um sich automatisch an die Auflösung des Endgeräts anzupassen, mit dem die Website aufgerufen wird. Dabei ist jedoch darauf zu achten, dass dies den Dienst nicht daran hindert, ein „{{< lang en >}}Responsive design{{< /lang >}}“ anzuwenden.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Qualität und Gewicht der angezeigten Rasterbilder auf verschiedenen Arten von Endgeräten bewerten.

Bei verlustbehafteter Komprimierung in der Ökodesign-Erklärung dokumentieren, nach welchen Regeln die Qualität beim Erzeugen oder Umwandeln der Bilder eingestellt wird.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung

**1. Zuerst verkleinern.** Das ist der wichtigste Hebel (siehe den Tab [Designers Éthiques](#sources-designers-ethiques)). Kein Bild sollte breiter sein als seine größte Anzeigegröße, bei Bedarf multipliziert mit der angestrebten Bildschirmdichte.

**2. Die Qualität nach dem Ergebnis einstellen, mit [Squoosh](https://squoosh.app/).** Squoosh, das auch [Kriterium 5.1](../5-1_format-images/) nennt, zeigt das Original und das komprimierte Bild nebeneinander, mit einem Vergleichsregler und dem jeweils erreichten Gewicht. Statt einen festen Wert anzuwenden, wird für jedes Bild die niedrigste Qualität gesucht, die visuell akzeptabel bleibt:

1. Das Bild öffnen und in Squoosh auf seine tatsächliche Anzeigegröße **verkleinern**. Komprimierungsfehler lassen sich nur bei dieser Größe beurteilen: Vergrößert wirken sie immer schlimmer.
2. Das Format wählen (AVIF oder WebP) und vom Referenzwert des RGESN ausgehen (56 bei AVIF, 72 bei WebP).
3. Die Qualität schrittweise senken und dabei die empfindlichsten Bereiche beobachten: **Gesichter, Text, Farbverläufe am Himmel, scharfe Konturen**. Dort zeigen sich die Fehler zuerst (entstehende Farbflächen, verwischte Ränder an den Konturen).
4. Sobald ein Fehler sichtbar wird, ein oder zwei Stufen zurückgehen und den erreichten Wert und das Gewicht notieren.

Für eine Illustration mit Farbflächen oder einen verlustfrei komprimierten Screenshot wendet die Option **„{{< lang en >}}Reduce palette{{< /lang >}}“** von Squoosh die Palettenreduzierung an, die das RGESN für verlustfreie Formate empfiehlt.

**3. Kalibrieren, dann automatisieren.** Jedes Bild von Hand einzustellen, bleibt wichtigen Bildern vorbehalten (Banner, Startseite). Für den Rest wird einmal pro **Bildkategorie** kalibriert:

- 3 bis 5 repräsentative Bilder jeder Kategorie auswählen (Fotos von Personen, Landschaften, Screenshots mit Text, Illustrationen …);
- ihre Qualität wie oben mit Squoosh ermitteln;
- für die Kategorie den Wert des anspruchsvollsten Bildes übernehmen und ihn dann bei der Umwandlung automatisch anwenden.

So entsteht eine eigene **Qualitätspolitik** des Dienstes, die direkt der Dokumentationspflicht der Prüfmethode entspricht. Zum Beispiel, zum Anpassen:

| Kategorie | Format | Gewählte Qualität | Maximale Größe |
|---|---|---:|---:|
| Illustrationsfotos | AVIF (Ausweichformat WebP) | zu kalibrieren (Referenz RGESN: 56) | 1200 px |
| Produktfotos („vertraglich relevant“) | AVIF (Ausweichformat WebP) | zu kalibrieren, höher | 1600 px |
| Screenshots mit Text | WebP, verlustfrei, reduzierte Palette | — | 1200 px |

**4. Mehrere Auflösungen beim Build erzeugen** und nicht auf Anfrage (siehe den Tab [GR491](#sources-inr-gr491)). Mit Hugo zum Beispiel:

```go-html-template
{{ $foto := resources.Get "images/foto.jpg" }}
{{ $klein := $foto.Resize "480x webp q72" }}
{{ $gross := $foto.Resize "960x webp q72" }}
<img src="{{ $klein.RelPermalink }}"
     srcset="{{ $klein.RelPermalink }} 480w, {{ $gross.RelPermalink }} 960w"
     sizes="(min-width: 60rem) 960px, 100vw"
     width="{{ $klein.Width }}" height="{{ $klein.Height }}" alt="…">
```

Die Qualität (hier `q72`) stammt aus der Kalibrierung. Dank `srcset` und `sizes` wählt der Browser selbst die Version, die zur Anzeigebreite und zur Dichte des Bildschirms passt. Das Bild bleibt flexibel: Das Responsive Design wird nicht infrage gestellt.

**5. Auf verschiedenen Endgeräten kontrollieren**, wie es die Prüfmethode verlangt. In den Entwicklerwerkzeugen lässt sich mit dem Emulationsmodus für Endgeräte ein Mobilgerät simulieren. Fährt man im Tab **Elemente** mit der Maus über ein Bild, lässt sich seine angezeigte Größe (*{{< lang en >}}rendered size{{< /lang >}}*) mit seiner tatsächlichen Größe (*{{< lang en >}}intrinsic size{{< /lang >}}*) vergleichen: Eine deutliche Abweichung weist auf ein für seine Anzeige zu großes Bild hin. Eine abschließende Kontrolle auf einem echten Smartphone bleibt nützlich, um das Ergebnis zu beurteilen.

**6. In der Erklärung dokumentieren**: die Qualitätspolitik aus Schritt 3, wie es die Prüfmethode verlangt. Zum Beispiel: „Fotos in AVIF mit Qualität 52 (Ausweichformat WebP 70), höchstens 1200 Pixel breit, auch in 480 und 960 Pixeln; Screenshots in verlustfreiem WebP. Ergebnis am 13. Dezember 2026 auf Mobilgerät und Computer kontrolliert.“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Kriterium 5.2 führt das [unverzichtbare Kriterium des GR491](https://gr491.isit-europe.org/en/crit.php?id=2-contents-the-transmission-of-compressed-data-is-essential-8898dc) weiter, das auch [Kriterium 5.1](../5-1_format-images/) nennt und dessen zweiter Test genau die Komprimierung betrifft: „Verwendet jedes Bild einen Komprimierungsgrad, der an die Darstellung des Bildes im digitalen Dienst angepasst ist?“

Zwei Kriterien der [Empfehlung Nr. 9 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) („Technische Lösungen mit den geringsten Auswirkungen umsetzen“) bringen nützliche Präzisierungen:

- [„Ist die Auflösung des Bildes reduziert und an seinen Zweck angepasst (Illustration, vertraglich relevant, ...)?“](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-illustrative-images-and-images-that-carry-more-01ef1a). Dieses Kriterium unterscheidet Bilder nach ihrer Rolle: „Illustrationsbilder und Bilder, die eine eher vertragliche Information tragen, wie das Bild eines Produkts, haben nicht denselben Bedarf an Qualität.“ Ein einziger Qualitätswert für den ganzen Dienst berücksichtigt diesen Unterschied nicht.
- [„Werden Größenänderungen von Bildern vorab und statisch (serverseitig) vorgenommen?“](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-services-use-multiple-sizes-of-the-same-91e489), mit Priorität **High**: Die Größenänderung „auf Anfrage erzeugt Verarbeitungslasten und Zwischendateien, die bei jeder Anfrage Energieverluste mit sich bringen“. Die verschiedenen in einem `srcset` angebotenen Größen müssen also einmal im Voraus erzeugt werden.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat kein mit „RGESN 5.2“ gekennzeichnetes Bilderblatt, aber das Blatt [**RWEB 0048 – „Bilder browserseitig richtig dimensionieren“**](https://rweb.greenit.fr/en/fiches/RWEB_0048-avoid-resizing-images-in-the-browser), mit **4/5** bei den Umweltauswirkungen und **5/5** bei der Priorität bewertet, deckt den zweiten Hebel des Kriteriums ab: mehrere Auflösungen. Es geht von einem einfachen Prinzip aus: „Die Anzeigegröße eines Bildes im Browser muss so nah wie möglich an der der heruntergeladenen Bilddatei liegen“.

Sein Beispiel zeigt, worum es geht: Ein PNG-Bild von 350 × 300 Pixeln ist 41 KB groß; als Vorschaubild mit 70 × 60 Pixeln angezeigt, ist es weiterhin 41 KB groß, „obwohl es 3 KB nicht überschreiten dürfte“. Das Blatt empfiehlt, „die Attribute srcset oder sources sorgfältig festzulegen, damit jede Art von Gerät eine Bildversion verwendet, die an Größe und Auflösung seines Bildschirms angepasst ist“.

Sein Validierungsprinzip nennt einen Schwellenwert, den das RGESN nicht festlegt: Die unnötig heruntergeladenen Kilobyte müssen **höchstens 5 % der Gesamtmenge** ausmachen.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 5.2 **ausdrücklich** in seinem Abschnitt [**7.1 Bilder**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). Er zerlegt die Optimierung eines Fotos von 2800 × 3823 Pixeln in einzelne Schritte:

| Schritt | Größe | Gewicht |
|---|---|---:|
| Originalfoto | 2800 × 3823 px | 1,4 MB |
| Nach dem Verkleinern | 640 × 874 px | 123 KB |
| Nach dem Verkleinern und mit Qualität 70 % | 640 × 874 px | 90 KB |
| Nach Verkleinern, Qualität und Komprimierung | 640 × 874 px | 72 KB |

Das **Verkleinern** allein bringt mehr als 90 % des Gewinns. Der Leitfaden erinnert daran, dass ein nicht verkleinertes Foto oft „zwischen 2000 und 4000 Pixel breit“ ist, um „mit etwa 700 oder 800 Pixeln Breite“ angezeigt zu werden.

Der Leitfaden warnt auch vor einer verbreiteten Praxis auf Websites mit Ökodesign, dem Rastern (*Dithering*): „Der Gewichtsverlust ist nicht garantiert“, und diese Darstellung „kann auch das Verständnis und die Deutung der Bilder für bestimmte Menschen mit einer Sehbehinderung erschweren“.

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) gibt den Wert des RGESN verzerrt wieder: „Man schätzt, dass ein JPEG um 70 % komprimiert werden kann“. Das RGESN spricht von einer Qualitätseinstellung von 70 %, nicht von einer um 70 % kleineren Datei.

{{% /tab %}}

{{% tab tabName="Woher stammen die Referenzwerte?" id="D'où viennent les valeurs de référence ?" %}}

Betroffene Rollen: Entwicklung

Die Werte in der Tabelle der [„Umsetzung“](#rgesn-mise-en-oeuvre) (70 % bei JPEG, 72 % bei WebP, 56 % bei AVIF) stammen aus einem [im Februar 2021 veröffentlichten Artikel von Malte Ubl](https://www.industrialempathy.com/posts/avif-webp-quality-settings/). Dessen Methode erklärt sowohl ihren Nutzen als auch ihre Grenzen:

- JPEG-, AVIF- und WebP-Bilder wurden in vielen Qualitätsstufen kodiert, danach wurde ihr visueller Unterschied zum Original mit dem Werkzeug **dssim** gemessen;
- für jede JPEG-Qualität wurde die AVIF- und WebP-Qualität übernommen, die **denselben visuellen Unterschied** erzeugt. Die Tabelle stellt also eine **Gleichwertigkeit** zwischen Formaten her, keine ideale Qualität;
- die Daten stammen aus **nur 4 Bildern** (eine Landschaft, eine Person, Blumen, eine Architektur), kodiert mit der Bibliothek sharp.

Der Artikel sagt es selbst: „{{< lang en >}}Results with different encoders may vary{{< /lang >}}“, und seine Beispielbilder „{{< lang en >}}may not be representative for the images on your website and you may require different encoding settings{{< /lang >}}“.

Diese Werte sind ein guter **Ausgangspunkt**, vor allem, um eine bekannte JPEG-Qualität in WebP oder AVIF umzurechnen. Sie ersetzen nicht das Einstellen an den Bildern des Dienstes selbst, zumal das GR491 daran erinnert, dass eine Illustration und ein Produktfoto nicht denselben Bedarf haben. Das ist das im Tab [„Umsetzung“](#complement-mise-en-oeuvre) vorgeschlagene Vorgehen.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Das Blatt [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026), das auch die Kriterien [4.6](../../ux-ui/4-6_contenu-porteur-information/), [4.7](../../ux-ui/4-7_choix-sobre-format/) und [4.12](../../ux-ui/4-12_impacts-fonctionnalites/) nennen, deckt beide Teile von Kriterium 5.2 ab:

- **{{< lang en >}}Optimized media{{< /lang >}}**: „{{< lang en >}}Resize, optimize, and compress media for different screen sizes, devices, and user needs.{{< /lang >}}“
- **{{< lang en >}}Media management and use{{< /lang >}}**: „{{< lang en >}}Create a media management and usage policy. Include guidance on compression, rendering performance, file formats, data retention, storage, review, and deletion.{{< /lang >}}“

Das zweite Erfolgskriterium entspricht der Dokumentationspflicht des RGESN („in der Ökodesign-Erklärung dokumentieren, nach welchen Regeln die Qualität [...] eingestellt wird“), aber in einem weiteren Rahmen. Das W3C verlangt eine schriftliche Richtlinie für **alle** Medien, die auch Aufbewahrungsdauer und Löschung umfasst. Dieser letzte Punkt knüpft an [Kriterium 5.8](../5-8_archivage-suppression/) des RGESN an (Archivierung und Löschung veralteter Inhalte).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt dieses Kriterium mit zwei Angaben als **„Erfüllt“**:

- „Mehrere Auflösungen vorhanden: Einige Bilder werden in der mobilen Ansicht entfernt, weil sie an Sichtbarkeit verlieren würden.“ Bei einem Bild, das auf einem kleinen Bildschirm nicht lesbar wäre, ist die beste mobile Auflösung manchmal gar kein Bild.
- „Regeln zur Einstellung der Qualität beim Speichern der Bilder: N/A bei Eingaben der Nutzenden, ja bei statischen Bildern.“ Die Erklärung unterscheidet zwischen den Bildern des Dienstes, deren Qualität gesteuert wird, und den von Nutzenden gesendeten Bildern, die nicht nachbearbeitet werden. Sie gibt allerdings an, dass es Regeln gibt, ohne deren Werte zu nennen. Die Tabelle dieser Regeln zu veröffentlichen (Format, Qualität, maximale Größe), wie im Tab [„Umsetzung“](#complement-mise-en-oeuvre), würde die Erklärung überprüfbar machen.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt es als **„Nicht anwendbar“**, mit der Begründung und dem Vorbehalt aus [Kriterium 5.1](../5-1_format-images/#plus-loin-retours-dexperience): Die Nichtanwendbarkeit ist nur vorgesehen, wenn der Dienst keine Rasterbilder verwendet.

Auf der Website von [Niji](https://www.niji.fr/en/), die auch die Kriterien [4.15](../../ux-ui/4-15_controle-usages/) und [5.1](../5-1_format-images/) nennen, wird jedes Foto der Startseite in zwei Breiten (375 und 768 Pixel) in jedem der drei Formate (AVIF, WebP, JPEG) angeboten, mit einem Attribut `sizes`, das den Browser wählen lässt (festgestellt am 20. Oktober 2026).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung

- [Kriterium 5.1](../5-1_format-images/) (passendes Dateiformat): 5.1 wählt das **Format**, 5.2 stellt **Größe** und **Qualität** ein. Beides wirkt zusammen: Ein gutes Format mit falschen Abmessungen bleibt schwer, eine gute Komprimierung in einem alten Format ebenso;
- [Kriterium 2.5](../../specifications/2-5_terminaux-affichage/) (Anzeigegeräte): Mehrere Auflösungen setzen es für Bilder um;
- [Kriterium 6.4](../../frontend/6-4_dimensions-images/) (Bildabmessungen): Es erläutert `srcset` und `sizes`, die Dichte der Bildschirme und das Verkleinern der von Beitragenden gesendeten Bilder;
- [Kriterium 4.15](../../ux-ui/4-15_controle-usages/) (Kontrolle der Nutzung): Eine stärkere Komprimierung kann Teil eines sparsamen Modus sein;
- [Kriterium 6.3](../../frontend/6-3_compression-ressources/) (Komprimierung der übertragenen Ressourcen): Seine [„Umsetzung“](../../frontend/6-3_compression-ressources/#rgesn-mise-en-oeuvre) verlangt, es nicht mit 5.2 zu verwechseln. Es betrifft die Komprimierung von Textdateien während der Übertragung (gzip, Brotli): Ein JPEG- oder WebP-Bild gewinnt dabei nichts, ein SVG-Bild als Textdatei fällt darunter.

{{% /tab %}}
{{< /tabs >}}
