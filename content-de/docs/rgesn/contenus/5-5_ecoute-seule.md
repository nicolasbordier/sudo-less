---
weight: 500
title: "5.5 - Modus „nur anhören“ für Videos"
description: "Kriterium 5.5 des RGESN: einen Modus „nur anhören“ anbieten, der nur noch den Ton herunterlädt, ihn automatisch auslösen, wenn das Video nicht mehr angezeigt wird, und seine Funktionsweise dokumentieren."
icon: "headphones"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Bietet der digitale Dienst einen Modus „nur anhören“ für seine Videos an?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Inhalte |
| **Kriterium** | 5.5 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Videoinhalte mit Tonspur anbietet |
| **Betroffene Rollen** | Entwicklung, IT-Leitung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.5/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ein erheblicher Teil des Videoverkehrs im Internet besteht aus Videos, die angehört werden (Quelle: Studie von Chris Priest, Universität Bristol, Vereinigtes Königreich, zur Nutzung einer Schaltfläche „nur Audio“ in der YouTube-App, Mai 2019):

- Musikvideos als Hintergrundmusik;
- gefilmte Podcasts, die angehört und nicht angesehen werden;
- Sendungen, die während einer anderen Tätigkeit angehört werden.

Das erste Ziel ist, den Datenverkehr zu verringern, indem die Nutzenden ihren Videostrom über eine Option „nur anhören“, „{{< lang en >}}audio only{{< /lang >}}“ oder „null Pixel“ abschalten können, um den Datenverkehr durch nicht angesehenes Video zu verringern.

Das zweite Ziel ist, den Energieverbrauch der Endgeräte zu verringern, indem sich die Tonspur eines Videos bei ausgeschaltetem Bildschirm anhören lässt.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Eine Option anbieten, mit der die Nutzenden im Videoplayer einfach in den Modus „nur anhören“ wechseln können (und nach Möglichkeit zurück in den Videomodus, wenn sie das Video wieder ansehen möchten). Im Modus „nur anhören“ lädt der Videoplayer den Videostrom nicht mehr herunter und beschränkt sich auf den Audiostrom.

Die Videos automatisch auf „nur anhören“ umschalten, wenn der digitale Dienst erkennt, dass das Medium nicht mehr angesehen wird oder die Nutzenden ihren Bildschirm ausschalten. Zum Beispiel:

- Nutzung des digitalen Dienstes auf Smartphone / Tablet / vernetztem Gerät (native App oder über einen Webbrowser): Ein Druck auf die Standby-Taste muss das Video in den reinen Audiomodus umschalten, damit die Nutzenden das Video weiter anhören können und der Energieverbrauch stark sinkt, da der Bildschirm aus ist und nur die für den Ton nötigen Daten übertragen werden.
- Wird der digitale Dienst in einem Webbrowser genutzt, muss der Wechsel in einen anderen Tab als den des Videos den Modus „nur anhören“ auslösen. Zeigen die Nutzenden den Tab mit dem Video wieder an, kann es in den Videomodus zurückwechseln.

Verwendet ein digitaler Dienst eine Videoplattform ohne Modus „nur anhören“, ist eine Alternative, unter dem Video einen Link zur Audioversion anzubieten, damit die Nutzenden ihre Wiedergabeart wählen können.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn:

- Der Dienst für Videos einen Modus „nur anhören“ anbietet, der auf Wunsch der Nutzenden aktivierbar ist und sich einschaltet, wenn erkannt werden kann, dass das Video auf dem Endgerät nicht angezeigt wird (zum Beispiel: Wechsel des Tabs in einem Browser oder der App auf einem Endgerät, Ausschalten des Bildschirms usw.). Werden die Videos des Dienstes bereits von einem Drittanbieterdienst gehostet, der diesen Modus „nur anhören“ nicht anbietet, lässt sich das Kriterium erfüllen, indem unter jedem Video eine Aufnahme zum „nur anhören“ angeboten wird (ohne Vorabladen des zugehörigen Videos).
- In der Ökodesign-Erklärung des digitalen Dienstes Position und Funktionsweise des Modus „nur anhören“ dokumentiert sind.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

**1. Was der Browser nicht von selbst tut.** Seit Chrome 62 deaktiviert der Browser die Videospur eines im Hintergrund abgespielten Videos, aber nur beim MSE-Streaming ([Chrome for Developers](https://developer.chrome.com/blog/media-updates-in-chrome-61)). Bei einer klassischen Datei zeigt der Test aus Schritt 4, dass Chromium das Video weiter herunterlädt. Da Bild und Ton in der Datei verschachtelt sind, braucht es eine **separate Audioversion**.

**2. Die Audioversion erzeugen**, ohne erneute Kodierung, die Tonspur wird unverändert übernommen:

```bash
ffmpeg -i vortrag-720p.webm -vn -c:a copy vortrag-audio.webm
ffmpeg -i vortrag-720p.mp4 -vn -c:a copy vortrag-audio.m4a
```

`-vn` entfernt die Videospur, und `-c:a copy` kopiert die Tonspur unverändert.

**3. Im selben Player zwischen Video und Ton umschalten**, auf Wunsch oder wenn die Seite nicht mehr angezeigt wird:

```html
<video id="player" controls preload="none" width="1280" height="720" poster="vortrag.webp">
  <source src="vortrag-720p.webm" type='video/webm; codecs="av01.0.05M.08, opus"'>
  <source src="vortrag-720p.mp4" type='video/mp4; codecs="avc1.64001F, mp4a.40.2"'>
</video>
<button type="button" id="nur-anhoeren" aria-pressed="false">Nur anhören</button>
```

```js
const player = document.querySelector('#player');
const schalter = document.querySelector('#nur-anhoeren');
const VERSIONS = {
  video: [
    { src: 'vortrag-720p.webm', type: 'video/webm; codecs="av01.0.05M.08, opus"' },
    { src: 'vortrag-720p.mp4', type: 'video/mp4; codecs="avc1.64001F, mp4a.40.2"' },
  ],
  audio: [
    { src: 'vortrag-audio.webm', type: 'audio/webm; codecs="opus"' },
    { src: 'vortrag-audio.m4a', type: 'audio/mp4; codecs="mp4a.40.2"' },
  ],
};
let audioGewaehlt = false; // Modus „nur anhören“, von den Nutzenden gewählt
let audioAuto = false;     // Modus „nur anhören“, ausgelöst durch den Wechsel in den Hintergrund

function laden(type) {
  const version = VERSIONS[type].find((v) => player.canPlayType(v.type));
  const position = player.currentTime;
  const laeuft = !player.paused;
  player.src = version.src;      // bricht den Download der vorherigen Datei ab
  player.currentTime = position; // setzt an derselben Stelle fort
  if (laeuft) player.play().catch(() => {});
}

schalter.addEventListener('click', () => {
  audioGewaehlt = !audioGewaehlt;
  audioAuto = false;
  schalter.setAttribute('aria-pressed', audioGewaehlt);
  laden(audioGewaehlt ? 'audio' : 'video');
});

document.addEventListener('visibilitychange', () => {
  if (document.hidden && !audioGewaehlt && !player.paused) {
    audioAuto = true;
    laden('audio');
  } else if (!document.hidden && audioAuto) {
    audioAuto = false;
    laden('video');
  }
});
```

- **`visibilitychange`** wird ausgelöst, wenn die Nutzenden den Tab wechseln, zu einer anderen App gehen oder den Bildschirm ausschalten ([MDN](https://developer.mozilla.org/de/docs/Web/API/Page_Visibility_API)): Das sind die vom RGESN genannten Fälle.
- **`src` zu ändern**, bricht den laufenden Download ab; `currentTime` bewahrt die Position.
- **Dasselbe Element `<video>`** dient für beide Versionen: Da es bereits Ton abspielen darf, wird es von den Autoplay-Regeln nicht blockiert. Sein Vorschaubild bleibt sichtbar.
- **Die Rückkehr zum Video** erfolgt nur automatisch, wenn der Wechsel zum Ton es war: Eine ausdrückliche Auswahl der Nutzenden wird respektiert.

**4. Das Verhalten prüfen.** Dieser Code wurde am 20. Oktober 2026 in Chromium 155 getestet, mit der strengsten Autoplay-Regel (Ton erst nach einer Geste der Nutzenden erlaubt) und einem Testvideo von 60 Sekunden (720p, 6,6 Mbit/s), ausgeliefert mit höchstens 8 Mbit/s. Die Wiedergabe wird per Klick gestartet, danach geht es für 10 Sekunden in einen anderen Tab:

| Während der 10 s im Hintergrund | Ohne Umschalten | Mit Umschalten |
|---|---:|---:|
| Video heruntergeladen | 10,2 MB | 0 (Anfrage 0,1 s nach dem Tabwechsel abgebrochen) |
| Ton heruntergeladen | im Video enthalten | 0,28 MB |
| Wiedergabe | läuft weiter | läuft weiter, ohne neuen Klick, an derselben Position |

Bei der Rückkehr setzt das Video nach 3 bis 4 Sekunden Laden an der richtigen Position fort. Das Verhalten ist noch in Safari, Firefox und auf echten Smartphones mit ausgeschaltetem Bildschirm zu prüfen. Um es selbst zu kontrollieren: Tab **Netzwerk**, Filter **Medien**, das Video starten und dann den Tab wechseln. Die Anfrage an das Video muss enden und durch die für die Audiodatei ersetzt werden.

**5. Beim adaptiven Streaming (HLS, DASH)** führt die Lösung über einen von den Videoströmen **getrennten** Audiostrom im Manifest. Der Player kann dann aufhören, die Videosegmente herunterzuladen, und nur den Ton behalten. Genau das tut PeerTube, wenn die entsprechende Option aktiviert ist (siehe die Praxisbeispiele).

**6. Bei einer Drittplattform ohne Modus „nur anhören“** akzeptiert die Prüfmethode eine Audioaufnahme unter jedem Video, ohne Vorabladen des zugehörigen Videos:

```html
<!-- Player des Drittanbieters wird erst beim Klick geladen -->
<p>Nur anhören:</p>
<audio controls preload="none" src="vortrag-audio.m4a"></audio>
```

Der Player des Drittanbieters darf dann erst beim Klick geladen werden (siehe [Kriterium 4.4](../../ux-ui/4-4_activation-service-tiers/)).

**7. In der Erklärung dokumentieren**: Position und Funktionsweise des Modus „nur anhören“, wie es die Prüfmethode verlangt. Zum Beispiel: „Eine Schaltfläche ‚Nur anhören‘ unter jedem Videoplayer ersetzt das Video durch seine Tonspur (Opus, 24 kbit/s Mono). Der Wechsel erfolgt automatisch, wenn der Tab verborgen oder der Bildschirm ausgeschaltet ist; das Video setzt bei der Rückkehr zum Tab fort.“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Das [GR491](https://gr491.isit-europe.org/en/) (INR) hat kein Kriterium zum Modus „nur anhören“, geht aber mit [„Kann der Ton des Videos in Textform wiedergegeben werden?“](https://gr491.isit-europe.org/en/crit.php?id=3-contents-access-to-sound-is-difficult-if-not-d013c9), Priorität **High**, den umgekehrten Weg. Die Transkription macht den Inhalt ohne Ton zugänglich und ist die leichteste der Versionen. Bei einem Vortrag decken das Video, der reine Ton und die Transkription alle drei Nutzungen ab.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat kein mit „RGESN 5.5“ gekennzeichnetes Blatt. [**RWEB 0106 – „Automatisches Abspielen und Laden von Videos und Ton vermeiden“**](https://rweb.greenit.fr/fr/fiches/RWEB_0106-eviter-la-lecture-et-le-chargement-automatique-des-videos-et-des-sons) (auf Französisch) entspricht jedoch einer Bedingung der Prüfmethode, einer Audioversion „ohne Vorabladen des zugehörigen Videos“: Das Blatt verlangt `preload="none"` auf **allen** Tags `<video>` und `<audio>`.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 5.5 **ausdrücklich** in seinem Abschnitt [**7.2 Videos und Ton**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio). Er geht weiter: „bei Musik oder Vorträgen nur den Ton anbieten“. Bei einem Vortrag, der in einer festen Einstellung gefilmt wurde, kann die Audioversion zum Hauptformat werden und das Video zur Option (siehe [Kriterium 4.7](../../ux-ui/4-7_choix-sobre-format/)).

Er erinnert auch an das Umgekehrte: „85 % der Facebook-Videos werden ohne Ton angesehen“. Untertitel und Transkription dienen denen, die zusehen oder lesen, ohne zuzuhören.

{{% /tab %}}

{{% tab tabName="Woher stammt die zitierte Studie?" id="D'où vient l'étude citée ?" %}}

Betroffene Rollen: IT-Leitung

Die im Ziel des Kriteriums genannte Studie (das RGESN schreibt „Priest“) ist der Artikel von Chris Preist, Paul Shabajee und Daniel Schien, [**„{{< lang en >}}Evaluating Sustainable Interaction Design of Digital Services: The Case of YouTube{{< /lang >}}“**](https://research-information.bris.ac.uk/en/publications/evaluating-sustainable-interaction-design-of-digital-services-the/) (CHI 2019). Nach seiner Zusammenfassung und der [Mitteilung der Universität Bristol](https://www.sciencedaily.com/releases/2019/05/190506080833.htm):

- entsprach die Verbreitung von YouTube 2016 etwa **10 MtCO2e**, „{{< lang en >}}approximately that of a city the size of Glasgow{{< /lang >}}“;
- würde es **100 bis 500 ktCO2e** pro Jahr einsparen, denen keine Bilder mehr zu senden, die nur zuhören, also **1 bis 5 %** dieser Gesamtmenge;
- „{{< lang en >}}most of the energy is used in the network, particularly the mobile network{{< /lang >}}“.

Das ist eine **Schätzung** auf der Grundlage öffentlicher Daten, nicht die Messung einer vorhandenen Schaltfläche. Sie beziffert den vermiedenen Datenverkehr; der ausgeschaltete Bildschirm, das zweite Ziel des Kriteriums, kommt auf der Seite des Endgeräts hinzu.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung

Das Blatt [**„{{< lang en >}}Use sustainable JavaScript and APIs{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) empfiehlt die Page Visibility API, die erkennt, dass ein Video nicht mehr angezeigt wird. Sein Beispiel **pausiert** das Medium jedoch, wenn die Seite verborgen ist. Das RGESN verlangt etwas anderes: **den Ton fortsetzen und das Bild anhalten**. Bei einem Video, das während einer anderen Tätigkeit angehört wird, würde die Pause die Nutzung beseitigen, statt sie leichter zu machen.

Das Blatt [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) verlangt „{{< lang en >}}offer lower-bandwidth alternatives{{< /lang >}}“: Die Audioversion eines Videos ist eine solche Alternative.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt die Kriterien [5.3](../5-3_definition-videos/), [5.4](../5-4_compression-videos/) und 5.5 als **„Nicht anwendbar“**: „Kein Video“.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„Erfüllt“**, obwohl seine Begründung das Gegenteil sagt: „Dieser Modus wird über die Youtube-Einbettungen angeboten, aber nur für Premium-Nutzende dieses Dienstes. Ohnehin erscheint diese Funktion für die hier angebotenen Videos nicht sinnvoll.“ Ein Modus, der den zahlenden Abonnierenden einer Drittplattform vorbehalten ist, wird nicht vom Dienst angeboten. Genau diesen Fall sieht die Prüfmethode vor: eine Audioaufnahme unter jedem Video (Schritt 6 im Tab [„Umsetzung“](#complement-mise-en-oeuvre)).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als **„Nicht erfüllt“** (Bewertung vom 28. Mai 2024): „Unsere Videointerviews sind auch als Podcast verfügbar, aber wir haben diese Möglichkeit auf dem Medium nicht sichtbar eingebunden.“ Sind diese Interviews eingebettete YouTube-Videos, würde ein Player für die Folge unter jedem Video, ohne Vorabladen des Videos, für die Prüfmethode genügen.

[PeerTube](https://joinpeertube.org/), die freie Software von Framasoft zur Videoverbreitung, enthält den Modus „nur anhören“ seit Version 6.3.0. Laut dem [Änderungsprotokoll](https://github.com/Chocobozzz/PeerTube/blob/develop/CHANGELOG.md) gilt, wenn die Administration Audio- und Videoströme trennt: „{{< lang en >}}an ‘Audio only’ resolution is available in the HLS player{{< /lang >}}“. Die Option ist standardmäßig deaktiviert (`split_audio_and_video: false` in der [Konfigurationsdatei](https://github.com/Chocobozzz/PeerTube/blob/develop/config/production.yaml.example)). Laut der öffentlichen API von vier Instanzen in Version 8.3.1, festgestellt am 20. Oktober 2026:

| Instanz | Getrennter Audiostrom („{{< lang en >}}Audio only{{< /lang >}}“ im Player) | Reine Audioauflösung „0p“ | Beispiel |
|---|---|---|---|
| [peertube.fr](https://peertube.fr/) | Ja | Nein | Video von 6 Min.: 50,7 MB Bild in 720p, 5,9 MB Ton |
| [Framatube](https://framatube.org/) | Nein | Ja | Gespräch von 56 Min.: 595 MB in 720p, 55 MB nur Audio |
| Zwei Instanzen von [apps.education.fr](https://portail.apps.education.fr/) | Nein | Nein | — |

Auf Framatube gibt es die Audioversion, aber das HLS-Manifest führt sie nicht auf: Der Player kann sie nicht anbieten, obwohl sie das übertragene Volumen auf ein Elftel senken würde. Auf peertube.fr ist der Ton ein eigener Strom, den alle Auflösungen gemeinsam nutzen: Der Player kann das Bild anhalten, ohne den Ton abzuschalten.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung

- [Kriterium 5.3](../5-3_definition-videos/) (Videoauflösung): Nur anhören ist davon der Extremfall, eine Auflösung von null, die PeerTube im Übrigen „0p“ nennt;
- [Kriterium 5.4](../5-4_compression-videos/) (Komprimierung von Videos): Die Tonspur ist dann alles, was bleibt, und ihre Kodierung wird entscheidend (siehe auch [Kriterium 5.6](../5-6_compression-audio/));
- [Kriterium 4.15](../../ux-ui/4-15_controle-usages/) (sparsamer Modus): Die Schaltfläche „Nur anhören“ ist eines seiner Kontrollmittel;
- die Kriterien [2.10](../../specifications/2-10_services-tiers/) (Drittanbieterdienste) und [4.4](../../ux-ui/4-4_activation-service-tiers/) (Aktivierung eines Drittanbieterdienstes): Ein Video eines Drittanbieters muss ebenfalls 5.5 erfüllen.

{{% /tab %}}
{{< /tabs >}}
