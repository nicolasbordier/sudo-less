---
weight: 100
title: "4.1 - Deaktivierung von Autoplay"
description: "Kriterium 4.1 des RGESN: warum und wie Autoplay bei Animationen, Videos und Tönen standardmäßig deaktiviert wird, um Aufmerksamkeitsbindung und genutzte Ressourcen zu begrenzen."
icon: "play_disabled"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Enthält der digitale Dienst nur Animationen, Videos und Töne, deren automatische Wiedergabe deaktiviert ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.1 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Entwicklung, UX/UI-Design, Qualitätsmanagement |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.1/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Je mehr Zeit Nutzende auf einer Website oder in einer App verbringen, desto größer ist der mit dieser Nutzung verbundene ökologische Fußabdruck, da Netz- und Systemressourcen auf dem Endgerät länger beansprucht werden. Natürlich entscheiden die Nutzenden selbst, wie viel Zeit sie welcher Nutzung widmen möchten; die Entwicklungspraktiken der betreffenden Website oder App können sich jedoch direkt auf diese Nutzungsdauer auswirken, insbesondere durch Praktiken der Aufmerksamkeitsbindung.

Das automatische Starten von Inhalten, vor allem von Videos, gehört zu den Mechanismen, die die Aufmerksamkeit der Nutzenden aufrechterhalten sollen. Inhalte ohne Zustimmung der Nutzenden zu starten und vorab zu laden, ist im Sinne einer sparsamen Nutzung zu vermeiden.

Dieses Kriterium gibt den Nutzenden die Kontrolle, um die Nutzung nicht notwendiger Ressourcen zu begrenzen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Das automatische Laden und Abspielen von Video- und/oder Toninhalten in den Einstellungen des Dienstes standardmäßig deaktivieren. Ist das nicht möglich, den Nutzenden ermöglichen, diese Funktionen mit einer Schaltfläche oder einer direkt zugänglichen und sichtbaren Oberfläche abzuschalten.

So weit wie möglich keine animierten Grafiken verwenden, die sich nicht oder nur teilweise von den Nutzenden steuern lassen (insbesondere animierte GIF-Bilder). Automatisch abgespielte Video- und/oder Audiohintergründe sind insbesondere dann zu vermeiden, wenn sie rein ästhetischen Zwecken dienen.

Bei Animationen, die für die Funktionen des Dienstes als wesentlich gelten, den Nutzenden die Möglichkeit geben, diese Elemente anzuhalten. Dauert eine visuelle Animation länger als 4 Sekunden oder ein Ton länger als 2 Sekunden, ist das Multimediaobjekt stets mit den nötigen Bedienelementen zu versehen: Start, Stopp, Stummschaltung oder Lautstärke. Eine einfache Deaktivierung ermöglichen, sobald diese Inhalte 4 Sekunden überschreiten, und ihre Größe minimieren (siehe Kriterien 5.3, 5.4 und 5.5).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Prüfen, dass der Dienst standardmäßig keine Inhalte automatisch abspielt. Ist das nicht möglich, sicherstellen, dass der digitale Dienst den Nutzenden ermöglicht, das automatische Laden oder Starten von Videos oder Audioinhalten leicht abzuschalten. Die Möglichkeiten zum Abschalten müssen im digitalen Dienst hervorgehoben sein (zum Beispiel mit einer gut sichtbaren Schaltfläche zum Deaktivieren in der Benutzeroberfläche).

Außerdem ist die Zahl nicht steuerbarer visueller Animationen auf das unbedingt Nötige zu begrenzen, und es sind quantitative Ziele festzulegen, die nicht überschritten werden dürfen. Nicht steuerbare Animationen, die für die Funktionen des Dienstes als wesentlich gelten, müssen sich anhalten lassen, sobald sie bei visuellen Animationen 4 Sekunden und bei Audio 2 Sekunden überschreiten.

Das Kriterium ist erfüllt, wenn der Dienst nicht auf einer standardmäßigen, unkontrollierten Autoplay-Funktion beruht und den Einsatz visueller Animationen, blinkender Elemente oder nicht steuerbaren automatischen Scrollens unter den genannten Bedingungen begrenzt.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Medien und Animationen erfassen**, Seitenvorlage für Seitenvorlage. In der Konsole der Entwicklerwerkzeuge (`F12`) listet dieses Skript die automatisch abgespielten Medien und die laufenden Animationen auf:

```js
console.table([...document.querySelectorAll('video, audio, iframe, img[src*=".gif"]')]
  .map(e => ({ tag: e.tagName,
               autoplay: e.tagName === 'IMG' || (e.autoplay ?? /autoplay=1/.test(e.src)),
               preload: e.preload, source: e.currentSrc || e.src })));
console.table(document.getAnimations().map(a => ({
  ziel: a.effect?.target?.tagName, dauer_ms: a.effect?.getTiming().duration,
  wiederholungen: a.effect?.getTiming().iterations })));
```

Das Ergebnis wird in einer Tabelle festgehalten, zum Beispiel für einen fiktiven Dienst:

| Element | Autoplay | Dauer | Maßnahme |
|---|---|---|---|
| Hintergrundvideo der Startseite | ja, in Schleife | endlos | entfernen ([Kriterium 4.6](../4-6_contenu-porteur-information/)) |
| Vorstellungsvideo | nein | 2 min | `preload="none"` ergänzen |
| GIF der Anleitung | ja | 6 s | in ein Video mit Bedienelementen umwandeln |
| Öffnen des Menüs | beim Klick | 0,3 s | keine |

**2. Ohne Handlung der Nutzenden nichts starten oder vorab laden**: `autoplay` entfernen und `preload="none"` ergänzen, wie es das Blatt [RWEB 0106](#sources-rweb-greenit) verlangt:

```html
<video controls preload="none" poster="vorstellung.jpg" src="vorstellung.webm"></video>
```

Einen Player Dritter (YouTube, Vimeo) erst beim Klick auf ein Vorschaubild einfügen, wie es [Kriterium 4.4](../4-4_activation-service-tiers/) verlangt.

**3. Animierte GIFs durch ein Video ersetzen**, das deutlich leichter ist ([RWEB 0099](#sources-rweb-greenit)). Die Umwandlung erfolgt mit [ffmpeg](https://ffmpeg.org/); die Optionen erläutert [diese Anleitung zur Umwandlung](https://sidneyliebrand.io/blog/converting-gif-to-web-safe-video-formats-using-ffmpeg):

```bash
ffmpeg -i anleitung.gif -c:v vp9 -b:v 0 -crf 40 anleitung.webm
ffmpeg -i anleitung.gif -movflags +faststart -pix_fmt yuv420p \
  -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" anleitung.mp4
```

`scale` vermeidet einen Kodierungsfehler bei ungeraden Abmessungen, die bei Bildschirmaufnahmen häufig sind. Da das GIF länger als 4 Sekunden dauert, behält das Video seine Bedienelemente und startet erst beim Klick:

```html
<video controls preload="none" poster="anleitung.jpg">
  <source src="anleitung.webm" type="video/webm">
  <source src="anleitung.mp4" type="video/mp4">
</video>
```

**4. Die Systemeinstellung** der Nutzenden mit der Media Query `prefers-reduced-motion` **beachten**, die das [W3C](#sources-w3c-web-sustainability-guidelines) nennt:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

**5. Alles mit Bedienelementen versehen, was länger dauert** als 4 Sekunden (Animation) oder 2 Sekunden (Ton): Pause, Stopp, Lautstärke. Das RGAA verlangt diese Bedienelemente bereits ab 5 Sekunden bei Bewegung ([Kriterium 13.8](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#13.8) (auf Französisch), übernommen aus dem [WCAG-Erfolgskriterium 2.2.2 „{{< lang en >}}Pause, Stop, Hide{{< /lang >}}“](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)) und ab 3 Sekunden bei Ton ([Kriterium 4.10](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#4.10), auf Französisch): Ein vorhandenes Bedienelement für die Barrierefreiheit deckt also einen großen Teil der Anforderung ab. Ein Video, das aus dem Bildschirm verschwindet, lässt sich auch mit der browsereigenen [Intersection Observer API](https://developer.mozilla.org/de/docs/Web/API/Intersection_Observer_API) anhalten, wie es das [GR491](#sources-inr-gr491) vorschlägt.

**6. In der Erklärung dokumentieren**: das Ergebnis der Erfassung und das bezifferte Ziel, das die Prüfmethode verlangt. Zum Beispiel: „Kein Video und kein Ton startet ohne Handlung der Nutzenden. Ziel: keine nicht steuerbare Animation von mehr als 4 Sekunden; zwei Animationen von weniger als einer Sekunde (Menü, Laden).“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Kriterium 4.1 entspricht der [Empfehlung Nr. 9 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Technische Lösungen mit den geringsten Auswirkungen umsetzen“, mit zwei direkt übertragbaren Kriterien: „Löst wirklich eine Handlung der Nutzenden das ‚Play‘ aus?“ und „Werden Videos oder Animationen außerhalb des aktiven Bereichs automatisch angehalten / gestoppt?“. Diese zweite Frage geht über den Text des RGESN hinaus, der den ersten Start behandelt, aber nicht ausdrücklich den Fall eines Videos, das außerhalb des Sichtfelds der Nutzenden weiterläuft (Scrollen der Seite, Wechsel des Tabs).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) deckt dieses Kriterium mit zwei sich ergänzenden Blättern ab:

- [**RWEB 0106 – „Automatisches Abspielen und Laden von Videos und Tönen vermeiden“**](https://rweb.greenit.fr/fr/fiches/RWEB_0106-eviter-la-lecture-et-le-chargement-automatique-des-videos-et-des-sons) (auf Französisch): übersetzt die Empfehlung in zwei genaue HTML-Attribute – das Attribut `autoplay` aus den Tags `<video>` und `<audio>` entfernen und `preload="none"` ergänzen, damit der Browser die Mediendatei nicht herunterlädt, solange die Wiedergabe nicht gestartet wurde. Validierungsprinzip: null Elemente `<video>` oder `<audio>` ohne eines dieser beiden Attribute.
  ```html
  <video src="fichiervideo.webm" preload="none"></video>
  <audio controls src="fichieraudio.mp3" preload="none"></audio>
  ```
- [**RWEB 0099 – „Die Verwendung animierter GIFs begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0099-limit-the-use-of-animated-gif): Ein animiertes GIF ist deutlich schwerer als ein gleichwertiges Video. Das Blatt nennt zwei gemessene Beispiele: 90 KB als GIF gegenüber 36 bis 38 KB als WebM oder MP4, und 5,45 MB gegenüber 266 bis 274 KB, also ein Faktor von über 20. Es empfiehlt ein Video, das sich wie ein GIF verhält, `<video autoplay loop muted playsinline>`. Dieses Video bleibt eine automatisch abgespielte Animation: Ab 4 Sekunden muss es sich anhalten lassen, und das RGESN verlangt, rein dekorative zu vermeiden. Die Umwandlung erläutert der Tab [„Umsetzung“](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 4.1 **ausdrücklich** in zwei Abschnitten:

- [**7.2 Videos und Töne**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio): „Das automatische Abspielen von Videos und Tönen zu deaktivieren, erfüllt teilweise Kriterium 4.1 des allgemeinen Referenzrahmens für das Ökodesign digitaler Dienste.“ Der Leitfaden veranschaulicht die Kosten von Autoplay an zwei gemessenen Fällen: einer Seite mit Hintergrundvideo, die noch vor jedem Scrollen mehr als **17,8 MB** überträgt (Hennessy), und der Startseite von La Chaîne Météo mit **13,7 MB**. Er erinnert auch daran, dass die Deaktivierung von Autoplay Menschen zugutekommt, die Screenreader nutzen und von einem unerwartet startenden Ton gestört werden.
- [**7.3 Animationen**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-3-animations): greift das Verbot nicht steuerbarer animierter Grafiken auf (insbesondere GIFs) und schreibt Bedienelemente vor, sobald eine visuelle Animation **5 Sekunden** oder ein Ton **3 Sekunden** überschreitet. Diese Schwellenwerte sind etwas großzügiger als die des RGESN (4 und 2 Sekunden): Sie stammen aus den WCAG-Kriterien [2.2.2 „{{< lang en >}}Pause, Stop, Hide{{< /lang >}}“](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) (5 Sekunden) und [1.4.2 „{{< lang en >}}Audio Control{{< /lang >}}“](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html) (3 Sekunden). Der Leitfaden verknüpft das Thema auch mit [Kriterium 4.6](../4-6_contenu-porteur-information/): Eine Animation ohne nützliche Information ist zu entfernen, statt sie mit Bedienelementen zu versehen.

Auch ihre [Captology-Matrix](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (auf Französisch, Arbeitsdokument, Version 0.1) bewertet Autoplay: 20 Punkte, wenn der Dienst es verwendet, weitere 10 ohne Ton oder 30 mit Ton, in einer Summe, die in eine Bewertung von A bis G umgerechnet wird. Damit lässt sich das Kriterium an einem bestehenden Dienst prüfen, zusammen mit den anderen Verfahren der Aufmerksamkeitsbindung.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken dieses Kriterium mit drei sich ergänzenden Empfehlungen ab:

- [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use): „{{< lang en >}}Disable autoplay for audio, video, and other media by default. Ensure users can control playback and resolution. Inform users about media length, format, and expected data use.{{< /lang >}}“
- [**„{{< lang en >}}Ensure animation is proportionate and easy to control{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-animation-is-proportionate-and-easy-to-control): „{{< lang en >}}Let users start, pause, stop, or control animated and moving content{{< /lang >}}“ und Zahl und Häufigkeit der Animationen begrenzen, um Ablenkung und Rendering-Aufwand zu verringern.
- [**„{{< lang en >}}Use media queries that support sustainability goals{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-media-queries-that-support-sustainability-goals): empfiehlt die CSS-Media-Query `prefers-reduced-motion`, mit der sich Animationen automatisch deaktivieren oder abschwächen lassen, wenn Nutzende diese Einstellung in ihrem Betriebssystem gewählt haben.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Der digitale Dienst bietet keine Inhalte auf Basis von Animationen, Videos oder Tönen.“ Ohne Medien ist das Kriterium von vornherein erfüllt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium als **„Erfüllt“** (Bewertung vom 28. Mai 2024): „Animationen/Videos/Töne sind auf unserem Medium recht selten, aber wenn es sie gibt, ist die automatische Wiedergabe deaktiviert.“ Die Begründung deckt Autoplay ab, nicht aber das bezifferte Ziel für nicht steuerbare Animationen, das die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt.

Auch das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Schon bei der Konzeption wurde entschieden, keine automatisch abgespielten Komponenten einzubinden.“ Seine Startseite lädt jedoch die Animationsbibliothek GSAP und deren Erweiterung ScrollTrigger, die für Animationen beim Scrollen gedacht ist, sowie die Karussellbibliothek Swiper (Stand vom 13. Dezember 2026). Die Prüfmethode verlangt, nicht steuerbare Animationen zu begrenzen und ein beziffertes Ziel festzulegen: Die Erklärung enthält weder das eine noch das andere.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

- [Kriterium 4.6](../4-6_contenu-porteur-information/) (informative Inhalte): Ein Medium ohne Information muss nicht abgespielt werden;
- [Kriterium 6.5](../../frontend/6-5_chargement-ressources/) (nur nützliche Ressourcen laden): kein Medium vorab laden, das niemand startet;
- [Kriterium 5.5](../../contenus/5-5_ecoute-seule/) (reines Zuhören): den Ton ohne das Bild anbieten;
- [Kriterium 4.4](../4-4_activation-service-tiers/) (Aktivierung eines Drittanbieterdienstes): Ein Videoplayer Dritter lädt nur auf Wunsch.

{{% /tab %}}
{{< /tabs >}}
