---
weight: 600
title: "4.6 - Informative Video-, Audio- und animierte Inhalte"
description: "Kriterium 4.6 des RGESN: warum und wie Video-, Audio- und animierte Inhalte auf informative Verwendungen beschränkt werden, statt rein dekorativ zu sein."
icon: "smart_display"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst ausschließlich Video-, Audio- und animierte Inhalte, die Informationen vermitteln?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.6 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Entwicklung, Design |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.6/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ein großer Teil des Internetverkehrs entfällt auf das Ansehen von Videos. Auch Audio- und animierte Inhalte sind größer als Text und Bilder.

Beim Ökodesign ist es sinnvoll, schwere Medieninhalte mit rein ästhetischem Zweck so wenig wie möglich einzusetzen und stattdessen alternative Lösungen zu bevorzugen, wo sie möglich sind.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Prüfen, ob der Einsatz von Videos, Animationen und Audioinhalten sachgerecht ist, das heißt, ob diese Medien im Rahmen der kritischen Funktionen des Dienstes bereitgestellt werden und/oder Informationen vermitteln. Keine rein dekorativen Video-, animierten oder Audioinhalte verwenden, die den Nutzenden keinerlei Information bieten.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Bewerten, ob die Entscheidung, eine Animation, ein Video oder einen Audioinhalt anzuzeigen, sachgerecht ist.

Das Kriterium ist erfüllt, wenn der Dienst keine Video-, Audio- oder animierten Inhalte zu rein dekorativen Zwecken enthält, also solche, die nicht die kritischen Funktionen des Dienstes betreffen. In der Ökodesign-Erklärung des Dienstes ist der Grund für die Verwendung von Video-, animierten und Audioinhalten zu dokumentieren, um zu zeigen, dass sie den kritischen Funktionen des Dienstes dienen und/oder den Nutzenden Informationen bieten.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Design, Entwicklung

**1. Medien und Animationen erfassen**, Seite für Seite oder nach Seitenvorlage. Dieses Skript, in die Konsole der Entwicklerwerkzeuge (`F12`) eingefügt, listet Videos, Töne, eingebettete Player und GIFs auf, dann die laufenden Animationen, ob CSS oder JavaScript (Web Animations):

```js
const medien = document.querySelectorAll(
  'video, audio, iframe[src*="youtube"], iframe[src*="vimeo"], iframe[src*="dailymotion"], img[src*=".gif"]'
);
console.table([...medien].map(e => ({
  tag: e.tagName.toLowerCase(),
  quelle: e.currentSrc || e.src || e.querySelector('source')?.src,
  autoplay: e.tagName === 'IMG' || (e.autoplay ?? /autoplay=1/.test(e.src)),
  schleife: e.loop,
})));
console.table(document.getAnimations().map(a => ({
  element: a.effect?.target?.tagName.toLowerCase(),
  klasse: a.effect?.target?.getAttribute('class'),
  name: a.animationName ?? a.transitionProperty,
  dauer_ms: a.effect?.getTiming().duration,
  wiederholungen: a.effect?.getTiming().iterations,
})));
```

Getestet am 13. Dezember 2026 in Chromium 158. `document.getAnimations()` erkennt nur laufende Animationen: vor dem Start des Skripts die Seite durchscrollen und die Menüs öffnen. Ein Wert `Infinity` bei `wiederholungen` weist auf eine Animation hin, die ständig läuft; eine leere Quelle auf ein Medium, dessen Datei später von einem Skript geladen wird. Animationen, die eine Bibliothek Bild für Bild zeichnet, wie Lottie, erscheinen nicht. Das Panel **Netzwerk**, nach Größe sortiert, vervollständigt die Erfassung: Es zeigt das Gewicht jeder Datei, auch das der Lottie-Animationen (Dateien `.json` oder `.lottie`).

**2. Jedes Element** mit drei Fragen **einordnen**: Welche Information vermittelt es? Was geht den Nutzenden ohne es verloren? Dient es einer kritischen Funktion des Dienstes? Geht nichts verloren, ist das Element dekorativ. Einige häufige Fälle:

| Element | Vermittelte Information | Urteil |
|---|---|---|
| Video in Schleife im Hintergrund der Startseite | keine, nur Stimmung | dekorativ |
| Fortschrittsbalken, Ladeanzeige | der Fortschritt eines Vorgangs | informativ, wie der [Leitfaden der Designers Éthiques](#sources-designers-ethiques) anmerkt |
| Anleitung, die einen Handgriff zeigt | der Handgriff selbst | informativ; Format nach [Kriterium 4.7](../4-7_choix-sobre-format/) wählen |
| Animation beim Öffnen eines Panels | woher das Panel kommt, wohin es verschwindet | informativ, wenn sie kurz bleibt |
| Animiertes Maskottchen, GIF zur Illustration | keine | dekorativ |
| Ton beim Klick auf eine Schaltfläche | keine | dekorativ |

**3. Dekorative Elemente entfernen** oder durch ein Standbild ersetzen, wenn das Layout es braucht. Bei informativen Elementen auf das Nötige beschränken: Wiedergabe auf Abruf ([Kriterium 4.1](../4-1_lecture-automatique/)) und leichtestes Format (Kriterium 4.7).

**4. In der Erklärung dokumentieren**: den Grund für jedes beibehaltene Medium, wie es die Prüfmethode verlangt. Zum Beispiel: „Die Videos auf den Anleitungsseiten zeigen Montagegriffe, die sich mit Text schlecht beschreiben lassen; sie starten auf Abruf. Der Dienst hat keine dekorative Animation; die Ladeanzeige signalisiert das Senden einer Datei.“

**5. Die Rückkehr dekorativer Elemente verhindern**: die Frage „Welche Information vermittelt dieses Medium?“ in die Design-Reviews des [Kriteriums 2.6](../../specifications/2-6_revue-conception-code/) und in die Vorgaben für die Mitwirkenden der Website aufnehmen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Design

Kriterium 4.6 entspricht der [Empfehlung Nr. 8 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=8) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Media Engineering: die Medien des digitalen Dienstes so weit wie möglich verschlanken (Bilder, Animationen, Inhalte …)“. Eines ihrer Kriterien stellt eine verwandte Frage, die auf den Wert für die Nutzenden statt auf die vermittelte Information zielt und den Ton nicht erwähnt: „Werden Videos und Animationen nur verwendet, wenn sie den Nutzenden einen Wert bieten?“

Dieselbe Empfehlung stellt zwei Fragen, die [Kriterium 4.5](../4-5_composants-natifs/) nahekommen:

- „Lässt sich die Funktion ohne den Aufruf externer Skripte oder Bibliotheken (JS, AJAX, ...) anbieten?“
- „Können die nativen Funktionen und Komponenten des Systems den Bedarf decken?“

Ob ein Medium sachgerecht ist (4.6) und wie schwer seine technische Umsetzung ist (4.5), wird daher oft zusammen behandelt.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Design, Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt **Kriterium 4.6 ausdrücklich** in seinem Abschnitt [**7.3 Animationen**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-3-animations): „Animationen nur zu verwenden, wenn sie Informationen liefern, erfüllt teilweise Kriterium 4.6 des allgemeinen Referenzrahmens für das Ökodesign digitaler Dienste (dasselbe gilt für Videos und Töne).“

Der Leitfaden merkt an, dass Animationen, „oft als bloßer ‚dekorativer Zierrat‘ verwendet“, manche Nutzende stören und die Seite schwerer machen. Umgekehrt nennt er den **Ladebalken** als Beispiel für eine Animation, die die User Experience verbessert: Sie vermittelt eine Information, den Fortschritt eines Vorgangs.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Betroffene Rollen: Entwicklung, Design

Der [Ökodesign-Leitfaden, den Gauthier Roussilhe und Team für die ADEME verfasst haben](https://gauthierroussilhe.com/book/ademe/VIDEOS.html) (Begleitung des staatlichen Start-ups „Territoires en Transitions“, 2020-2022), stellt die Frage des Kriteriums in seinem Blatt zu Videos: „Hat mein Video einen echten Wert für die Nutzenden, oder dient es eher dazu, Daten abzugreifen?“

Der Leitfaden verknüpft die Frage auch mit der Aufmerksamkeitsbindung, nicht nur mit dem technischen Gewicht:

- „Video wird manchmal als Mechanismus der Aufmerksamkeitsbindung zu kommerziellen Zwecken eingesetzt“;
- „Ein Video, das die Aufmerksamkeit der Nutzenden auf sich zieht, ist nicht unbedingt ein Video, das ihnen nützt“.

Seine praktische Empfehlung: „Die richtigen Worte sind wichtiger als ein Video als Füllmaterial“. Ein gut geschriebener Text kann ein Video manchmal ersetzen, statt es zu ergänzen oder zu schmücken.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Design

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken dieses Kriterium mit zwei sich ergänzenden Empfehlungen ab:

- [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use): „{{< lang en >}}Only include media when it supports user experience or improves understanding and keep the number of media items to a minimum.{{< /lang >}}“
- [**„{{< lang en >}}Design to assist and not to distract{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#design-to-assist-and-not-to-distract) (auch in [Kriterium 4.2](../4-2_defilement-infini/) genannt): „{{< lang en >}}Use decorative design only when it improves the user experience, and make optional assets removable or turned off by default.{{< /lang >}}“

Statt dekorative Inhalte zu verbieten, knüpfen beide Blätter sie an eine Verbesserung der User Experience. Diese Begründung ist zu dokumentieren, wie es die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) des RGESN verlangt.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Der digitale Dienst enthält keine Video-, Audio- oder animierten Inhalte.“ Bei einem Dienst zum Abruf von Daten (Tabellen, Diagramme) ist das Kriterium durch das Fehlen von Medien erfüllt, ohne dass abzuwägen wäre.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt es als **„Erfüllt“**, mit einer ähnlichen Formulierung: Der Dienst „enthält keine Video-, Audio- oder animierten Inhalte zu rein dekorativen Zwecken“.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als erfüllt und nennen den Grund für die beibehaltenen Videos (Bewertung vom 28. Mai 2024): Es seien „von uns geführte Interviews oder nützliche Videos zur Veranschaulichung des Artikels“. Das ist der Grund, der nach der Prüfmethode zu dokumentieren ist, hier nach Kategorien statt Video für Video.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als erfüllt: „Es wird kein rein dekoratives Medium gezeigt; das sollte direkt in die redaktionellen Richtlinien aufgenommen werden.“ Die Regel in den redaktionellen Richtlinien zu verankern, entspricht Schritt 5 des Tabs [„Umsetzung“](#complement-mise-en-oeuvre). Die Begründung sagt dagegen nichts zu den Animationen beim Scrollen, die GSAP und seine Erweiterung ScrollTrigger ermöglichen, die die Startseite lädt (Stand vom 13. Dezember 2026).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Design

- [Kriterium 4.1](../4-1_lecture-automatique/) (Autoplay): Ein nützliches Medium startet auf Abruf;
- [Kriterium 4.7](../4-7_choix-sobre-format/) (sparsamstes Format): das leichteste Format, das dieselbe Information vermittelt;
- [Kriterium 5.1](../../contenus/5-1_format-images/) (Bildformat): das Dateiformat jedes Bildes;
- [Kriterium 6.4](../../frontend/6-4_dimensions-images/) (Bildabmessungen): Bilder in der Größe ihrer Anzeige.

{{% /tab %}}
{{< /tabs >}}
