---
weight: 600
title: "1.6 - Datenerhebung"
description: "Kriterium 1.6 des RGESN: wie die Daten eines digitalen Dienstes verantwortungsvoll und mit Bedacht erhoben, gespeichert und aufbewahrt werden, über die reinen DSGVO-Pflichten hinaus."
icon: "database"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Erhebt der digitale Dienst Daten verantwortungsvoll und mit Bedacht?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Strategie |
| **Kriterium** | 1.6 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Data Science, Leitung Recht |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.6/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Diese Praxis soll zu einer verantwortungsvollen und bedachten Datenerhebung anregen, ergänzend zu den gesetzlichen Pflichten der Datenminimierung, die die Datenschutz-Grundverordnung (DSGVO) für personenbezogene Daten vorsieht.

Wie der Bericht der französischen Datenschutzbehörde CNIL „[Daten, Fußabdruck und Freiheiten](https://www.cnil.fr/sites/cnil/files/2023-07/cnil_cahier_ip9_0.pdf)“ (2023, auf Französisch) hervorhebt, gehen manche Anforderungen des Datenschutzes und Ziele des Ökodesigns Hand in Hand.

Es geht also darum, **weniger Daten** durch den Dienst **zu erheben**, zu verarbeiten und zu speichern, einschließlich der **nicht personenbezogenen Daten und Metadaten**, um die Nutzung der IT-Ressourcen zu optimieren. Um das ressourcenintensive Profiling der Nutzenden zu begrenzen, soll das Kriterium auch **die Erhebung und Verarbeitung von Metadaten zu Trackingzwecken einschränken**.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Klar festlegen, welche **Daten** für den Betrieb des Dienstes **notwendig** sind, im Einklang mit den **Zielgruppen** und ihren **Erwartungen**, wie sie in Kriterium 1.2 dieses Referenzrahmens festgelegt sind. Trägt eine **Angabe nicht direkt** dazu bei, das Nutzererlebnis zu verbessern oder den Dienst zu betreiben, sollte man eher in Betracht ziehen, **sie nicht zu erheben**. Die **Erhebung von Metadaten** zum Zweck des Profilings der Nutzenden ist zu **vermeiden**.

Für jede Art von Daten, die für den Betrieb des Dienstes und die Bedürfnisse der Nutzenden als wesentlich gilt, **die Bedingungen der Erhebung festlegen**; bei personenbezogenen Daten müssen sie ausdrücklich den Bestimmungen der **DSGVO** entsprechen. Bei **nicht personenbezogenen Daten** ist auch die **Aufbewahrungsdauer** zu **minimieren**, um eine übermäßige Speicherung zu vermeiden.

Systematisch für vollständige Information, das Widerspruchsrecht und/oder die Einholung der ausdrücklichen Einwilligung der Nutzenden für alle erhobenen Daten sorgen, auch für nicht personenbezogene.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

**Art** und **Menge der Daten** kontrollieren, die der Dienst erhebt, verarbeitet und speichert.

Bei personenbezogenen Daten ist die Minimierung der Erhebung unabhängig vom Ökodesign eine zwingende Vorgabe der DSGVO, die der Verantwortliche strikt einhalten muss.

Allgemeiner ist für alle erhobenen Daten (auch nicht personenbezogene) **in der Ökodesign-Erklärung** des Dienstes **zu begründen**, warum diese Erhebung im Hinblick auf die Zielgruppen des Dienstes (Kriterium 1.2) nötig ist und wie Verarbeitung und Aufbewahrungsdauer begrenzt werden; gegebenenfalls sind die Werkzeuge zur Einholung der Einwilligung zu dokumentieren. Bei personenbezogenen Daten kann auf das von der DSGVO vorgesehene Verzeichnis der Verarbeitungstätigkeiten verwiesen werden.

Keine Metadaten erheben, die dem Profiling der Nutzenden dienen, es sei denn, diese Erhebung ist für die Bedürfnisse der Zielgruppen des Dienstes (Kriterium 1.2) oder für seinen Betrieb wesentlich und die Nutzenden haben ausdrücklich und in informierter Weise eingewilligt und können die Erhebung jederzeit abschalten. Gegebenenfalls sind diese Angaben in der Ökodesign-Erklärung des digitalen Dienstes zu dokumentieren.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Data Science, Leitung Recht

**1. Ein Verzeichnis der erhobenen Daten führen**, zusammen mit dem Code versioniert: eine Zeile pro Angabe, personenbezogen oder nicht, Metadaten eingeschlossen.

| Angabe | Zweck | Dauer |
|---|---|---|
| E-Mail-Adresse | Newsletter, mit Einwilligung | Bis zur Abmeldung |
| Zugriffsprotokolle (IP, URL, Datum) | Sicherheit | 6 Monate bis 1 Jahr ([CNIL](https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation), auf Französisch) |
| Reichweitenmessung | Besuchsstatistik | 13 Monate für den Tracker, höchstens 25 Monate für die Daten ([CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience), auf Französisch) |

Eine Angabe ohne Zeile muss nicht erhoben werden. Die Fristen werden mit den Mechanismen des [Kriteriums 7.2](../../backend/7-2_durees-conservation/) umgesetzt.

**2. Die Granularität schon im Formular verringern**, wie es die CNIL anregt (Tab [„CNIL“](#sources-cnil)): das Geburtsjahr statt des vollständigen Datums.

```html
<label for="annee">Geburtsjahr</label>
<input id="annee" name="annee_naissance" type="number" inputmode="numeric" autocomplete="bday-year">
```

**3. Ein einziges Werkzeug zur Reichweitenmessung** (Blatt RWEB 0111 im Tab [„RWEB (GreenIT)“](#sources-rweb-greenit)), möglichst ohne Cookies. Bei Matomo schaltet eine Zeile vor `trackPageView` die Cookies ab ([Matomo](https://matomo.org/faq/general/faq_157/)):

```js
var _paq = window._paq = window._paq || [];
_paq.push(['disableCookies']);
_paq.push(['trackPageView']);
```

Mit einem Cookie kann das Werkzeug in Frankreich von der Einwilligung ausgenommen sein, wenn es die Bedingungen der [CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience) einhält (Seite vom 4. Juli 2025, auf Französisch): auf die Reichweitenmessung beschränkter Zweck, ausschließlich im Auftrag des Anbieters der Website, anonyme statistische Daten, keine Verfolgung von einer Website zur anderen.

**4. Prüfen, was der Dienst auf dem Endgerät ablegt**, ohne im Banner etwas zu akzeptieren, in einem privaten Browserfenster. Nach dem Laden in die Konsole einfügen:

```js
({
  cookies: document.cookie ? document.cookie.split('; ').map((c) => c.split('=')[0]) : [],
  localStorage: Object.keys(localStorage),
  sessionStorage: Object.keys(sessionStorage),
  indexedDB: (await indexedDB.databases()).map((b) => b.name),
})
```

`HttpOnly`-Cookies erscheinen dort nicht: Der Tab **Anwendung** von Chromium oder **Web-Speicher** von Firefox zeigt sie alle. Die kontaktierten Drittdomains lassen sich mit dem Skript des [Kriteriums 6.7](../../frontend/6-7_domaine-unique/) erfassen.

Getestet am 30. Oktober 2026 in Chromium 155, vor jeder Auswahl in den Bannern:

- **DiaLog** legt nichts ab;
- **Les e-novateurs** legen ein Sprach-Cookie und das von Wysistat ab, ihrer Reichweitenmessung;
- **das Kunstmuseum Nantes** legt neben dem Cookie seines Banners drei Cookies von Piano Analytics ab, die 13 Monate gültig sind, darunter eine Browserkennung. Eines davon speichert den Modus „essential“, den [Piano](https://docs.piano.io/en/compliance/consent-management) für eine von der Einwilligung ausgenommene Messung vorsieht;
- **SPOTE** legt ein Cookie `SRV` auf der eigenen Domain und auf `audience-sites.din.developpement-durable.gouv.fr` ab.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: das Verzeichnis oder, bei personenbezogenen Daten, einen Verweis auf das Verzeichnis der Verarbeitungstätigkeiten, wie es die Prüfmethode erlaubt; das Werkzeug zur Reichweitenmessung und seine Einstellungen; die ohne Einwilligung abgelegten Cookies und ihre Begründung.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Data Science

Drei Blätter des [RWEB-Referenzrahmens des Collectif GreenIT](https://rweb.greenit.fr/en) enthalten konkrete, bezifferte Prüfregeln für dieses Kriterium:

- [RWEB 0111 – „Analysewerkzeuge und erhobene Daten begrenzen“](https://rweb.greenit.fr/fr/fiches/RWEB_0111-limiter-les-outils-d-analytics-et-les-donnees-collectees) (auf Französisch) *(Auswirkung 4/5, Priorität 4/5)*: nicht mehr als **ein einziges Analysewerkzeug** einsetzen. Das Blatt zeigt ein häufiges Anti-Pattern: Google Analytics, Matomo und ContentSquare nebeneinander in einem Dienst, um „den Gewohnheiten jedes Teammitglieds“ im Marketing gerecht zu werden, wobei jedes Werkzeug Anfragen, JavaScript-Dateien und Cookies hinzufügt.
- [RWEB 0023 – „Das gespeicherte Datenvolumen auf das Nötigste verringern“](https://rweb.greenit.fr/en/fiches/RWEB_0023-reduce-stored-data-volume-to-the-bare-minimum) *(Auswirkung 4/5, Priorität 5/5)*: nur speichern, was unverzichtbar oder gesetzlich vorgeschrieben ist, mit Archivierung im Cold Storage nach einer ersten Zugriffsphase, Löschung nach Ablauf der Aufbewahrungsfrist und regelmäßiger Bereinigung von Dubletten und veralteten Einträgen. Die dort genannte Frist von „18 Monaten“ gilt nicht allgemein: Die DSGVO legt keine Dauer fest, sie ergibt sich aus dem Zweck der Verarbeitung (siehe [Kriterium 5.8](../../contenus/5-8_archivage-suppression/)). Prüfkriterium: Die Menge gespeicherter Daten ohne Nutzen für den Dienst muss auf null sinken.
- [RWEB 0062 – „Die Größe der Cookies optimieren“](https://rweb.greenit.fr/en/fiches/RWEB_0062-optimise-cookie-size): in Cookies nur Daten speichern, die für den Betrieb unbedingt nötig sind (zum Beispiel eine Sitzungskennung), keine vollständigen Geschäftsobjekte.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Data Science, Leitung Recht

Kriterium 1.6 des RGESN entspricht der [Empfehlung Nr. 1 des Themenbereichs Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1) des [GR491](https://gr491.isit-europe.org/en/) (INR): „Die Auswirkungen der Speicherung von Daten und des Zugriffs darauf verringern“. Sie hinterfragt mehr als nur das gespeicherte Volumen, unter anderem:

- **Tatsächlicher Nutzen**: Sind die erhobenen Datensätze wirklich notwendig?
- **Sensible Daten**: Sind die erhobenen sensiblen Daten unverzichtbar?
- **Lebenszyklus**: Haben die Daten ein vorgesehenes Löschdatum? Werden veraltete Daten tatsächlich gelöscht?
- **Unterschiedliche Verwaltung**: Werden „aktive“ und „inaktive“ Daten unterschiedlich verwaltet (z. B. aktive Daten im Speicher-Cache, inaktive im Cold Storage)?
- **Replikation**: Ist die Replikation der Datenbanken nach der Sensibilität und dem tatsächlichen Verfügbarkeitsbedarf ausgelegt statt nach Standardwerten?

{{% /tab %}}

{{% tab tabName="CNIL" %}}

Betroffene Rollen: Leitung Recht

Das [Cahier IP Nr. 9 „Daten, Fußabdruck und Freiheiten“](https://linc.cnil.fr/cahier-ip9-donnees-empreinte-et-libertes) (LINC – CNIL, 2023, auf Französisch), das im RGESN-Merkblatt dieses Kriteriums bereits genannt ist, dokumentiert ausführlich, wo Datenschutz und digitale Suffizienz zusammenlaufen – und wo sie **einander widersprechen**:

- **Gemeinsamkeiten**: Datenminimierung, Speicherbegrenzung und Zweckbindung (die die DSGVO bereits vorschreibt) entsprechen direkt den Zielen digitaler Suffizienz – eine Art „digitale Hygiene“, die beiden Anliegen gemeinsam ist.
- **Spannungen**: Umgekehrt **vergrößern** manche Datenschutzpflichten den ökologischen Fußabdruck der Verarbeitung – die Kryptografie zum Schutz personenbezogener Daten ist das am besten dokumentierte Beispiel des Hefts. Datenschutz und Ökodesign gehen also nicht immer in dieselbe Richtung, und eine ausdrückliche Abwägung kann nötig sein.

Der Praxisleitfaden der CNIL [Erhobene Daten minimieren](https://www.cnil.fr/fr/minimiser-les-donnees-collectees) (auf Französisch) ergänzt dies um praktische Fragen, die sich direkt auf dieses Kriterium übertragen lassen: Ist diese Angabe für *alle* Nutzergruppen nötig oder nur für bestimmte? Lässt sich die Granularität verringern (z. B. Geburtsjahr statt vollständiges Datum), ohne die Funktion zu beeinträchtigen? Gibt es ein System zur automatischen Löschung nach Ablauf der Aufbewahrungsfrist?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Leitung Recht, Data Science

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C behandeln dieses Kriterium in [**„{{< lang en >}}Promote responsible data practices{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices): personenbezogene Daten nur für einen festgelegten Zweck erheben und aufbewahren und nicht länger als nötig („{{< lang en >}}for a defined purpose and for no longer than necessary{{< /lang >}}“). Die Empfehlung verlangt außerdem, dass Löschung und Widerruf der Einwilligung überall greifen, auch in Backups und Caches, und dass veraltete Inhalte und Daten nach einem veröffentlichten Zeitplan archiviert oder gelöscht werden.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Anders als bei den übrigen Kriterien des Themenbereichs Strategie gehen die eingesehenen Ökodesign-Erklärungen kaum auf ihre Datenerhebung ein. [DiaLog](https://dialog.beta.gouv.fr/ecoconception) und [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (beide auf Französisch) erfüllen das Kriterium mit zwei Sätzen: keine „Erhebung von Metadaten zu Werbezwecken“ und Verarbeitung personenbezogener Daten gemäß der DSGVO. Keine nennt die Zahl der Messwerkzeuge oder die Aufbewahrungsdauer der Daten. Dieses Schweigen ist selbst ein Hinweis: Die Datenminimierung wird in der Praxis eher unter dem Blickwinkel der DSGVO dokumentiert (Verzeichnis der Verarbeitungstätigkeiten, Datenschutz-Folgenabschätzung) als unter dem des Ökodesigns.

Die [Ökodesign-Erklärung des Kunstmuseums Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, zur v2 des RGESN, auf Französisch) bildet eine Ausnahme: Das Kriterium ist als „In Prüfung“ gekennzeichnet, mit ausdrücklicher Selbstkritik statt einer Erklärung vollständiger Konformität – „Die Erhebung personenbezogener Daten erfolgt unter Einhaltung der DSGVO. […] Die Einbindung von YouTube erfordert die Erhebung zusätzlicher Daten, die der Einwilligung der Nutzenden unterliegen. In dieser Hinsicht sollte die Verwendung von YouTube infrage gestellt werden.“ Der Dienst benennt seine Schwachstelle also selbst, statt sie zu verschweigen – ein seltenes Beispiel für Transparenz bei einem ungelösten Kompromiss.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium in ihrer am 21. September 2026 aktualisierten Erklärung als „Erfüllt“. Ihre Reichweitenmessung läuft über Wysistat, „unter den von der CNIL festgelegten Bedingungen für die Ausnahme von der Einwilligung“: anonyme Statistiken, ohne Verfolgung von einer Website zur anderen. Die E-Mail-Adresse wird nur mit Einwilligung für den Newsletter erhoben, und die Konten der Lesenden beschränken sich auf das „unbedingt Notwendige“, dank einer Anmeldung per Einmal-Link ohne gespeichertes Passwort.

Allein das im Tab [„RWEB (GreenIT)“](#sources-rweb-greenit) beschriebene Anti-Pattern des Blatts RWEB 0111 rechtfertigt es, dieses Kriterium bei jedem Ökodesign-Review zu prüfen ([Kriterium 1.4](../1-4_revue-ecoconception/)).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Data Science, Leitung Recht

- [Kriterium 7.2](../../backend/7-2_durees-conservation/) (Aufbewahrungsfristen): Eine erhobene Angabe braucht auch ein Enddatum;
- [Kriterium 5.8](../../contenus/5-8_archivage-suppression/) (Archivierung und Löschung von Inhalten): dieselbe Logik für veröffentlichte Inhalte;
- [Kriterium 1.7](../1-7_niveau-chiffrement/) (Verschlüsselungsniveau): weniger sensible Daten, weniger zu schützende Daten;
- [Kriterium 6.6](../../frontend/6-6_capteurs-terminaux/) (Sensoren der Endgeräte): Ein Sensorwert ist eine Datenerhebung wie jede andere;
- [Kriterium 9.4](../../algorithmie/9-4_donnees-apprentissage/) (Trainingsdaten): dieselbe Minimierung für das Training von Modellen.

{{% /tab %}}
{{< /tabs >}}
