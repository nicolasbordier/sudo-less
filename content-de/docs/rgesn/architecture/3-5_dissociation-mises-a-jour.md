---
weight: 500
title: "3.5 - Trennung von Korrektur- und Funktionsupdates"
description: "Kriterium 3.5 des RGESN: warum und wie Korrekturupdates von Funktionsupdates getrennt werden, mit Changelog und Regeln für die Langzeitunterstützung."
icon: "manage_history"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Bietet der digitale Dienst an, Korrekturupdates unabhängig von Funktionsupdates auf transparente Weise zu installieren?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Architektur |
| **Kriterium** | 3.5 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine funktionalen (nicht notwendigen) Updates anbietet |
| **Betroffene Rollen** | Softwarearchitektur, Projektleitung, Qualitätsmanagement |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.5/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Seit der Verordnung Nr. 2021-1247 vom 29. September 2021 über die gesetzliche Gewährleistung der Vertragsmäßigkeit von Waren, digitalen Inhalten und digitalen Dienstleistungen sieht das französische Verbrauchergesetzbuch mehrere Pflichten zu Softwareupdates vor, damit die für die Vertragsmäßigkeit der Waren nötigen Updates während der gesamten gesetzlichen Gewährleistungsfrist (zwei Jahre oder mehr) oder, wenn die Bereitstellung der Ware über zwei Jahre hinaus zugesagt ist, während der gesamten Vertragslaufzeit empfangen werden. Außerdem gelten für Verkäufer mehrere Pflichten bei Updates, die für die Vertragsmäßigkeit der Ware nicht nötig sind: Sie müssen die Verbraucher informieren und ihnen ermöglichen, das Update abzulehnen und zu deinstallieren.

In Fortführung dieser Bestimmungen soll dieses Kriterium den Beitrag zur Obsoleszenz der Geräte begrenzen, indem Nutzende sich nur für die Updates entscheiden können, die für Funktion, Sicherheit und Vertragsmäßigkeit des Dienstes oder Geräts nötig sind. Diese Trennung kann auch verhindern, dass „Komfortfunktionen“ hinzukommen, die auf dem jeweiligen Gerät möglicherweise nicht nutzbar sind oder zusätzliche Hardware- oder IT-Ressourcen verlangen und so eine schnelle Obsoleszenz der Endgeräte fördern könnten.

Dieses Kriterium soll auch die Langzeitunterstützung („{{< lang en >}}long-term support{{< /lang >}}“) und den Betrieb des digitalen Dienstes auf Betriebssystemen älterer Generation fördern. Außerdem geht es darum, transparenter über die Art der installierten Updates zu informieren und dem Risiko von **Bloatware** vorzubeugen (dieser Begriff bezeichnet die übermäßige Zuweisung von System- oder Hardwareressourcen für einen Dienst, insbesondere durch neue Versionen oder Funktionen, die nicht unbedingt nötig sind).

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Dieses Kriterium ist besonders relevant für digitale Dienste wie APIs / Komponenten / Bibliotheken / Frameworks / Open-Source-Werkzeuge und seltener für Dienste, die sich an Endnutzende richten.

Korrekturupdates oder andere Updates, die für die Vertragsmäßigkeit und Sicherheit des digitalen Dienstes oder des Endgeräts der Nutzenden wesentlich sind, lassen sich getrennt von Funktionsupdates installieren, die für die Vertragsmäßigkeit der Ware nicht nötig sind.

Außerdem ist die Häufigkeit nicht notwendiger Funktionsupdates zu verfolgen. Lässt es die Art des Dienstes zu, sollten Korrekturupdates auf Wunsch der Nutzenden unabhängig von Funktionsupdates installierbar sein.

Generell dürfen Funktionsupdates nicht verhindern, dass der digitale Dienst während der gesamten Wartungsdauer der unterstützten Betriebssysteme funktioniert (sofern keine technischen oder sicherheitsbedingten Einschränkungen bestehen). Die Transparenz der Änderungen ist durch ein Änderungsprotokoll (Changelog) zu gewährleisten. Außerdem sollte eine optimale Versionsstrategie gefördert werden, zum Beispiel mit „{{< lang en >}}long-term support{{< /lang >}}“-Versionen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen:

- In der Beschreibung der Updates einer Anwendung (Changelog oder Änderungsprotokoll) angeben, ob es sich um ein Sicherheits- bzw. Wartungsupdate („Korrektur“) oder um ein Funktionsupdate handelt, das Funktionen hinzufügt.
- Sicherstellen, dass Funktionsupdates, die für die Vertragsmäßigkeit des Dienstes nicht wesentlich sind, den Dienst während der gesamten Wartungsdauer der unterstützten Betriebssysteme nicht am Funktionieren hindern.
- Nach Möglichkeit gewährleisten, dass sich Updates, die für die Vertragsmäßigkeit und Sicherheit des digitalen Dienstes oder des Endgeräts der Nutzenden wesentlich sind, getrennt von Funktionsupdates installieren lassen, die für die Vertragsmäßigkeit der Ware nicht nötig sind.
- Wenn möglich prüfen, ob es eine Versionsstrategie für den Dienst gibt, die die nötigen Updates optimieren soll, zum Beispiel durch „{{< lang en >}}Long-term support{{< /lang >}}“-Versionen des Dienstes.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Softwarearchitektur, Qualitätsmanagement

**1. Jede Änderung schon beim Commit einordnen.** Die Konvention [Conventional Commits](https://www.conventionalcommits.org/de/v1.0.0/) stellt jeder Nachricht ein Präfix voran: `fix:` für eine Korrektur, `feat:` für eine Funktion, `BREAKING CHANGE` für einen Bruch der Kompatibilität. Diese Präfixe entsprechen den Stufen des [„{{< lang en >}}Semantic Versioning{{< /lang >}}“](#complement-semantic-versioning): `fix` ergibt eine PATCH-Version, `feat` eine MINOR-Version. Werkzeuge wie [release-please](https://github.com/googleapis/release-please) oder [semantic-release](https://github.com/semantic-release/semantic-release) leiten daraus die Versionsnummer ab und erzeugen das [„Changelog“](#complement-changelog), Korrekturen und Neuerungen getrennt: Der erste Punkt der Prüfmethode ist damit ohne manuelle Eingabe erfüllt.

**2. Die Korrekturen ohne die Weiterentwicklungen veröffentlichen.** Für die letzte Nebenversion einen Wartungszweig behalten und jede Korrektur dorthin übertragen:

```sh
git switch maintenance/2.4
git cherry-pick 3f2c1ab
git tag v2.4.8
```

Wer bei 2.4 bleibt, erhält die Korrektur ohne die Funktionen von 2.5. Auf der Seite der Abhängigkeiten akzeptiert eine Einschränkung wie `~2.4.0` (npm) nur die Korrekturversionen von 2.4: Das ist die getrennte Installation, die das Kriterium verlangt.

**3. Die Entfernung einer API-Funktion vorab ankündigen**, damit die Clients nicht jede Weiterentwicklung mitmachen müssen. Die Header `Deprecation` ([RFC 9745](https://www.rfc-editor.org/rfc/rfc9745)) und `Sunset` ([RFC 8594](https://www.rfc-editor.org/rfc/rfc8594)) geben in jeder Antwort an, ab wann ein Endpunkt veraltet ist und zu welchem Termin er wegfällt:

```http
Deprecation: @1798761600
Sunset: Fri, 31 Dec 2027 23:59:59 GMT
Link: <https://beispiel.de/docs/migration-v3>; rel="deprecation"
```

**4. Die Häufigkeit der Weiterentwicklungen verfolgen**, wie es die Umsetzung verlangt. Mit der Konvention aus Schritt 1 genügt ein Befehl:

```sh
git log --since=2026-01-01 --format=%s | grep -oE '^(feat|fix)' | sort | uniq -c
```

Ein starker Anstieg der `feat` von einem Jahr zum nächsten ist ein Bloatware-Signal, das beim Ökodesign-Review zu untersuchen ist ([Kriterium 1.4](../../strategie/1-4_revue-ecoconception/)).

**5. Jede Version auf der ältesten unterstützten Plattform testen**, da Weiterentwicklungen den Dienst während der gesamten Wartungsdauer der unterstützten Systeme nicht am Funktionieren hindern dürfen: diese Version in die Matrix der Continuous Integration aufnehmen ([Kriterium 2.4](../../specifications/2-4_anciennes-versions-os/#complement-mise-en-oeuvre)).

**6. Die Versionsregeln dokumentieren**, in der Ökodesign-Erklärung und in der Projektdokumentation: welche Versionen noch Korrekturen erhalten, bis wann (siehe [„Langzeitunterstützung (LTS)“](#complement-support-a-long-terme-lts)) und wie sich nur die Korrekturen beziehen lassen. Ein Beispiel für einen fiktiven Dienst:

| Version | Status | Korrekturen bis |
|---|---|---|
| 3.x | aktuell | Erscheinen von 4.0 |
| 2.4 | Wartung | 31.12.2027 |
| 2.3 und älter | Lebensende | — |

{{% /tab %}}

{{% tab tabName="Semantic Versioning" %}}

Betroffene Rollen: Softwarearchitektur, Qualitätsmanagement

Für APIs, Bibliotheken und Frameworks, auf die das Kriterium vorrangig zielt, ist das [Semantic Versioning](https://semver.org/) (SemVer), `MAJOR.MINOR.PATCH`, die maßgebliche Konvention zur Versionierung; npm und die meisten Paketmanager folgen ihr:

- **PATCH** (z. B. 2.1.3 → 2.1.4): abwärtskompatible Fehlerkorrektur ohne neue Funktion – das ist das „Korrekturupdate“ des Kriteriums.
- **MINOR** (z. B. 2.1.4 → 2.2.0): abwärtskompatible Ergänzung einer Funktion – ein „Funktionsupdate“, das nichts Bestehendes beschädigt.
- **MAJOR** (z. B. 2.2.0 → 3.0.0): nicht abwärtskompatible Änderung.

Die Nutzenden oder ihr Paketmanager unterscheiden so ein Korrektur- von einem Funktionsupdate **allein an der Versionsnummer**: Erst das macht die getrennte Installation möglich.

{{% /tab %}}

{{% tab tabName="Changelog" %}}

Betroffene Rollen: Softwarearchitektur, Projektleitung

Das Kriterium verlangt ausdrücklich ein „Änderungsprotokoll (Changelog)“. [Keep a Changelog](https://keepachangelog.com/de/1.1.0/) ist die am weitesten verbreitete Konvention, um dieses Dokument zu gliedern: Jede Version listet ihre Änderungen darin unter festen Kategorien auf – `Hinzugefügt`, `Geändert`, `Veraltet`, `Entfernt`, `Behoben`, `Sicherheit` –, wobei die Kategorien `Behoben`/`Sicherheit` direkt den Korrekturupdates des Kriteriums entsprechen, die anderen den Funktionsupdates.

So ist für jede Version zu sehen, ob sie nur Korrekturen enthält und sich ohne Verhaltensänderung installieren lässt.

{{% /tab %}}

{{% tab tabName="Langzeitunterstützung (LTS)" id="Support à long terme (LTS)" %}}

Betroffene Rollen: Softwarearchitektur, Qualitätsmanagement

Das Kriterium befürwortet „{{< lang en >}}long-term support{{< /lang >}}“-Versionen, eine Praxis, die sich von Sprache zu Sprache stark unterscheidet:

| Sprache / Laufzeitumgebung | Supportregeln | Einzelheiten |
|---|---|---|
| [Node.js](https://nodejs.org/en/about/previous-releases) | ausdrückliches LTS | Bis Node.js 26 alle 6 Monate eine Hauptversion, von denen jede zweite **LTS** wird: Sie erhält keine Funktionen mehr, nur noch Sicherheits- und Fehlerkorrekturen, **30 Monate** lang. Ab Node.js 27 (April 2027) [veröffentlicht das Projekt nur noch eine Hauptversion pro Jahr](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule), die im Oktober LTS wird: Node.js 27 erhält Korrekturen bis April 2030. In beiden Fällen eine stabile Zielversion, auf der nur Korrekturupdates ankommen. |
| [Java](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) | ausdrückliches LTS | Alle 2 Jahre eine LTS-Version (8, 11, 17, 21, 25 …) mit abgestuftem Support: 5 Jahre Korrekturen (Premier Support), +3 weitere Jahre (Extended Support), dann unbegrenzter Support, aber ohne Korrekturen (Sustaining Support). |
| [Python](https://devguide.python.org/versions/) | gleichwertiger Support, ohne die Bezeichnung „LTS“ | Jede Version hat einen in [PEP 602](https://peps.python.org/pep-0602/) festgelegten Zyklus von 5 Jahren: 2 Jahre Fehlerkorrekturen, danach 3 weitere Jahre nur Sicherheitskorrekturen. |
| [Rust](https://github.com/rust-lang/rfcs/pull/2483) | kein LTS | Alle 6 Wochen eine stabile Version, nur die letzte wird unterstützt. Ein RFC mit einem Vorschlag für einen LTS-Kanal wurde diskutiert, aber nie angenommen. Die *Editions* (2015, 2018, 2021, 2024) sind keine Langzeitunterstützung: Sie vermeiden Brüche der Kompatibilität, erhalten aber keine eigenen Korrekturen. |
| [Go](https://go.dev/doc/devel/release) | kein LTS | **Die letzten beiden Hauptversionen** werden unterstützt (eine alle 6 Monate, also etwa 1 Jahr Support pro Version), mit kleineren Korrekturen (1.26.1, 1.26.2 …). Das Go-Team befürwortet laufende Updates statt einer eingefrorenen Version. |

Dasselbe gilt für Betriebssysteme:

| Betriebssystem | Supportregeln | Einzelheiten |
|---|---|---|
| [Ubuntu](https://ubuntu.com/about/release-cycle) | ausdrückliches LTS | Alle zwei Jahre eine LTS-Version mit **5 Jahren Sicherheitsupdates** (über Ubuntu Pro auf 10 Jahre erweiterbar), gegenüber nur 9 Monaten bei einer Standardversion. |
| [Debian](https://www.debian.org/releases/) | ausdrückliches LTS, abgestuft | Etwa alle ~2 Jahre eine stabile Version: **3 Jahre** Support durch das Sicherheitsteam, dann **2 Jahre** LTS durch ein eigenes Team und ein kommerzielles **Extended LTS** ([Freexian](https://www.freexian.com/lts/extended/)) bis insgesamt 10 Jahre. |
| [RHEL](https://access.redhat.com/support/policy/updates/errata) | längstes LTS auf dem Markt | **10 Jahre** Korrekturen (Full Support, dann Maintenance Support). Seit RHEL 9 verlängern die kostenpflichtigen Erweiterungen Extended Life Cycle Premium und Long-Life sie bei bestimmten Nebenversionen auf bis zu **14 Jahre**. |
| [Windows](https://learn.microsoft.com/en-us/windows/whats-new/ltsc/overview) | zwei getrennte Kanäle | Der Kanal für die breite Öffentlichkeit erhält ein Funktionsupdate pro Jahr, das 2 bis 3 Jahre unterstützt wird. Der **LTSC**-Kanal, Spezialsystemen vorbehalten (Medizintechnik, Kassensysteme), erhält keines und garantiert **5 Jahre** Korrekturen (10 Jahre in der IoT-Version). |
| macOS | keine veröffentlichten LTS-Regeln | **Keine zugesagte Dauer**: eine Hauptversion pro Jahr und in der Praxis Sicherheitskorrekturen für die beiden vorherigen, also etwa 3 Jahre (verfolgt auf [endoflife.date](https://endoflife.date/macos)). |

„LTS“-Regeln sind keineswegs überall gleich: Sie sind für die tatsächlich genutzte Sprache, das Framework und das System zu prüfen, statt sie in Analogie zu Node.js oder Ubuntu vorauszusetzen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Softwarearchitektur, Qualitätsmanagement

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken sich mit diesem Kriterium im Blatt [**„{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), Erfolgskriterium „{{< lang en >}}Maintaining compatibility{{< /lang >}}“:

- „{{< lang en >}}Clearly explain whether updates are major changes that may affect performance or smaller updates that fix issues or improve security{{< /lang >}}“: Das ist der erste Punkt der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle), das Änderungsprotokoll, das Korrekturen und Weiterentwicklungen trennt;
- „{{< lang en >}}Maintain compatibility for as long as reasonably possible{{< /lang >}}“: Das ist der zweite Punkt, Weiterentwicklungen, die den Dienst während der Wartungsdauer der unterstützten Systeme nicht am Funktionieren hindern.

Die WSG verlangen weder die getrennte Installation der Korrekturen noch Versionen mit Langzeitunterstützung.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht anwendbar“**, ohne weitere Begründung. Das Feld „Anwendbarkeit“ sieht diesen Ausschluss jedoch nur für einen Dienst vor, der keine Funktionsupdates anbietet, und die Erklärung sagt nicht, dass FACE keine mehr erhält. Die [„Umsetzung“](#rgesn-mise-en-oeuvre) weist nur darauf hin, dass das Kriterium „seltener“ Dienste für Endnutzende betrifft. Bei einem Webdienst ist die getrennte Installation kaum sinnvoll, da der Browser immer die neueste Version lädt. Der erste Punkt der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) bleibt dagegen anwendbar: ein Änderungsprotokoll, das für jede Version angibt, ob es sich um eine Korrektur oder eine Weiterentwicklung handelt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur, Qualitätsmanagement

- [Kriterium 3.4](../3-4_mises-a-jour-correctives/) (Korrekturupdates der Geräte): die Dauer, für die Korrekturen bereitgestellt werden;
- [Kriterium 3.6](../3-6_mises-a-jour-incrementielles/) (inkrementelle Updates): Updates, die nur das übertragen, was sich ändert;
- [Kriterium 2.4](../../specifications/2-4_anciennes-versions-os/) (alte OS- und Browserversionen): Eine getrennte Korrektur bleibt auf einer alten Version installierbar.

{{% /tab %}}
{{< /tabs >}}
