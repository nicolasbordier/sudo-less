---
weight: 200
title: "4.2 - Kein Endlos-Scrollen"
description: "Kriterium 4.2 des RGESN: warum und wie Endlos-Scrollen und Inhaltswände zugunsten einer Seitennummerierung oder des Ladens auf Abruf vermieden werden."
icon: "format_list_numbered"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Zeigt der digitale Dienst ausschließlich Inhalte ohne Endlos-Scrollen an?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.2 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Mensch-Maschine-Interaktion (HMI) umfasst |
| **Betroffene Rollen** | Entwicklung, Design, UX/UI-Design |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.2/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

„Inhaltswände“ gehören zu den Strategien mancher digitaler Plattformen, um Aufmerksamkeit zu binden, und tragen dazu bei, dass der ökologische Fußabdruck digitaler Dienste wächst. Ziel ist es also, weniger digitale Dienste zu gestalten, die auf einem Design als „Inhaltswand“, auf endlosen Listen oder einer endlosen Abfolge von Inhalten beruhen, was die auf der Seite verbrachte Zeit und damit das Gewicht der Seite und die nötigen Ressourcen erhöht.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

„Inhaltswände“, endlose Vorschläge oder eine endlose Abfolge von Inhalten vermeiden, um das Gewicht der genutzten Seite zu verringern und die User Experience zu optimieren.

Eine einfach zu bedienende und dem Nutzungskontext angemessene Navigation einrichten, bei der Inhalte auf Wunsch der Nutzenden geladen werden (zum Beispiel mit einer Schaltfläche „Mehr anzeigen“, mit der sich die Navigation fortsetzen lässt, oder mit einer Seitennummerierung).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn das Design des digitalen Dienstes auf einem dem Nutzungskontext angemessenen Laden der Inhalte auf Abruf beruht (insbesondere mit einer Schaltfläche „Mehr anzeigen“, um die Navigation fortzusetzen, oder mit einer Seitennummerierung) oder vollständig auf einem Bildschirm angezeigt werden kann.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Die beim Scrollen geladenen Listen finden.** Den Tab **Netzwerk** der Entwicklerwerkzeuge öffnen und jede Liste des Dienstes (Artikel, Produkte, Ergebnisse, Newsfeed) durchscrollen, ohne etwas anzuklicken: Jede Anfrage, die dabei erscheint, weist auf Endlos-Scrollen hin. Im Code führen die Schlüsselwörter `IntersectionObserver` oder `scroll` in Verbindung mit einem `fetch`-Aufruf zum selben Ergebnis. Ein Beispiel für einen fiktiven Dienst:

| Liste | Aktueller Mechanismus | Entscheidung |
|---|---|---|
| Blogartikel | Endlos-Scrollen | Seitennummerierung, 10 pro Seite |
| Newsfeed | Endlos-Scrollen | Schaltfläche „Mehr anzeigen“ |
| Suchergebnisse | 10 Ergebnisse, dann Seiten | keine Änderung |
| Kategorienmenü | 8 Einträge, passt auf einen Bildschirm | keine Änderung |

**2. Zwischen Seitennummerierung und „Mehr anzeigen“ wählen.** Die **Seitennummerierung** mit einer URL pro Seite (`?page=2`) eignet sich für Listen, die abschnittsweise gelesen werden: Jede Seite ist ein echter Link, per Tastatur erreichbar und im Verlauf wiederzufinden. Die **Schaltfläche „Mehr anzeigen“** eignet sich, wenn durchgehendes Lesen zählt, wie in einem Newsfeed. In beiden Fällen löst ein Link oder eine Schaltfläche das Laden aus und nicht die Scrollposition.

**3. „Mehr anzeigen“ auf Basis der Seitennummerierung umsetzen.** Der Link funktioniert ohne JavaScript; das Skript macht daraus ein Nachladen an Ort und Stelle:

```html
<ul id="articles"><!-- 10 articles --></ul>
<a id="mehr-anzeigen" href="/artikel?page=2">Mehr Artikel anzeigen</a>
```

```js
const link = document.querySelector('#mehr-anzeigen');
link.addEventListener('click', async (evenement) => {
  evenement.preventDefault();
  const html = await (await fetch(link.href)).text();
  const page = new DOMParser().parseFromString(html, 'text/html');
  const neue = [...page.querySelectorAll('#artikel > li')];
  document.querySelector('#artikel').append(...neue);
  neue[0]?.querySelector('a')?.focus(); // für die Tastaturnavigation
  const naechster = page.querySelector('#mehr-anzeigen');
  if (naechster) link.href = naechster.getAttribute('href'); else link.remove();
});
```

**4. Die Zahl der Elemente pro Seite festlegen**: standardmäßig 10, mit der Wahl, 25 oder 50 anzuzeigen, wie es das Blatt [RWEB 0013](#sources-rweb-greenit) vorschlägt.

**5. In der Erklärung dokumentieren**: jede Liste und ihren Mechanismus. Zum Beispiel: „Die Artikel- und Ergebnislisten sind in Seiten unterteilt (10 Elemente pro Seite). Der Newsfeed lädt über eine Schaltfläche ‚Mehr anzeigen‘. Beim Scrollen wird kein Inhalt geladen.“

{{% /tab %}}
{{% tab tabName="Barrierefreiheit: mehr als Ökodesign" id="Accessibilité : au-delà de l'écoconception" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Endlos-Scrollen ist auch ein Problem für die Barrierefreiheit. Die ständig nachgeladenen Inhalte verhindern, dass der Seitenfuß erreichbar ist (`Strg+Ende` funktioniert nicht mehr wie erwartet). Löst nur das Scrollen mit der Maus das nächste Laden aus, kommt nicht mehr weiter, wer per Tastatur navigiert, was ein Verstoß gegen [WCAG-Erfolgskriterium 2.1.1 „Tastatur“](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html) sein kann. Kein WCAG-Kriterium zielt auf das Endlos-Scrollen als solches, und Audits zur Barrierefreiheit übersehen es oft.

Seitennummerierung und die Schaltfläche „Mehr anzeigen“ beruhen auf Links und Schaltflächen, die nativ mit Tastatur und Screenreadern zugänglich sind.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Design, UX/UI-Design, Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) deckt dieses Kriterium mit dem Blatt [**RWEB 0013 – „Seitennummerierung dem Endlos-Scrollen vorziehen“**](https://rweb.greenit.fr/en/fiches/RWEB_0013-prefer-pagination-to-infinite-scrolling) ab: Statt eine Produkt- oder Artikelliste beim Scrollen endlos nachzuladen, eine klassische Seitennummerierung mit einem wirksamen Filtersystem einrichten – was zugleich Leistung, Suchmaschinenoptimierung (SEO) und Konformität mit der Web-Barrierefreiheit verbessert. Das Blatt nennt ein konkretes Beispiel: standardmäßig 10 Elemente anzeigen und den Nutzenden die Wahl lassen, je nach Bedarf 25, 50 oder 100 anzuzeigen. Validierungsprinzip von RWEB: Der Anteil der Listen ohne klassische Seitennummerierung darf höchstens 10 % aller Listen des Dienstes betragen.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Design

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 4.2 **ausdrücklich** in seinem Abschnitt [**7.8 Interaktionen**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-8-interactions): „Endlos-Scrollen zu verbannen, erfüllt Kriterium 4.2 des allgemeinen Referenzrahmens für Ökodesign“. Der Leitfaden erläutert den psychologischen Mechanismus: „Scrollen ist so einfach, dass man es kaum bemerkt oder von selbst aufhört“. Beim Endlos-Scrollen entfällt der Klick zur nächsten Seite, der ein Entscheidungspunkt war. Die empfohlene Lösung entspricht der des RGESN: „Endlos-Scrollen so weit wie möglich durch eine Handlung ersetzen, etwa eine Seitennummerierung oder eine Schaltfläche ‚Mehr anzeigen‘“.

Der Leitfaden nennt Endlos-Scrollen auch als Beispiel für ein *Dark Pattern*, ebenso wie das automatische Aneinanderreihen von Videos oder „Serien“ aufeinanderfolgender Tage (Duolingo, Snapchat): ein Verfahren, das die Nutzung verlängern soll, statt einen Bedarf zu decken.

Die [Captology-Matrix](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (auf Französisch, Arbeitsdokument, Version 0.1) macht daraus eine Frage: 30 Punkte, wenn der Dienst Endlos-Scrollen verwendet, weitere 30 bei einem chronologischen Feed und 60 bei einem algorithmisch sortierten Feed, nichts zusätzlich bei Suchergebnissen. Die Summe wird in eine Bewertung von A bis G umgerechnet.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken sich mit diesem Kriterium im Blatt [**„{{< lang en >}}Design to assist and not to distract{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#design-to-assist-and-not-to-distract): „{{< lang en >}}Avoid design patterns that engage users longer than necessary, such as infinite scroll or disabling standard browser controls and navigation features.{{< /lang >}}“ Dasselbe Blatt empfiehlt, nur die für die laufende Aufgabe nützlichen Informationen zu zeigen.

{{% /tab %}}

{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Die auditierten Inhalte dieses digitalen Dienstes sind in Seiten unterteilt, und es wurde kein Endlos-Scrollen festgestellt.“ Die Begründung sagt, was geprüft wurde und mit welchem Ergebnis, wie es die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium als **„Erfüllt“** (Bewertung vom 28. Mai 2024): „Keine Seite bietet Endlos-Scrollen; wo es sich anbietet, haben wir ein System mit Seitennummerierung.“ Die Formulierung „wo es sich anbietet“ lässt den Fall der Listen ohne Seitennummerierung offen: Die Prüfmethode lässt sie nur zu, wenn sie auf einen Bildschirm passen.

Auch das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als erfüllt: „Für die Inhaltslisten wird eine Seitennummerierung angeboten.“ Wie bei Les e-novateurs fehlt die Liste der geprüften Seiten.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

- [Kriterium 4.3](../4-3_parcours-navigation/) (Nutzungswege): Ein kurzer Weg macht Endlos-Scrollen überflüssig;
- [Kriterium 6.5](../../frontend/6-5_chargement-ressources/) (nur nützliche Ressourcen laden): das Laden auf Abruf ohne Endlos-Scrollen;
- [Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/) (Gewicht und Anfragen pro Bildschirm): Eine Seite, die endlos wächst, hat kein Budget mehr;
- [Kriterium 4.14](../4-14_dark-patterns/) (manipulative Verfahren): Endlos-Scrollen dient oft dazu, Aufmerksamkeit zu binden.

{{% /tab %}}
{{< /tabs >}}
