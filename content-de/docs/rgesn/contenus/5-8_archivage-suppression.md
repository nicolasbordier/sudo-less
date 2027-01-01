---
weight: 800
title: "5.8 - Archivierung und Löschung veralteter Inhalte"
description: "Kriterium 5.8 des RGESN: jeder Art von Inhalt eine Lebensdauer geben, Abgelaufenes automatisch löschen, eine manuelle Durchsicht vorsehen, DSGVO und öffentliches Archivrecht einhalten und die Speicherbelegung verfolgen."
icon: "auto_delete"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Hat der digitale Dienst eine automatische oder manuelle Strategie zur Archivierung und Löschung veralteter oder abgelaufener Inhalte?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Inhalte |
| **Kriterium** | 5.8 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst keine Inhalte verwaltet |
| **Betroffene Rollen** | Softwarearchitektur, Data Science, Leitung IT-Sicherheit, Leitung Recht |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.8/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Datenbanken und physische Server von nicht benötigten Daten entlasten.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Eine Strategie zur Archivierung und Löschung von Inhalten festlegen, die veraltet, abgelaufen, überholt oder im digitalen Dienst nicht aufzubewahren sind. Diese Strategie kann automatisch sein, indem ein Ablaufdatum und ein automatischer Archivierungs- und/oder Löschprozess festgelegt werden.

Ergänzend zu automatischen Archivierungsmechanismen auch Mechanismen zur manuellen Löschung für bestimmte Inhalte vorsehen, die eine Beurteilung durch Menschen erfordern.

Diese Strategie ist verpflichtend für die Teilmenge der von den Diensten erhobenen personenbezogenen Daten: Für sie muss eine Aufbewahrungsdauer festgelegt und mitgeteilt werden (Art. 13 Abs. 2 DSGVO).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen, prüfen, ob es eine klar festgelegte Strategie zur Archivierung und Löschung, automatische Mechanismen und manuelle Prozesse für Inhalte gibt, deren Behandlung ein menschliches Eingreifen erfordert. Diese Strategie lässt sich verfolgen, indem die Belegung der Datenbanken und der physischen Server regelmäßig bewertet wird.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Softwarearchitektur, Data Science

**1. Die Inhalte und ihre Lebensdauer erfassen.** Das ist die „klar festgelegte Strategie“ der Prüfmethode. Zum Beispiel, zum Anpassen:

| Art des Inhalts | Dauer in der aktiven Datenbank | Bei Ablauf | Mechanismus |
|---|---|---|---|
| Aufgegebene Entwürfe | 6 Monate ohne Änderung | Löschung | Automatisch |
| Token und Anmeldelinks | Ihr Ablaufdatum | Löschung | Automatisch |
| Inaktive Konten | 2 Jahre ohne Anmeldung | Erinnerung, dann Löschung | Automatisch |
| Technische Protokolle (Logs) | 12 Monate | Löschung | Automatisch (Rotation) |
| Nachrichten, Veranstaltungen | Jährliche Durchsicht | Leichteres Archiv oder Löschung | Manuell |
| Hochgeladene Dateien | Dauer des Vorgangs, zu dem sie gehören | Löschung mit dem Vorgang | Automatisch |

Diese Zeiträume sind Beispiele, die nach dem Zweck festzulegen sind und bei einem öffentlichen Dienst gemeinsam mit dem Archivdienst.

**2. Das Ablaufdatum beim Anlegen festlegen und jede Nacht löschen.** PostgreSQL und MySQL haben keine native Lebensdauer: Die Löschung ist ein geplanter Vorgang.

```sql
ALTER TABLE entwurf ADD COLUMN laeuft_ab_am timestamptz;

-- Bei jeder Änderung eines Entwurfs: laeuft_ab_am = now() + interval '6 months'

-- Tägliche Löschung
DELETE FROM entwurf WHERE laeuft_ab_am < now();
```

Die Löschung wird durch eine geplante Aufgabe gestartet (`cron`, systemd-Timer, Aufgaben des Hosting-Anbieters), wie bei DiaLog für seine Token.

**3. Bei umfangreichen Daten mit Zeitstempel**, etwa Zugriffsprotokollen oder Messwerten, die Tabelle nach Monaten partitionieren und ganze Partitionen löschen:

```sql
CREATE TABLE zugriffsprotokoll (
  erstellt_am timestamptz NOT NULL,
  pfad        text
) PARTITION BY RANGE (erstellt_am);

CREATE TABLE zugriffsprotokoll_2026_10 PARTITION OF zugriffsprotokoll
  FOR VALUES FROM ('2026-10-01') TO ('2026-11-01');

-- Ein Jahr später
DROP TABLE zugriffsprotokoll_2025_10;
```

Eine Partition zu löschen, „{{< lang en >}}is far faster than a bulk operation{{< /lang >}}“ ([PostgreSQL](https://www.postgresql.org/docs/current/ddl-partitioning.html)) und vermeidet das `VACUUM` eines massenhaften `DELETE`. Bei Protokollen in Dateien erledigt `logrotate` dieselbe Arbeit:

```text
/var/log/mein-dienst/*.log {
    weekly
    rotate 52
    compress
    missingok
    notifempty
}
```

52 wöchentliche Dateien werden aufbewahrt, also ein Jahr.

**4. Die CMS einstellen.** WordPress behält standardmäßig alle Revisionen der Artikel ([Dokumentation](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/)). Eine Zeile in `wp-config.php` begrenzt sie:

```php
define( 'WP_POST_REVISIONS', 5 );
```

Das ist das Blatt [RWP 4.03](https://rwp.greenit.fr/fr/fiches/RWP_4.03-limiter-le-nombre-de-revisions) des [RWP](https://rwp.greenit.fr/) (beide auf Französisch), der WordPress-Variante von RWEB. Dessen Blatt [RWP 8.01](https://rwp.greenit.fr/fr/fiches/RWP_8.01-entretenir-son-site-regulierement) (auf Französisch), die WordPress-Fassung von [RWEB 0116](#sources-rweb-greenit), ergänzt drei Aufräumarbeiten: die ungenutzten Medien der Mediathek, die Reste in der Datenbank (Spam-Kommentare, Entwürfe, Daten gelöschter Erweiterungen) und die alten Backups.

**5. Die manuelle Durchsicht** der Inhalte **vorsehen**, deren Veralten eine Beurteilung verlangt: ein Datum der letzten Durchsicht bei jedem Inhalt und jedes Jahr die Liste der seit mehr als einem Jahr nicht durchgesehenen Inhalte. Ein alter, noch nützlicher Inhalt kann leichter gemacht und als Archiv dargestellt werden.

**6. Die Belegung verfolgen**, wie es die Prüfmethode vorschlägt:

```sql
SELECT pg_size_pretty(pg_database_size(current_database()));

SELECT relname, pg_size_pretty(pg_total_relation_size(relid)) AS groesse
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC
LIMIT 10;
```

Nach einem `DELETE` gibt PostgreSQL den Speicherplatz nicht an das System zurück: Das Standard-`VACUUM` „{{< lang en >}}will not return the space to the operating system{{< /lang >}}“ ([Dokumentation](https://www.postgresql.org/docs/current/routine-vacuuming.html)). Eine erfolgreiche Löschung zeigt sich also zuerst an einer Größe, die **nicht mehr wächst**. Bei hochgeladenen Dateien erfüllt ein monatlich notiertes `du -sh` denselben Zweck.

**7. Die Backups nicht vergessen.** Gelöschte Daten bleiben in den Backups, bis diese ablaufen: Deren Aufbewahrungsdauer bestimmt, wann die Daten tatsächlich verschwinden.

**8. In der Erklärung dokumentieren**: die Strategie, wie es die Prüfmethode verlangt, also die Tabelle aus Schritt 1, die automatischen Mechanismen (Aufgabe, Häufigkeit), den manuellen Prozess (wer, wann) und die Aufbewahrungsdauer der Backups.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Softwarearchitektur

Das [GR491](https://gr491.isit-europe.org/en/) (INR) behandelt das Thema aus drei Blickwinkeln.

**Die Inhalte.** [„Gibt es einen Archivierungsplan und eine leichtere Version der alten, noch abrufbaren Inhalte?“](https://gr491.isit-europe.org/en/crit.php?id=5-uxui-often-a-significant-amount-of-files-often-2ba955) schlägt einen Indikator vor, „Gelöschtes Volumen / Volumen der inaktiven Inhalte“, und einen Weg zwischen Aufbewahren und Löschen: eine **leichtere Version** der alten Inhalte. Der Ratschlag [„Ist jedem Videoinhalt eine Lebensdauer zugeordnet?“](https://gr491.isit-europe.org/en/crit.php?id=4-contents-videos-can-be-news-stories-that-are-35b86f) erinnert daran, dass das Enddatum oft schon „bei der Erstellung“ bekannt ist.

**Die Daten.** Im [Themenbereich Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1) fragen zwei Kriterien mit Priorität **High**, ob [die Daten ein Ablaufdatum haben](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-specifications-reveal-data-collections-of-asynchronous-44a117) und ob [die Löschung veralteter Daten geregelt ist](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-regulations-require-control-of-the-data-0b5888). Vor der Löschung schlägt das GR491 auch vor, die Genauigkeit alter Daten zu verringern.

**Die Speicherung.** [„Werden ‚lebende‘ und ‚tote‘ Daten unterschiedlich verwaltet (z. B. langsamer Speicher für ‚tote‘ Daten)?“](https://gr491.isit-europe.org/en/crit.php?id=1-backend-historical-data-must-be-retained-for-legal-3761e0): Inaktive Daten rechtfertigen keinen Hochleistungsspeicher.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Softwarearchitektur

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat drei mit „RGESN 5.8“ gekennzeichnete Blätter. Das direkteste ist [**RWEB 0114 – „Eine Strategie für das Lebensende von Inhalten haben“**](https://rweb.greenit.fr/en/fiches/RWEB_0114-set-up-a-content-end-of-life-plan). Es betrifft **nicht mehr veröffentlichte** Inhalte, die von aktiven Datenträgern zu löschen oder bei Bedarf „auf kalten Speichermedien“ aufzubewahren sind. Sein Validierungsprinzip: **kein** Inhalt, der gespeichert, aber über die Webseiten nicht zugänglich ist.

Die beiden anderen erweitern den Rahmen:

- [**RWEB 0023 – „Das gespeicherte Datenvolumen auf das strikt Nötige verringern“**](https://rweb.greenit.fr/en/fiches/RWEB_0023-reduce-stored-data-volume-to-the-bare-minimum), auch mit 7.2 gekennzeichnet, beschreibt einen vollständigen Zyklus: ein Jahresbericht bei seinem Erscheinen auf SSD, einen Monat später archiviert, nach zehn Jahren gelöscht. Seine Frist von „18 Monaten“ zur Einhaltung der DSGVO gilt nicht allgemein: Jede Dauer ergibt sich aus dem Zweck der Verarbeitung;
- [**RWEB 0115 – „Einen Plan für das Lebensende der Website aufstellen“**](https://rweb.greenit.fr/en/fiches/RWEB_0115-have-an-end-of-life-strategy-for-the-website), auch mit 2.7 gekennzeichnet, behandelt das Lebensende der gesamten Website: die Liste „aller stillzulegenden, zu löschenden oder zu sichernden Ressourcen“, mit einer verantwortlichen Person und einem Datum für jede.

Zwei Blätter, die 5.8 nicht zugeordnet sind, vervollständigen das Ganze:

- [**RWEB 0116 – „Die eigene Website regelmäßig pflegen“**](https://rweb.greenit.fr/en/fiches/RWEB_0116-maintain-your-site-regularly) bringt den **manuellen** Teil: kein Inhalt, der seit mehr als **einem Jahr** nicht durchgesehen wurde;
- [**RWEB 0079 – „Regeln für Ablauf und Löschung der Daten einführen“**](https://rweb.greenit.fr/en/fiches/RWEB_0079-define-a-data-expiration-and-deletion-policy) behauptet, dass „viele RDBMS“ eine Lebensdauer nativ verwalten. Das gilt weder für PostgreSQL noch für MySQL, die einen geplanten Vorgang verlangen.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Softwarearchitektur, Leitung Recht

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) der Designers Éthiques verlangt, schon in der Recherchephase „die erforderlichen Aufbewahrungsfristen der Inhalte für die Nutzenden zu ermitteln: Entwürfe, Posts, Verlauf ...“, denn „es ist besser, die Verwaltungsregeln vor der Erhebung der Daten festzulegen“. Drei Fragen sind zu entscheiden:

- „Wie lange werden diese Daten aufbewahrt?“
- „Welcher Prozess erinnert daran, sie bei Ablauf zu löschen (falls manuell)?“
- „Werden sie am Ende archiviert oder gelöscht?“

Die Entscheidung fällt beim Entwurf der Nutzungswege; die Löschung wird danach programmiert.

{{% /tab %}}

{{% tab tabName="DSGVO und öffentliche Archive" id="RGPD et archives publiques" %}}

Betroffene Rollen: Leitung Recht, Softwarearchitektur

Die **Rechtsabteilung** ist von zwei Regelungen betroffen, die die französische Datenschutzbehörde CNIL in ihrem [Praxisleitfaden zu Aufbewahrungsfristen](https://www.cnil.fr/sites/cnil/files/atoms/files/guide_durees_de_conservation.pdf) (auf Französisch) zusammenführt, verfasst mit dem interministeriellen Dienst der Archive Frankreichs.

**Die DSGVO** legt keine Dauer fest: Laut der [Seite der CNIL zum Thema](https://www.cnil.fr/fr/passer-laction/les-durees-de-conservation-des-donnees) (auf Französisch) muss der Verantwortliche sie „nach dem Zweck der Verarbeitung“ bestimmen. Der Leitfaden unterscheidet drei Phasen:

| Phase | Was sie umfasst |
|---|---|
| Aktive Datenbank | „Die Daten sind in der unmittelbaren Arbeitsumgebung zugänglich“ |
| Zwischenarchivierung | Daten, die für das festgelegte Ziel nicht mehr gebraucht werden, aber noch nützlich (Rechtsstreit) oder gesetzlich vorgeschrieben sind, eingesehen „punktuell und begründet durch eigens befugte Personen“ |
| Endgültige Archivierung | Aufbewahrung ohne zeitliche Begrenzung, nur für Archivgut von öffentlichem Interesse |

Das ist das Schema von Kriterium 5.8. Eine Anonymisierung kann die Löschung ersetzen.

**Die öffentlichen Archive.** Bei einem öffentlichen Dienst in Frankreich sind die erzeugten Daten öffentliches Archivgut ({{< lang fr >}}Code du patrimoine{{< /lang >}}, Artikel L. 211-1), dessen Vernichtung „der Vernichtungsgenehmigung der für die wissenschaftliche und technische Kontrolle verantwortlichen Stelle“ unterliegt. Ein öffentlicher Dienst legt seine Fristen also gemeinsam mit seinem Archivdienst fest; die automatische Löschung wendet dann genehmigte Regeln an. Ohne diese Genehmigung ist es eine nicht genehmigte Vernichtung.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Softwarearchitektur, Leitung IT-Sicherheit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) haben ein Erfolgskriterium, das 5.8 fast wörtlich entspricht, „{{< lang en >}}Outdated content{{< /lang >}}“, im Blatt [**„{{< lang en >}}Promote responsible data practices{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices):

> „{{< lang en >}}Archive and delete outdated or otherwise expired product content and data via automated expiration dates and scheduled product audits.{{< /lang >}}“

Das Blatt [**„{{< lang en >}}Store data according to the needs of users{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users) ergänzt die Löschung ungenutzter Daten („dark data“), Lebenszyklusregeln je nach Art der Daten und die Rotation der **Protokolle** (Logs), einer oft vergessenen Kategorie, die endlos wächst, wenn niemand ihre Dauer festlegt.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt das Kriterium als **„Nicht erfüllt“**: „Eine Regel zur automatischen Archivierung der Entwürfe nach 6 Monaten ist geplant und wird demnächst eingeführt.“ Der am 20. Oktober 2026 eingesehene [Quellcode](https://github.com/MTES-MCT/dialog) enthält sie noch nicht. Den Mechanismus gibt es jedoch für eine andere Art von Daten: `cron.json` startet jede Nacht `app:user_tokens:purge`, das die abgelaufenen Token löscht. Die Regel für die Entwürfe passt in dasselbe Schema.

Auch [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt es als **„Nicht erfüllt“**: „Bislang keine Strategie ermittelt.“ Die Erfassung aus Schritt 1 im Tab [„Umsetzung“](#complement-mise-en-oeuvre) ist der Ausgangspunkt dafür.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als **„Erfüllt“** (Bewertung vom 28. Mai 2024): „Wir löschen nicht nützliche Inhalte manuell und stützen uns dabei auf die Zahl der Seitenaufrufe oder darauf, ob ein Inhalt nicht mehr gepflegt wird.“ Ihre Artikel behalten sie, denn „für ein Medium ist es wesentlich, sein historisches Gedächtnis zu bewahren“. Die Prüfmethode verlangt jedoch automatische Mechanismen **und** manuelle Prozesse: Ohne automatische Löschung genügt die manuelle Durchsicht allein nicht.

[PeerTube](https://joinpeertube.org/) zeigt laut seiner [Standardkonfigurationsdatei](https://github.com/Chocobozzz/PeerTube/blob/develop/config/production.yaml.example) eine je nach Art der Daten einstellbare Strategie:

| Daten | Standarddauer |
|---|---|
| Aufrufstatistiken der Videos anderer Instanzen | 30 Tage (`views.videos.remote.max_age`) |
| Archive aus Kontoexporten | 2 Tage (`export_expiration`) |
| Aufrufstatistiken der lokalen Videos | Unbegrenzt (`views.videos.local.max_age: -1`) |
| Wiedergabeverlauf der Nutzenden | Unbegrenzt (`history.videos.max_age: -1`) |

Der Wiedergabeverlauf gehört zu den personenbezogenen Daten, deren Dauer nach der DSGVO festzulegen ist: Eine Zeile in der Konfiguration (zum Beispiel `'6 months'`) genügt, um ihn zu löschen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur, Leitung Recht

- [Kriterium 1.6](../../strategie/1-6_collecte-donnees/) (Datenerhebung): Am einfachsten zu löschen sind Daten, die gar nicht erhoben wurden;
- [Kriterium 2.7](../../specifications/2-7_maintenance-decommissionnement/) (Wartung und Stilllegung): das Lebensende des gesamten **Dienstes**, das das Blatt [RWEB 0115](#sources-rweb-greenit) auch 5.8 zuordnet;
- [Kriterium 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (Dateigrößen und -formate): Die Größengrenze bremst das Wachstum des Speichers, die Lebensdauer hält es an;
- [Kriterium 5.7](../5-7_format-documents/) (Dokumentformat): Ein komprimiertes Dokument bleibt gespeichert, solange es nicht gelöscht wird;
- [Kriterium 7.2](../../backend/7-2_durees-conservation/) (Aufbewahrungsfristen der Daten): das Gegenstück zu 5.8 auf der Datenseite, im Themenbereich Backend.

{{% /tab %}}
{{< /tabs >}}
