---
weight: 500
title: "4.5 - Native Funktionskomponenten"
description: "Kriterium 4.5 des RGESN: warum und wie native Funktionskomponenten des Betriebssystems, des Browsers oder der Sprache gegenüber zusätzlich entwickelten Komponenten bevorzugt werden."
icon: "layers_clear"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst überwiegend native Funktionskomponenten des Betriebssystems, des Browsers oder der verwendeten Sprache?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.5 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.5/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Funktionskomponenten sind zum Beispiel Oberflächenkomponenten (Menü, Schaltfläche, Formular …). In der Regel brauchen native Komponenten eines Systems nur wenige Ressourcen, anders als zusätzlich entwickelte Komponenten. Daher kann es vorzuziehen sein, native Komponenten eines Systems zu verwenden statt zusätzlich entwickelter Komponenten.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Zur Deckung des Bedarfs bevorzugt die nativen Funktionskomponenten des Betriebssystems, des Browsers oder der verwendeten Sprache einsetzen.

Ergänzend ist es besser, Ressourcen und Komponenten erst dann zu laden, wenn sie tatsächlich genutzt werden.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn der Dienst nach Möglichkeit native Funktionskomponenten bevorzugt.

Werden nicht native Komponenten eingesetzt, ist außerdem zu bewerten, ob sie nötig sind (zum Beispiel wegen technischer Einschränkungen), und gegebenenfalls sind die Gründe für ihre Verwendung in der Ökodesign-Erklärung zu dokumentieren. Ihr Einsatz ist regelmäßig zu verfolgen, indem der Inhalt der geladenen Ressourcen und ihre tatsächliche Nutzung geprüft werden.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

**1. Die nicht nativen Komponenten erfassen**: die Oberflächenabhängigkeiten des Projekts (`package.json`) und dann Seite für Seite den tatsächlich ausgeführten Code. Das Panel **Coverage** (Abdeckung) von Chrome (Menü ⋮ > {{< lang en >}}More tools > Coverage{{< /lang >}}) zeigt für jede JavaScript- und CSS-Datei den geladenen, aber ungenutzten Anteil. Das ist die Verfolgung der „tatsächlichen Nutzung“, die die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt.

**2. Ersetzen, was eine native Entsprechung hat.** Die Spalte Baseline zeigt, ob das Element in allen gängigen Browsern funktioniert („weithin verfügbar“) oder nur in den neuesten („neu verfügbar“):

| Bedarf | Übliche nicht native Komponente | Native Entsprechung | Baseline |
|---|---|---|---|
| Modales Fenster | Bibliothek für modale Fenster | [`<dialog>`](https://developer.mozilla.org/de/docs/Web/HTML/Reference/Elements/dialog) | weithin verfügbar |
| Akkordeon | JS-Akkordeon | [`<details>`](https://developer.mozilla.org/de/docs/Web/HTML/Reference/Elements/details) / `<summary>` | weithin verfügbar |
| Aufklappmenü, Tooltip | Popup-Bibliothek | Attribut [`popover`](https://developer.mozilla.org/de/docs/Web/HTML/Reference/Global_attributes/popover) | neu verfügbar (Januar 2025) |
| Fortschrittsbalken | animierte JS-Komponente | [`<progress>`](https://developer.mozilla.org/de/docs/Web/HTML/Reference/Elements/progress) | weithin verfügbar |
| Datumsauswahl | JS-Datepicker | `<input type="date">` | weithin verfügbar |
| Formularvalidierung | Validierungsbibliothek | `required`, `pattern`, `min`, `max` | weithin verfügbar |
| Eingabevorschläge | Autovervollständigungsbibliothek | [`<datalist>`](https://developer.mozilla.org/de/docs/Web/HTML/Reference/Elements/datalist) | eingeschränkt: kein Firefox für Android |

Bei `<datalist>` prüfen, dass die Vorschläge nur eine Hilfe sind: Wer Firefox für Android nutzt, muss auch ohne sie eingeben können.

**3. Web Components einem Framework vorziehen**, wenn eine wiederverwendbare Komponente nötig ist und kein natives Element passt. [Web Components](https://developer.mozilla.org/de/docs/Web/API/Web_components) (benutzerdefinierte Elemente, Shadow DOM, `<template>`) sind weithin verfügbar, ebenso seit August 2026 das deklarative Shadow DOM, das eine erste Darstellung ohne JavaScript ermöglicht.

**4. Die übrigen Komponenten auf Abruf laden**, wie es die [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN verlangt. Ein Rich-Text-Editor lädt zum Beispiel erst beim ersten Klick:

```js
button.addEventListener('click', async () => {
  const { oeffneEditor } = await import('./rich-text-editor.js');
  oeffneEditor();
}, { once: true });
```

**5. In der Erklärung dokumentieren**: jede nicht native Komponente und ihren Grund, wie es die Prüfmethode verlangt. Ein Beispiel für einen fiktiven Dienst: „Rich-Text-Editor: keine native Entsprechung für die Formatierung; lädt beim Öffnen des Editors. Adressvorschläge: Da Firefox für Android `<datalist>` nicht unterstützt, ersetzt sie ein Skript von 3 KB. Panel Coverage bei jeder Hauptversion geprüft.“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Kriterium 4.5 entspricht der [Empfehlung Nr. 3 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Umgebungen und Werkzeuge verwenden, mit denen sich die Auswirkungen begrenzen lassen“, die auch [Kriterium 2.9](../../specifications/2-9_composants-interface/) zitiert. Ihre Frage fasst das Kriterium zusammen: „Ließe sich die gewünschte Funktion nicht mit den nativen Fähigkeiten des Browsers umsetzen?“

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Betroffene Rollen: Entwicklung

Differenzierter als das RGESN behandelt das Thema der [Ökodesign-Leitfaden von Gauthier Roussilhe und Team](https://gauthierroussilhe.com/book/ademe/JS.html), verfasst für die [ADEME](https://www.ademe.fr/) bei der Begleitung des staatlichen Start-ups „Territoires en Transitions“ (2020-2022). Bei der Wahl einer JavaScript-Bibliothek relativiert der Leitfaden den scharfen Gegensatz zwischen nativ und Framework: „Die Manipulation des DOM ist ein aufwendiger Vorgang, ob in Vanilla JavaScript (ohne Framework) oder mit einem Framework“ – Vanilla JS bleibt in der Regel leistungsfähiger, aber die Wahl eines Frameworks sollte sich nicht auf dieses eine Kriterium der reinen Leistung beschränken.

Seine praktische Empfehlung deckt sich mit der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle): Wird eine Bibliothek verwendet, nur die nötigen Module importieren, sofern sie das zulässt.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken dieses Kriterium mit zwei sich ergänzenden Empfehlungen ab:

- [**„{{< lang en >}}Use the most efficient solution for your service{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-most-efficient-solution-for-your-service): „{{< lang en >}}Favor native components and file systems over WYSIWYG editors, visual page builders, or heavy frameworks. Be mindful of the performance, maintenance, security, and environmental impact of third-party solutions.{{< /lang >}}“ Dasselbe Blatt empfiehlt, nach Möglichkeit statische statt dynamischer Inhalte auszuliefern.
- [**„{{< lang en >}}Use dependencies sparingly and maintain them{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-dependencies-sparingly-and-maintain-them): „{{< lang en >}}Limit the use of external libraries and frameworks to what is necessary, as this reduces the amount of code that must be downloaded and parsed by the browser. […] Prioritize plain code where possible.{{< /lang >}}“

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Bei diesem digitalen Webdienst wurde keine Verwendung nicht nativer Komponenten festgestellt.“ Die Begründung sagt nicht, wie das festgestellt wurde und wie oft es erneut geprüft wird, obwohl die Prüfmethode eine regelmäßige Verfolgung verlangt.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt es als **„Erfüllt“**: Die Oberfläche stützt sich auf das Designsystem des französischen Staates (DSFR), und „die Verwendung nicht nativer Komponenten ist gerechtfertigt, wenn das DSFR die nötige Komponente nicht bereitstellt“. Der Grundsatz steht, aber die Liste dieser Komponenten und ihre Gründe, die nach der Prüfmethode zu dokumentieren sind, fehlen in der Erklärung.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es unter Verweis auf „die Webstandards“ als erfüllt (Bewertung vom 28. Mai 2024). Die Website ist mit Next.js gebaut, einem React-Framework: Eine Erfassung ihrer nicht nativen Komponenten fehlt. Die Begründung verweist zusätzlich auf den Verzicht auf „eigene Schriftarten“, dem die Website widerspricht (siehe [Kriterium 4.8](../4-8_polices-caracteres/#plus-loin-retours-dexperience)).

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als erfüllt, da seine Komponenten „überwiegend die der WordPress-Basis“ seien. Seine Startseite lädt jedoch die Bibliotheken Swiper (Karussells) und GSAP (Animationen) (Stand vom 13. Dezember 2026), zwei nicht native Komponenten, für die die Erklärung keine Gründe nennt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung

- [Kriterium 2.9](../../specifications/2-9_composants-interface/) (gebrauchsfertige Oberflächenkomponenten): 2.9 vergleicht nicht native Komponenten untereinander, 4.5 fragt zuerst, ob eine native Komponente genügt. Ein Designsystem kann das sparsamste seiner Art sein und trotzdem Elemente ersetzen, die natives HTML abdeckt;
- [Kriterium 6.5](../../frontend/6-5_chargement-ressources/) (nur nützliche Ressourcen laden): eine nicht native Komponente nur laden, wenn sie gebraucht wird;
- [Kriterium 4.9](../4-9_requetes-saisie-utilisateur/) (Anfragen bei der Eingabe): `<datalist>` bietet Vorschläge ohne Serveranfrage.

{{% /tab %}}
{{< /tabs >}}
