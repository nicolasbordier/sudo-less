---
weight: 800
title: "8.8 - Heiße und kalte Daten getrennt gehostet"
description: "Kriterium 8.8 des RGESN: ab 10 TB die genutzten Daten von Archiven und Backups trennen und Letztere auf einem Cold Storage ablegen, der zur Häufigkeit der Zugriffe passt."
icon: "ac_unit"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Hostet der digitale Dienst „heiße“ und „kalte“ Daten getrennt?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Hosting |
| **Kriterium** | 8.8 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst auf dem Hosting von umgerechnet weniger als 10 TB Daten beruht |
| **Betroffene Rollen** | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Datenbankarchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.8/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

„Heiße“ Daten sind genutzte Daten, „kalte“ Daten sind archivierte Daten. Verschiedene Hostings zu nutzen, würde es ermöglichen, die Umweltauswirkungen zu verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Heiße Daten von „kalten“ Daten trennen, mit technischen Lösungen, die zum Nutzungskontext passen. Es ist zu überlegen, wie die „kalten“ Daten gespeichert werden: Auf dem Markt gibt es mehrere Technologien, nicht alle haben zwangsläufig dieselben Auswirkungen.

Zum Beispiel können langfristig aufzubewahrende Archive und Backups in einem „kalten“ Speicher abgelegt werden.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Trennung der „heißen“ und „kalten“ Daten in der Architektur des digitalen Dienstes prüfen, zum Beispiel indem die Konfiguration der Systeme untersucht und sichergestellt wird, dass sie für beide Arten von Daten getrennt sind.

Um dieses Kriterium zu erfüllen, sicherstellen, dass für die „kalten“ Daten geeignete Speicherstrategien eingeführt sind, die ihren Umweltfußabdruck berücksichtigen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

[Kriterium 7.2](../../backend/7-2_durees-conservation/) legt fest, **wann** Daten kalt und wann sie gelöscht werden. 8.8 betrifft die Frage, **wo** sie dazwischen gespeichert sind.

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Datenbankarchitektur, Leitung Hosting

**1. Das Volumen messen**, um zu wissen, ob das Kriterium gilt: Datenbanken, hochgeladene Dateien, Backups und Archive. Unter 10 TB ist es nicht anwendbar.

**2. Die Daten nach Zugriffshäufigkeit einordnen**, anhand der Protokolle oder des Datums des letzten Lesezugriffs: aktiv, gelegentlich eingesehen, archiviert.

**3. Kalte Dateien in eine Archivklasse legen.** Bei einem S3-kompatiblen Objektspeicher verschiebt eine Lebenszyklusregel die Dateien nach einer Frist und löscht sie dann. Ein vollständiges Beispiel steht in Schritt 3 von [Kriterium 7.2](../../backend/7-2_durees-conservation/).

**4. Auch in der Datenbank trennen.** Bei PostgreSQL können alte Partitionen einer Tabelle mit Zeitstempel (siehe [Kriterium 5.8](../../contenus/5-8_archivage-suppression/)) auf langsamere Festplatten umziehen:

```sql
CREATE TABLESPACE kalt LOCATION '/srv/langsame-platten/postgresql';
ALTER TABLE zugriffsprotokoll_2025_10 SET TABLESPACE kalt;
```

Das Verschieben sperrt die Partition während des Kopierens: außerhalb der Nutzungszeiten einplanen.

**5. Die Backups aus dem Produktivsystem herausnehmen.** Backups, die älter als einige Wochen sind, kommen auf den kalten Speicher, die neuesten bleiben für eine schnelle Wiederherstellung zugänglich.

**6. Eine Wiederherstellung** aus dem Cold Storage **testen**, um ihre tatsächliche Dauer zu kennen.

**7. In der Ökodesign-Erklärung dokumentieren**: das Gesamtvolumen, die verwendeten Speicherklassen und die Regel für den Übergang von der einen zur anderen.

{{% /tab %}}

{{% tab tabName="Welcher Cold Storage?" id="Quel stockage froid ?" %}}

Betroffene Rollen: Leitung Hosting, Datenbankarchitektur

Das RGESN verlangt, über das Speichermedium nachzudenken, denn „nicht alle haben zwangsläufig dieselben Auswirkungen“. Die wichtigsten, von heiß nach kalt:

| Medium | Verwendung | Im Ruhezustand | Zugriffszeit |
|---|---|---|---|
| SSD | Aktive Daten, Datenbanken | Geringer Verbrauch | Sofort |
| Festplatte | Lauwarme Daten, neuere Backups | Verbraucht, solange sie sich dreht | Sofort |
| Archivklasse eines Objektspeichers | Archive, alte Backups | Je nach Technik des Hosting-Anbieters | Von einigen Minuten bis zu einigen Stunden |
| Magnetband | Langzeitarchive | Kein Verbrauch außerhalb des Lesens | Mehrere Minuten, oft Stunden |

**Der Speicher wird nach der Häufigkeit der Zugriffe gewählt.** Ein einmal pro Jahr gelesenes Archiv braucht kein sofort verfügbares Medium, und eine Wiederherstellung von einigen Stunden passt dafür. Umgekehrt verursachen täglich gelesene Daten im Archiv wiederholte Wiederherstellungen.

**Auch das Volumen zählt.** Weniger Kopien und inkrementelle Backups verringern den Cold Storage selbst (siehe [Kriterium 8.9](../8-9_duplication-donnees/)).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Datenbankarchitektur, Leitung Hosting

Das [GR491](https://gr491.isit-europe.org/en/) (INR) stellt die Frage im Themenbereich Backend, [„Werden ‚lebende‘ und ‚tote‘ Daten unterschiedlich verwaltet?“](https://gr491.isit-europe.org/en/crit.php?id=1-backend-historical-data-must-be-retained-for-legal-3761e0), mit dem Beispiel eines „langsamen Speichers für ‚tote‘ Daten“. Im Themenbereich Hosting schlägt [„Lässt sich mit den Speicherlösungen die Zahl der Komponenten verringern?“](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-the-density-of-the-storage-space-determines-b39c01) (Priorität **Medium**) einen Indikator vor: das „Verhältnis zwischen dem belegten Speicherplatz und dem Datenvolumen“.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Datenbankarchitektur, Leitung Hosting

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen im Blatt [**„{{< lang en >}}Store data according to the needs of users{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users), den Speicher an die Zugriffshäufigkeit anzupassen und selten eingesehene Daten „{{< lang en >}}to energy-efficient storage{{< /lang >}}“ zu verschieben.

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
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | Erfüllt | Website auf LXC-Servern, Backups auf einem Backup-Server |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht anwendbar | „Der digitale Dienst beruht auf dem Hosting von weniger als umgerechnet 10 TB Daten.“ |

**FACE** wendet die Anwendbarkeitsregel wie vorgesehen an: Unter 10 TB gilt das Kriterium nicht.

**Das Kunstmuseum Nantes** erfüllt das Kriterium, indem es die Website von ihren Backups trennt. Die Erklärung nennt das gehostete Volumen nicht: Unter 10 TB wäre das Kriterium nicht anwendbar. Gilt es, trennt ein eigener Backup-Server die Daten zwar, aber die Prüfmethode verlangt auch einen Speicher, der ihren Fußabdruck berücksichtigt: Die Art des Mediums ist noch anzugeben.

**DiaLog** bewertet das Kriterium in seiner Erklärung nicht. Zumindest wäre das Volumen anzugeben, um es für nicht anwendbar zu erklären, falls es unter 10 TB liegt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Datenbankarchitektur

- [Kriterium 7.2](../../backend/7-2_durees-conservation/) (Aufbewahrungsfristen): legt das Datum für den Übergang in den kalten Speicher und dann die Löschung fest;
- [Kriterium 5.8](../../contenus/5-8_archivage-suppression/) (Archivierung von Inhalten): dasselbe Vorgehen für die veröffentlichten Inhalte;
- [Kriterium 8.9](../8-9_duplication-donnees/) (Duplizierung): Jede zusätzliche Kopie kommt zum heißen oder kalten Speicher hinzu.

{{% /tab %}}
{{< /tabs >}}
