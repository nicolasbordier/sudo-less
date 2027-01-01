---
weight: 1000
title: "4.10 - Information über das erwartete Eingabeformat"
description: "Kriterium 4.10 des RGESN: warum und wie das erwartete Eingabeformat angegeben und Formulare clientseitig validiert werden, um fehlerhafte Absendungen und unnötigen Austausch mit dem Server zu vermeiden."
icon: "fact_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## Informiert der digitale Dienst die Nutzenden über das erwartete Eingabeformat und vermeidet so unnötige Serveranfragen beim Absenden eines Formulars?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.10/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.10 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf einem Formular beruht |
| **Betroffene Rollen** | UX/UI-Design, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.10/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Den Austausch zwischen Client und Server begrenzen, indem die Eingabe auf dem Endgerät geprüft wird. So sinkt die Zahl der Eingabefehler und falsch ausgefüllten Formulare, die zur Korrektur zum Server zurückmüssten.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die erwarteten Eingabeformate sollten festgelegt und bei der Eingabe klar und ausdrücklich angegeben werden, bevor das Formular abgesendet wird (zum Beispiel als Hilfetexte, Beispiele oder fest vorgegebene Standardformate). Bei einem Fehler sollten das betroffene Feld und die nötige Korrektur genau angegeben werden.

Eingaben und verpflichtende Datenformate sind beim Absenden eines Formulars nach Möglichkeit ohne Serveranfrage zu validieren. Das ist mit Validierungsfunktionen möglich, die in Webprogrammiersprachen wie JavaScript enthalten sind. Achtung: Die Daten im Frontend vorab zu validieren, ersetzt nicht die Validierung im Backend. Eine zusätzliche serverseitige Validierung bleibt daher nötig, um die Integrität der Daten zu gewährleisten.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Umsetzung ist zu kontrollieren, indem der Nutzungsweg des Dienstes getestet oder bei der Konzeption der Quellcode durchgesehen wird, um zu prüfen, ob die Angaben zum erwarteten Format auf dem Endgerät richtig hinterlegt sind. Den Dienst testen, indem das Formular mit falschen oder fehlenden Daten ausgefüllt und geprüft wird, ob passende Fehlermeldungen auf die Eingabefehler hinweisen.

Das Kriterium ist erfüllt, wenn die Nutzenden vor dem Absenden des Formulars über die erwarteten Eingabeformate informiert werden. Eingaben und verpflichtende Datenformate des Dienstes müssen außerdem zuerst clientseitig validiert werden, bevor das Formular abgesendet wird.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Die Felder und ihr Format erfassen.** Für jedes Formular das erwartete Format, die Art der Einschränkung und die Fehlermeldung notieren. Ein Beispiel für einen fiktiven Dienst:

| Feld | Erwartetes Format | Einschränkung | Fehlermeldung |
|---|---|---|---|
| Postleitzahl | 5 Ziffern | `pattern="[0-9]{5}"`, numerische Tastatur | „Die Postleitzahl muss aus 5 Ziffern bestehen, zum Beispiel 10115.“ |
| E-Mail | name@beispiel.de | `type="email"` | „Die E-Mail-Adresse muss dem Format name@beispiel.de entsprechen.“ |
| Termin | Tag, Monat, Jahr | `type="date"` | — (Kalender des Browsers) |
| Anrede | 3 Optionen | Optionsfelder | — (kein Formatfehler möglich) |

Eine Auswahlliste oder ein Optionsfeld schließt Formatfehler von vornherein aus: Das sind die „fest vorgegebenen Standardformate“ aus der [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN.

**2. Das Format unter dem Label angeben** und nicht in einem `placeholder`, der mit der Eingabe verschwindet (siehe die [Designers Éthiques](#sources-designers-ethiques) und den Tab [„Barrierefreiheit“](#complement-accessibilite-au-dela-de-lecoconception)). Durch das Attribut `aria-describedby` lesen Screenreader Hilfe und Fehler vor; `autocomplete` lässt den Browser ausfüllen, was er bereits kennt:

```html
<form id="anmeldung" action="/anmeldung" method="post" novalidate>
  <p>Alle Felder sind Pflichtfelder.</p>

  <label for="plz">Postleitzahl</label>
  <p id="plz-hilfe">Erwartetes Format: 5 Ziffern, zum Beispiel 10115</p>
  <input id="plz" name="plz" type="text" inputmode="numeric"
         autocomplete="postal-code" required pattern="[0-9]{5}"
         aria-describedby="plz-hilfe plz-fehler"
         data-fehler="Die Postleitzahl muss aus 5 Ziffern bestehen, zum Beispiel 10115.">
  <p id="plz-fehler"></p>

  <label for="email">E-Mail-Adresse</label>
  <p id="email-hilfe">Erwartetes Format: name@beispiel.de</p>
  <input id="email" name="email" type="email"
         autocomplete="email" required
         aria-describedby="email-hilfe email-fehler"
         data-fehler="Die E-Mail-Adresse muss dem Format name@beispiel.de entsprechen.">
  <p id="email-fehler"></p>

  <button type="submit">Absenden</button>
</form>
```

**3. Beim Absenden im Browser validieren.** `novalidate` ersetzt die nativen Fehlerblasen durch bleibende Meldungen unter jedem Feld, wie es das RGESN verlangt („das betroffene Feld und die nötige Korrektur“); `checkValidity()` wendet die im HTML angegebenen Regeln an, ohne Bibliothek:

```js
const formular = document.querySelector('#anmeldung');

formular.addEventListener('submit', (ereignis) => {
  let erstesUngueltigesFeld = null;

  for (const feld of formular.querySelectorAll('input, select, textarea')) {
    const gueltig = feld.checkValidity();
    feld.setAttribute('aria-invalid', String(!gueltig));
    const bereich = document.getElementById(`${feld.id}-fehler`);
    // Meldung des Felds, sonst die des Browsers oder von setCustomValidity()
    const meldung = gueltig ? '' : feld.dataset.fehler ?? feld.validationMessage;
    if (bereich) bereich.textContent = meldung;
    if (!gueltig && !erstesUngueltigesFeld) erstesUngueltigesFeld = feld;
  }

  if (erstesUngueltigesFeld) {
    ereignis.preventDefault(); // keine Serveranfrage
    erstesUngueltigesFeld.focus();
  }
});
```

`preventDefault()` erspart den Umweg über den Server: Solange ein Feld ungültig ist, wird das Formular nicht gesendet.

**4. Die serverseitige Validierung mit denselben Regeln beibehalten.** Die clientseitige lässt sich umgehen, und die des Servers greift, wenn das JavaScript nicht lädt. Ein `pattern`, das mehr zulässt als die Prüfung des Servers, würde den Austausch wieder erzeugen, den das Kriterium vermeiden will.

**5. Kontrollieren**, wie es die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) vorschlägt: bei geöffnetem Tab **Netzwerk** das Formular mit leeren oder falsch ausgefüllten Feldern absenden. Es darf keine Anfrage erscheinen, und jedes fehlerhafte Feld muss seine Meldung anzeigen.

**6. In der Erklärung dokumentieren**, welche Formulare geprüft wurden. Zum Beispiel: „Die 3 Formulare des Dienstes geben unter jedem Feld das erwartete Format an und werden vor dem Senden im Browser validiert. Am 13. Dezember 2026 im Tab Netzwerk geprüft.“

{{% /tab %}}
{{% tab tabName="Barrierefreiheit: mehr als Ökodesign" id="Accessibilité : au-delà de l'écoconception" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Der erste Teil von Kriterium 4.10 – die Nutzenden über das erwartete Format zu informieren – ist auch eine eigenständige **Anforderung der Barrierefreiheit**. [Kriterium 11.10 des RGAA](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#11.10) (auf Französisch) („Wird die Eingabekontrolle in jedem Formular sachgerecht verwendet?“) verlangt insbesondere in seinem Test 11.10.5, dass eine Angabe zum verpflichtenden Datentyp oder Format „im Label oder im zugehörigen Textabschnitt des Feldes vor dem Absenden des Formulars sichtbar“ ist. Es stützt sich auf die WCAG-Kriterien [3.3.1 „Fehlererkennung“](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html) und [3.3.2 „Beschriftungen oder Anweisungen“](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html). Ein Formular, das in diesem Punkt dem RGAA entspricht, erfüllt bereits die Hälfte des RGESN-Kriteriums.

Der zweite Teil – clientseitig validieren – verlangt dagegen eine Differenzierung. Das [GOV.UK Design System](https://design-system.service.gov.uk/patterns/validation/), das Designsystem der britischen Verwaltung, empfiehlt, die native HTML5-Validierung der Browser zu deaktivieren („{{< lang en >}}To turn off HTML5 validation, add 'novalidate' to your form tags{{< /lang >}}“), weil sich Aussehen und Inhalt ihrer Fehlerblasen nicht steuern lassen, und eine clientseitige Validierung nur bei nachgewiesenem Bedarf der Nutzenden zu ergänzen, mit dem Hinweis „{{< lang en >}}it's hard to tell the user about errors in a way that works reliably across different browsers and assistive technologies{{< /lang >}}“. Es rät auch davon ab, ein Feld schon beim Verlassen zu validieren, statt den Klick auf „Weiter“ oder „Absenden“ abzuwarten. Für ein Datum, das die Nutzenden kennen, etwa ihr Geburtsdatum, verlangt sein [Muster „Dates“](https://design-system.service.gov.uk/patterns/dates/) drei Felder (Tag, Monat, Jahr) und behält den Kalender nahen Terminen vor, etwa einer Verabredung.

Beide Ansätze sind nicht unvereinbar: Es ist möglich, **clientseitig beim Absenden** zu validieren und dabei eigene, bleibende und dem Feld zugeordnete Fehlermeldungen anzuzeigen – was sowohl die Serveranfrage vermeidet, auf die das RGESN zielt, als auch die Grenzen der nativen Fehlerblasen, auf die GOV.UK hinweist. Das ist der Ansatz im Tab [„Umsetzung“](#complement-mise-en-oeuvre).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Kriterium 4.10 hat eine direkte Entsprechung in der [Empfehlung Nr. 4 des Themenbereichs Inhalte](https://gr491.isit-europe.org/en/?famille=contents&num_reco=4) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Den Nutzenden die Wahrnehmung der Inhalte erleichtern“, mit ihrem [Kriterium zu Formularen](https://gr491.isit-europe.org/en/crit.php?id=4-contents-data-entry-in-forms-is-a-source-38a974): „Wird die Gültigkeit der Daten vor dem Absenden des Formulars kontrolliert?“

Seine beiden Tests decken sich fast genau mit den beiden Teilen des RGESN-Kriteriums – informieren, dann kontrollieren:

- „Haben Sie jedem Eingabefeld einen Wertebereich oder ein Format zugeordnet?“
- „Sind die in jedem Feld erwarteten Daten klar benannt und werden sie möglichst früh nach der Eingabe durch die Nutzenden kontrolliert?“

Die Erläuterungen des Kriteriums fassen den ökologischen Mechanismus zusammen: „Werden die Daten erst nach dem Absenden des Formulars kontrolliert, steigt die Zahl der Austauschvorgänge. Das Format der erwarteten Daten vor dem Senden an den Server zu kontrollieren, verringert Datenübertragungen und unnötige Verarbeitungen.“ Als Mittel zur Prüfung nennt das GR491 im Übrigen den Tab **Netzwerk** der Entwicklerwerkzeuge von Chrome – eben den, der im Tab [„Umsetzung“](#complement-mise-en-oeuvre) verwendet wird.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat kein mit „RGESN 4.10“ gekennzeichnetes Blatt. Das Blatt [**RWEB 0014 – „Unterstützte Eingabe der Autovervollständigung vorziehen“**](https://rweb.greenit.fr/en/fiches/RWEB_0014-prefer-assisted-input-to-autocomplete), das [Kriterium 4.9](../4-9_requetes-saisie-utilisateur/) nennt, deckt sich jedoch mit seinem ersten Teil: Die „unterstützte Eingabe“ besteht darin, „die Nutzenden durch lokal verwaltete Informationen und Hinweise zu führen, was den Austausch mit dem Server verringert“. Das erwartete Format unter jedem Feld anzugeben, ist ihre einfachste Form.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 4.10 **ausdrücklich** in seinem Abschnitt [**7.7 Formulare**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-7-forms): „Die Nutzenden vor dem Absenden des Formulars über das erwartete Eingabeformat zu informieren, erfüllt Kriterium 4.10“. Er erklärt den Mechanismus aus Sicht der Nutzenden: „Kennen Nutzende das erwartete Eingabeformat nicht im Voraus, besteht die Gefahr, dass sie falsch antworten und das Formular mehrmals absenden, wodurch überflüssige Anfragen entstehen.“ Und empfiehlt:

- „Pflichtfelder klar kennzeichnen (und für Screenreader oben auf der Seite)“;
- „ein Eingabebeispiel am oder unter dem Feld angeben (ein Beispiel im Feld ist nicht barrierefrei, da es bei der Eingabe verschwindet)“;
- „wo möglich und sinnvoll, das Eingabeformat einschränken (nur Ziffern, Datumsformat usw.)“;
- „bei Eingabefehlern eindeutige Fehlermeldungen anzeigen, und zwar an der Stelle des betroffenen Feldes“;
- „die Eingaben ohne Serveranfrage im Frontend validieren (erfordert Hilfe aus der Entwicklung)“.

Die zweite Empfehlung enthält einen Hinweis, den das RGESN nicht gibt: Das Formatbeispiel darf nicht im Attribut `placeholder` des Feldes stehen, das verschwindet, sobald getippt wird – genau dann, wenn es gebraucht wird. Derselbe Abschnitt erinnert daran, dass vor der Optimierung eines Formulars zu fragen ist, ob es überhaupt nützlich ist (siehe die [Praxisbeispiele](#plus-loin-retours-dexperience)).

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), die auch [Kriterium 4.9](../4-9_requetes-saisie-utilisateur/) nennt, greift das Kriterium in ihrer Rubrik **Formulare** in der Prototyping-Phase auf: „Die Nutzenden vor dem Bestätigen über das erwartete Eingabeformat informieren und Eingabefehler vor dem Absenden des Formulars anzeigen.“

{{% /tab %}}

{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“** und wendet die Empfehlung der Designers Éthiques an: „Die Felder sind, wenn nötig, unter dem Label mit einer Beschreibung samt Beispiel für das erwartete Format versehen.“ Nicht alle Felder brauchen einen Hilfetext (ein Name, eine Stadt); überall einen zu ergänzen, würde das Formular überladen.

Auch [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt es als erfüllt, in beiden Teilen des Kriteriums: „Die Formulare beruhen auf Auswahllisten, Kontrollkästchen, Datumsangaben und freien Texten. Datumsformate und Textlängen sind angegeben. Vor dem Senden der Anfrage erfolgt eine clientseitige Validierung.“ Jede Auswahlliste und jedes Kontrollkästchen ersetzt ein freies Feld und schließt Formatfehler von vornherein aus.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es für ihr einziges Formular als erfüllt, die Anmeldung zum Newsletter, „dessen Format vom Browser angezeigt und kontrolliert wird“ (Bewertung vom 28. Mai 2024). Bei einem einzigen Feld genügt die native Validierung des Browsers.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„Erfüllt“**, obwohl seine Begründung einen Fall der Nichtanwendbarkeit beschreibt: „Derzeit sind Formulare nur auf Websites Dritter eingebunden.“ Das Kriterium ist „N/A, wenn der digitale Dienst nicht auf einem Formular beruht“; gehören diese Websites Dritter zum Nutzungsweg, wie der Ticketverkauf, sind ihre Formulare zu bewerten.

Schließlich berichtet der [Leitfaden der Designers Éthiques](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-7-forms) vom eigenen Fall: Auf ihrer Website „wurde das WordPress-Kontaktformular durch eine einfache E-Mail-Adresse ersetzt“. Die Zahl der Spam-Nachrichten „ist von etwa zehn pro Tag auf einige wenige pro Woche gesunken“. Ohne Formular wird das Kriterium nicht anwendbar.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

- [Kriterium 4.9](../4-9_requetes-saisie-utilisateur/) (Anfragen bei der Eingabe): 4.9 betrifft die **während** der Eingabe ausgelösten Anfragen, 4.10 die beim **Absenden**. Ein Formular ohne Autovervollständigung, das nur vom Server validiert wird, erfüllt das eine und das andere nicht;
- [Kriterium 4.11](../4-11_poids-formats-fichiers/) (erwartete Dateigrößen und -formate): dieselbe Logik für Dateien, bei denen ein Fehler die Übertragung der ganzen Datei kostet;
- [Kriterium 4.5](../4-5_composants-natifs/) (native Komponenten): die native Validierung des Browsers statt einer Bibliothek.

{{% /tab %}}
{{< /tabs >}}
