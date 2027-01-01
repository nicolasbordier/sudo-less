---
weight: 900
title: "1.9 - Standardisierte und interoperable Technologien"
description: "Kriterium 1.9 des RGESN: warum standardisierte und interoperable Technologien (Web statt nativ) vorzuziehen sind, um der Obsoleszenz von Endgeräten entgegenzuwirken."
icon: "integration_instructions"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Wurde der digitale Dienst mit standardisierten, interoperablen Technologien statt mit spezifischen, geschlossenen Technologien entwickelt?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.9/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Strategie |
| **Kriterium** | 1.9 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | IT-Leitung, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.9/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ziel ist es, **der softwarebedingten Obsoleszenz von Geräten entgegenzuwirken**. Jeder digitale Dienst, der darauf achtet, **möglichst stabil und langfristig beständig** zu sein, ermöglicht es, Endgeräte länger zu nutzen.

Typischerweise können **neue Programmierschnittstellen (APIs)** oder **neue Standards, die ältere Endgeräte nicht unterstützen**, eine schnelle Obsoleszenz der Endgeräte begünstigen. Daher ist die **Interoperabilität der Standards** ein Mittel, um deren Nutzungs- und Lebensdauer zu verlängern. Ebenso benötigen **native Apps** möglicherweise die neuesten Versionen des Betriebssystems (OS) oder sogar die neuesten Geräte, was zur Obsoleszenz der Hardware führt.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

**Weit vor der Entwicklung** prüfen, ob sich der Dienst mit **Standardtechnologien** (zum Beispiel Web statt nativer Apps) gestalten lässt, um den Bedarf der Nutzenden und der Fachbereiche zu decken. Außerdem ist sicherzustellen, dass die **verwendeten APIs standardisiert und gut unterstützt sind** (zum Beispiel JavaScript-APIs in Webbrowsern).

Interoperable Technologien helfen, **softwarebedingter Obsoleszenz** entgegenzuwirken. Ebenso behält man die Kontrolle über die Wartung des verwendeten Codes, wenn man seinen Dienst aus **Open-Source-Komponenten** aufbaut; das verbessert die Langlebigkeit des Codes und verringert das Risiko, dass Software die Hardware veralten lässt.

Ist eine **native App notwendig** (zum Beispiel, wenn der digitale Dienst besonders sensible Daten verarbeiten muss), sicherstellen, dass sie Standards verwendet, die **mit den wichtigsten Betriebssystemen kompatibel** sind.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Prüfen, ob der digitale Dienst **über ein und dieselbe Oberfläche auf allen relevanten Endgeräten nutzbar** ist (zum Beispiel: eine Web-App). Ist der digitale Dienst eine native App, ist zu bewerten, ob die **Entscheidung für eine native App notwendig** war: technische Zwänge, klar abgegrenzte Zielhardware?

Das Kriterium ist **erfüllt**, wenn der Dienst auf **interoperablen Standards** beruht, **die den wichtigsten Ökosystemen gemeinsam sind** (Endgeräte, Betriebssysteme, Browser ...).

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung

**1. Den Baseline-Status einer API prüfen, bevor sie eingesetzt wird.** Die W3C WebDX Community Group veröffentlicht den Status aller Webfunktionen im Paket [web-features](https://github.com/web-platform-dx/web-features), das sich ohne Node.js lesen lässt:

```sh
curl -sL https://cdn.jsdelivr.net/npm/web-features/data.json -o web-features.json
for f in intl structured-clone share; do
  jq -r --arg f "$f" '.features[$f].status | "\($f) : \(.baseline) \(.baseline_high_date // "")"' web-features.json
done
```

```
intl : high 2020-03-28
structured-clone : high 2024-09-14
share : false
```

`high`, `low` und `false` entsprechen den Status „{{< lang en >}}Widely available{{< /lang >}}“ (seit dem angegebenen Datum), „{{< lang en >}}Newly available{{< /lang >}}“ und „Limited“, die im Tab [„Werkzeuge“](#complement-outils) definiert sind. Getestet am 30. Oktober 2026 mit web-features 3.44.0. Um den gesamten Code auf einmal zu prüfen, vergleicht eslint-plugin-compat, vorgestellt in [Kriterium 2.4](../../specifications/2-4_anciennes-versions-os/), die verwendeten APIs mit der Liste der angestrebten Browser.

**2. Eine Bibliothek durch eine Standard-API ersetzen**, im Sinne der Empfehlung Nr. 3 des GR491 (Tab [„INR - GR491“](#sources-inr-gr491)):

| Bedarf | Gängige Bibliothek | Standard-API | Widely available seit |
|---|---|---|---|
| Daten und Zahlen formatieren | Moment.js, Numeral.js | `Intl` | März 2020 |
| Abbrechbare HTTP-Anfragen | Axios | `fetch()` und `AbortController` | September 2021 |
| Ein Objekt tief kopieren | `cloneDeep` von Lodash | `structuredClone()` | September 2024 |

Zu Oberflächenkomponenten (`<dialog>`, `<details>` …) siehe [Kriterium 4.5](../../ux-ui/4-5_composants-natifs/).

**3. Die Funktion erkennen, nicht den Browser**, wenn eine API noch „Limited“ ist. `navigator.share()` öffnet das Teilen-Menü des Systems, existiert aber nicht überall. Der Link funktioniert für alle; das Systemmenü ersetzt ihn, wo es vorhanden ist:

```html
<a id="teilen" href="mailto:?body=https://beispiel.de/merkblatt">Per E-Mail teilen</a>
<script>
  if ('share' in navigator) {
    document.querySelector('#teilen').addEventListener('click', (e) => {
      e.preventDefault();
      navigator.share({ title: document.title, url: location.href });
    });
  }
</script>
```

Getestet am 30. Oktober 2026 in Chromium 155 unter Linux, das `navigator.share` nicht hat: Der Link bleibt ein einfacher Link. Mit einem simulierten `navigator.share` ruft der Klick das Teilen mit Titel und Adresse der Seite auf.

**4. Bei einer nativen App** diese Entscheidung in der Erklärung begründen (technischer Zwang, klar abgegrenzte Zielhardware), wie es die Prüfmethode verlangt, mit den Mindestversionen von Android und iOS (siehe den Tab [„Werkzeuge“](#complement-outils)).

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die gewählten Standards (HTML, CSS, JavaScript-APIs mit Status „{{< lang en >}}Widely available{{< /lang >}}“), die Ausnahmen und ihre Ausweichlösung.

{{% /tab %}}

{{% tab tabName="Werkzeuge" id="Outils" %}}

Betroffene Rollen: Entwicklung

Um konkret zu prüfen, ob eine API oder eine Webfunktion „standardisiert und gut unterstützt“ ist, bevor man sie einsetzt:

- [**Baseline**](https://web.dev/baseline) (branchenübergreifende Initiative der W3C WebDX Community Group, unterstützt von Google, Microsoft, Apple und Mozilla) gibt für jede Webfunktion ein einheitliches, normiertes Urteil ab: **Widely available** (seit mindestens 2,5 Jahren von allen großen Browsern unterstützt), **Newly available** (neu, auf alten Endgeräten noch nicht verlässlich) oder **Limited** (teilweise unterstützt). Dieser Status ist direkt auf den Seiten der [MDN Web Docs](https://developer.mozilla.org/) und auf [Can I Use](https://caniuse.com/) zu sehen.
- Eine **Web-App** (oder auch eine [Progressive Web App](https://web.dev/learn/pwa/progressive-web-apps)) bleibt von ihrer Bauart her der direkteste Weg, das Kriterium zu erfüllen: eine einzige HTML/CSS/JS-Codebasis, von Haus aus interoperabel zwischen Betriebssystemen und Endgeräten, ohne App-Store und ohne vorgeschriebene Mindestversion des Betriebssystems. Zwei bezifferte Praxisbeispiele bestätigen das (siehe die [„Praxisbeispiele“](#plus-loin-retours-dexperience)).

Für Mobilgeräte drei ergänzende Anhaltspunkte:

- [**Can I Use**](https://caniuse.com/) und **Baseline** decken auch mobile Browser ab (Chrome Android, Safari iOS, Samsung Internet): Eine Funktion mit Status „{{< lang en >}}Widely available{{< /lang >}}“ ist es auch auf Mobilgeräten, nicht nur auf dem Desktop.
- **Android System WebView**, die Rendering-Engine der Apps mit eingebetteten Webinhalten, wird seit Android 5 (2014) **über den Play Store unabhängig von der Android-Version** aktualisiert – ein konkretes Argument für eingebettete Webinhalte: Ein Telefon, das auf einer alten Android-Version festsitzt, behält eine aktuelle Rendering-Engine, anders als bei nativen APIs, die mit der Systemversion eingefroren sind, allerdings nur, solange Google diese Version unterstützt. Seit Version 139 (August 2025) setzt der Code von Chromium, auf dem Chrome und WebView beruhen, mindestens Android 10 voraus ([Chromium](https://groups.google.com/a/chromium.org/g/chromium-dev/c/vEZz0721rUY)).
- [**PWABuilder**](https://www.pwabuilder.com/) (Microsoft, Open Source) verpackt eine bestehende Progressive Web App als installierbare App für den Play Store, über [Bubblewrap](https://github.com/GoogleChromeLabs/bubblewrap), und für den App Store – nützlich, wenn eine Präsenz im App-Store verlangt ist, ohne auf eine einzige, interoperable Web-Codebasis zu verzichten.

Bleibt eine wirklich native App nötig, sollten `minSdkVersion` (Android) und die iOS-Mindestversion nicht höher angesetzt werden, als es technisch unbedingt nötig ist: Jede ohne Begründung angehobene Stufe schließt ältere Endgeräte sofort vom Dienst aus, entgegen dem Ziel des Kriteriums.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

Kriterium 1.9 des RGESN entspricht direkt der [Empfehlung Nr. 4 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) des [GR491](https://gr491.isit-europe.org/en/) (INR): „Obsoleszenzeffekte verringern“, deren erstes Kriterium als **„Unverzichtbar“** eingestuft ist. Sie geht über die Wahl zwischen Web und nativ hinaus:

- **Abwärtskompatibilität**: Ist der angestrebte Bereich der Abwärtskompatibilität ausdrücklich festgelegt?
- **Leichte Version**: Gibt es eine leichtere Version des Dienstes für alte Geräte oder eingeschränkte Verbindungen?
- **Künftige Kompatibilität**: Bleiben ältere Geräte kompatibel, und in welchen Grenzen?

Die [Empfehlung Nr. 3](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) („Umgebungen und Werkzeuge verwenden, mit denen sich die Auswirkungen begrenzen lassen“) desselben Themenbereichs ergänzt ein direkt umsetzbares Kriterium: Könnte die gewünschte Funktion durch eine **native Fähigkeit des Browsers** abgedeckt werden statt durch eine externe Abhängigkeit?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C verlangen in [**„{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), die unterstützten Endgeräte, Systeme und Browser mit ihren Versionsbereichen zu dokumentieren und diese Kompatibilität „{{< lang en >}}for as long as reasonably possible{{< /lang >}}“ aufrechtzuerhalten. Sie verlangen außerdem, den Dienst bei langsamen oder instabilen Verbindungen und auf alten oder leistungsschwachen Endgeräten zu testen, wie die Kriterien [2.2](../../specifications/2-2_anciens-terminaux/) und [2.3](../../specifications/2-3_connexion-bas-debit/).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) erfüllt dieses Kriterium mit einer einfachen, direkt übertragbaren Begründung: „Der digitale Dienst ist eine Webanwendung, die auf interoperablen Standards beruht, die den wichtigsten Ökosystemen (Endgeräte, Betriebssysteme, Browser …) gemeinsam sind.“

Dieser Fall zeigt die Logik des Kriteriums gut: Anders als bei anderen Kriterien dieses Themenbereichs (1.7, 1.8), die eigenen Aufwand erfordern, ergibt sich Kriterium 1.9 fast von selbst, wenn **von Anfang an eine standardkonforme Webarchitektur** gewählt wird – während eine native App im Nachhinein verlangt, diese Entscheidung zu begründen und ihre Kompatibilitätsgrenzen in der Ökodesign-Erklärung zu dokumentieren.

Zwei bezifferte Praxisbeispiele, von den Entwicklungsteams selbst dokumentiert, bestätigen, wie viel leichter und kompatibler eine Web-App ist:

- [**Twitter Lite**](https://web.dev/case-studies/twitter) (2017): Die PWA war nur **600 KB** groß, gegenüber **23,5 MB** für die entsprechende native Android-App – 1 bis 3 % ihrer Größe –, mit einer um 30 % kürzeren mittleren Ladezeit für angemeldete Nutzende und bis zu 70 % weniger Daten dank optimierter Bilder.
- [**Uber (m.uber.com)**](https://www.uber.com/GB/en/blog/m-uber/) (2017): auf nur **50 KB** ausgelegt, um auch in 2G-Netzen nutzbar zu bleiben; das Entwicklungsteam beschreibt sie als „{{< lang en >}}compatible with all modern browsers{{< /lang >}}“, mit einem Erlebnis nahe an der App auf Einstiegsgeräten, „{{< lang en >}}including those not supported by our native client{{< /lang >}}“. Das ist das direkteste Beispiel für den Gewinn an Abwärtskompatibilität, den dieses Kriterium anstrebt.

Noch radikaler treibt [Low-tech Magazine](https://solar.lowtechmagazine.com/2018/09/how-to-build-a-low-tech-website/) dieselbe Logik technischer Suffizienz auf die Spitze und bleibt dabei bei offenen Standards: **statische** Website (keine Erzeugung bei jedem Besuch), kein JavaScript-Framework, auf ein Minimum reduzierte Bilder, kein Logo, kein Video, keine Cookies und keine Werbung. Die Website läuft sogar auf einem **zu 100 % mit Solarenergie betriebenen Server** – ihre Verfügbarkeit hängt also vom Sonnenschein ab, was offen vertreten statt verborgen wird (Quelle: [ADEME, Bestandsaufnahme und Perspektiven von Low-Tech-Ansätzen – Blatt „Digitales“](https://librairie.ademe.fr/economie-circulaire-et-dechets/5421-demarches-low-tech.html), 2021, auf Französisch).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

- [Kriterium 1.8](../1-8_efforts-open-source/) (Open Source): offene Technologien, die alle warten können;
- [Kriterium 1.10](../1-10_api-materiel/) (offene APIs für Hardware): dokumentierte Schnittstellen für Hardware;
- [Kriterium 2.4](../../specifications/2-4_anciennes-versions-os/) (alte OS- und Browserversionen): Die Standards werden von alten Versionen weiter unterstützt;
- [Kriterium 4.5](../../ux-ui/4-5_composants-natifs/) (native Komponenten): die Standardkomponenten des Browsers oder des Systems.

{{% /tab %}}
{{< /tabs >}}
