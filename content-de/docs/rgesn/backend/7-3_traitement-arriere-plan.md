---
weight: 300
title: "7.3 - Information über eine laufende Verarbeitung"
description: "Kriterium 7.3 des RGESN: das zweite Absenden eines Formulars blockieren, eine barrierefreie Statusmeldung anzeigen, Langes im Hintergrund verarbeiten und Duplikate serverseitig ignorieren."
icon: "hourglass_top"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## Informiert der digitale Dienst die Nutzenden über eine im Hintergrund laufende Verarbeitung?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Backend |
| **Kriterium** | 7.3 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Hintergrundverarbeitung durchführt |
| **Betroffene Rollen** | Entwicklung, Produktmanagement |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.3/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Gleichzeitige Anfragen vermeiden, die die Nutzenden auslösen, wenn sie nicht wissen, dass ihre Aktion gerade bearbeitet wird.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die Aktion, die die Verarbeitung auslöst (zum Beispiel eine Schaltfläche zum Absenden eines Formulars), nicht verfügbar machen, sobald die Nutzenden sie gestartet haben und solange die Anfrage bearbeitet wird. Die Nutzenden sind außerdem darüber zu informieren, dass die Verarbeitung läuft, gegebenenfalls mit Angabe einer ungefähren Verarbeitungsdauer.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Funktionstests durchführen, mit denen sich prüfen lässt, dass die Schaltfläche oder das auslösende Element deaktiviert ist, während eine Aktion verarbeitet wird, und dass ein visueller Hinweis oder eine Wartemeldung die Nutzenden informiert.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

**1. Die Verarbeitungen auflisten, die Zeit brauchen**, wie es das GR491 verlangt: Absenden eines Formulars, Export, Import, Umwandlung von Dateien. Das Protokoll der Antwortzeiten aus [Kriterium 7.1](../7-1_cache-serveur/) macht sie sichtbar.

**2. Das Formular sperren und das Warten ankündigen.** Das im Tab [„Der Doppelklick“](#complement-le-double-clic) getestete Skript:

```html
<form method="post" action="/antrag" id="antrag">
  …
  <button name="action" value="absenden">Absenden</button>
</form>
<p id="status" role="status"></p>
```

```js
const form = document.querySelector('#antrag');
const button = form.querySelector('button');
const status = document.querySelector('#status');
const beschriftung = button.textContent;

form.addEventListener('submit', (e) => {
  if (e.defaultPrevented) return; // Eingabe von der Validierung abgelehnt: nicht sperren
  if (form.dataset.gesendet) { e.preventDefault(); return; }
  form.dataset.gesendet = 'ja';
  button.setAttribute('aria-disabled', 'true');
  button.textContent = 'Wird gesendet …';
  status.textContent = 'Wird gesendet, bitte warten.';
});

// Beim Zurückgehen kommt die Seite noch gesperrt aus dem Browser-Cache zurück.
window.addEventListener('pageshow', (e) => {
  if (!e.persisted) return;
  delete form.dataset.gesendet;
  button.removeAttribute('aria-disabled');
  button.textContent = beschriftung;
  status.textContent = '';
});
```

Der Bereich `role="status"` ist schon beim Laden der Seite vorhanden, leer: Ein Screenreader liest den dort eingefügten Text vor. Ein Stil `button[aria-disabled="true"]` macht den Zustand sichtbar. Prüft ein Skript die Eingabe (Kriterium [4.10](../../ux-ui/4-10_format-saisie/#complement-mise-en-oeuvre)), muss es vor diesem stehen: Ein abgelehntes Absenden sperrt das Formular dann nicht.

**3. Langes im Hintergrund verarbeiten.** Bei einem Export oder Import von mehreren Sekunden den Auftrag speichern und sofort antworten. Die Arbeit kommt dann in eine Aufgabenwarteschlange (Symfony Messenger, Celery, Sidekiq …). Die Warteseite nennt eine ungefähre Dauer, zum Beispiel „Wird erzeugt, etwa 30 Sekunden“. Bei einer Verarbeitung von mehreren Minuten informiert am Ende eine E-Mail, wie es RWEB 0007 vorschlägt.

**4. Duplikate serverseitig ignorieren**, für die Fälle, in denen das Skript nicht ausgeführt wird. Das Formular enthält ein eindeutiges, bei der Anzeige erzeugtes Token in einem versteckten Feld `sende_token`. Eine Eindeutigkeitsbedingung verhindert das zweite Speichern:

```sql
CREATE UNIQUE INDEX antrag_sende_token ON antrag (sende_token);

INSERT INTO antrag (sende_token, betreff) VALUES ($1, $2)
ON CONFLICT (sende_token) DO NOTHING;
```

Ist der Antrag bereits vorhanden, gibt der Server dieselbe Bestätigungsseite zurück.

**5. Testen**, wie es die Prüfmethode verlangt. Im Tab **Netzwerk** der Entwicklerwerkzeuge eine langsame Verbindung wählen und dann zweimal auf die Schaltfläche klicken. Prüfen, dass nur eine Anfrage gesendet wird, dass die Schaltfläche nicht verfügbar ist und dass die Meldung erscheint. Danach zurückgehen und prüfen, dass das Formular wieder benutzbar ist.

**6. In der Ökodesign-Erklärung dokumentieren.** Zum Beispiel: „Formulare während des Sendens gesperrt, mit einer Statusmeldung. Exporte im Hintergrund verarbeitet, mit angezeigter geschätzter Dauer. Duplikate serverseitig ausgeschlossen.“

{{% /tab %}}

{{% tab tabName="Der Doppelklick" id="Le double clic" %}}

Betroffene Rollen: Entwicklung

Getestet am 30. Oktober 2026 in Chromium 155 auf einem lokalen Server, der in zwei Sekunden antwortet: ein Doppelklick auf die Schaltfläche zum Absenden eines `POST`-Formulars, im Abstand von 150 und dann 600 ms.

| Formular | Vom Server verarbeitete Anfragen | Gesendeter Wert der Schaltfläche |
|---|---:|---|
| Ohne Skript | **2** | Ja |
| `disabled` im Ereignis `submit` auf die Schaltfläche gesetzt | 1 | **Nein** |
| Sperre in JavaScript und `aria-disabled`, Skript aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre) | 1 | Ja |
| Absenden über Turbo 7.3, verwendet von DiaLog | 1 | Ja |

**Ohne Skript verarbeitet der Server den Antrag zweimal.** Beim zweiten Klick bricht der Browser die erste Anfrage ab (`net::ERR_ABORTED`), aber der Server hat sie bereits erhalten. Er legt zwei Datensätze an oder sendet zwei E-Mails.

**Durch `disabled` geht der Wert der Schaltfläche verloren.** Der Browser stellt die Daten des Formulars nach dem Ereignis `submit` zusammen und schließt deaktivierte Felder davon aus ([HTML](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#constructing-the-form-data-set)). `name` und `value` der Schaltfläche verschwinden. Ein Server, der damit „Speichern“ von „Veröffentlichen“ unterscheidet, erhält eine unvollständige Anfrage.

**Beim Zurückgehen erscheint die gesperrte Seite.** Nach dem Absenden holt die Schaltfläche „Zurück“ die Seite aus dem Browser-Cache, mit der Schaltfläche noch auf „Wird gesendet …“. Das Skript muss sie im Ereignis `pageshow` zurücksetzen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

Kriterium 7.3 übernimmt fast wörtlich einen Ratschlag der [Empfehlung Nr. 2 des Themenbereichs Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) des [GR491](https://gr491.isit-europe.org/en/) (INR): [„Werden die Nutzenden über eine im Hintergrund laufende Verarbeitung informiert?“](https://gr491.isit-europe.org/en/crit.php?id=2-backend-some-processing-is-invisible-from-the-users-df0953). Seine Erläuterungen nennen den Grund: Manche Verarbeitungen „können unverstandene Antwortzeiten verursachen und die Nutzenden dazu verleiten, ihre Vorgänge zu wiederholen“. Sein Test: „Ist die Liste der Verarbeitungen erstellt, die kein sofortiges Ergebnis erfordern?“

Der benachbarte Ratschlag, [„Wurde die Einbindung einer asynchronen Verarbeitung bewertet?“](https://gr491.isit-europe.org/en/crit.php?id=2-backend-deferred-processing-of-operations-allows-the-demands-a0e1c9), fügt hinzu, dass eine zeitversetzte Verarbeitung ermöglicht, „die Lastanforderungen über einen längeren Zeitraum zu verteilen“.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet 7.3 kein Blatt zu. [**RWEB 0007 – „Wenn möglich eine asynchrone Verarbeitung anbieten“**](https://rweb.greenit.fr/en/fiches/RWEB_0007-provide-asynchronous-processing-whenever-possible) behandelt den längsten Fall: Die Nutzenden starten die Verarbeitung und werden am Ende benachrichtigt, „durch den Empfang einer E-Mail oder einer Benachrichtigung“. Sein Validierungsprinzip: **keine** synchrone Verarbeitung von mehr als einer Minute.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

Die Designers Éthiques zählen 7.3 in [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) zu den Interaktionen, die zu entwerfen sind. Ohne Information besteht bei den Nutzenden „die Gefahr, dass sie die Aktion erneut starten und überflüssige Anfragen erzeugen“.

{{% /tab %}}

{{% tab tabName="Barrierefreiheit" id="Accessibilité" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

**Die Wartemeldung muss angekündigt werden.** Kriterium 7.5 des [RGAA](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/) (auf Französisch), das dem Kriterium 4.1.3 der WCAG (Stufe AA) entspricht, betrifft Statusmeldungen. Eine Ergebnismeldung verwendet `role="status"` (Test 7.5.1). Eine Meldung, die den Fortschritt eines Prozesses angibt, verwendet `role="log"`, `role="progressbar"` oder `role="status"` (Test 7.5.3). Ohne diese Rolle liest ein Screenreader die Meldung nicht unbedingt vor.

**Auch eine deaktivierte Schaltfläche ist problematisch.** Das [GOV.UK Design System](https://design-system.service.gov.uk/components/button/) schreibt: „{{< lang en >}}Disabled buttons have poor contrast and can confuse some users, so avoid them if possible.{{< /lang >}}“ Das Attribut `disabled` nimmt die Schaltfläche außerdem aus der Tastaturnavigation heraus. Mit `aria-disabled="true"` bleibt die Schaltfläche lesbar und erreichbar, aber das Skript muss die Klicks ignorieren.

GOV.UK schlägt `data-prevent-double-click="true"` vor, das einen zweiten Klick ignoriert. Es erinnert daran, dass das nur mit JavaScript funktioniert: Man muss auch „{{< lang en >}}think about the issue server-side{{< /lang >}}“.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 30. Oktober 2026 erneut gelesen und der Quellcode von DiaLog eingesehen.

| Website | Erklärung | Begründung |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Erfüllt | „Die Nutzenden werden über eine im Hintergrund laufende Verarbeitung informiert, zum Beispiel beim Erzeugen des Word-Dokuments.“ |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | Nicht anwendbar | „Keine Hintergrundverarbeitung.“ |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht anwendbar | „Der digitale Dienst führt keine von den Nutzenden ausgelöste Hintergrundverarbeitung durch“ |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | Nicht im Einzelnen angegeben | — |

**DiaLog** deckt das Kriterium laut seinem [Quellcode](https://github.com/MTES-MCT/dialog) auf zwei Arten ab:

- Seine Formulare werden über Turbo 7.3 abgesendet, das kein Template mit `data-turbo="false"` abschaltet. Turbo deaktiviert die Schaltfläche während des Sendens und zeigt nach 500 ms einen Fortschrittsbalken an. Der Test im Tab [„Der Doppelklick“](#complement-le-double-clic) wurde mit dieser Version durchgeführt;
- der Link zum Word-Export zeigt „Dokument wird erzeugt …“ an und ignoriert weitere Klicks bis zum Ende des Downloads. Schlägt er fehl, weist eine Meldung darauf hin.

Die Meldung des Exports ersetzt den Text des Links, ohne einen Bereich `role="status"`, den Kriterium 7.5 des RGAA für eine Fortschrittsmeldung verlangt. Ein Screenreader liest sie daher möglicherweise nicht vor.

**Das Museum und FACE** erklären das Kriterium für nicht anwendbar. Das RGESN nennt jedoch die Schaltfläche zum Absenden eines Formulars als Beispiel: Ein Dienst mit Formularen ist betroffen, sobald deren Verarbeitung Zeit braucht. Das Museum hat mindestens eine Suchmaschine. Bei einer Suche kostet eine doppelte Anfrage wenig; bei einem Formular, das Daten speichert oder eine E-Mail sendet, erzeugt sie ein Duplikat.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

- [Kriterium 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (Anfragen während der Eingabe): die Anfragen vor dem Absenden begrenzen, so wie 7.3 sie währenddessen begrenzt;
- [Kriterium 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (Auswirkungen der Funktionen): vor dem Start einer aufwendigen Verarbeitung informieren, während 7.3 im Verlauf informiert;
- [Kriterium 4.13](../../ux-ui/4-13_notifications/) (Benachrichtigungen): Die E-Mail am Ende der Verarbeitung ist eine davon;
- [Kriterium 7.1](../7-1_cache-serveur/) (Server-Cache): Ein bereits berechnetes Ergebnis braucht keine Warteseite;
- [Kriterium 8.10](../../hebergement/8-10_decalage-asynchrone/) (zeitversetzte Verarbeitung): Eine Hintergrundaufgabe kann die Stunde abwarten, in der der Strom am wenigsten CO2 verursacht.

{{% /tab %}}
{{< /tabs >}}
