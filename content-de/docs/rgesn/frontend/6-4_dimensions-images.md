---
weight: 400
title: "6.4 - An die Anzeige angepasste Bildabmessungen"
description: "Kriterium 6.4 des RGESN: Bilder einordnen (Vektorbilder, feste Größe, flexible Größe), srcset und sizes unter Berücksichtigung der Bildschirmdichte einstellen, Bilder von Beitragenden beim Hochladen verkleinern und das Ergebnis in mehreren Anzeigekontexten kontrollieren."
icon: "photo_size_select_large"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Zeigt der digitale Dienst überwiegend Bilder an, deren ursprüngliche Abmessungen denen des Anzeigekontexts entsprechen?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Frontend |
| **Kriterium** | 6.4 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Grafiken und/oder Medien enthält |
| **Betroffene Rollen** | Entwicklung, UX/UI-Design |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die heruntergeladenen Daten verringern oder begrenzen, indem Bilder mit zu hoher Auflösung serverseitig verkleinert werden. Es geht auch darum, den Energieverbrauch des Endgeräts zu minimieren.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die von einem digitalen Dienst angebotenen Rasterbilder (oder Bitmap-Bilder) werden entweder in ihrer Originalgröße angezeigt oder in mehreren Auflösungen angeboten, damit kein Bild geladen wird, dessen Auflösung deutlich über der des vom Client verwendeten Anzeigekontexts liegt.

Beim Hinzufügen von Rasterbildern zum digitalen Dienst werden die Anzeigeabmessungen verlangt, oder die Bilder werden serverseitig verkleinert, wenn Beitragende die Datei hinzufügen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen, müssen die Bilder des digitalen Dienstes in eine der drei folgenden Kategorien fallen:

- Vektorbilder;
- Rasterbilder, die in ihrer Originalgröße angezeigt werden (keine Größenänderung);
- Bei flexiblen Bildern (das Bild nimmt einen Prozentsatz der Breite des übergeordneten Elements ein) gibt es mehrere Bildvarianten mit verschiedenen Auflösungen, und je nach Anzeigekontext wird die beste auf dem Bildschirm angeboten.

Können Beitragende dem digitalen Dienst Bilder hinzufügen, müssen Bilder, die eine bestimmte Größe oder Auflösung überschreiten, serverseitig verkleinert werden.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Die Bilder in die drei Kategorien der Prüfmethode einordnen.**

| Kategorie des RGESN | Beispiele | Was vorzusehen ist |
|---|---|---|
| Vektorbild | Logo, Icon, Schema | Ein optimiertes SVG (siehe [Kriterium 5.1](../../contenus/5-1_format-images/)) |
| Rasterbild mit fester Größe | Avatar, Vorschaubild | Eine Datei in den Anzeigeabmessungen, dazu eine 2x-Version |
| Flexibles Bild | Foto in voller Breite, Illustration in einer Spalte | Mehrere Breiten, mit `srcset` und `sizes` |

**2. Bilder mit fester Größe: eine 1x- und eine 2x-Version.** Eine 3x-Version ist nicht nötig.

```html
<img src="avatar-48.webp" srcset="avatar-48.webp 1x, avatar-96.webp 2x"
     width="48" height="48" alt="…">
```

**3. Flexible Bilder: Breiten im Abstand von etwa dem 1,5-Fachen und ein `sizes`, das dem CSS entspricht.** Die Breiten einmal erzeugen, beim Build oder beim Speichern (siehe das Hugo-Beispiel von [Kriterium 5.2](../../contenus/5-2_compression-images/)):

```html
<img src="foto-600.webp"
     srcset="foto-400.webp 400w, foto-600.webp 600w, foto-900.webp 900w, foto-1350.webp 1350w"
     sizes="(min-width: 62em) 600px, (min-resolution: 3dppx) 67vw, 100vw"
     width="600" height="400" alt="…">
```

Die Bedingung `(min-resolution: 3dppx) 67vw` begrenzt Bildschirme mit Dichte 3 auf Dichte 2, denn 3 × 2/3 = 2. Getestet in Chromium 155: Ein Smartphone mit 390 Pixeln und Dichte 3 lädt die Version mit 900 Pixeln statt der mit 1350 herunter. `sizes="auto"` erlaubt diese Begrenzung nicht.

**4. CSS-Hintergrundbilder.** `srcset` gilt für sie nicht: eine Version pro Breakpoint vorsehen und [`image-set()`](https://developer.mozilla.org/de/docs/Web/CSS/Reference/Values/image/image-set) für die Dichten.

```css
.banner { background-image: url("karte-800.webp"); }
@media (min-width: 40em) {
  .banner { background-image: image-set("karte-1366.webp" 1x, "karte-2732.webp" 2x); }
}
```

**5. Die Bilder der Beitragenden beim Hochladen verkleinern** und dabei **das Original ersetzen**: Sonst bleibt es die größte Version im `srcset`, und die dichtesten Bildschirme erhalten es.

- **WordPress** verkleinert nur Bilder über 2560 Pixel ([Filter `big_image_size_threshold`](https://developer.wordpress.org/reference/hooks/big_image_size_threshold/)). Der Schwellenwert lässt sich im Theme senken: `add_filter( 'big_image_size_threshold', fn() => 1920 );`
- **Drupal** bietet in den Einstellungen jedes Bildfelds „{{< lang en >}}Maximum image dimensions{{< /lang >}}“ an, standardmäßig leer.
- **Ohne CMS** ImageMagick beim Speichern: `magick upload.jpg -auto-orient -resize '1920x1920>' -quality 82 image.jpg` (das Suffix `>` verkleinert nur größere Bilder).

**6. In drei Anzeigekontexten kontrollieren**, mit der Emulation der Entwicklerwerkzeuge: Computer mit Dichte 1 (1366 × 768), Computer mit Dichte 2 (1440 × 900) und Smartphone mit Dichte 3 (390 × 844). Die ganze Seite scrollen und dann dieses Skript in die Konsole einfügen. Es lädt jedes Bild neu, um die tatsächliche Breite der Datei zu lesen, und vergleicht sie mit seiner Nutzbreite:

```js
const dpr = window.devicePixelRatio;
const zeilen = await Promise.all([...document.images]
  .filter((img) => img.currentSrc && !/\.svg(\?|#|$)/i.test(img.currentSrc) && img.getClientRects().length > 0)
  .map(async (img) => {
    const datei = new Image();
    datei.src = img.currentSrc;
    await datei.decode().catch(() => {});
    const nutzbreite = Math.round(img.getBoundingClientRect().width * dpr);
    return {bild: img.currentSrc.split('/').pop(), datei: datei.naturalWidth, nutzbreite,
            faktor: Number((datei.naturalWidth / nutzbreite).toFixed(2))};
  }));
console.table(zeilen.sort((a, b) => b.faktor - a.faktor));
console.log(`${zeilen.filter((l) => l.faktor <= 1.5).length} / ${zeilen.length} Rasterbilder unter dem 1,5-Fachen ihrer Nutzbreite (Dichte ${dpr})`);
```

CSS-Hintergrundbilder, die weder dieses Skript noch der Indikator „{{< lang en >}}Improve image delivery{{< /lang >}}“ von [Lighthouse 13](https://developer.chrome.com/blog/moving-lighthouse-to-insights) kontrolliert, werden im Tab **Netzwerk** geprüft. [RespImageLint](https://ausi.github.io/respimagelint/) meldet zusätzlich `sizes`-Angaben, die nicht zum Layout passen.

**7. In der Ökodesign-Erklärung dokumentieren.** Zum Beispiel: „Logos und Piktogramme in SVG. Fotos in vier Breiten mit `srcset` und `sizes`, Dichte auf 2 begrenzt. Bilder der Beitragenden beim Speichern auf 1920 Pixel verkleinert. Kontrolle bei jedem Release in drei Anzeigekontexten: kein Rasterbild über dem 1,5-Fachen seiner Nutzbreite.“

{{% /tab %}}

{{% tab tabName="Pixeldichte und srcset" id="Densité d'écran et srcset" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**Der Anzeigekontext wird in physischen Pixeln gezählt.** Ein Bildschirm mit Dichte 2 zeigt 2 × 2 physische Pixel pro CSS-Pixel an (`window.devicePixelRatio`). Die Nutzbreite eines Bildes ist also seine Anzeigebreite multipliziert mit der Dichte:

| Endgerät | Bildschirmbreite | Dichte | Nutzbreite eines Bildes in voller Breite |
|---|---:|---:|---:|
| Gängiger Laptop | 1366 px | 1 | 1366 px |
| Computer mit hochauflösendem Bildschirm | 1440 px | 2 | 2880 px |
| Neueres Smartphone | 390 px | 3 | 1170 px |

**Ohne `sizes` nimmt der Browser ein Bild in voller Breite an.** Er wählt im `srcset` noch vor dem Layout, anhand des Attributs `sizes`, dessen Standardwert `100vw` ist. Getestet in Chromium 155 mit einem Bild, das auf einem Computer mit 1366 Pixeln in 300 Pixeln angezeigt wird: Mit `sizes="100vw"` lädt er die Version mit **1600 Pixeln** herunter, mehr als fünfmal zu breit. Mit `sizes="auto"` nimmt er die mit 400 Pixeln.

**`sizes="auto"` liest die tatsächliche Breite**, aber nur mit `loading="lazy"`, wenn das Bild nach dem Layout geladen wird. Für Browser, die es nicht unterstützen ([MDN](https://developer.mozilla.org/de/docs/Web/HTML/Reference/Elements/img#sizes)), bleibt eine Liste nach `auto` stehen: `sizes="auto, (min-width: 62em) 600px, 100vw"`. WordPress fügt es seit [Version 6.7](https://make.wordpress.org/core/2024/10/18/auto-sizes-for-lazy-loaded-images-in-wordpress-6-7/) selbst hinzu.

**Dichte 3, ein Mehraufwand, den das Auge nicht sieht.** 2019 hat Twitter seine Bilder auf Dichte 2 begrenzt: Laut dem [Entwicklungsblog](https://blog.x.com/engineering/en_us/topics/infrastructure/2019/capping-image-fidelity-on-ultra-high-resolution-devices) wurden sie danach „{{< lang en >}}roughly 33% faster while using 1/3rd less data, and with no visible quality change{{< /lang >}}“ geladen. Am 21. Oktober 2026 auf einem Smartphone mit 390 × 844 Pixeln gemessen, ergibt die Startseite des Kunstmuseums Nantes:

| Dichte des Bildschirms | Gewicht der 11 Fotos | Gewicht der Seite |
|---|---:|---:|
| 3 | 1460 KB | 1928 KB |
| 2 | 899 KB | 1368 KB |

Das RGESN verbietet nicht, unter der Auflösung des Bildschirms zu bleiben: Die Begrenzung auf Dichte 2 ist eine sparsame Entscheidung, die auf echten Bildschirmen zu bestätigen ist (siehe den Tab [„Umsetzung“](#complement-mise-en-oeuvre)).

{{% /tab %}}

{{% tab tabName="Die Kosten für das Endgerät" id="Le coût pour le terminal" %}}

Betroffene Rollen: Entwicklung

Das RGESN zielt „auch“ auf den Energieverbrauch des Endgeräts. Bevor der Browser ein Bild anzeigt, muss er es Pixel für Pixel **dekodieren** und dann verkleinern. Getestet am 21. Oktober 2026 in Chromium 155 (`createImageBitmap`, Median aus 40 Decodierungen, Prozessor AMD Ryzen 7 7735HS):

| Bild (WebP) | Originaldatei | Decodierung | In Anzeigegröße | Decodierung |
|---|---:|---:|---:|---:|
| Banner der RGESN-Website | 1920 × 1080 px | 12,5 ms | 792 × 446 px | 3,5 ms |
| Kartenhintergrund von DiaLog | 2377 × 1137 px | 20,2 ms | 1366 × 653 px | 9,0 ms |

Diese Zeiten sind auf einem neueren Computer kurz, wiederholen sich aber auf jeder Seite, denn der Cache erspart den Download, nicht die Decodierung. Auf alten Endgeräten sind sie länger (siehe [Kriterium 2.2](../../specifications/2-2_anciens-terminaux/)).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Die [Empfehlung Nr. 9 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) des [GR491](https://gr491.isit-europe.org/en/) (INR) fragt: [„Werden alternative Bildformate über srcset bereitgestellt?“](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-the-selection-of-the-different-sizes-of-3611a0) Sie fügt einen Vorbehalt hinzu: „Diese Technik ist aus Sicht verantwortungsvoller Digitalisierung nicht immer die wirksamste“, daher ihr Test: „Wurden die Einsparungen durch die Verwendung von srcset gemessen?“

Der Vorbehalt ist begründet: `srcset` wählt das für den Bildschirm **schärfste** Bild, nicht das leichteste. Auf dem Smartphone sind die Fotos der Startseite des Kunstmuseums Nantes bei Dichte 3 1460 KB groß, gegenüber 899 KB bei Dichte 2 (siehe den Tab [„Pixeldichte und srcset“](#complement-densite-decran-et-srcset)).

Das Kriterium [„Werden Größenänderungen von Bildern vorab und statisch (serverseitig) vorgenommen?“](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-services-use-multiple-sizes-of-the-same-91e489), mit Priorität **High**, wird in [Kriterium 5.2](../../contenus/5-2_compression-images/) erläutert.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat kein mit „RGESN 6.4“ gekennzeichnetes Blatt. Am nächsten kommt [**RWEB 0048 – „Bilder browserseitig richtig dimensionieren“**](https://rweb.greenit.fr/en/fiches/RWEB_0048-avoid-resizing-images-in-the-browser), das auch [Kriterium 5.2](../../contenus/5-2_compression-images/) nennt, mit **4/5** bei den Umweltauswirkungen und **5/5** bei der Priorität bewertet: „Die Anzeigegröße eines Bildes im Browser muss so nah wie möglich an der der heruntergeladenen Bilddatei liegen“. Es bringt:

- **eine Messung**: „Vergleichen Sie die Zahl der Pixel des geladenen Bildes mit der Zahl der tatsächlich angezeigten Pixel“, wobei die Anzeigegröße vor allem durch das CSS bestimmt wird;
- **einen Schwellenwert**, den das RGESN nicht nennt: Die unnötig heruntergeladenen Kilobyte müssen **höchstens 5 % der Gesamtmenge** ausmachen. DiaLog und die RGESN-Website überschreiten ihn auf dem Computer;
- **ein zu korrigierendes Beispiel**: In `srcset="image_3ko.png 640w, image_41ko.png 1920w"` muss der Deskriptor `w` die tatsächliche Breite der Datei angeben, hier 70 und 350 Pixel. Und ohne Attribut `sizes` nimmt der Browser an, dass das Bild die ganze Bildschirmbreite einnimmt.

Für Vektorbilder [**RWEB 0038 – „Rasterbilder für die Oberfläche vermeiden“**](https://rweb.greenit.fr/en/fiches/RWEB_0038-avoid-using-raster-images-for-the-interface) (siehe [Kriterium 5.1](../../contenus/5-1_format-images/)): Ein Logo in SVG hat nie falsche Abmessungen.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 6.4 in seinem Abschnitt [**7.1 Bilder**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). Er verlangt vom Design, der Entwicklung jedes Bild „in mehreren Auflösungen“ zu liefern, „mindestens eine für Desktop und eine für Mobile“. Zwei Präzisierungen:

- **Die mobile Version hängt von der Dichte des Bildschirms ab.** Ein Smartphone mit 375 Pixeln Breite und Dichte 3 zeigt 1125 physische Pixel an: Eine mobile Version mit 375 Pixeln wäre dort unscharf;
- **Das Codebeispiel betreibt Art Direction.** `<picture>` mit `media`-Bedingungen erzwingt eine Version nach der Bildschirmbreite, ohne dessen Dichte zu berücksichtigen. Das ist die Technik für einen anderen **Bildausschnitt**; bei demselben Bild in mehreren Größen lassen `srcset` und `sizes` den Browser wählen.

Der Leitfaden verweist auch auf [„Die kleine Klinik der responsiven Bilder“](https://nicolas-hoizey.com/talks/2018/10/06/la-petite-clinique-des-images-responsives/) von Nicolas Hoizey, die gängige Fehler durchgeht.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Das Blatt [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangt: „{{< lang en >}}Resize, optimize, and compress media for different screen sizes, devices, and user needs.{{< /lang >}}“

Die Worte „{{< lang en >}}user needs{{< /lang >}}“ gehen weiter als das RGESN: Wer die Seite zum Lesen vergrößert, braucht schärfere Bilder. Die Auflösung der Bilder zu begrenzen (siehe den Tab [„Pixeldichte und srcset“](#complement-densite-decran-et-srcset)), ist also eine bewusst zu treffende Entscheidung.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Drei Startseiten wurden am 21. Oktober 2026 in Chromium 155 erfasst, vollständig gescrollt, in den drei Kontexten aus Schritt 6 der [„Umsetzung“](#complement-mise-en-oeuvre), CSS-Hintergrundbilder eingeschlossen. Das vermeidbare Gewicht wurde geschätzt, indem die mehr als 1,5-mal zu breiten Bilder in ihrer Nutzbreite neu kodiert wurden. SPOTE, an diesem Tag in Wartung, konnte nicht gemessen werden.

| Website | Angezeigte Rasterbilder | Mit `srcset` | Mehr als 1,5-mal zu breit (Dichte 1 / 2 / 3) | Vermeidbares Gewicht (Dichte 1) |
|---|---:|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | 12 | 0 | 6 / 1 / 0 | ~120 KB (11 %) |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/) (auf Französisch) | 9 bis 11 | alle | 1 / 0 / 0 | ~24 KB (1 %) |
| [Website des RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (auf Französisch) | 2 | 0 | 2 / 1 / 2 | ~77 KB (14 %) |

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt das Kriterium als **„Nicht erfüllt“**, wegen seines Kartenhintergrunds, der „mehrere Varianten vorsehen müsste, um sich an die Bildschirmgröße anzupassen“. Die Erfassung bestätigt das: Dieses Hintergrundbild ist 2377 Pixel breit bei 1366 angezeigten und 211 KB groß statt etwa 110.

**Das Kunstmuseum Nantes** führt das Kriterium in seiner [Ökodesign-Erklärung](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) als **„Erfüllt“**. Jedes Foto liegt tatsächlich in vier bis neun Breiten vor. Aber die größte Version jedes Fotos ist das von den Beitragenden **hochgeladene Original**: Das Bild am Seitenanfang liegt dort als JPEG in höchster Qualität vor, **4,7 MB** gegenüber 628 KB für die Version mit 1720 Pixeln. Auf einem Computer mit Dichte 2 wählt der Browser dieses Original, und die Seite wächst von 2,1 auf 6,2 MB. Es fehlt die von der Prüfmethode verlangte Verkleinerung beim Hochladen.

**Die Website des RGESN** zeigt nur zwei Rasterbilder an, beide zu groß: ein Banner mit 1920 Pixeln, angezeigt in 792 (109 KB, in der richtigen Größe etwa 41 KB), und ein Logo mit 681 Pixeln, angezeigt in 144 (11,5 KB, etwa 3 KB), das besser in SVG vorläge.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

- die Kriterien [4.6](../../ux-ui/4-6_contenu-porteur-information/) (informative Video-, Audio- und animierte Inhalte) und [4.7](../../ux-ui/4-7_choix-sobre-format/) (Wahl des sparsamsten Formats): Sie fragen zuallererst, ob das Bild nützlich ist;
- [Kriterium 6.1](../6-1_poids-requetes-ecran/) (maximales Gewicht und Anfragelimit pro Bildschirm): Bilder machen oft den größten Teil des Gewichts einer Seite aus, 6.4 ist daher ein wichtiger Hebel dieses Budgets, der bei mehreren Bildschirmdichten zu messen ist;
- [Kriterium 5.1](../../contenus/5-1_format-images/) (Format): Ein Vektorbild fällt automatisch in die erste Kategorie;
- [Kriterium 5.2](../../contenus/5-2_compression-images/) (Komprimierung): 6.4 regelt die Zahl der Pixel, 5.2 das Gewicht jedes Pixels;
- [Kriterium 2.5](../../specifications/2-5_terminaux-affichage/) (Anzeigegeräte): Es stellt responsive Bilder vor;
- [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (Information über erwartete Dateigrößen und -formate): die Beitragenden über die erwarteten Abmessungen informieren und das Bild vor dem Senden verkleinern;
- [Kriterium 6.5](../6-5_chargement-ressources/) (nur nützliche Ressourcen laden): das verzögerte Laden und die Bilder, die heruntergeladen, aber nicht angezeigt werden.

{{% /tab %}}
{{< /tabs >}}
