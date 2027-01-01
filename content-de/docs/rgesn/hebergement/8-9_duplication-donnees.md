---
weight: 900
title: "8.9 - Duplizierung der Daten nach Bedarf"
description: "Kriterium 8.9 des RGESN: pro Funktion ein Service-Level (SLA, RPO, RTO) festlegen, die leichteste Wiederanlaufstrategie wählen, die es einhält, nur kritische Daten duplizieren und inkrementell sichern."
icon: "content_copy"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Dupliziert der digitale Dienst Daten nur, wenn es nötig ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.9/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Hosting |
| **Kriterium** | 8.9 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst kein Hosting nutzt |
| **Betroffene Rollen** | Leitung Hosting, Speichertechnik, Leitung IT-Sicherheit, Systemarchitektur/-technik |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.9/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die genutzten IT- und Speicherressourcen verringern.

Es geht um die Frage, ob das gewählte Service-Level zum Bedarf passt. Je höher die verlangte Verfügbarkeit, desto mehr wird eine finanziell und ökologisch aufwendige Infrastruktur beansprucht.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Nicht systematisch alle Daten duplizieren, sondern die Daten ermitteln, die dupliziert werden müssen (zum Beispiel kritische oder sehr stark angefragte Daten). Zu finden ist ein Gleichgewicht zwischen Absicherung (um Datenverlust zu vermeiden) und Verstreuung (zu viele überall zu haben).

Die Zweckmäßigkeit der Redundanz des Dienstes hinterfragen, um das richtige Maß festzulegen. Ist es kritisch, wenn eine der Funktionen des Dienstes eine gewisse Zeit lang nicht verfügbar ist?

- Backup & Restore ist am günstigsten und passt bestens zu Anwendungen mit einem RTO (Recovery Time Objective) oder RPO (Recovery Point Objective) von einigen Stunden.
- Pilot Light, also zum Beispiel eine „gespiegelte“ / duplizierte Datenbank, aber mit ausgeschalteten virtuellen Maschinen. Dieses Verfahren ist etwas teurer als Backup & Restore und funktioniert für die meisten Anwendungen, die keine extremen SLA-Anforderungen (Service Level Agreement) haben (unter 1 Stunde).
- Warm Standby, wenn die VMs bereits laufen, aber mit begrenzter Skalierbarkeit, fast in Echtzeit, bei einem Vorfall aber möglicherweise in leicht verminderter Qualität.
- Hot Standby an mehreren Standorten: volle Resilienz für Echtzeit-SLAs (Service Level Agreements). Es wird kein Ausfall des Dienstes toleriert, aber das hat zwangsläufig seinen Preis.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen, prüfen, dass es ein an den Bedarf angepasstes SLA (Service Level Agreement) gibt.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Systemarchitektur/-technik, Speichertechnik

**1. Das Service-Level pro Funktion festlegen**, gemeinsam mit den Fachbereichen, wie es das GR491 verlangt. Zum Beispiel, zum Anpassen:

| Funktion | Verfügbarkeit | RPO | RTO | Strategie |
|---|---|---|---|---|
| Öffentliche Ansicht | 99,5 % | 24 Std. | 4 Std. | Backup und Wiederherstellung |
| Eingabe der Vorgänge | 99,9 % | 1 Std. | 1 Std. | Pilot Light |
| Zahlung, Notfall | 99,99 % | Kein Verlust | Einige Minuten | Warm oder Hot Standby |

**2. Nur duplizieren, was es rechtfertigt.** Caches, Vorschaubilder und Exporte lassen sich neu berechnen: Sie brauchen weder Replikation noch Backup.

**3. Inkrementell sichern**, mit Deduplizierung und einer Aufbewahrungsdauer. Zum Beispiel mit restic:

```sh
restic backup /srv/daten
restic forget --keep-daily 7 --keep-weekly 4 --keep-monthly 12 --prune
```

Bei jedem Backup werden nur die geänderten Blöcke gesendet. Der zweite Befehl behält 7 tägliche, 4 wöchentliche und 12 monatliche Backups und gibt den Rest frei.

**4. Die Wiederherstellung testen**, mindestens einmal pro Jahr, und den tatsächlichen RTO messen. Ein nie getestetes Ziel ist kein Service-Level.

**5. Das SLA in der Ökodesign-Erklärung dokumentieren**, wie es die Prüfmethode verlangt: die Tabelle aus Schritt 1, die gewählte Strategie und das Datum des letzten Wiederherstellungstests.

{{% /tab %}}

{{% tab tabName="Das Service-Level wählen" id="Choisir le niveau de service" %}}

Betroffene Rollen: Leitung Hosting, Systemarchitektur/-technik

Drei Größen definieren das Service-Level:

- die **Verfügbarkeit** (SLA): der Anteil der Zeit, in der der Dienst funktioniert;
- der **RPO** (*Recovery Point Objective*): die Datenmenge, deren Verlust hingenommen wird, ausgedrückt in Zeit;
- der **RTO** (*Recovery Time Objective*): die hinnehmbare Dauer der Unterbrechung.

Jede „9“ mehr bei der Verfügbarkeit teilt die zulässige Unterbrechung durch zehn:

| Verfügbarkeit | Zulässige Unterbrechung pro Jahr |
|---|---:|
| 99 % | 3,65 Tage |
| 99,9 % | 8,8 Stunden |
| 99,99 % | 53 Minuten |

Die vier Strategien des RGESN ordnen sich nach diesen Zielen und danach, was sie dauerhaft laufen lassen:

| Strategie | Typischer RTO | Was dauerhaft läuft |
|---|---|---|
| Backup und Wiederherstellung | Einige Stunden | Nur das Produktivsystem, dazu der Speicher der Backups |
| Pilot Light | Etwa eine Stunde | Eine Kopie der Datenbank, ohne Anwendungsserver |
| Warm Standby | Einige Minuten | Ein zweites, verkleinertes Produktivsystem |
| Hot Standby an mehreren Standorten | Keine Unterbrechung | Zwei vollständige Produktivsysteme |

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Speichertechnik, Leitung IT-Sicherheit

Die [Empfehlung Nr. 3 des Themenbereichs Hosting](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) des [GR491](https://gr491.isit-europe.org/en/) (INR) enthält zwei Kriterien mit Priorität **High**:

- [„Ist die Hochverfügbarkeit modular konzipiert?“](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-the-security-needs-are-different-depending-on-242cad), mit dem Test: „Ist der Absicherungsbedarf für jede Funktion festgelegt?“ Dieselbe „allgemeine Exzellenzregel“ ist nicht immer nötig;
- [„Ist das Backup-System inkrementell?“](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-security-is-one-of-the-key-points-115877), mit dem Test: „Wie groß ist das Volumen der täglichen Backups?“ Nicht geänderte Daten „haben keinen Grund, Backup-Speicher unnötig zu belegen“.

Ein Ratschlag der Empfehlung Nr. 6 zieht in die entgegengesetzte Richtung: [mehrere mehr als 100 km voneinander entfernte Rechenzentren](https://gr491.isit-europe.org/en/crit.php?id=6-hosting-the-impacts-of-natural-or-industrial-disasters-aadb3e) zu haben. 8.9 verlangt, dieses Niveau den Funktionen vorzubehalten, die es erfordern.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Leitung Hosting, Systemarchitektur/-technik

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet 8.9 das Blatt [**RWEB 0091 – „Dienstqualität und Verfügbarkeitsniveau anpassen“**](https://rweb.greenit.fr/en/fiches/RWEB_0091-adapt-quality-of-service-and-availability-level) zu, das auch mit den Kriterien [3.1](../../architecture/3-1_architecture-composants/) und [3.2](../../architecture/3-2_architecture-elastique/) verbunden ist. Es hält es für unnötig, „die Datenbank kontinuierlich auf mehrere Rechenzentren zu replizieren“, vor allem, wenn die Nutzenden bei einem nicht kritischen Dienst eine Verfügbarkeit von 99 % oder weniger hinnehmen.

Es erinnert an den Grund: Je verfügbarer ein Rechenzentrum ist, desto größer ist sein Fußabdruck, denn „alles ist redundant und aktiv“, Stromversorgung wie Kühlung. Sein Validierungsprinzip: **keine** Erhöhung des Verfügbarkeitsniveaus, wenn das aktuelle Niveau genügt.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Speichertechnik, Leitung IT-Sicherheit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) behandeln Backups im Blatt [**„{{< lang en >}}Back up critical data at routine intervals{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#back-up-critical-data-at-routine-intervals). Sein Kriterium „{{< lang en >}}Data backups{{< /lang >}}“ verlangt Backups, die „{{< lang en >}}secure and incremental{{< /lang >}}“ sind, mit beschränktem Zugriff, und Mechanismen, die verhindern, dass Informationen, mit denen sich Nutzende identifizieren lassen, lange aufbewahrt werden.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 13. Dezember 2026 erneut gelesen.

| Website | Erklärung | Begründung |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht bewertet | — |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | In Prüfung | Daten in Echtzeit auf zwei physischen Servern dupliziert, Umschaltung in 5 Minuten |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht erfüllt | „Die Daten sind nach den Kriterien des Hosting-Anbieters redundant, aber für dieses digitale Produkt wurde keine Anpassung ermittelt.“ |

**FACE** erkennt, was fehlt: Die Redundanz ist die, die der Hosting-Anbieter auf alle anwendet, kein für den Dienst gewähltes Niveau. Das Kriterium ist also nicht erfüllt.

**Das Kunstmuseum Nantes** beschreibt ein hohes Niveau: eine Duplizierung „in Echtzeit auf 2 physischen Servern“, mit automatischer Umschaltung in höchstens 5 Minuten: Das kommt einem Warm Standby nahe. Die Erklärung sagt nicht, ob eine Unterbrechung von einigen Stunden hinnehmbar wäre; wenn ja, würde ein Backup mit Wiederherstellung genügen. Die Prüfmethode verlangt ein „an den Bedarf angepasstes“ SLA: Es fehlt die Analyse, die dieses Niveau begründet.

**DiaLog** bewertet das Kriterium nicht. Seine Erklärung nennt weder die angestrebte Verfügbarkeit noch die Backup-Strategie.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Systemarchitektur/-technik

- [Kriterium 3.2](../../architecture/3-2_architecture-elastique/) (elastische Architektur): Ein zweites, verkleinertes Produktivsystem kann bei Bedarf wachsen;
- [Kriterium 8.8](../8-8_donnees-chaudes-froides/) (heiße und kalte Daten): Alte Backups kommen auf einen Cold Storage;
- [Kriterium 7.2](../../backend/7-2_durees-conservation/) (Aufbewahrungsfristen): Gelöschte Daten bleiben in den Backups, bis diese ablaufen;
- [Kriterium 7.1](../../backend/7-1_cache-serveur/) (Server-Cache): Ein Cache wird neu aufgebaut, nicht gesichert.

{{% /tab %}}
{{< /tabs >}}
