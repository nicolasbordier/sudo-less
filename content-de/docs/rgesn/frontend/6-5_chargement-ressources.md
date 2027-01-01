---
weight: 500
title: "6.5 - Nur nützliche Ressourcen laden"
description: "Kriterium 6.5 des RGESN: Bilder, iframes und Videos außerhalb des Bildschirms verzögert laden, ohne das Hauptbild zu verzögern, das JavaScript einer Funktion erst laden, wenn sie gebraucht wird, Stile auf die verwendeten Komponenten begrenzen und Ressourcen finden, die heruntergeladen, aber nie angezeigt werden."
icon: "downloading"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Vermeidet der digitale Dienst, für jede Funktion das Laden ungenutzter Ressourcen und Inhalte auszulösen?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Frontend |
| **Kriterium** | 6.5 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine grafische Oberfläche verwendet |
| **Betroffene Rollen** | Entwicklung, UX/UI-Design |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.5/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die heruntergeladenen Daten verringern oder begrenzen und den Energieverbrauch der Endgeräte optimieren.

Für das Entwicklungsteam ist es oft einfacher, unabhängig von der Funktion alle Komponenten in einer komprimierten Datei zu laden. Dadurch laden die Nutzenden Komponenten, die nicht unbedingt verwendet werden. Nur das zu verwenden, was für den Betrieb des Dienstes tatsächlich nötig ist, spart IT-Ressourcen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Ressourcen und Komponenten dürfen nur geladen werden, wenn sie tatsächlich verwendet werden.

Mechanismen für ein schrittweises Laden der grafischen Elemente und Medien vorsehen, die einen Download erfordern. Zum Beispiel: Streaming bei Video, Laden nur der auf dem Bildschirm angezeigten Bilder oder Ressourcen („{{< lang en >}}lazy loading{{< /lang >}}“), wenn die Nutzenden sie beim Scrollen der Seite erreichen (Veranschaulichung: [MDN-Dokumentation zum verzögerten Laden](https://developer.mozilla.org/de/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading)).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Den Inhalt der geladenen Ressourcen und ihre tatsächliche Verwendung prüfen und sicherstellen, dass sie den tatsächlich verwendeten Funktionen entsprechen: Um dieses Kriterium zu erfüllen, dürfen keine Ressourcen unnötig geladen werden.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Bestandsaufnahme machen.** Für jede Art von Seite (Startseite, Liste, Detailseite, Karte …) den Tab **Netzwerk** öffnen, Cache deaktiviert, ohne zu scrollen oder zu klicken: Jede Ressource muss einem sichtbaren Element oder einer Funktion der Seite entsprechen.

**2. Bilder und iframes: `loading="lazy"` unterhalb des ersten Bildschirms, nie darüber.**

```html
<!-- Hauptbild, beim Öffnen sichtbar: normales Laden, hohe Priorität -->
<img src="banner.webp" width="1200" height="600" fetchpriority="high" alt="…">

<!-- Weiter unten auf der Seite: verzögertes Laden -->
<img src="foto.webp" width="600" height="400" loading="lazy" alt="…">
<iframe src="https://beispiel.de/formular/" width="600" height="800" loading="lazy" title="…"></iframe>
```

**3. JavaScript: den Code einer Funktion laden, wenn sie gebraucht wird**, mit `import()`:

```js
// Suchmodul: erst beim ersten Klick heruntergeladen
document.querySelector('#suche-oeffnen').addEventListener('click', async () => {
  const { sucheOeffnen } = await import('./suche.js');
  sucheOeffnen();
});

// Kartenmodul: heruntergeladen, wenn sich sein Container dem Bildschirm nähert
const container = document.querySelector('#karte');
new IntersectionObserver(async (eintraege, beobachter) => {
  if (!eintraege[0].isIntersecting) return;
  beobachter.disconnect();
  const { init } = await import('./karte.js');
  init(container);
}, { rootMargin: '600px' }).observe(container);
```

Build-Werkzeuge machen aus jedem `import()` eine eigene Datei, außer wenn die Bibliothek an anderer Stelle auch statisch importiert wird. Mit Symfony wird ein Stimulus-Controller bei Bedarf geladen, wenn der Kommentar `/* stimulusFetch: 'lazy' */` vor `export default class` steht ([Dokumentation von StimulusBundle](https://symfony.com/bundles/StimulusBundle#lazy-stimulus-controllers)).

**4. CSS: nur die verwendeten Komponenten laden.** Das [DSFR](https://github.com/GouvernementFR/dsfr#readme) wird pro Komponente geladen, und jede Datei gibt es in einer Version `.main` ohne die Stile für Internet Explorer 11: Komprimiert ist `dsfr.main.min.css` 1.15.4 77,3 KB groß statt 94,1 KB, der Kern allein 24,9 KB. Bei einem anderen CSS-Framework entfernt [PurgeCSS](https://purgecss.com/) die ungenutzten Selektoren; bei Hugo liefert ihm die Option [`build.buildStats`](https://gohugo.io/configuration/build/#build-stats) die Klassen aller Seiten.

**5. Jedes Vorabladen prüfen.** Jedes `preload`, `prefetch` oder `preconnect` muss allen Besuchenden der Seite nützen. Die Konsole von Chrome meldet ein ungenutztes `preload`, das Panel **Leistung** (Performance) eine „Nicht verwendete Vorverbindung“ („Unused preconnect“).

**6. Den ungenutzten Code messen.** In Chrome und Edge das Panel [Abdeckung](https://developer.chrome.com/docs/devtools/coverage) (Coverage) mit `Strg+Umschalt+P`, „Abdeckung anzeigen“, öffnen, auf seine Schaltfläche zum Neuladen klicken und dann die Seite benutzen. Es misst, was während der Aufzeichnung nicht gebraucht wurde, nicht, was unnütz ist: Auf den vier erfassten Websites werden 61 bis 91 % des Codes auf der Startseite nicht gebraucht. Der Hebel sind die großen Blöcke, die für **alle** Besuchenden unnütz sind, etwa eine Bibliothek, die nur auf einer anderen Seite gebraucht wird. [webpack-bundle-analyzer](https://github.com/webpack/webpack-bundle-analyzer) oder [rollup-plugin-visualizer](https://github.com/btd/rollup-plugin-visualizer) zeigen, welche Bibliotheken eine Datei enthält.

**7. Bilder finden, die heruntergeladen, aber nicht angezeigt werden**, mit diesem Skript, das nach dem Scrollen der Seite in die Konsole einzufügen ist (auch das Icon der Website erscheint dort; das ist normal):

```js
const angezeigt = new Set();
const merken = (url) => { try { angezeigt.add(new URL(url, document.baseURI).href.split('#')[0]); } catch {} };
for (const el of document.querySelectorAll('*')) {
  if (!el.getClientRects().length || getComputedStyle(el).visibility === 'hidden') continue;
  if (el.currentSrc) merken(el.currentSrc);
  if (el.tagName === 'use') merken(el.getAttribute('href') || el.getAttribute('xlink:href'));
  for (const pseudo of [null, '::before', '::after']) {
    const cs = getComputedStyle(el, pseudo);
    for (const wert of [cs.backgroundImage, cs.maskImage, cs.webkitMaskImage]) {
      for (const m of String(wert).matchAll(/url\("?([^")]+)"?\)/g)) merken(m[1]);
    }
  }
}
const zeilen = performance.getEntriesByType('resource')
  .filter((r) => /\.(avif|webp|png|jpe?g|gif|svg)(\?|#|$)/i.test(r.name) && !angezeigt.has(r.name.split('#')[0]))
  .map((r) => ({datei: r.name.split('/').pop(), KB: r.transferSize ? Math.round(r.transferSize / 100) / 10 : '?'}));
console.table(zeilen);
console.log(`${zeilen.length} heruntergeladene(s) Bild(er) ohne sichtbares Element`);
```

**8. In der Ökodesign-Erklärung dokumentieren.** Zum Beispiel: „Bilder unterhalb des ersten Bildschirms verzögert geladen, nie das Hauptbild. Kartenbibliothek nur auf den Seiten geladen, die eine Karte anzeigen. Kontrolle bei jedem Release: keine heruntergeladene Ressource ohne sichtbares Element oder entsprechende Funktion.“

{{% /tab %}}

{{% tab tabName="Verzögertes Laden" id="Le chargement différé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**Der Browser lädt im Voraus.** Ein Bild mit `loading="lazy"` wird heruntergeladen, wenn es sich dem Bildschirm nähert. Am 30. Oktober 2026 getestet, lädt Chromium 155 alles, was weniger als diesen Abstand unterhalb des Bildschirms liegt, wie es sein [Quellcode](https://chromium.googlesource.com/chromium/src/+/main/third_party/blink/renderer/core/frame/settings.json5) vorsieht:

| Von Chromium geschätzte Verbindung | Bilder | Iframes |
|---|---:|---:|
| 4G und schneller | 1250 px | 2500 px |
| 3G | 2500 px | 3500 px |
| 2G | 6000 px | 6000 px |

Firefox 158 hält sich an etwa 600 Pixel. Auf einer Seite mit zwei oder drei Bildschirmen ändert das Attribut in Chromium also fast nichts.

**Nie beim Hauptbild.** Es würde erst nach den Stylesheets angefordert: in Chromium 155 getestet, 0,65 s nach der Seite statt nach 7 ms. Laut dem [Web Almanac 2025](https://almanac.httparchive.org/en/2025/performance#lcp-lazy-loading) machen 16 bis 17 % der Seiten diesen Fehler.

**Videos und Drittanbieterdienste.** `preload="none"` bei einem Video (siehe [Kriterium 4.1](../../ux-ui/4-1_lecture-automatique/)), eine Fassade für den Player oder die Karte eines Drittanbieterdienstes (siehe die Kriterien [2.10](../../specifications/2-10_services-tiers/) und [4.4](../../ux-ui/4-4_activation-service-tiers/)).

**Im Tab Netzwerk zu prüfen.** Lighthouse kontrolliert das verzögerte Laden seit [Version 13](https://developer.chrome.com/blog/moving-lighthouse-to-insights) nicht mehr: das Gewicht der Seite beim Öffnen und nach vollständigem Scrollen vergleichen.

{{% /tab %}}

{{% tab tabName="Heruntergeladen, aber nicht angezeigt" id="Téléchargé sans être affiché" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Eine Logovariante für den Dunkelmodus oder der Inhalt eines geschlossenen Fensters können heruntergeladen werden, ohne je angezeigt zu werden. Getestet am 30. Oktober 2026, mit demselben Ergebnis in Chromium 155 und Firefox 158:

| Verborgenes Element | Heruntergeladen? |
|---|---|
| `<img>` mit `display: none` oder `visibility: hidden` | Ja |
| `<img loading="lazy">` mit `display: none` | **Nein** |
| CSS-Hintergrundbild eines Elements mit `display: none` | Nein |
| CSS-Hintergrundbild in einer Media Query, die nicht zutrifft | Nein |
| `<picture>` mit mehreren `<source media="…">` | Nur die gewählte Quelle |
| Externes SVG, aufgerufen mit `<use href="…">`, selbst in einem geschlossenen `<dialog>` | **Ja** |

Daraus folgen drei Regeln:

- eine Variante, die sich per Media Query erkennen lässt (Dunkelmodus, Bildschirmbreite): `<picture>` und `media`;
- ein mit `display: none` verborgenes Bild: `loading="lazy"`;
- ein selten geöffnetes Fenster: seinen Inhalt beim Öffnen einfügen.

Beispiel: Das geschlossene Fenster „Anzeigeeinstellungen“ des DSFR ruft seine drei Piktogramme mit `<use href>` auf. Alle Besuchenden laden sie herunter: 11,5 KB auf der Website des RGESN, 22,2 KB bei SPOTE.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Im Themenbereich Frontend des [GR491](https://gr491.isit-europe.org/en/) (INR):

- Die [Empfehlung Nr. 9](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) fragt: [„Bringt Lazy Loading einen Gewinn (Gewicht der Seite, CPU-Ressource)?“](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-when-loading-the-service-on-the-user-5657e6) Sie meint, es wirke, „ohne das geladene Volumen wirklich zu verringern“. Es verringert es jedoch bei allen Besuchenden, die nicht die ganze Seite scrollen: 528 KB beim Kunstmuseum Nantes;
- die [Empfehlung Nr. 3](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) enthält zwei Kriterien mit Priorität **High**: [„Erlauben die verwendeten Bibliotheken, nur die tatsächlich nützlichen Komponenten zu übernehmen?“](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-very-often-components-from-public-libraries--4f3e4c) und [„Werden nicht verwendete Abhängigkeiten ermittelt und entfernt?“](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-dependency-trees-provide-the-mapping-of-components-2dac91), zu kontrollieren mit „{{< lang en >}}CHROME : console / coverage{{< /lang >}}“.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet Kriterium 6.5 sechs Blätter zu:

- [**RWEB 0051 – „Lazy Loading verwenden“**](https://rweb.greenit.fr/en/fiches/RWEB_0051-use-lazy-loading) (mit **5/5** bei den Umweltauswirkungen und **5/5** bei der Priorität bewertet): `loading="lazy"` bei Bildern und iframes „unterhalb des sichtbaren Bereichs“;
- [**RWEB 0046 – „Daten oder Code nur laden, wenn es unerlässlich ist“**](https://rweb.greenit.fr/en/fiches/RWEB_0046-only-load-datacode-when-necessary): kein `preload`, `prefetch` oder `preconnect` für eine Ressource, die „nur unter bestimmten Bedingungen verwendet“ wird;
- [**RWEB 0015 – „Nur die unverzichtbaren Teile von JavaScript-Bibliotheken und CSS-Frameworks verwenden“**](https://rweb.greenit.fr/en/fiches/RWEB_0015-only-use-required-parts-of-javascript-libraries-and-css-frameworks) (mit **4/5** bei den Umweltauswirkungen und **5/5** bei der Priorität bewertet). Die durch die „slim“-Version von jQuery eingesparten „17 KB“ sind unkomprimiert: Mit gzip beträgt der Unterschied nur 6 KB;
- [**RWEB 0035 – „Die Zahl der CSS-Dateien begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0035-limit-the-number-of-css) (mit **4/5** bei den Umweltauswirkungen und **5/5** bei der Priorität bewertet): ein Stylesheet pro Media Query, das der Browser „herabstuft“. Er lädt es trotzdem herunter: In Chromium 155 und Firefox 158 wird ein Stylesheet `media="print"` bei jedem Laden heruntergeladen;
- [**RWEB 0069 – „In einem CMS das Theme gut wählen und die Erweiterungen begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0069-choose-your-theme-carefully-and-limit-the-number-of-extensions-in-a-cms) und [**RWEB 0022 – „Eine maßgeschneiderte Entwicklung einem CMS vorziehen“**](https://rweb.greenit.fr/en/fiches/RWEB_0022-prefer-custom-solutions-to-cms), denn „jede Erweiterung fügt ihre Daten in der Datenbank, ihre CSS- und JavaScript-Dateien hinzu“. Für WordPress rät das [RWP](https://rwp.greenit.fr/) (auf Französisch), ungenutzte Erweiterungen zu löschen ([RWP 3.05](https://rwp.greenit.fr/fr/fiches/RWP_3.05-limiter-le-nombre-d_extensions), auf Französisch) und schon bei der Installation zu entfernen, was nicht gebraucht wird, etwa das auf jeder Seite ergänzte Emoji-Skript ([RWP 1.02](https://rwp.greenit.fr/fr/fiches/RWP_1.02-nettoyer-des-l-installation), auf Französisch, dessen Code für Farbverläufe eine seit WordPress 6.3 veraltete Funktion verwendet).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques behandelt das Thema in drei Rubriken:

- [**7.1 Bilder**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images): „Das Laden der Bilder verzögern“ mit `loading="lazy"`, aber nie das der beim Öffnen sichtbaren, die es verlangsamt;
- [**7.2 Videos und Ton**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio): ein HTML5-Player, der „das Video erst lädt, wenn die Nutzenden auf die Schaltfläche Play drücken“. Das stimmt nur mit `preload="none"`: Andernfalls liest Chromium Anfang und Ende der Datei vor jedem Klick;
- [**7.5 Plugins und Widgets**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party): „Müssen alle Nutzenden die Karte laden?“ Die Frage gilt auch für ihren Code, wie DiaLog zeigt.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026):

- [**„{{< lang en >}}Modularize bandwidth-heavy components{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#modularize-bandwidth-heavy-components): Module, „{{< lang en >}}that load only when needed{{< /lang >}}“, ohne übertriebene Aufteilung, denn diese „{{< lang en >}}can increase overhead, reduce caching efficiency{{< /lang >}}“;
- [**„{{< lang en >}}Minify and remove unused code{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#minify-and-remove-unused-code): „{{< lang en >}}Identify and remove unused or dead code{{< /lang >}}“;
- [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) und [**„{{< lang en >}}Address unsustainable practices in your supply chain as if they were your own{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own): eine Fassade für schwere Medien und Inhalte Dritter.

Vorsicht beim Beispiel von [**„{{< lang en >}}Defer the loading of non-critical resources{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#defer-the-loading-of-non-critical-resources): Sein `<link rel="prefetch">` lässt alle Besuchenden eine Seite herunterladen, ob sie sie öffnen oder nicht. Die Stufe `conservative` der Speculation Rules, die [WordPress 6.8](https://make.wordpress.org/core/2025/03/06/speculative-loading-in-6-8/) verwendet, lädt erst zu Beginn des Klicks vorab.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Vier Startseiten wurden am 30. Oktober 2026 in Chromium 155 erfasst, ohne Cache und ohne Cookie-Einwilligung, auf einem Bildschirm mit 1366 × 768 Pixeln, danach nach vollständigem Scrollen. Der nicht verwendete Code wurde so gemessen wie im Panel Abdeckung.

| Website | Gewicht beim Laden | Durch Scrollen hinzugekommen | JavaScript: übertragen, nicht ausgeführt | CSS: übertragen, nicht verwendet |
|---|---:|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | 1042 KB | 132 KB | 536 KB, 66 % | 71 KB, 79 % |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/) (auf Französisch) | 1475 KB | 528 KB | 228 KB, 67 % | 89 KB, 86 % |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | 1038 KB | 0 | 194 KB, 76 % | 150 KB, 91 % |
| [Website des RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (auf Französisch) | 595 KB | 0 | 65 KB, 61 % | 138 KB, 91 % |

Diese Anteile sind üblich (siehe Schritt 6 im Tab [„Umsetzung“](#complement-mise-en-oeuvre)); die folgenden Feststellungen betreffen, was keinem der Besuchenden nützt.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt das Kriterium als **„Erfüllt“**. Seine Startseite, die keine Karte enthält, lädt jedoch MapLibre GL JS herunter, die Kartenbibliothek (komprimiert 276 KB): Im [Quellcode](https://github.com/MTES-MCT/dialog) importieren sie vier Stimulus-Controller ohne den Kommentar `stimulusFetch: 'lazy'`. Sie verzögert zu laden, würde die Startseite unter das Budget von 900 KB bringen, das sich DiaLog gesetzt hat (siehe [Kriterium 6.1](../6-1_poids-requetes-ecran/)).

**Das Kunstmuseum Nantes** führt das Kriterium in seiner [Ökodesign-Erklärung](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) als **„In Prüfung“**. Sein verzögertes Laden ist wirksam: 528 KB an Bildern werden erst beim Scrollen heruntergeladen. Aber das Hauptbild (628 KB) trägt `loading="lazy"` neben `fetchpriority="high"`: Es wird erst nach 0,28 s angefordert, nach dem Stylesheet.

**SPOTE** verwendet kein verzögertes Laden: Vier Bilder (350 KB, ein Drittel der Seite), die mehr als 2000 Pixel vom Seitenanfang entfernt sind, werden beim Öffnen heruntergeladen. Die Website lädt auch zwei Versionen des JavaScripts des DSFR, 1.12.1 und 1.14.2.

**Die Website des RGESN** lädt ihr weißes Logo für den Dunkelmodus herunter (10,9 KB), das im Hellmodus verborgen ist, sowie die Piktogramme des Fensters „Anzeigeeinstellungen“. Ihr Stylesheet `utility.min.css` (41 KB), das die Klassen der 1038 Icons des DSFR enthält, wird nur zu 0,2 % verwendet. Die Versionen `.main` des DSFR würden ihr komprimiert 38 KB ersparen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

- [Kriterium 6.1](../6-1_poids-requetes-ecran/) (maximales Gewicht und Anfragelimit pro Bildschirm): 6.5 ergänzt die Hebel dieses Budgets; Cache ([6.2](../6-2_cache-navigateur/)), Komprimierung ([6.3](../6-3_compression-ressources/)) und Verkleinerung ([6.4](../6-4_dimensions-images/)) machen eine Ressource leichter, 6.5 entfernt sie;
- [Kriterium 4.1](../../ux-ui/4-1_lecture-automatique/) (Abschalten von Autoplay): `preload="none"` für Videos und Ton;
- [Kriterium 4.2](../../ux-ui/4-2_defilement-infini/) (kein Endlos-Scrollen): Seitennummerierung statt Endlos-Scrollen;
- die Kriterien [2.10](../../specifications/2-10_services-tiers/) (Umweltauswirkungen der Drittanbieterdienste) und [4.4](../../ux-ui/4-4_activation-service-tiers/) (Entscheidung der Nutzenden über die Aktivierung eines Drittanbieterdienstes): die Fassade für Drittanbieterdienste;
- die Kriterien [2.9](../../specifications/2-9_composants-interface/) (fertige Oberflächenkomponenten) und [3.1](../../architecture/3-1_architecture-composants/) (Architektur, Ressourcen und Komponenten nach Ökodesign): vor der Entwicklung modulare Bibliotheken wählen.

{{% /tab %}}
{{< /tabs >}}
