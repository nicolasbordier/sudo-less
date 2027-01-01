---
weight: 600
title: "5.6 - Angepasste Komprimierung von Audioinhalten"
description: "Kriterium 5.6 des RGESN: Audioinhalte mit einem effizienten Codec (Opus, AAC) kodieren, Sprache in Mono, unter 1 MB pro Minute bleiben und die verwendeten Codecs und Bitraten dokumentieren."
icon: "audiotrack"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Bietet der digitale Dienst Audioinhalte an, deren Komprimierungsverfahren an Inhalt und Hörkontext angepasst ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Inhalte |
| **Kriterium** | 5.6 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Audioinhalte anbietet |
| **Betroffene Rollen** | Entwicklung, IT-Leitung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.6/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Größe der von den Nutzenden heruntergeladenen Audioinhalte und damit die nötigen IT-Ressourcen verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Um die Größe der Audioinhalte zu verringern, folgende Maßnahmen in Betracht ziehen:

- Effiziente Audio-Codecs verwenden (derzeit: Opus, AAC, HE-AAC, HE-AAC v2, HD-AAC, Dolby E-AC-3 oder Dolby AC-4) und die umfangreichsten Formate vermeiden. Alle Webbrowser unterstützen einen reinen Audiostrom (ohne begleitendes Video) mit dem Codec Opus in einem WebM-Container und mit dem Codec AAC in einem MP4-Container.
- Bitrate, Komprimierungsverhältnis und Abtastrate innerhalb des Formats optimieren.
- Eine passende Wahl treffen: Stereo für Musik oder Mono für Dialoge.
- Ein Verhältnis von Gewicht in Megabyte zu Dauer in Minuten über 1 vermeiden.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn der Dienst folgende Bedingungen einhält:

- Die im digitalen Dienst verfügbaren Audioinhalte werden mit einem effizienten Audio-Codec angeboten, derzeit Opus, AAC oder Dolby AC-4 (ein nicht effizienter Codec kann als Fallback angeboten werden, sofern kompatiblen Endgeräten ein leistungsfähigerer Codec angeboten wird).
- Der oder die verwendeten Audio-Codecs und die Art der Audiokodierung (Bitrate, Zahl der Kanäle) sind in der Ökodesign-Erklärung des digitalen Dienstes dokumentiert.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung

**1. Einmal kodieren, vor der Veröffentlichung** (Blatt [RWEB 0104](#sources-rweb-greenit)), ausgehend von der unkomprimierten Originaldatei. Je nach Inhalt:

```bash
# Sprache (Podcast, Vortrag, Interview): Opus Mono, 24 kbit/s
ffmpeg -i interview.wav -c:a libopus -b:a 24k -ac 1 interview.webm

# Ausweichformat und RSS-Feed: AAC Mono, 48 kbit/s bei 24 kHz
ffmpeg -i interview.wav -c:a aac -b:a 48k -ac 1 -ar 24000 -movflags +faststart interview.m4a

# Musik: Opus Stereo, 96 kbit/s
ffmpeg -i konzert.wav -c:a libopus -b:a 96k konzert.webm
```

- **Bitrate**: 24 kbit/s in Mono für ein Hörbuch oder einen Podcast und 64 bis 96 kbit/s in Stereo für Musik sind die Werte des [Wikis von Xiph.Org](https://wiki.xiph.org/Opus_Recommended_Settings), das dazu einlädt, sie nach Gehör anzupassen.
- **Kanäle**: `-ac 1` wandelt in Mono um, wie es das RGESN für Dialoge verlangt. Ein in Stereo aufgenommenes Interview enthält in der Regel keine nützliche räumliche Information.
- **Abtastrate**: Bei Opus ist nichts einzustellen. Der Encoder wählt den wiedergegebenen Frequenzbereich selbst nach der Bitrate und gibt laut demselben Wiki bei Stimme schon ab 16 kbit/s in Mono den gesamten hörbaren Bereich wieder. Bei AAC bleiben 48 kbit/s bei 24 kHz im Bereich, den Apple Podcasts für Mono angibt (siehe den Tab [„Formate und Kompatibilität“](#complement-formats-et-compatibilite)).
- **Qualität**: das Ergebnis mit Kopfhörern an einer anspruchsvollen Stelle anhören (hohe Stimme, Titelmusik, Lachen). Treten Fehler auf, eine Stufe höher gehen, wie bei den Bildern in [Kriterium 5.2](../5-2_compression-images/).

**2. Beide Formate im Element `<audio>` anbieten.** Der Browser nimmt das erste, das er lesen kann, und lädt nur dieses herunter:

```html
<audio controls preload="none">
  <source src="interview.webm" type='audio/webm; codecs="opus"'>
  <source src="interview.m4a" type='audio/mp4; codecs="mp4a.40.2"'>
</audio>
<p><a href="interview.m4a" download>Interview herunterladen (AAC, 22 MB)</a></p>
```

`preload="none"` vermeidet jeden Download vor der Wiedergabe (Blatt [RWEB 0106](https://rweb.greenit.fr/fr/fiches/RWEB_0106-eviter-la-lecture-et-le-chargement-automatique-des-videos-et-des-sons), auf Französisch, [Kriterium 4.1](../../ux-ui/4-1_lecture-automatique/)). Der Download-Link gibt die Größe der Datei an, wie es [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/) über 10 MB verlangt.

**3. Den Schwellenwert von 1 MB pro Minute** bei allen veröffentlichten Audiodateien mit `ffprobe` (mit FFmpeg geliefert) **kontrollieren**:

```bash
for f in *.webm *.m4a *.mp3; do
  [ -e "$f" ] || continue
  ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f" \
    | awk -F, -v f="$f" '{ r = $2 / 1e6 / ($1 / 60); printf "%s: %.2f MB/min%s\n", f, r, (r > 1 ? "  <- über 1 MB/min" : "") }'
done
```

Am 20. Oktober 2026 an einer Testquelle von 60 Sekunden (Rauschen und Sinuston) getestet, zeigt der Befehl 0,17 MB/min für Opus Mono mit 24 kbit/s, 0,37 MB/min für AAC Mono mit 48 kbit/s und 1,44 MB/min, über dem Schwellenwert, für ein MP3 mit 192 kbit/s.

**4. In der Erklärung dokumentieren**: Codec, Bitrate und Kanäle jeder Art von Inhalt, wie es die Prüfmethode verlangt. Zum Beispiel:

| Art des Inhalts | Codec | Ausweichformat | Bitrate | Kanäle |
|---|---|---|---:|---|
| Podcasts und Interviews | Opus (WebM) | AAC (MP4), auch im RSS-Feed verwendet | 24 kbit/s (Ausweichformat: 48 kbit/s) | Mono |
| Musik | Opus (WebM) | AAC (MP4) | 96 kbit/s (Ausweichformat: 128 kbit/s) | Stereo |

{{% /tab %}}

{{% tab tabName="Der Schwellenwert von 1 MB pro Minute" id="Le seuil de 1 Mo par minute" %}}

Betroffene Rollen: Entwicklung

Der Schwellenwert der [„Umsetzung“](#rgesn-mise-en-oeuvre) lässt sich in eine Bitrate umrechnen: 1 MB pro Minute (1 000 000 Byte) entspricht etwa **133 kbit/s**. Das Gewicht einer Audiodatei hängt fast nur von ihrer Bitrate und ihrer Dauer ab. Für eine Minute, bei nomineller Bitrate:

| Kodierung | Bitrate | Gewicht pro Minute | Eine Stunde |
|---|---:|---:|---:|
| WAV, CD-Qualität (unkomprimiert) | 1411 kbit/s | 10,6 MB | 635 MB |
| MP3 oder AAC Stereo | 192 kbit/s | 1,44 MB | 86 MB |
| AAC Stereo | 160 kbit/s | 1,20 MB | 72 MB |
| MP3 oder AAC Stereo | 128 kbit/s | 0,96 MB | 58 MB |
| Opus Stereo (Musik) | 96 kbit/s | 0,72 MB | 43 MB |
| AAC Mono (Sprache) | 48 kbit/s | 0,36 MB | 22 MB |
| Opus Mono (Sprache) | 24 kbit/s | 0,18 MB | 11 MB |

Drei Erkenntnisse:

- **Der Schwellenwert ist großzügig.** Ein MP3 mit 128 kbit/s, eine gängige Einstellung, bleibt knapp darunter. Der Schwellenwert schließt unkomprimierte oder mit hoher Bitrate kodierte Dateien aus, nicht die mittleren Einstellungen.
- **Bei Sprache lässt sich deutlich weniger anstreben.** Ein einstündiges Interview ist als Stereo-MP3 mit 128 kbit/s 58 MB groß und als Opus Mono mit 24 kbit/s 11 MB, also ein Fünftel.
- **Der Schwellenwert ist keine Bedingung der Prüfmethode.** Das RGESN führt ihn in der [„Umsetzung“](#rgesn-mise-en-oeuvre) auf: Nur Codec und Dokumentation entscheiden über die Erfüllung. Er bleibt ein guter Kontrollindikator, wie im Blatt [RWEB 0105](#sources-rweb-greenit).

Der [Leitfaden des Shift Project](../5-4_compression-videos/#sources-the-shift-project) hält den Gewinn bei der Tonspur eines Videos unter 160 kbit/s für „minimal“ und rät, die ursprüngliche Bitrate beizubehalten. Bei reinem Audio überschreitet eine solche Einstellung den Schwellenwert: 1,2 MB pro Minute bei 160 kbit/s.

{{% /tab %}}

{{% tab tabName="Formate und Kompatibilität" id="Formats et compatibilité" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Nach [Can I use](https://caniuse.com/) (abgerufen am 13. Dezember 2026), als Anteil der weltweit verwendeten Browser:

| Codec | Unterstützung | Anmerkung | Im Sinne des RGESN |
|---|---:|---|---|
| [Opus](https://caniuse.com/opus) | 93,29 % (+ 4,07 % teilweise) | Safari unter macOS: erst ab macOS 15.4 | Effizient |
| [AAC](https://caniuse.com/aac) | 95,11 % (+ 2,43 % teilweise) | Firefox: nur in einem MP4-Container, wenn das System den Decoder bereitstellt | Effizient |
| [MP3](https://caniuse.com/mp3) | 97,54 % | Überall abspielbar | Nur als Ausweichformat |

Die Aussage des RGESN („Alle Webbrowser unterstützen“ Opus in WebM und AAC in MP4) stimmt also bis auf einige Ausnahmen, die sich gegenseitig ausgleichen: **Beide** anzubieten, deckt nahezu alle Browser ab.

Zwei weitere Gesichtspunkte spielen bei der Wahl eine Rolle:

- **Die Lizenzen.** Laut [MDN](https://developer.mozilla.org/de/docs/Web/Media/Guides/Formats/Audio_codecs) ist AAC ein patentbelastetes Format („{{< lang en >}}patent-encumbered{{< /lang >}}“), während die Patente auf MP3 abgelaufen sind. Opus ist frei.
- **Podcasts.** Ein RSS-Feed bietet in der Praxis nur eine Datei pro Folge an (ein einziges `enclosure`-Tag), ohne mögliche Ausweichlösung. Apple Podcasts akzeptiert laut seinen [Audioanforderungen](https://podcasters.apple.com/support/893-audio-requirements) in RSS-Feeds nur „{{< lang en >}}MP3 or AAC formats{{< /lang >}}“ und empfiehlt AAC „strongly“. Für Mono gibt Apple 40 bis 80 kbit/s bei 22,05 oder 24 kHz an, ohne zwischen Sprache und Musik zu unterscheiden. Ein per RSS verbreiteter Podcast liegt also in **AAC** vor, auf Wunsch mit Opus als Hauptversion auf der Website.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Das [GR491](https://gr491.isit-europe.org/en/) (INR) widmet dem Ton zwei Ratschläge. Der erste, [„Ist die Auflösung des Tons angepasst?“](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-the-sounds-broadcast-by-the-service-are-c9e848), in der [Empfehlung Nr. 9 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9), schlägt einen einfachen Test vor: „Ist die erwartete Tonqualität festgelegt?“ Er zählt die Hebel auf: „ihre Dauer, die Zahl der Wiederholungen, die Tonqualität und schließlich die verwendete Art der Kodierung (Codec)“.

Der zweite, [„Sind die CODECS der Tondateien maximal komprimiert?“](https://gr491.isit-europe.org/en/crit.php?id=3-contents-lower-sound-quality-and-sampling-reduce-the-415cb5), den auch [Kriterium 5.4](../5-4_compression-videos/) nennt, verlangt zu prüfen, dass die verringerte Qualität „verständlich“ bleibt.

Beide Ratschläge warnen vor den Kosten der Decodierung: Bestimmte stark komprimierte Codecs würden „viele Verarbeitungsressourcen“ verlangen, „was den Gesamtnutzen stark abschwächt“. Bei Video ist das ein echtes Thema (siehe [Kriterium 5.4](../5-4_compression-videos/#complement-codecs-et-decodage-materiel)). Bei Audio fällt es kaum ins Gewicht: Laut [MDN](https://developer.mozilla.org/de/docs/Web/API/MediaCapabilities/decodingInfo) betrachtet die Media Capabilities API der Browser alle unterstützten Audio-Codecs als energiesparend („{{< lang en >}}All supported audio codecs report `powerEfficient` as true{{< /lang >}}“).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat zwei mit „RGESN 5.6“ gekennzeichnete Blätter. Das direkteste ist [**RWEB 0105 – „Ton an den Hörkontext anpassen“**](https://rweb.greenit.fr/en/fiches/RWEB_0105-adapt-sounds-to-the-listening-context). Von ihm stammt der Schwellenwert des RGESN: Sein Validierungsprinzip zählt die „Audiospuren, deren Verhältnis von Gewicht in Megabyte zu Dauer in Minuten über 1 liegt“, mit dem Ziel **null**.

Das Blatt und das RGESN weichen bei den Codecs voneinander ab. Das Blatt empfiehlt MP3, das das RGESN nur als Ausweichformat akzeptiert. Sein Validierungsprinzip wertet „proprietäre (nicht freie) Audio-Codecs“ als Mangel, darunter AAC, das das RGESN für effizient hält. **Opus** mit einem Ausweichformat in **MP3** mit höchstens 128 kbit/s erfüllt beide, außer bei RSS-Feeds für Podcasts, wo AAC nötig bleibt (siehe den Tab [„Formate und Kompatibilität“](#complement-formats-et-compatibilite)).

Das Blatt [**RWEB 0104 – „Ton außerhalb des CMS kodieren“**](https://rweb.greenit.fr/en/fiches/RWEB_0104-encode-sounds-outside-the-cms), mit **4/5** bei den Umweltauswirkungen und **5/5** bei der Priorität bewertet, ergänzt ein organisatorisches Prinzip: Ton vor der Veröffentlichung umwandeln und optimieren, denn „ein Webserver ist nicht für die (Neu-)Kodierung von Audiodateien optimiert“.

Das zweite mit 5.6 gekennzeichnete Blatt, [**RWEB 0108 – „Dokumente komprimieren“**](https://rweb.greenit.fr/fr/fiches/RWEB_0108-compresser-les-documents) (auf Französisch), betrifft Dateien zum Herunterladen (siehe [Kriterium 5.4](../5-4_compression-videos/#sources-rweb-greenit)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 5.6 **ausdrücklich** in seinem Abschnitt [**7.2 Videos und Ton**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio), den auch die Kriterien [5.3](../5-3_definition-videos/) bis [5.5](../5-5_ecoute-seule/) nennen: „Audioinhalte anzubieten, deren Komprimierungsverfahren effizient und an Inhalt und Hörkontext angepasst ist, erfüllt Kriterium 5.6“.

Der Leitfaden rät: „Viele Tonspuren können mit Software wie Adobe Audition, dem kostenlosen Encoder Lame oder auch kostenlosen Websites in mp3 komprimiert werden, ohne merklichen Verlust für die Endnutzenden“. Im Sinne des RGESN ist MP3 nur ein Ausweichformat: Opus oder AAC ergeben bei gleicher Qualität eine leichtere Datei.

Er fügt hinzu, dass es „in der Musik- oder Filmbranche vorzuziehen ist, die Dateien nicht zu komprimieren“. Der Rat gilt für Produktion und Archivierung, wo eine Datei weiterbearbeitet wird: MDN empfiehlt dann, verlustbehaftete Komprimierung zu vermeiden, deren Verluste mit jeder erneuten Kodierung zunehmen. Für die **Verbreitung**, auch von Musik, verlangt das RGESN dagegen einen effizienten Codec, in Stereo und mit angepasster Bitrate.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken 5.6 in zwei Blättern ab. [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), das auch [Kriterium 5.4](../5-4_compression-videos/#sources-w3c-web-sustainability-guidelines) nennt, verlangt Formate, die „{{< lang en >}}widely supported, efficient{{< /lang >}}“ sind. [**„{{< lang en >}}Reduce data transfer with compression{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) ergänzt in seinem Erfolgskriterium **{{< lang en >}}Media compression{{< /lang >}}**: „{{< lang en >}}Compress media files such as images, video, and audio before uploading anywhere to reduce storage and transfer requirements.{{< /lang >}}“ Das ist Schritt 1 im Tab [„Umsetzung“](#complement-mise-en-oeuvre): vor der Veröffentlichung kodieren.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt Kriterium 5.6 als **„Nicht anwendbar“**: „Kein Audio“.

Auch [Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als **„Nicht anwendbar“** (Bewertung vom 28. Mai 2024), ohne Begründung. Ihre Erklärung gibt jedoch bei [Kriterium 5.5](../5-5_ecoute-seule/#plus-loin-retours-dexperience) an, dass ihre Interviews „als Podcast“ vorliegen: Bietet der Dienst diese Folgen an, gilt das Kriterium.

Drei öffentliche Audiodateien aus zwei Diensten, am 20. Oktober 2026 mit `ffprobe` untersucht:

| Datei | Codec | Kanäle | Bitrate | Gewicht pro Minute |
|---|---|---|---:|---:|
| Kolumne aus dem Podcast [„{{< lang fr >}}Signé Anne Rosencher{{< /lang >}}“](https://radiofrance-podcast.net/podcast09/podcast_34fde451-ca3d-463e-b8b3-fe132776cd78.xml) von France Inter (3 Min. 01, Folge vom 3. Juli 2026) | AAC | Stereo | 192 kbit/s | 1,46 MB |
| Audioversion eines Gesprächs von 56 Min. auf [Framatube](https://framatube.org/) (PeerTube), Datei für Podcasts | AAC | Stereo | 109 kbit/s | 0,83 MB |
| Dasselbe Gespräch, Audioversion des HLS-Players | AAC | Stereo | 129 kbit/s | 0,98 MB |

Alle diese Dateien verwenden einen im Sinne des RGESN effizienten Codec: Die Codec-Bedingung der Prüfmethode ist erfüllt. Es handelt sich aber um Sprache, die in Stereo mit einer für Musik gedachten Bitrate kodiert ist:

- **Radio France** überschreitet den Schwellenwert von 1 MB pro Minute. Der RSS-Feed gibt für diese Folge jedoch 2 896 000 Byte an, was 128 kbit/s entsprechen würde; die ausgelieferte Datei hat 4 405 209. In AAC Mono mit 48 kbit/s, im Bereich von Apple für Mono, wäre die Kolumne nur ein Viertel so groß.
- **PeerTube** behält die Audio-Bitrate der gesendeten Datei bei (bis höchstens 384 kbit/s) und erzwingt Stereo, wenn es den Ton neu kodiert, wie ein Kommentar in seinem [Quellcode](https://github.com/Chocobozzz/PeerTube/blob/develop/packages/ffmpeg/src/ffmpeg-default-transcoding-profile.ts) angibt („{{< lang en >}}Force stereo as it causes some issues with HLS playback in Chrome{{< /lang >}}“). Die Audioeinstellung erfolgt also **vor** dem Senden, wie es das Blatt [RWEB 0104](#sources-rweb-greenit) empfiehlt. In Opus Mono mit 24 kbit/s wäre dieses Gespräch von 56 Minuten etwa 10 MB groß, statt 47 und 55 MB.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung

- [Kriterium 5.4](../5-4_compression-videos/) (Komprimierung von Videos) verweist für die Tonspur von Videos auf 5.6: dieselben Codecs, dieselbe Wahl zwischen Mono und Stereo;
- [Kriterium 5.5](../5-5_ecoute-seule/) (Modus „nur anhören“): Nur die Tonspur wird übertragen, und ihre Bitrate bestimmt den Gewinn;
- [Kriterium 4.7](../../ux-ui/4-7_choix-sobre-format/) (Wahl des sparsamsten Formats): Bei einem Vortrag oder einem Interview kann reines Audio das Video ersetzen;
- [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (Dateigrößen und -formate): Eine einstündige Folge als MP3 mit 128 kbit/s überschreitet 10 MB, ihre Größe muss vor dem Download angezeigt werden;
- [Kriterium 4.1](../../ux-ui/4-1_lecture-automatique/) (Autoplay): Ein Ton, der nicht von selbst startet, wird nicht unnötig heruntergeladen.

{{% /tab %}}
{{< /tabs >}}
