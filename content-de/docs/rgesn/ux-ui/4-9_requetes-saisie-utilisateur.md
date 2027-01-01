---
weight: 900
title: "4.9 - Begrenzung der Serveranfragen bei der Eingabe"
description: "Kriterium 4.9 des RGESN: warum und wie die während der Eingabe an den Server gesendeten Anfragen begrenzt werden, mit Regeln für die Autovervollständigung (3 Zeichen, 500 ms, Aktivierung nach Wahl der Nutzenden)."
icon: "keyboard"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## Begrenzt der digitale Dienst die Serveranfragen während der Eingabe durch die Nutzenden?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.9/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.9 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Mensch-Maschine-Schnittstelle (HMI) umfasst |
| **Betroffene Rollen** | Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.9/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ein Teil des Energiefußabdrucks digitaler Dienste hängt mit der Menge der über die Netze ausgetauschten Daten zusammen. Ziel ist es also, die Datenmenge des Dienstes zu verringern, indem unnötige Client-Server-Anfragen vermieden werden (zum Beispiel bei Formularen, Ergebnisvorschlägen usw.). In den meisten Fällen ist diese Verringerung ohne Einbußen bei der User Experience möglich.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Um den Austausch zwischen Servern und Nutzenden zu verringern, sollten digitale Dienste die Aufrufe von APIs, Skripten, Bibliotheken oder Schriftarten Dritter reduzieren.

Es wird empfohlen, die automatische Online-Vervollständigung zu begrenzen. Diese Mechanismen zur Autovervollständigung oder für Vorschläge, die Eingaben automatisch ergänzen oder Optionen vorschlagen, erfordern viele Anfragen an den Server. Wird ein solcher Mechanismus eingerichtet, weil er aus Sicht der Nutzenden gerechtfertigt ist, wird empfohlen, zum Beispiel drei Zeichen und 500 ms nach jeder Eingabe abzuwarten, bevor eine Netzanfrage gesendet wird. Alternativ kann den Nutzenden die Wahl gelassen werden, die Autovervollständigung bei Bedarf über ein Konfigurationselement zu aktivieren (Opt-in).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um das Kriterium zu erfüllen, sicherstellen, dass der Dienst keine Autovervollständigung anbietet; andernfalls prüfen, dass sie aus Sicht der Nutzenden gerechtfertigt ist, und regelmäßig kontrollieren, dass sie mindestens 500 ms und mindestens 3 eingegebene Zeichen abwartet, bevor sie aktiv wird. In der Benutzeroberfläche lässt sich die Autovervollständigung deaktivieren.

Die Zahl der HTTP-Anfragen zwischen Client und Server ist zu kontrollieren und über die Zeit zu verfolgen.

Ebenso regelmäßig prüfen, dass es keine identischen und redundanten Anfragen gibt.

Prüfen, dass die beim Aufruf der Website gestellten externen Anfragen (nach Leeren des Caches oder mit einer geeigneten Erweiterung) tatsächlich die sind, die für die Ausführung des Dienstes nötig sind.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

**1. Feld für Feld entscheiden, ob Vorschläge nötig sind.** Ein Beispiel für einen fiktiven Dienst:

| Feld | Mögliche Werte | Entscheidung |
|---|---|---|
| Land | etwa 200, stabil | `<datalist>`, mit der Seite ausgeliefert |
| Gemeinde | etwa 35 000 | Autovervollständigung per Server, standardmäßig deaktiviert |
| Suche in Artikeln | freier Text | keine Vorschläge, Suche beim Absenden |

`<datalist>` stellt während der Eingabe keine Anfrage (siehe den Tab [RWEB](#sources-rweb-greenit)). Firefox für Android zeigt die Vorschläge nicht an, aber das Feld bleibt mit freier Eingabe nutzbar.

**2. Bleibt eine Autovervollständigung per Server nötig, sie begrenzen**, wie es die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt:

```html
<label for="suche">Gemeinde suchen</label>
<input id="suche" type="search">
<label>
  <input id="vorschlaege-aktiv" type="checkbox">
  Während der Eingabe Vorschläge anzeigen
</label>
```

```js
const MIN_ZEICHEN = 3;
const WARTEZEIT_MS = 500;

const feld = document.querySelector('#suche');
const optIn = document.querySelector('#vorschlaege-aktiv');
const cache = new Map();
let timer;
let controller;

feld.addEventListener('input', () => {
  clearTimeout(timer);
  controller?.abort(); // eine Antwort auf die vorherige Eingabe darf nicht mehr erscheinen
  const eingabe = feld.value.trim().toLowerCase();
  if (!optIn.checked || eingabe.length < MIN_ZEICHEN) return;

  timer = setTimeout(async () => {
    if (cache.has(eingabe)) return anzeigen(cache.get(eingabe));

    controller = new AbortController();
    try {
      const antwort = await fetch(
        `/api/gemeinden?q=${encodeURIComponent(eingabe)}&limit=5`,
        { signal: controller.signal }
      );
      const ergebnisse = await antwort.json();
      cache.set(eingabe, ergebnisse);
      anzeigen(ergebnisse); // Anzeige passend zu Ihrer Oberfläche
    } catch (fehler) {
      if (fehler.name !== 'AbortError') throw fehler;
    }
  }, WARTEZEIT_MS);
});
```

- **Kontrollkästchen `#vorschlaege-aktiv`**: Die Autovervollständigung ist standardmäßig deaktiviert und wird nach Wahl der Nutzenden aktiviert, das „{{< lang en >}}Opt-in{{< /lang >}}“ aus der [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN. Es erfüllt auch die Prüfmethode: „In der Benutzeroberfläche lässt sich die Autovervollständigung deaktivieren.“
- **`MIN_ZEICHEN = 3`**: keine Anfrage, solange die Eingabe weniger als drei Zeichen hat.
- **`clearTimeout` + `setTimeout(…, WARTEZEIT_MS)`**: die sogenannte *Debounce*-Technik. Jeder Tastendruck bricht den vorherigen Timer ab, die Anfrage geht also erst **500 ms nach dem letzten Tastendruck** hinaus, das „500 ms nach jeder Eingabe“ des RGESN. Wer „montpellier“ in einem Zug tippt, löst nur eine einzige Anfrage aus, statt neun mit der Schwelle von drei Zeichen allein (eine pro Tastendruck ab dem dritten).
- **`cache`**: Eine bereits abgefragte Eingabe (zum Beispiel nach dem Löschen eines Zeichens) wird aus dem Speicher bedient, was der Prüfmethode entspricht, „regelmäßig prüfen, dass es keine identischen und redundanten Anfragen gibt“.
- **`AbortController`**: Bei jedem Tastendruck bricht der Browser die noch unbeantwortete Anfrage ab: Ihre überholten Vorschläge erscheinen nicht. Der Server hat sie möglicherweise schon zu bearbeiten begonnen: Die Serverlast verringert das *Debounce*.
- **`limit=5`**: die von RWEB empfohlene Begrenzung der Ergebniszahl und die Vorgabe des [W3C](#sources-w3c-web-sustainability-guidelines), nur die nötigen Daten zu übertragen.

**3. Mit den Entwicklerwerkzeugen kontrollieren**:

- Tab **Netzwerk**, Filter **Fetch/XHR**: ein Wort eintippen und die Anfragen zählen. Es muss eine pro Eingabepause sein und keine unter drei Zeichen;
- Kästchen **Cache deaktivieren** angekreuzt, dann neu laden: Das ist die Methode „nach Leeren des Caches“ des RGESN, um die externen Anfragen aufzulisten. In Chrome zeigt der Filter `-domain:mein-dienst.de` nur die Anfragen an Dritte.

**4. In der Erklärung dokumentieren**: die Felder mit Vorschlägen und ihre Einstellungen. Zum Beispiel: „Autovervollständigung der Gemeinden standardmäßig deaktiviert, ab 3 Zeichen und 500 ms nach dem letzten Tastendruck, höchstens 5 Ergebnisse. ‚montpellier‘ in einem Zug einzugeben, löst eine Anfrage aus. Länderliste als `<datalist>`, ohne Anfrage.“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung

Kriterium 4.9 entspricht der [Empfehlung Nr. 7 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=7) des [GR491](https://gr491.isit-europe.org/en/) (INR), „‚{{< lang en >}}Barebone Iteration{{< /lang >}}‘: Ihre Lösung bis zum für Ihre Nutzenden ‚akzeptablen‘ Minimalismus iterieren“, mit ihrem [Kriterium zu internen Suchmaschinen](https://gr491.isit-europe.org/en/crit.php?id=7-uxui-internat-search-engines-usage-in-the-service-835c00): „Wurden die häufigsten Suchanfragen untersucht und so behandelt, dass sie entweder im Cache liegen oder den Nutzenden ohne Anfrage oder unnötige Klicks angezeigt werden?“

Das GR491 betrachtet das Thema aus einem Blickwinkel, der das RGESN ergänzt: Statt *den Zeitpunkt* der Anfrage zu regeln (Zeichenschwelle, Wartezeit), schlägt es vor, **die Anfrage selbst zu vermeiden**, indem die häufigsten Suchanfragen vorab analysiert und aus einem Cache bedient werden. Seine Tests fragen unter anderem: „Wird eine Liste der am häufigsten gestellten Anfragen geführt?“ und ob es „Lösungen gibt, die die Nutzenden bei der Präzisierung ihrer Suche unterstützen, um die Zahl der an den Server gesendeten Anfragen zu begrenzen“. Die Erläuterungen des Kriteriums fassen zusammen, worum es geht: Eine interne Suchmaschine ist ein Vorteil für die Sparsamkeit (sie verkürzt die Navigation), sofern sie „den Austausch zwischen Ihrem Dienst und den entfernten Servern verringert, um den erzielten Nutzen nicht aufzuheben“.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat eine direkte, ausdrücklich mit „RGESN 4.9“ gekennzeichnete Entsprechung: das Blatt [**RWEB 0014 – „Unterstützte Eingabe der Autovervollständigung vorziehen“**](https://rweb.greenit.fr/en/fiches/RWEB_0014-prefer-assisted-input-to-autocomplete), auf der Skala der Umweltauswirkungen mit **3/5** bewertet. Es geht von derselben Feststellung aus wie das RGESN: „Bei jedem eingegebenen Zeichen wird eine Anfrage an den Server gesendet, um die passenden Ergebnisse abzurufen.“ Und schlägt eine Alternative vor: die **unterstützte Eingabe**, „die die Nutzenden durch lokal verwaltete Informationen und Hinweise führt, was den Austausch mit dem Server verringert“.

Bleibt die Autovervollständigung nötig, nennt das Blatt dieselben Hebel wie das RGESN (Wartezeit von einigen Zehntelsekunden, Mindestzahl an Zeichen), ergänzt einen dritten – die **Begrenzung der angezeigten Ergebnisse** – und schlägt bei kleinen Listen vor, den Austausch mit dem nativen HTML-Element `<datalist>` ganz zu vermeiden:

```html
<label for="ice-cream-choice">Choose a flavor:</label>
<input list="ice-cream-flavors" id="ice-cream-choice" name="ice-cream-choice" />

<datalist id="ice-cream-flavors">
  <option value="Chocolate"></option>
  <option value="Coconut"></option>
  <option value="Mint"></option>
  <option value="Strawberry"></option>
  <option value="Vanilla"></option>
</datalist>
```

Die Vorschläge werden ein einziges Mal mit der Seite ausgeliefert und dann während der Eingabe vom Browser selbst gefiltert – ohne jede Anfrage. Validierungsprinzip von RWEB: Der Anteil der Felder mit Autovervollständigung darf höchstens **20 %** betragen.

Das Blatt [**RWEB 0047 – „Die Zahl der HTTP-Anfragen begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0047-limit-the-number-of-http-requests), gekennzeichnet mit „RGESN 6.1 und 4.9“, deckt den anderen Teil der Prüfmethode ab (die Zahl der HTTP-Anfragen über die Zeit verfolgen), mit einem bezifferten Schwellenwert, den das RGESN nicht nennt: **höchstens 40 HTTP-Anfragen** pro Seite.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung

Die Ressource der Designers Éthiques [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), die auch [Kriterium 4.7](../4-7_choix-sobre-format/) nennt, widmet Kriterium 4.9 drei Zeilen in der Rubrik **Formulare**, in der Phase des **Prototyping**:

- „Serveranfragen bei der Eingabe begrenzen: Autovervollständigung, vorgeschlagene Ergebnisse … vermeiden“
- „Ist ihre Einrichtung gerechtfertigt, 3 Zeichen und 500 ms nach jeder Eingabe abwarten, bevor eine Netzanfrage gesendet wird.“
- „Ermöglichen, die Autovervollständigung zu aktivieren und zu deaktivieren.“

Das RGESN nennt als betroffene Rollen Entwicklung und Softwarearchitektur; die Designers Éthiques weisen dieses Kriterium zuerst dem **Design** zu, beim Prototyp. Dort wird entschieden, ob es eine Autovervollständigung gibt und ob sie standardmäßig aktiv oder optional ist; Wartezeit und Schwelle sind danach nur noch Parameter.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) erwähnen die Autovervollständigung nicht als solche, aber das Blatt [**„{{< lang en >}}Use sustainable JavaScript and APIs{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis) stellt in seinem Erfolgskriterium „{{< lang en >}}API requests{{< /lang >}}“ das allgemeine Prinzip auf:

- „{{< lang en >}}Only call client-side or server-side APIs when needed.{{< /lang >}}“
- „{{< lang en >}}Ensure only data required for the task is included in requests and responses.{{< /lang >}}“

Der erste Satz entspricht dem Kern von Kriterium 4.9 (den Server nicht bei jedem Tastendruck abfragen). Der zweite ergänzt eine Dimension, die das RGESN nicht ausführt: auch den **Inhalt** jeder Antwort verringern – bei einer Autovervollständigung nur die wenigen Felder zurückgeben, die in der Vorschlagsliste erscheinen (eine Bezeichnung, eine Kennung), statt des vollständigen Objekts jedes Ergebnisses, und nur die ersten Ergebnisse.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Der Dienst bietet keine Autovervollständigung an.“ Das ist der erste in der Prüfmethode vorgesehene Fall: Ohne Vorschläge gibt es weder Wartezeit noch Schwelle zu prüfen. Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es ebenso als erfüllt: „Das Suchformular enthält keine Autovervollständigung.“

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) bietet eine Autovervollständigung an und führt das Kriterium ebenfalls als **„Erfüllt“**: „Die Anfragen werden bei der Eingabe begrenzt, insbesondere indem die Autovervollständigung ab 3 Zeichen startet, mit einer Ausnahme bei 2 Zeichen für National- und Departementsstraßen.“ Eine Straßenkennung wie „N7“ hat nur zwei Zeichen: Mit einer Schwelle von drei wäre sie nicht zu finden. Die [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN nennt die Schwelle von drei nur als Beispiel, die Prüfmethode verlangt jedoch „mindestens 3 eingegebene Zeichen“: Die Ausnahme muss begründet werden, was DiaLog tut. Die Erklärung sagt dagegen nichts zur Wartezeit und zur Deaktivierung der Autovervollständigung, die die Prüfmethode ebenfalls verlangt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium als **„Nicht erfüllt“** (Bewertung vom 28. Mai 2024) und planen, „die Zahl der Aufrufe in der Suchleiste zu begrenzen, indem gewartet wird, bis die ersten 3 Zeichen eingegeben sind“. Die Schwelle allein genügt nicht: Ohne Wartezeit würde jeder weitere Tastendruck noch eine Anfrage auslösen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

- [Kriterium 4.4](../4-4_activation-service-tiers/) (Aktivierung von Drittanbieterdiensten): Die [„Umsetzung“](#rgesn-mise-en-oeuvre) von 4.9 verlangt auch, Aufrufe von Skripten Dritter zu verringern, deren Ladezeitpunkt 4.4 regelt;
- [Kriterium 4.8](../4-8_polices-caracteres/) (Schriftarten): Es legt Schwellenwerte für Schriften fest, einen der Drittaufrufe, die 4.9 nennt;
- [Kriterium 4.10](../4-10_format-saisie/) (erwartetes Eingabeformat): 4.9 behandelt die Anfragen **während** der Eingabe, 4.10 die beim **Absenden**;
- [Kriterium 4.5](../4-5_composants-natifs/) (native Komponenten): `<datalist>` ersetzt eine Bibliothek zur Autovervollständigung.

{{% /tab %}}
{{< /tabs >}}
