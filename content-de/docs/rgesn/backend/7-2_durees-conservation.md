---
weight: 200
title: "7.2 - Aufbewahrungsfristen der Daten"
description: "Kriterium 7.2 des RGESN: allen Daten ein Ablaufdatum geben, selten Eingesehenes auf einem kalten Speicher archivieren, den Nutzenden helfen, ihre veralteten Daten zu erkennen, automatisch löschen und die Entwicklung des Speichers verfolgen."
icon: "inventory_2"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Legt der digitale Dienst für Daten und Dokumente Aufbewahrungsfristen fest, nach deren Ablauf sie gelöscht oder archiviert werden?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Backend |
| **Kriterium** | 7.2 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf der Nutzung eines Servers beruht |
| **Betroffene Rollen** | Systemadministration, Entwicklung, Produktmanagement, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.2/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Speicherung von Daten ist weder unbegrenzt noch kostenlos, sie hat Umweltauswirkungen und muss optimiert werden. Manche Dienste verarbeiten große Datenmengen, die nie eingesehen werden, weil die Nutzenden das Produkt nicht mehr verwenden (aber zum Beispiel das Konto nicht gelöscht haben) oder weil die Daten seit Langem veraltet sind. Die Begrenzung der Aufbewahrungsfristen personenbezogener Daten gehört im Übrigen zu den Pflichten der DSGVO.

Ziel ist es, Datenbanken und physische Server von nicht benötigten Daten zu entlasten.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Ablaufdaten für die Daten (Dateien, Einträge in der Datenbank …) festlegen, mit denen sich diese Daten später archivieren und/oder löschen lassen. Funktionen umsetzen, die den Nutzenden durch Indikatoren und/oder Hinweise, wo sich Daten löschen lassen, helfen, veraltete Daten zu erkennen.

Einen (vorzugsweise automatischen) Prozess zur Archivierung oder Löschung der Daten (Dateien, Einträge in der Datenbank …) einrichten, deren Aufbewahrungsfrist überschritten ist.

Soweit möglich, selten eingesehene Informationen archivieren und in die Interaktionen der Nutzenden eine Oberfläche zur „Wiederherstellung aus dem Archiv“ einbinden. Ungenutzte Archive nach einer den Nutzenden mitgeteilten Dauer löschen.

Die Archive („kalte“ Daten) gegebenenfalls auf ein anderes Speichermedium verschieben als das für die aktiven Daten („heiße“ Daten) verwendete, siehe Kriterium 8.8.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen, Ablaufdaten für veraltete Informationen festlegen und einen Mechanismus zur Archivierung oder Löschung der Daten einrichten, die die festgelegte Aufbewahrungsfrist überschreiten. Eine Verfolgung der Entwicklung des Gewichts der gespeicherten Dateien und der Datenbanken.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

[Kriterium 5.8](../../contenus/5-8_archivage-suppression/) behandelt die veröffentlichten **Inhalte**: Es erläutert die Erfassung der Fristen, den Rahmen aus DSGVO und öffentlichen Archiven, die Löschung in SQL, die Partitionen, die Rotation der Protokolle und die Messung der Datenbankgröße. 7.2 weitet das Vorgehen auf **alle Daten** des Servers aus und fügt drei Anforderungen hinzu: die Archivierung auf einem kalten Speicher, eine Oberfläche zur Wiederherstellung und Indikatoren für die Nutzenden.

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Systemadministration, Entwicklung

**1. Die Erfassung der Fristen** aus [Kriterium 5.8](../../contenus/5-8_archivage-suppression/) um die Daten **ergänzen**, die der Dienst erzeugt, ohne sie zu veröffentlichen: Konten, hochgeladene Dateien, Aufgabenwarteschlangen, temporäre Dateien, Caches, erzeugte Exporte, Protokolle und Backups. Jede Art erhält eine Frist und eine Aktion bei Ablauf: archivieren oder löschen.

**2. Das Ablaufdatum bei den Daten speichern**, sobald die Frist bekannt ist, beim Anlegen oder beim Abschluss, statt es beim Löschen neu zu berechnen:

```sql
ALTER TABLE vorgang ADD COLUMN archiviert_am timestamptz,
                    ADD COLUMN loeschen_am timestamptz;

-- Beim Abschluss eines Vorgangs: archiviert und ein Jahr später gelöscht
UPDATE vorgang SET archiviert_am = now(), loeschen_am = now() + interval '1 year' WHERE id = $1;

-- Tägliche Löschung
DELETE FROM vorgang WHERE loeschen_am < now();
```

Das Feld `loeschen_am` ist das, was die Oberfläche aus dem Tab [„Aufseiten der Nutzenden“](#complement-cote-utilisateur) anzeigt. Die Löschung wird wie in 5.8 durch eine geplante Aufgabe gestartet.

**3. Kalte Dateien auf ein anderes Speichermedium verschieben.** Bei einem S3-kompatiblen Objektspeicher erledigt eine Lebenszyklusregel die Arbeit ohne Code. Zum Beispiel bei Scaleway, das eine Archivklasse `GLACIER` anbietet:

```json
{
  "Rules": [{
    "ID": "anhaenge",
    "Filter": { "Prefix": "anhaenge/" },
    "Status": "Enabled",
    "Transitions": [{ "Days": 90, "StorageClass": "GLACIER" }],
    "Expiration": { "Days": 1095 }
  }]
}
```

```sh
aws s3api put-bucket-lifecycle-configuration --bucket mein-dienst \
  --lifecycle-configuration file://lebenszyklus.json --endpoint-url https://s3.fr-par.scw.cloud
```

Die Anhänge kommen nach 90 Tagen ins Archiv und werden nach drei Jahren gelöscht. Bei Scaleway muss eine seit April 2026 angelegte Regel eine Datei mindestens 90 Tage in der Standardklasse belassen, bevor sie in `GLACIER` übergeht. Der Befehl ersetzt außerdem die gesamte Lebenszykluskonfiguration des Buckets: Sie muss die vorhandenen Regeln übernehmen ([Dokumentation](https://www.scaleway.com/en/docs/object-storage/storage-classes/lifecycle-rules/)). Klassen und Fristen unterscheiden sich je nach Hosting-Anbieter. Die Wiederherstellung einer archivierten Datei dauert, was für selten eingesehene Daten passt.

**4. Den Indikator für die Nutzenden berechnen**:

```sql
SELECT count(*), pg_size_pretty(sum(groesse)) FROM datei
WHERE eigentuemer = $1 AND geoeffnet_am < now() - interval '2 years';
```

**5. Die Entwicklung des Gewichts verfolgen**, wie es die Prüfmethode verlangt. Eine Zeile pro Monat genügt:

```sql
CREATE TABLE speicherverlauf (gemessen_am date PRIMARY KEY, datenbank bigint, dateien bigint);

-- Jeden Monat, mit der über du -sb oder den Objektspeicher ermittelten Größe der Dateien:
INSERT INTO speicherverlauf VALUES (current_date, pg_database_size(current_database()), $1);
```

Eine Kurve, die nicht mehr steigt, zeigt, dass die Löschung funktioniert. PostgreSQL gibt den frei gewordenen Speicherplatz nicht sofort an die Festplatte zurück (siehe 5.8).

**6. In der Ökodesign-Erklärung dokumentieren**: die Tabelle der Fristen, die Lösch- und Archivierungsaufgaben mit ihrer Häufigkeit, das Speichermedium der Archive und die Verlaufskurve.

{{% /tab %}}

{{% tab tabName="Aufseiten der Nutzenden" id="Côté utilisateur" %}}

Betroffene Rollen: Produktmanagement, Entwicklung

7.2 verlangt auch Funktionen: Die Nutzenden wissen besser als der Server, was sie nicht mehr brauchen. Die Designers Éthiques ordnen diese Entscheidungen in [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) den Kriterien [5.8](../../contenus/5-8_archivage-suppression/) und 7.2 zu und verlangen, sie schon beim Entwurf zu treffen: „Wie lange werden diese Daten aufbewahrt?“

Drei Elemente der Oberfläche entsprechen dem Kriterium:

- **ein Indikator** im Bereich der Nutzenden. Zum Beispiel: „312 Dateien (1,2 GB) wurden seit zwei Jahren nicht geöffnet“, mit einem Link zur nach Größe sortierten Liste;
- **ein wiederherstellbares Archiv**: Ein abgeschlossener Vorgang kommt ins Archiv, außerhalb der laufenden Ansicht, mit einer Schaltfläche „Wiederherstellen“. Die Frist bis zur Löschung wird auf der Seite angezeigt, zum Beispiel „Archiv wird am 30. Oktober 2027 gelöscht“;
- **ein Papierkorb mit angekündigter Dauer**, zum Beispiel „Vor mehr als 30 Tagen gelöschte Elemente werden endgültig entfernt“.

Die angekündigte Dauer muss die sein, die tatsächlich gilt. Standardmäßig behält Nextcloud die Dateien im Papierkorb „{{< lang en >}}for at least 30 days{{< /lang >}}“ und entfernt sie danach nur, „{{< lang en >}}if space is needed{{< /lang >}}“ ([Dokumentation](https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/config_sample_php_parameters.html)). Ohne Quota ist die Grenze der freie Speicherplatz der Festplatte: Der Papierkorb kann jahrelang wachsen. Die Einstellung `'trashbin_retention_obligation' => '30, 30'` entfernt die Dateien nach 30 Tagen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Softwarearchitektur, Systemadministration

Das [GR491](https://gr491.isit-europe.org/en/) (INR) erinnert an die Daten, die niemand sieht. Das Kriterium [„Haben die Daten ein Ablaufdatum, an dem sie gelöscht werden?“](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-specifications-reveal-data-collections-of-asynchronous-44a117), mit Priorität **High**, betrifft die Daten „asynchroner Verfahren oder regelmäßiger Aufgaben“. Sie sind „meist unsichtbar“, daher: „Jedes dieser Elemente muss seine eigene Information zum Lebensende tragen.“

Zwei Kriterien der [Empfehlung Nr. 2 des Themenbereichs Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) nennen Beispiele dafür:

- [„Sind die temporären Dateien in den ‚logrotate‘ einbezogen?“](https://gr491.isit-europe.org/en/crit.php?id=2-backend-during-the-runtime-temporary-files-are-produced.-0d119d), mit dem Indikator „Überwachte temporäre Dateien / temporäre Dateien“;
- [„Ist die Protokollierungsstufe an die Umgebung angepasst?“](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-deployment-of-services-is-linked-to-fbe34a): Debug-Ausgaben, die „gesammelt werden, um ignoriert zu werden“, sind im Produktivbetrieb Verschwendung.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Systemadministration, Softwarearchitektur

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet Kriterium 7.2 zwei Blätter zu.

[**RWEB 0079 – „Regeln für Ablauf und Löschung der Daten einführen“**](https://rweb.greenit.fr/en/fiches/RWEB_0079-define-a-data-expiration-and-deletion-policy) verlangt eine Aufbewahrungsdauer für „alle gespeicherten Daten“. Sein Validierungsprinzip: **keine** gespeicherten, aber ungenutzten Daten.

Sein Beispiel, vorgestellt als „eine Oracle-Datenbank in Java“, verwendet tatsächlich Berkeley DB Java Edition, eine Key-Value-Datenbank von Oracle. Das Blatt behauptet auch, dass „viele RDBMS“ eine native Lebensdauer verwalten, was weder auf PostgreSQL noch auf MySQL zutrifft (siehe 5.8).

[**RWEB 0023 – „Das gespeicherte Datenvolumen auf das strikt Nötige verringern“**](https://rweb.greenit.fr/en/fiches/RWEB_0023-reduce-stored-data-volume-to-the-bare-minimum), das auch Kriterium [5.8](../../contenus/5-8_archivage-suppression/) nennt, beschreibt den Zyklus eines Jahresberichts: bei seinem Erscheinen auf SSD gespeichert, einen Monat später auf klassischem Speicher archiviert, nach zehn Jahren gelöscht. Seine Frist von „18 Monaten“ zur Einhaltung der DSGVO gilt nicht allgemein: Jede Dauer ergibt sich aus dem Zweck der Verarbeitung.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Softwarearchitektur, Systemadministration

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken 7.2 in zwei Blättern ab:

- In [**„{{< lang en >}}Store data according to the needs of users{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users), das auch Kriterium [5.8](../../contenus/5-8_archivage-suppression/) nennt, verlangt das Erfolgskriterium „{{< lang en >}}Lifecycle management{{< /lang >}}“, die Daten zu klassifizieren, um ihre Regeln für „{{< lang en >}}retention, expiration, and archiving{{< /lang >}}“ festzulegen, und die am wenigsten eingesehenen „{{< lang en >}}to energy-efficient storage{{< /lang >}}“ zu verschieben. Das ist der kalte Speicher aus 7.2;
- in [**„{{< lang en >}}Reduce the number and complexity of database queries{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-number-and-complexity-of-database-queries) nennt das Kriterium „{{< lang en >}}Data lifecycle controls{{< /lang >}}“ die Lebensdauer („{{< lang en >}}Time-to-Live (TTL){{< /lang >}}“), die Anonymisierung und die Minimierung der gespeicherten Daten.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 30. Oktober 2026 erneut gelesen und der Quellcode von DiaLog eingesehen.

| Website | Erklärung | Begründung |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht erfüllt | „Zu tun: Regeln zur Löschung der Daten festlegen“ |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht erfüllt | „Die Daten sind mit einem Zeitstempel versehen, aber es wurde keine Lösch- oder Archivierungsstrategie ermittelt.“ |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | In Prüfung | „Mit dem Kunden zu klären.“ |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | Nicht im Einzelnen angegeben | — |

**Keiner der Dienste erfüllt das Kriterium.** 7.2 verlangt eine Entscheidung über die Dauer aller Daten, die das technische Team nicht allein treffen kann. Das Museum gibt die Frage an den Kunden zurück, wie bei [5.8](../../contenus/5-8_archivage-suppression/).

**DiaLog** hat den Mechanismus bereits: Seine Datei `cron.json` startet jede Nacht `app:user_tokens:purge`, das die abgelaufenen Token löscht. Die drei übrigen geplanten Aufgaben aktualisieren eine Rangliste, versenden Erinnerungen oder erzeugen einen Export neu: Keine löscht Daten. Die für 5.8 angekündigte Regel zur Archivierung der Entwürfe nach sechs Monaten steht noch nicht im Code. Auch die Dauer der übrigen Daten, etwa inaktiver Konten, ist noch festzulegen.

**FACE** hat den ersten Schritt getan: Seine Daten tragen einen Zeitstempel. Ein Erstellungsdatum allein genügt nicht. Für jede Art von Daten braucht es noch eine Frist und eine Aufgabe, die dieses Datum mit der Frist vergleicht.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur, Produktmanagement

- [Kriterium 5.8](../../contenus/5-8_archivage-suppression/) (Archivierung und Löschung von Inhalten): dieselbe Arbeit für die veröffentlichten Inhalte;
- [Kriterium 1.6](../../strategie/1-6_collecte-donnees/) (Datenerhebung): Am einfachsten zu löschen sind Daten, die gar nicht erhoben wurden;
- [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (Dateigrößen): Die Größengrenze bremst das Wachstum, die Aufbewahrungsfrist hält es an;
- [Kriterium 7.4](../7-4_mecanisme-consensus/) (Konsens): In eine Blockchain geschriebene Daten können nicht mehr gelöscht werden;
- [Kriterium 8.8](../../hebergement/8-8_donnees-chaudes-froides/) (heiße und kalte Daten): 7.2 verweist für die Speicherung der Archive darauf;
- [Kriterium 8.9](../../hebergement/8-9_duplication-donnees/) (Duplizierung der Daten): Gelöschte Daten bleiben in den Backups, bis diese selbst ablaufen.

{{% /tab %}}
{{< /tabs >}}
