---
weight: 500
title: "2.5 - Anzeigegeräte"
description: "Kriterium 2.5 des RGESN: warum und wie ein digitaler Dienst an verschiedene Arten von Anzeigegeräten angepasst wird (Responsive Design), um die Erneuerung von Hardware zu begrenzen."
icon: "responsive_layout"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Passt sich der digitale Dienst an verschiedene Arten von Anzeigegeräten an?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.5 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Benutzeroberfläche auf einem Bildschirm anbietet |
| **Betroffene Rollen** | Entwicklung, IT-Leitung, Design |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.5/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Der digitale Dienst sollte dazu beitragen, **den Kauf neuer Endgeräte zu begrenzen**, indem er auf Geräten mit **unterschiedlichen Bildschirmgrößen** funktioniert, auch auf den kleinsten (zum Beispiel alten Smartphones). Kann sich ein digitaler Dienst an Bildschirme mit geringer Auflösung anpassen, hilft das, der **softwarebedingten Obsoleszenz der Geräte** entgegenzuwirken.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Nur sofern anwendbar, die Oberfläche des digitalen Dienstes **an die Bildschirmgröße anpassbar machen, ohne die Nutzbarkeit zu beeinträchtigen** („{{< lang en >}}responsive design{{< /lang >}}“).

Damit nicht immer mehr Endgeräte nötig sind, um auf verschiedene Dienste zuzugreifen, sollten digitale Dienste **adaptiv** sein und auf dem kleinen Bildschirm eines Mobilgeräts ebenso einwandfrei erscheinen wie auf dem großen Bildschirm eines PCs. Es ist besser, den **digitalen Dienst nicht** mit einer eigenen Version für jedes Endgerät **zu verdoppeln**. Außerdem sollten Menüs **per Touch ebenso nutzbar sein wie über eine Tastatur**.

Wo es sinnvoll ist, kann es zu einer sparsameren Oberfläche führen, zuerst das Design der mobilen Version zu entwickeln (**mobile first**).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die kritischen Funktionen des digitalen Dienstes in verschiedenen Anzeigegrößen testen (Desktop-Computer, Tablet und Mobilgerät):

- Der Dienst muss seine Darstellung dynamisch an die Bildschirmgröße anpassen („{{< lang en >}}responsive web design{{< /lang >}}“).
- Prüfen, dass die verschiedenen Menükomponenten über jede Art von Oberfläche zugänglich sind, per Touch oder nicht, mit oder ohne Maus.
- Sicherstellen, dass der Dienst in einem Anzeigebereich von **1200 Pixeln Breite** vollständig dargestellt wird (das entspricht der Auflösung üblicher 17-Zoll-Computerbildschirme im Format 5/4, wobei 80 Pixel auf eine Startleiste entfallen).
- Bei Oberflächen, die kein Scrollen von oben nach unten erlauben, prüfen, dass der Dienst in einem Anzeigebereich von **720 Pixeln Höhe** vollständig dargestellt wird (das entspricht der Auflösung von Computerbildschirmen mit 800 Pixeln Höhe, wobei 80 Pixel auf eine Startleiste entfallen).

Das Kriterium ist **erfüllt**, wenn die genannten Bedingungen erfüllt sind. Die durchgeführten Tests sind in der **Ökodesign-Erklärung** zu dokumentieren.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Design

**1. Die zu testenden Größen auflisten**, nach der Prüfmethode und den Endgeräten des [Kriteriums 2.1](../2-1_profils-materiels/#complement-mise-en-oeuvre):

| Breite × Höhe | Wofür sie steht | Was geprüft wird |
|---|---|---|
| 320 × 568 px | kleines Smartphone, Breite aus [RGAA-Kriterium 10.11](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.11) (auf Französisch) | kein horizontales Scrollen, Menüs per Touch nutzbar |
| 768 × 1024 px | Tablet im Hochformat | mittleres Layout |
| 1200 × 720 px | Schwellenwert der Prüfmethode (17-Zoll-Bildschirm, Startleiste abgezogen) | vollständige Darstellung, ohne vertikales Scrollen bei Oberflächen, die keines vorsehen |

**2. Die Prüfung auf Überlauf automatisieren**, mit Playwright, das der Tab [„Testwerkzeuge“](#complement-outils-de-test) nennt. Dieser Test, mit `baseURL` in der Konfiguration, schlägt fehl, wenn die Seite in einer der Größen horizontal scrollt:

```js
// tests/anzeige.spec.js
const { test, expect } = require('@playwright/test');

for (const [breite, hoehe] of [[320, 568], [768, 1024], [1200, 720]]) {
  test(`Anzeige bei ${breite} px`, async ({ page }) => {
    await page.setViewportSize({ width: breite, height: hoehe });
    await page.goto('/');
    const deborde = await page.evaluate(() =>
      document.documentElement.scrollWidth > document.documentElement.clientWidth);
    expect(deborde).toBe(false);
  });
}
```

Die Bedingung wurde am 12. Dezember 2026 in Chromium 158 auf drei öffentlichen Seiten geprüft (DiaLog, code.gouv.fr und service-public.gouv.fr): Keine läuft bei 320 oder 1200 px über. Ein `overflow-x: hidden` auf `body` verdeckt den Überlauf, ohne ihn zu beheben: Der Test besteht, obwohl Inhalt abgeschnitten ist. Ein Screenshot in jeder Größe bleibt daher nützlich.

**3. Die Menüs mit Tastatur und Touch prüfen**, wie es die Prüfmethode ebenfalls verlangt. Mit der Tastatur: jeden Eintrag mit `Tab` erreichen, mit `Enter` öffnen, mit `Esc` schließen. Per Touch: Playwright simuliert einen Touchscreen mit `test.use({ hasTouch: true })` und `locator.tap()`. Ein Untermenü, das sich nur beim Überfahren mit der Maus öffnet, funktioniert weder mit dem Finger noch mit der Tastatur.

**4. Bei einer Oberfläche ohne Scrollen** (Dashboard, Vollbildanwendung) bei 1200 × 720 px prüfen, dass die wichtigsten Bedienelemente sichtbar bleiben, zum Beispiel mit `await expect(page.getByRole('button', { name: 'Bestätigen' })).toBeInViewport()`.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die getesteten Größen, die verwendeten Browser und echten Endgeräte und das Ergebnis jedes Tests, wie es die Prüfmethode verlangt.

{{% /tab %}}

{{% tab tabName="UX-Muster" id="Patterns UX" %}}

Betroffene Rollen: Design, Entwicklung

Mit bewährten Navigationsmustern lässt sich „{{< lang en >}}mobile first{{< /lang >}}“ gestalten, ohne die Oberfläche für jedes Endgerät zu verdoppeln:

- **[Priority+](https://bradfrost.com/blog/post/revisiting-the-priority-pattern/)** (Brad Frost): nur die wichtigsten Navigationslinks anzeigen und den Rest hinter einer Schaltfläche „Mehr“ zusammenfassen – die Zahl der sichtbaren Links steigt automatisch mit dem verfügbaren Platz, ohne das Menü je nach Bildschirmgröße zu verdoppeln. Reales Beispiel: die Rubrikennavigation auf der Website des Guardian.
- **Tab-Leiste / Navigations-Hub** statt **Hamburger-Menü**, wann immer möglich: Laut einer [Studie der Nielsen Norman Group](https://www.nngroup.com/articles/hamburger-menus/) (2016) verringert eine hinter einem Symbol versteckte Navigation deren Auffindbarkeit um mehr als 20 % gegenüber einer sichtbaren oder teilweise sichtbaren Navigation – ein Nachteil, der gegen den Platzgewinn abzuwägen ist, vor allem auf den kleinen Endgeräten, um die es diesem Kriterium geht.
- **Ausreichend große Touch-Ziele**: im Web mindestens 24 × 24 CSS-px für jedes anklickbare Element, nach [Erfolgskriterium 2.5.8 der WCAG 2.2](https://www.w3.org/TR/WCAG22/#target-size-minimum) (Stufe AA); in nativen Apps 44 × 44 Punkte unter iOS ([Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines)) und 48 × 48 dp unter Android ([Empfehlungen zur Barrierefreiheit von Android](https://developer.android.com/guide/topics/ui/accessibility/apps#large-controls)). Das ist eine direkte Voraussetzung für die Forderung des Kriteriums, dass „Menüs per Touch ebenso nutzbar sind wie über eine Tastatur“.

{{% /tab %}}

{{% tab tabName="Frontend-Techniken" id="Techniques Front" %}}

Betroffene Rollen: Entwicklung

Bei der Implementierung helfen vier Techniken, eine wirklich adaptive Website zu bauen, statt Korrekturen für einzelne Endgeräte anzuhäufen:

- **Media Queries mit Mobile First** (`min-width`): zuerst das Basis-CSS für den kleinen Bildschirm schreiben und dann schrittweise für größere Bildschirme erweitern, statt umgekehrt (`max-width` ausgehend vom Desktop). Der kleine Bildschirm wendet dann nur die Basisregeln an und muss keine für den Desktop gedachten Regeln aufheben. Das Stylesheet wird allerdings unabhängig von der Bildschirmgröße vollständig heruntergeladen: Media Queries verringern die Übertragung nicht.
- **Relative Einheiten und flexible Layouts** (`%`, `rem`, `clamp()`, Flexbox, CSS Grid) statt fester Pixelmaße: Der Inhalt ordnet sich von selbst nach dem verfügbaren Platz an, ohne dass die Regeln für jede neue Breitenstufe verdoppelt werden.
- **[Responsive Bilder](https://developer.mozilla.org/de/docs/Web/HTML/Guides/Responsive_images)** (`srcset`, `sizes`, `<picture>`): ein für den tatsächlichen Bildschirm passendes Bild ausliefern statt eines einzigen schweren Bildes für alle Endgeräte – ein Bandbreitengewinn, der direkt der in [Kriterium 2.3](../2-3_connexion-bas-debit/) angestrebten Sparsamkeit entspricht.
- Das Tag **[`meta viewport`](https://developer.mozilla.org/de/docs/Web/HTML/Viewport_meta_tag)** (`<meta name="viewport" content="width=device-width, initial-scale=1">`) bleibt eine technische Voraussetzung: Ohne es zeigt ein mobiler Browser standardmäßig eine verkleinerte, für den Desktop gedachte Seite an, und die Media Queries bleiben wirkungslos.

**[Container Queries](https://developer.mozilla.org/de/docs/Web/CSS/Guides/Containment/Container_queries)** passen eine Komponente an die Größe ihres Containers statt an die des Bildschirms an, was bei Komponenten nützt, die in verschiedenen Umgebungen wiederverwendet werden (Seitenleiste, volle Breite). Alle wichtigen Browser beherrschen sie seit Februar 2023 (Firefox 110), also alle Versionen, die [Kriterium 2.4](../2-4_anciennes-versions-os/) verlangt.

{{% /tab %}}

{{% tab tabName="Testwerkzeuge" id="Outils de test" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Um die bezifferten Schwellenwerte des Kriteriums konkret zu prüfen (1200 px Breite, 720 px Höhe):

- Der **Responsive-Modus der Entwicklerwerkzeuge** (Chrome, Firefox, Edge – kostenlos) simuliert lokal jede Bildschirmgröße, auch die genauen Schwellenwerte des Kriteriums.
- Um **diesen Test in CI/CD zu automatisieren**, läuft der [Playwright](https://playwright.dev/)-Test aus Schritt 2 der [„Umsetzung“](#complement-mise-en-oeuvre) bei jedem Pull Request.
- [BrowserStack](https://www.browserstack.com/) (kostenpflichtig) ergänzt diese automatisierten Tests um eine manuelle Prüfung auf echten Endgeräten (Touch, tatsächliche Auflösungen alter Smartphones).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Design, Entwicklung

Das Kapitel [„Mobile First gestalten“](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/5-mobile-first-design) im Leitfaden der Designers Éthiques nennt dieses Kriterium ausdrücklich: „Einen **responsiven** Dienst zu gestalten, der sich also an verschiedene Arten von Anzeigegeräten anpasst, erfüllt Kriterium 2.5“.

Zuerst für Mobilgeräte statt für den Desktop zu gestalten, zwingt das Team, sich von Anfang an auf das Wesentliche zu konzentrieren. Das verringert überflüssige Funktionen ebenso wie den ökologischen Fußabdruck – statt eine für den Desktop gedachte Oberfläche nachträglich an Mobilgeräte anzupassen.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Design, IT-Leitung

Kriterium 2.5 überschneidet sich teilweise mit der [Empfehlung Nr. 3 des Themenbereichs UX-UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=3) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Den digitalen Dienst möglichst vielen Nutzenden verfügbar und zugänglich machen“: Ist eine Strategie für die Kompatibilität mit Endgeräten festgelegt? Sind die Zielversionen (Geräte, OS, Browser) in den Personas angegeben?

Diese Empfehlung geht über das Responsive Design hinaus und verknüpft die Frage mit einem allgemein inklusiven Zugang zum Dienst.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Design, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) behandeln dieses Kriterium in [**„{{< lang en >}}Ensure layouts work for different devices and requirements{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-layouts-work-for-different-devices-and-requirements). Das Erfolgskriterium „Device-adaptable“ verlangt eine Darstellung, die „{{< lang en >}}across devices and screen sizes such as phones, tablets, laptops, desktops, TVs, and emerging platforms{{< /lang >}}“ funktioniert. „{{< lang en >}}Progressive enhancement{{< /lang >}}“ verlangt, von einer HTML-Basis auszugehen, ohne dass die wesentlichen Funktionen von Gestaltung oder Interaktion abhängen, was [Kriterium 2.4](../2-4_anciennes-versions-os/) entspricht.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) ist ein Beispiel für eine **dokumentierte Nichtkonformität**, nicht für einen Erfolg: „Der digitale Webdienst bietet eine Darstellung, die die Größe der Komponenten anpasst, ohne wirklich responsiv zu sein [...] Bei einer Konfiguration von 1200 x 800 ragt die gelbe Komponente ‚Notes‘ horizontal aus dem Fenster heraus [...] Die Komponente ‚Notes‘ wird erst ab etwa 1760 Pixeln korrekt dargestellt, also in einer Konfiguration mit 1080p oder mehr.“

FACE führt dieses Kriterium selbst als „Nicht erfüllt“, genau am Schwellenwert von 1200 Pixeln der Prüfmethode. Es genügt nicht, die Größe der Komponenten anzupassen, wenn eine einzelne Komponente für eine viel größere Breite ausgelegt bleibt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium als „Erfüllt“, mit einem Screenshot für jeden der vier in Firefox getesteten Bildschirme: Fernsehbildschirm LG M2362DP mit 23 Zoll, iPhone SE (320×568), iPad mit iOS 14.7 (1080×810) und MacBook Pro M1 mit 13 Zoll. Keiner entspricht jedoch dem 1200 px breiten Bereich, den die Prüfmethode vorsieht. Unter „Mögliche Weiterentwicklungen“ vermerkt die Erklärung außerdem „Probleme der Barrierefreiheit bei den Menüschaltflächen“ auf Tablets im Hochformat. Dieser Mangel betrifft genau das, was die Prüfmethode verlangt, nämlich mit jeder Art von Oberfläche nutzbare Menüs: Solange er nicht behoben ist, steht er dem Status „Erfüllt“ entgegen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Design

- [Kriterium 2.2](../2-2_anciens-terminaux/) (alte Endgeräte): Kleine Bildschirme gehören oft zu alten Endgeräten;
- [Kriterium 6.4](../../frontend/6-4_dimensions-images/) (Bildabmessungen): Bilder in der Größe des jeweiligen Bildschirms;
- [Kriterium 5.2](../../contenus/5-2_compression-images/) (Komprimierung von Bildern): das Gewicht dieser Bilder;
- [Kriterium 5.3](../../contenus/5-3_definition-videos/) (Auflösung von Videos): eine an die Bildschirmgröße angepasste Auflösung.

{{% /tab %}}
{{< /tabs >}}
