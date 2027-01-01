---
weight: 300
title: "5.3 - An Inhalt und Endgerät angepasste Videoauflösung"
description: "Kriterium 5.3 des RGESN: die Standardauflösung von Videos je nach Endgerät begrenzen (480p bis 1440p), einen gespeicherten Modus „Energiesuffizienz“ anbieten und diese Entscheidungen in der Ökodesign-Erklärung dokumentieren."
icon: "hd"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst für jedes Video eine Auflösung, die an Inhalt und Betrachtungskontext angepasst ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Inhalte |
| **Kriterium** | 5.3 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar auf die Verbreitung von Videos per Multicast/Broadcast |
| **Betroffene Rollen** | Entwicklung, Softwarearchitektur, Projektleitung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.3/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Videoinhalte liegen manchmal in hoher Auflösung vor, obwohl der Betrachtungskontext sie nicht erfordert. Das erhöht den Energieverbrauch des Endgeräts und die Menge der übertragenen Daten. Daher ist es wichtig, die Standardauflösung des Videos genau an das verwendete Endgerät anzupassen und den Nutzenden die Möglichkeit zu geben, die Umweltauswirkungen ihrer Nutzung selbst zu begrenzen, indem sie die Auflösung des Videos verringern oder erhöhen können.

Ziel ist es also, die mit dem Ansehen von Videos verbundenen IT-Ressourcen und den Energieverbrauch zu begrenzen.

- Das Kriterium gilt für Videos, die per Unicast übertragen werden, also über eine Punkt-zu-Punkt-Netzverbindung, das heißt von einem Host zu einem (einzigen) anderen Host. Das ist die im Internet verwendete Übertragungsart.
- Das Kriterium gilt nicht für Multicast/Broadcast, da dies zu einer kontraproduktiven Vervielfachung der Datenströme führen würde. Multicast-/Broadcast-Übertragungen betreffen nur bestimmte Arten der TV-Verbreitung (zum Beispiel DVB-T, bestimmte über die Set-Top-Box übertragene Datenströme) und bezeichnen eine Form der Übertragung von einem einzigen Sender an eine Gruppe von Empfängern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die Umsetzung hängt davon ab, ob der digitale Dienst für denselben Inhalt mehrere Videoauflösungen anbieten kann.

Kann der digitale Dienst für denselben Inhalt mehrere Videoauflösungen anbieten:

- Eine Standardauflösung festlegen, die die unten definierten Auflösungen des Modus „Standardqualität“ nicht überschreitet.
- Einen Modus „Energiesuffizienz“ (auch „Datensparen“ genannt) festlegen, der in der Oberfläche leicht zugänglich sein muss. Seine Aktivierung senkt die Auflösung, sodass die unten definierten Auflösungen des Modus „Energiesuffizienz“ nicht überschritten werden. Der digitale Dienst muss diese Auswahl speichern und bei den nächsten Videowiedergaben anwenden können.
- Optional einen Modus „hohe Qualität“ anbieten, der nur auf Wunsch der Nutzenden verwendet wird (gegebenenfalls mit dem Hinweis, dass sich dieser Modus „hohe Qualität“ auf die übertragene Datenmenge und den Energieverbrauch auswirken kann).

Maximale Auflösung nach Endgerät und Modus:

| Endgerät | Modus „Energiesuffizienz“ | Modus „Standardqualität“ | Modus „hohe Qualität“ |
|---|---:|---:|---:|
| Smartphone | höchstens 480p | höchstens 720p | Keine Vorgabe |
| Tablet | höchstens 720p | höchstens 1080p | Keine Vorgabe |
| PC | höchstens 720p | höchstens 1080p | Keine Vorgabe |
| TV | höchstens 1080p | höchstens 1440p | Keine Vorgabe |
| Unbekannter Bildschirmtyp | höchstens 720p | höchstens 1080p | Keine Vorgabe |

Kann der digitale Unicast-Dienst nicht mehrere Videoauflösungen für denselben Inhalt verwalten, die niedrigste mögliche Auflösung wählen, ohne Verständnis oder User Experience zu beeinträchtigen: eine Videoauflösung von 720p, die bei schwer lesbaren Inhalten auf 1080p erhöht werden kann (zum Beispiel bei Videos mit Text in kleiner Schrift).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Wiedergabe der Videos auf verschiedenen Endgeräten testen, auch regelmäßig, um zu prüfen, dass diese Videos in den Modi „Standardqualität“ und „Energiesuffizienz“ ein an diese Endgeräte angepasstes Format haben.

Kontrollieren, wie leicht der im Teil „Umsetzung“ beschriebene Modus „Energiesuffizienz“ (auch „Datensparen“ genannt) zugänglich ist.

Um dieses Kriterium zu erfüllen, in der Ökodesign-Erklärung die nach Art der Endgeräte angebotenen Auflösungen, die Wirkung des Modus „Energiesuffizienz“, seine Position und seine Fähigkeit, die Auswahl der Nutzenden zu speichern, dokumentieren.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

**1. Nur eine Auflösung pro Video kodieren**, der häufigste Fall. Das RGESN verlangt dann 720p oder 1080p, wenn das Video Text in kleiner Schrift enthält. Mit ffmpeg:

```bash
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" -c:v libx264 -crf 23 -preset slow \
       -c:a aac -b:a 128k -movflags +faststart video-720p.mp4
```

`scale=-2:'min(720,ih)'` verringert die Höhe auf höchstens 720 Pixel und behält die Proportionen bei. Eine kleinere Quelle behält ihre Auflösung: Mit `scale=-2:720` würde ein Video in 480p auf 720p vergrößert, schwerer, ohne schärfer zu sein. Bei einem Hochformatvideo wird die Auflösung an der Breite abgelesen: `scale='min(720,iw)':-2` verwenden. Die Wahl des Codecs gehört zu Kriterium [5.4](../5-4_compression-videos/).

**2. Oder mehrere Auflösungen per adaptivem Streaming anbieten** (HLS oder DASH). Der Player wählt die Auflösung nach der Bandbreite: Bei einer guten Verbindung kann ein Smartphone 1080p erhalten. Die Auflösung muss also je nach Endgerät und gewähltem Modus **begrenzt** werden. Mit [hls.js](https://github.com/video-dev/hls.js):

```js
const GRENZEN = {
  sparsam:  { smartphone: 480, andere: 720 },
  standard: { smartphone: 720, andere: 1080 },
};
const modus = localStorage.getItem('videomodus') ?? 'standard';
const geraet = matchMedia('(max-width: 600px)').matches ? 'smartphone' : 'andere';
const maxHoehe = GRENZEN[modus][geraet];

const hls = new Hls({ capLevelToPlayerSize: true });
hls.loadSource('/videos/vortrag/index.m3u8');
hls.attachMedia(document.querySelector('#video'));

hls.on(Hls.Events.MANIFEST_PARSED, () => {
  for (let index = hls.levels.length - 1; index > 0; index--) {
    if (hls.levels[index].height > maxHoehe) hls.removeLevel(index);
  }
});
```

- **`hls.removeLevel()`** entfernt schon beim Lesen des Manifests die Auflösungen, die die Grenze überschreiten, und behält immer die leichteste.
- **Nicht mit `hls.autoLevelCapping` begrenzen**: Mit `capLevelToPlayerSize: true` berechnet hls.js den Wert bei jeder Größenänderung neu. Mit hls.js 1.7.3 getestet, lud der Sparmodus dann auf dem Smartphone 720p.
- **`capLevelToPlayerSize: true`** begrenzt die Auflösung zusätzlich auf die tatsächliche Größe des Players: Ein Vorschaubild lädt keine Vollbildauflösung.
- **`localStorage`** speichert den gewählten Modus, wie es das RGESN verlangt. Eine Schaltfläche „Datensparen“ neben dem Player schaltet diesen Wert um (siehe das Beispiel von [Kriterium 4.15](../../ux-ui/4-15_controle-usages/)).

**3. Die Dateien prüfen**, „auch regelmäßig“, wie es die Prüfmethode verlangt. `ffprobe`, mit FFmpeg geliefert, zeigt Auflösung, Bildrate und Dauer:

```bash
ffprobe -v error -select_streams v:0 \
        -show_entries stream=width,height,avg_frame_rate:format=duration \
        -of default=nw=1 video-720p.mp4
```

Für eine ganze Mediathek listet diese Schleife die Videos über 720p auf und liest die Auflösung dabei an der kürzeren Seite ab:

```bash
for f in videos/*.mp4; do
  ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$f" \
    | awk -F, -v f="$f" '{ d = ($1 < $2) ? $1 : $2; if (d > 720) print f ": " d "p" }'
done
```

Jede Überschreitung muss begründet sein, zum Beispiel durch Text in kleiner Schrift. Ohne Terminal zeigt [MediaInfo](https://mediaarea.net/de/MediaInfo) dieselben Informationen an.

**4. Die Wiedergabe prüfen.** Beim adaptiven Streaming zeigt nur die Wiedergabe die tatsächlich geladene Auflösung. In der Smartphone-Emulation und dann in PC-Größe das Video in jedem Modus starten, etwa zehn Sekunden warten und dann die Auflösung in der Konsole ablesen:

```js
const v = document.querySelector('video');
`${v.videoWidth}×${v.videoHeight}`
```

**5. In der Erklärung dokumentieren**: die Auflösungen nach Endgerät und Modus, die Position der Schaltfläche „Datensparen“, die Speicherung der Auswahl und die festgestellten Auflösungen, wie es die Prüfmethode verlangt.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Projektleitung

Das [GR491](https://gr491.isit-europe.org/en/) (INR) erinnert im Kriterium [„Ist die Dauer der als notwendig bestätigten Videos optimiert?“](https://gr491.isit-europe.org/en/crit.php?id=3-contents-the-impact-of-video-streams-is-linked-524018) (Priorität **High**) daran, dass „die Auswirkung von Videoströmen von der Dauer des Videos, der Qualität von Bild und Ton und der Zahl der Wiedergaben abhängt“. Die Auflösung ist nur ein Hebel: Den Schnitt zu kürzen, verringert ebenfalls das übertragene Volumen.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Projektleitung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat ein ausdrücklich mit „RGESN 5.3“ gekennzeichnetes Blatt: [**RWEB 0107 – „Videos an den Betrachtungskontext anpassen“**](https://rweb.greenit.fr/fr/fiches/RWEB_0107-adapter-les-videos-aux-contextes-de-visualisation) (auf Französisch). Es empfiehlt, „mehrere Formate (Größe, Framerate, Audiokomprimierung usw.) je nach Wiedergabekontext der Videos vorzusehen“, optimiert „idealerweise in der Postproduktion“. Sein Beispiel, eine 15 Sekunden lange Hilfe für Nutzende, aufgenommen in 1680 × 1050:

| Version | Gewicht |
|---|---:|
| Nicht optimiert | 49 MB |
| Optimiert für 1024 × 720 (MPEG-4 / H.264 / AAC) | 3 MB |
| Optimiert für 480 × 320 (MPEG-4 / H.264 / AAC) | 1,2 MB |

Sein Validierungsprinzip: **kein** Video in 1080p oder mehr auf dem Smartphone, im Einklang mit der Grenze von 720p im RGESN. Das Blatt schlägt ersatzweise YouTube oder Vimeo vor; die Standardauflösung und die Speicherung des sparsamen Modus hängen dann von der Plattform ab (siehe den Tab [„Verwandte Kriterien“](#plus-loin-critere-associe)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Projektleitung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 5.3 **ausdrücklich** in seinem Abschnitt [**7.2 Videos und Ton**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio). Er ergänzt ein Auswahlkriterium, die **Art des Inhalts**: „Für einen Vortrag, ein Interview oder einen MOOC genügt 480p“; für ein Tutorial bevorzugt der Leitfaden 720p.

Beide Ansätze ergänzen sich: Das RGESN legt **Grenzen nach Endgerät** fest, der Leitfaden hilft, je nach dem, was das Video zeigt, **unter** diese Grenzen zu gehen. Er lädt auch dazu ein, das Video selbst zu hinterfragen: „Kann ich es kürzer machen?“, oder „bei Musik oder Vorträgen nur den Ton anbieten“.

Seine Ressource [„RGESN: was Designer tun müssen“](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) schlägt eine „sparsame Auswahl mit 420p“ vor: Das RGESN sagt **480p**, es handelt sich wahrscheinlich um einen Tippfehler.

{{% /tab %}}

{{% tab tabName="Empfehlung der Arcom" id="Recommandation de l'Arcom" %}}

Betroffene Rollen: Projektleitung, Entwicklung

Die [Empfehlung der Arcom vom 26. Juli 2023](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (auf Französisch), in [Kriterium 4.15](../../ux-ui/4-15_controle-usages/) näher beschrieben, verlangt von Videodiensten:

- eine „leicht zugängliche“ Funktion „Energiesuffizienz“, zum Beispiel „mit einem oder zwei ‚Klicks‘“, die „automatisch sämtliche umweltfreundlichsten Einstellungen“ anwendet;
- „das standardmäßige Angebot […] einer energiesparsamen Bildqualität“ hervorzuheben.

Die Arcom legt keine maximale Auflösung fest: Das RGESN ergänzt sie mit seinen Grenzen nach Endgerät.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Projektleitung

Das Blatt [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangt: „{{< lang en >}}Ensure users can control playback and resolution{{< /lang >}}“ und „{{< lang en >}}Provide the option to disable data-intensive media or offer lower-bandwidth alternatives{{< /lang >}}“. Das RGESN geht weiter: bezifferte Grenzen, ein **gespeicherter** sparsamer Modus und eine bereits begrenzte **Standardauflösung**.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) und [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führen dieses Kriterium mangels Video als **„Nicht anwendbar“**. Das RGESN sieht die Nichtanwendbarkeit jedoch nur für Multicast- oder Broadcast-Übertragungen vor: Ohne Video ist das Kriterium automatisch erfüllt. Auf Video zu verzichten, bleibt die sparsamste Art, das Thema zu behandeln, wenn es eine bewusste Entscheidung ist: [Kriterium 4.7](../../ux-ui/4-7_choix-sobre-format/) verlangt, das leichteste Format zu bevorzugen, das die Information tragen kann.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„Erfüllt“**: „Die Optimierung der Videos wird direkt von Youtube übernommen.“ Die Prüfmethode verlangt jedoch, die Auflösungen nach Endgerät, die Position des sparsamen Modus und die Speicherung der Auswahl zu dokumentieren, wozu die Erklärung nichts sagt. Ein eingebetteter YouTube-Player wählt seine Auflösung selbst: Der Dienst hat keinen Einfluss darauf (siehe den Tab [„Verwandte Kriterien“](#plus-loin-critere-associe)).

Die [Hilfe von Netflix](https://help.netflix.com/de/node/87) (abgerufen am 20. Oktober 2026) zeigt, wie groß die Unterschiede pro Stunde Wiedergabe sind:

| Einstellung | Verwendete Daten pro Stunde |
|---|---:|
| Niedrig („einfache Videoqualität“) | bis zu 0,3 GB |
| Mittel („Standard-Videoqualität“) | bis zu 0,7 GB |
| Hoch, High Definition | bis zu 3 GB |
| Hoch, Ultra High Definition (4K) | bis zu 7 GB |

Netflix **speichert** die Einstellung pro Profil, aber die Standardoption „Automatisch“ zielt je nach Verbindung auf „die bestmögliche Qualität“. Das ist das Gegenteil des RGESN, das die Standardauflösung unabhängig von der Verbindung begrenzt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Projektleitung, Entwicklung

- [Kriterium 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (Funktionen mit hohen Auswirkungen): die Nutzenden vor dem Modus „hohe Qualität“ informieren;
- [Kriterium 4.15](../../ux-ui/4-15_controle-usages/) (sparsamer Modus): Der Modus „Energiesuffizienz“ ist seine Umsetzung für Videos;
- [Kriterium 4.1](../../ux-ui/4-1_lecture-automatique/) (Autoplay): keine Wiedergabe ohne Aktion der Nutzenden;
- [Kriterium 4.4](../../ux-ui/4-4_activation-service-tiers/) (Aktivierung eines Drittanbieterdienstes): Die **Projektleitung** entscheidet vorab, ob sie ihre Videos selbst hostet oder von einer Plattform einbindet. Im zweiten Fall hängen Standardauflösung und sparsamer Modus von der Plattform ab, und der Dienst kann das Kriterium nicht mehr garantieren;
- die Kriterien [5.4](../5-4_compression-videos/) (Komprimierung von Videos) und [5.5](../5-5_ecoute-seule/) (Modus „nur anhören“): Sie ergänzen dieses Kriterium.

{{% /tab %}}
{{< /tabs >}}
