---
weight: 400
title: "5.4 - Effiziente und angepasste Videokomprimierung"
description: "Kriterium 5.4 des RGESN: Videos ab 720p mit einem effizienten Codec (AV1, VP9 oder HEVC) und H.264 als Ausweichlösung kodieren, mit begrenzter variabler Bitrate, ihre Hardware-Decodierung prüfen und die Audiokodierung anpassen."
icon: "video_settings"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Bietet der digitale Dienst Videos an, deren Komprimierungsverfahren effizient und an Inhalt und Betrachtungskontext angepasst ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Inhalte |
| **Kriterium** | 5.4 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Videos anbietet |
| **Betroffene Rollen** | Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Der größte Teil des Internetverkehrs entfällt auf das Ansehen von Videos (laut dem Sandvine-Bericht The Global Internet Phenomena Report macht Video 2023 fast 68 % des Internetverkehrs aus). Der Transport digitaler Daten stützt sich jedoch auf Infrastrukturen sowie auf die Nutzung von Geräten und Endgeräten, deren ökologischer Fußabdruck zu minimieren ist. Ein effizienter Video-Codec (derzeit: AV1, VP9 und HEVC) ermöglicht es, die verwendete Bandbreite deutlich zu verringern.

Außerdem beeinflusst die Art, wie das Endgerät den Video-Codec dekodiert, unmittelbar den Energieverbrauch des Geräts. Wird der Codec nicht hardwareseitig durch den Grafikprozessor (GPU) beschleunigt, ist die Videowiedergabe möglich, aber über den Mikroprozessor (CPU). In diesem Fall ist der Energieverbrauch des Endgeräts höher, was die Akkulaufzeit eines Endgeräts und möglicherweise seine Lebensdauer verringert.

Ziel ist es also, die Größe der von den Nutzenden heruntergeladenen Datenströme und die eingesetzten Ressourcen durch einen effizienten Codec und eine effiziente Kodierung zu optimieren.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die Videos werden mit mindestens einem leistungsfähigen Codec (derzeit: AV1, VP9 und HEVC) angeboten, wobei die Komprimierungseffizienz des Codecs und seine Hardwarebeschleunigung bei Auflösungen ab 720p berücksichtigt werden. H.264 kann ergänzend zum leistungsfähigen Codec angeboten werden.

Um bei einfach zu kodierenden Szenen Bandbreite zu sparen, ist eine Kodierung mit variabler Bitrate zu bevorzugen. Diese Kodierungsart kann in bestimmten Fällen mit einer Obergrenze für die maximale Bitrate verbunden werden, damit auch komplexere Inhalte mit einer langsamen Internetverbindung lesbar bleiben.

Außerdem sollte die Kodierungsqualität des Videos an den Bedarf der Nutzenden angepasst sein. Zum Beispiel die niedrigste Qualitätsstufe verwenden, bei der sich das Video im Nutzungskontext nicht sichtbar verschlechtert.

Die Kodierungsqualität der Audioströme sollte an den Bedarf der Nutzenden angepasst sein:

- Optimierung der Bitrate, des Komprimierungsverhältnisses und der Abtastrate innerhalb des Formats;
- Passende Wahl der Kanalzahl: Stereo für Musik oder Mono für Dialoge (siehe das eigene Kriterium 5.6 zu Audio).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn der Dienst folgende Bedingungen einhält:

- Die Videos sind mit variabler Bitrate kodiert, unabhängig vom verwendeten Video-Codec. Diese Kodierungsart kann in bestimmten Fällen mit einer Obergrenze für die maximale Bitrate verbunden werden, damit auch komplexere Inhalte mit einer langsamen Internetverbindung lesbar bleiben.
- Die im digitalen Dienst verfügbaren Videos haben eine Auflösung unter 720p oder werden mit einem effizienten Video-Codec angeboten, derzeit AV1, VP9 oder HEVC. Der Codec H.264 kann bei Inkompatibilität als Ersatz verwendet werden, sofern kompatiblen Endgeräten ein leistungsfähigerer Codec angeboten wird.
- Der oder die verwendeten Codecs werden von der Mehrheit der im Einsatz befindlichen Endgeräte hardwareseitig beschleunigt.
- In der Ökodesign-Erklärung des digitalen Dienstes sind für jede Videoauflösung der oder die verwendeten Video- und Audio-Codecs, die Art der Videokodierung (feste, variable, variable Bitrate mit Maximum/Vorhandensein von HDR) und die Art der Audiokodierung (Bitrate, Zahl der Kanäle) dokumentiert.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung

**1. Einmal kodieren, vor der Veröffentlichung.** Ausgehend vom 720p-Video aus [Kriterium 5.3](../5-3_definition-videos/), mit FFmpeg:

```bash
# Hauptversion: AV1 + Opus (WebM), begrenzte variable Bitrate
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" \
       -c:v libsvtav1 -preset 6 -crf 35 -maxrate 1500k -bufsize 3000k \
       -c:a libopus -b:a 24k -ac 1 video-720p.webm

# Ausweichversion: H.264 + AAC (MP4), dieselbe Logik
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" \
       -c:v libx264 -preset slow -crf 23 -maxrate 1500k -bufsize 3000k \
       -c:a aac -b:a 64k -ac 1 -movflags +faststart video-720p.mp4
```

- **`-crf`** legt eine Zielqualität statt einer Bitrate fest: Das ist die vom RGESN verlangte variable Bitrate. Je höher der Wert, desto leichter die Datei (35 ist der Standardwert von SVT-AV1, 23 der von x264).
- **`-maxrate` und `-bufsize`** begrenzen die Bitrate auf durchschnittlich 1,5 Mbit/s über 2 Sekunden. Diese Grenze richtet sich nach der langsamsten angestrebten Verbindung (siehe [Kriterium 2.3](../../specifications/2-3_connexion-bas-debit/)).
- **Audio**: `-ac 1` wandelt die Tonspur bei einem Sprachvideo in Mono um. Laut dem [Wiki von Xiph.Org](https://wiki.xiph.org/Opus_Recommended_Settings) genügen Opus 24 kbit/s in Mono für Sprache und 64 bis 96 kbit/s in Stereo für Musik.

**2. Die Qualität nach dem Ergebnis einstellen**, wie bei den Bildern in [Kriterium 5.2](../5-2_compression-images/): einen schwierigen Ausschnitt (schnelle Bewegungen, Text im Bild, Farbverläufe) in mehreren Qualitätsstufen kodieren.

```bash
for crf in 35 40 45; do
  ffmpeg -ss 00:01:00 -t 20 -i source.mp4 -vf "scale=-2:'min(720,ih)'" -an \
         -c:v libsvtav1 -preset 6 -crf $crf ausschnitt-crf$crf.webm
done
```

Die Ausschnitte **in ihrer tatsächlichen Anzeigegröße** ansehen und den höchsten Wert ohne sichtbaren Fehler übernehmen, einmal pro **Art von Video** (gefilmter Vortrag, Bildschirmaufnahme, Animation …).

**3. Beide Versionen im Element `<video>` anbieten.** Durch den Parameter `codecs` nimmt der Browser die erste Quelle, die er lesen kann, ohne die anderen herunterzuladen:

```html
<video controls preload="none" width="1280" height="720" poster="vortrag.webp">
  <source src="video-720p.webm" type='video/webm; codecs="av01.0.05M.08, opus"'>
  <source src="video-720p.mp4" type='video/mp4; codecs="avc1.64001F, mp4a.40.2"'>
</video>
```

AV1 steht nur dann an erster Stelle, wenn die Mehrheit der Endgeräte es hardwareseitig dekodiert; andernfalls tritt eine VP9-Version an seine Stelle. `preload="none"` vermeidet jeden Download vor dem Klick (siehe [Kriterium 4.1](../../ux-ui/4-1_lecture-automatique/)).

**4. Die Kodierung prüfen.** `ffprobe`, mit FFmpeg geliefert, zeigt die Codecs, die Auflösung und die Zahl der Kanäle, die in die Erklärung zu übernehmen sind:

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,channels,sample_rate \
        -of default=nw=1 video-720p.webm
```

Die Bitrate Sekunde für Sekunde zeigt, ob die Kodierung wirklich variabel ist und ob die Grenze eingehalten wird:

```bash
ffprobe -v error -select_streams v:0 -show_entries packet=pts_time,size -of csv=p=0 video-720p.webm \
  | awk -F, '{ s = int($1); b[s] += $2 * 8 } END { for (i in b) printf "%d s: %d kbit/s\n", i, b[i] / 1000 }' \
  | sort -n
```

Getestet an einer Sequenz von 10 Sekunden, 5 Sekunden Farbfläche und dann 5 Sekunden Rauschen, dem am schwersten zu komprimierenden Inhalt (720p, SVT-AV1 3.1.2):

| | Ohne Grenze | Mit Grenze von 1,5 Mbit/s |
|---|---:|---:|
| Bitrate bei der Farbfläche | einige kbit/s | einige kbit/s |
| Bitrate beim Rauschen, Sekunde für Sekunde | 13,8 bis 19,6 Mbit/s | 1,1 bis 2,8 Mbit/s |
| Dateigröße | 10,8 MB | 1,3 MB |

Die Grenze hält die komplexe Szene im Zaum, auf Kosten ihrer Qualität. Sie ist kein strikter Höchstwert: SVT-AV1 erlaubt eine Überschreitung um 50 % ([`mbr-overshoot-pct`](https://gitlab.com/AOMediaCodec/SVT-AV1/-/blob/master/Docs/Parameters.md)), und der VP9-Encoder `libvpx-vp9` hält sie noch weniger ein.

**5. Die Hardware-Decodierung** auf Endgeräten **prüfen**, die für den Bestand repräsentativ sind. In Chrome oder Edge das Panel **Media** der Entwicklerwerkzeuge öffnen (Menü „Weitere Tools“): Während der Wiedergabe steht **Hardware decoder** auf `true`, wenn das Video vom Grafikprozessor dekodiert wird. Bei **Decoder name** weisen `Dav1dVideoDecoder` (AV1) oder `VpxVideoDecoder` (VP9) auf eine Software-Decodierung hin.

**6. In der Erklärung dokumentieren**: die Codecs und die Art der Kodierung jeder Auflösung, wie es die Prüfmethode verlangt. Zum Beispiel:

| Auflösung | Video-Codec | Videokodierung | Audio-Codec | Audiokodierung |
|---|---|---|---|---|
| 720p | AV1 (WebM), Ausweichformat H.264 (MP4) | Variable Bitrate, begrenzt auf 1,5 Mbit/s, ohne HDR | Opus, Ausweichformat AAC | 24 kbit/s Mono (Ausweichformat: 64 kbit/s Mono) |

{{% /tab %}}

{{% tab tabName="Codecs und Hardware-Decodierung" id="Codecs et décodage matériel" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Das RGESN nennt drei effiziente Codecs (AV1, VP9 und HEVC) und akzeptiert H.264 als Ausweichlösung. Nach [Can I use](https://caniuse.com/) (abgerufen am 13. Dezember 2026), als Anteil der weltweit verwendeten Browser, und der [MDN-Dokumentation zu Video-Codecs](https://developer.mozilla.org/de/docs/Web/Media/Guides/Formats/Video_codecs):

| Codec | Unterstützung | Hardware-Decodierung | Rolle |
|---|---:|---|---|
| [AV1](https://caniuse.com/av1) | 81,04 % (+ 15,2 % teilweise) | Neuere Endgeräte. Safari spielt AV1 nur mit einem Hardware-Decoder ab: Mac M3 und neuer, iPhone 15 Pro, iPhone 16 und neuer (MDN) | Haupt-Codec, wenn die Mehrheit der Endgeräte ihn hardwareseitig dekodiert |
| VP9 ([WebM](https://caniuse.com/webm)) | 96,65 % (Container WebM) | „Ziemlich verbreitet“ (MDN) | Der am weitesten abspielbare effiziente Codec |
| [HEVC](https://caniuse.com/hevc) | 17,91 % (+ 76,89 % teilweise) | In Chrome, Edge und Firefox oft auf Endgeräte mit Hardware-Decoder beschränkt | Patentierter, lizenzpflichtiger Codec (MDN) |
| [H.264](https://caniuse.com/mpeg4) | 97,54 % | Sehr verbreitet (MDN) | Ab 720p nur als Ausweichlösung |

**Abspielbar heißt nicht hardwareseitig dekodiert.** Chrome und Firefox spielen AV1 dank eines Software-Decoders (dav1d) auf allen Endgeräten ab, also über den Prozessor, wenn das Endgerät keinen Hardware-Decoder hat. Die Bedingung „Mehrheit der im Einsatz befindlichen Endgeräte“ hängt von der Zielgruppe ab: AV1 kann sie bei einem internen Werkzeug erfüllen, das auf neueren Computern verwendet wird; für einen Dienst für die breite Öffentlichkeit, der auch auf alten Endgeräten aufgerufen wird (siehe [Kriterium 2.1](../../specifications/2-1_profils-materiels/)), ist VP9 die sicherste Wahl.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Das [GR491](https://gr491.isit-europe.org/en/) (INR) hat kein Kriterium zu Video-Codecs. Sein Ratschlag zu Audio, [„Sind die CODECS der Tondateien maximal komprimiert?“](https://gr491.isit-europe.org/en/crit.php?id=3-contents-lower-sound-quality-and-sampling-reduce-the-415cb5) ([Empfehlung Nr. 3 des Themenbereichs Inhalte](https://gr491.isit-europe.org/en/?famille=contents&num_reco=3)), benennt dennoch den Kompromiss im Kern von 5.4: Die Komprimierung verringert die ausgetauschten Daten, verlangt aber „mehr CPU-Ressourcen zum Dekodieren“.

Das RGESN löst ihn über die Hardwarebeschleunigung: Ein sehr effizienter Codec, der aber vom Prozessor dekodiert wird, verlagert die Auswirkung vom Netz auf das Endgerät.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat nur ein mit „RGESN 5.4“ gekennzeichnetes Blatt: [**RWEB 0108 – „Dokumente komprimieren“**](https://rweb.greenit.fr/fr/fiches/RWEB_0108-compresser-les-documents) (auf Französisch), das empfiehlt, herunterladbare Dateien einschließlich Videos zu komprimieren. Bei einem Video bringt dieser Hebel fast nichts: Eine ZIP-Komprimierung spart beim AV1-Video aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre) nur 2,2 %. Alles entscheidet sich bei der Kodierung.

Nützlicher ist [**RWEB 0098 – „Medien vor dem Import in ein CMS optimieren und erzeugen“**](https://rweb.greenit.fr/en/fiches/RWEB_0098-optimize-and-generate-media-before-importing-them-in-a-cms), mit **4/5** bei den Umweltauswirkungen und **5/5** bei der Priorität bewertet: Das Blatt empfiehlt, die Medien vor dem Import zu kodieren, zum Beispiel mit FFmpeg, statt mit CMS-Plugins, die „viel CPU, Arbeitsspeicher, Netz und Speicherplatz verbrauchen“.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 5.4 **ausdrücklich** in seinem Abschnitt [**7.2 Videos und Ton**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio). Sein Beispiel: HandBrake verkleinert „ein HD-Video von 1 Min. 35 in 720p“ um 38 %. Dieser Gewinn stammt vor allem vom Wechsel auf 720p, also von der **Auflösung**, die zu [Kriterium 5.3](../5-3_definition-videos/) gehört. 5.4 betrifft bei gleicher Auflösung einen anderen Hebel: den **Codec** und seine **Einstellung**. Beide wirken zusammen.

Der Leitfaden spricht von „Komprimierung ohne wahrnehmbaren Qualitätsverlust“. Alle im RGESN genannten Codecs komprimieren jedoch **verlustbehaftet**: Sie einzustellen heißt, einen Verlust zu wählen, den man nicht sieht.

{{% /tab %}}

{{% tab tabName="The Shift Project" %}}

Betroffene Rollen: Entwicklung

Der Leitfaden [**„Wie man in 5 Minuten das Gewicht eines Videos bei guter Qualität verringert“**](https://theshiftproject.org/app/uploads/2025/05/Guide-Reduire-le-poids-de-vos-videos-en-5-minutes_V6.pdf) von Gauthier Roussilhe und The Shift Project (2019) beschreibt eine Einstellung der freien Software [HandBrake](https://handbrake.fr/):

| Einstellung des Leitfadens | Wert | Im Hinblick auf Kriterium 5.4 |
|---|---|---|
| Video-Encoder | „H264 (x264)“ | Ab 720p wird H.264 nur noch als Ausweichlösung zu einem effizienteren Codec akzeptiert |
| Qualität | „{{< lang en >}}Constant Quality{{< /lang >}}“, Wert 22 (19 bis 23 bei 720p, 20 bis 24 bei 1080p) | Variable Bitrate: konform |
| Abmessungen | 1280 × 720 | Auflösung, die zu [Kriterium 5.3](../5-3_definition-videos/) gehört |
| Audio | Stereo, ursprüngliche Bitrate beibehalten | Anzupassen: Das RGESN verlangt Mono für Dialoge |

Die Methode bleibt mit einem anderen Encoder gültig: HandBrake bietet seit [Version 1.6.0](https://github.com/HandBrake/HandBrake/blob/master/NEWS.markdown) AV1 (SVT-AV1) an, aber der Wert 22 gilt nur für x264. Der Leitfaden schließt mit einer Feststellung, die über die Komprimierung hinausgeht: Das Gewicht seiner Videos zu verringern, „hat mich dazu gebracht, den Nutzen ihres Vorhandenseins infrage zu stellen. Ich habe beschlossen, drei davon zu löschen“.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Das Blatt [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) knüpft an 5.4 an:

- „{{< lang en >}}Use widely supported, efficient formats that enable native presentation or playback where possible.{{< /lang >}}“
- „{{< lang en >}}Use hardware-accelerated playback when available and compatible with security requirements.{{< /lang >}}“

Ein Player, der das Video selbst in JavaScript oder WebAssembly dekodiert, verzichtet auf den Hardware-Decoder des Endgeräts.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt die Kriterien [5.3](../5-3_definition-videos/), 5.4 und [5.5](../5-5_ecoute-seule/) als **„Nicht anwendbar“**: „Kein Video“. Diesen Fall sieht das RGESN für 5.4 vor, nicht für [5.3](../5-3_definition-videos/#plus-loin-retours-dexperience).

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es, wie die Kriterien [5.3](../5-3_definition-videos/#plus-loin-retours-dexperience) und [5.6](../5-6_compression-audio/), als **„Erfüllt“** und verlässt sich auf die Plattformen: „Die Optimierung der Videos wird direkt von Youtube übernommen.“ Die Prüfmethode verlangt jedoch, die Codecs, die Art der Kodierung und die Audio-Bitrate jeder Auflösung zu dokumentieren: Die Erklärung nennt nichts davon.

Netflix gibt in einem [Beitrag seines Technikblogs](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80) vom Dezember 2025, den der [Streaming Media Blog](https://www.streamingmediablog.com/2025/12/netflix-av1.html) aufgreift, an, dass AV1 etwa **30 %** der Wiedergaben ausmacht, hinter H.264. Die AV1-Sitzungen verbrauchen **ein Drittel weniger Bandbreite**, mit **45 %** weniger Unterbrechungen zum Nachladen. **88 %** der zwischen 2021 und 2025 zertifizierten Fernseher und Set-Top-Boxen unterstützen AV1. Netflix behält H.264 für die übrigen Endgeräte bei: Das ist das Schema von 5.4, ein effizienter Codec mit einer Ausweichlösung.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung

- [Kriterium 5.3](../5-3_definition-videos/) (Videoauflösung): 5.3 betrifft die **Auflösung**, 5.4 den **Codec**. Unter 720p akzeptiert die Prüfmethode von 5.4 H.264 allein, sofern mit variabler Bitrate kodiert wird;
- [Kriterium 5.6](../5-6_compression-audio/) (Audio-Komprimierung): die Wahl zwischen Mono und Stereo;
- [Kriterium 5.5](../5-5_ecoute-seule/) (nur anhören): Die Tonspur ist dann alles, was übertragen wird;
- [Kriterium 2.10](../../specifications/2-10_services-tiers/) (Drittanbieterdienste): Ein eingebettetes YouTube-Video muss ebenfalls 5.4 erfüllen. Ein Rechtsklick auf den Player, dann „Statistiken für Interessierte“, zeigt die empfangenen Codecs;
- [Kriterium 2.3](../../specifications/2-3_connexion-bas-debit/) (langsame Verbindung): die Referenzbandbreite für die Wahl der Grenze.

{{% /tab %}}
{{< /tabs >}}
