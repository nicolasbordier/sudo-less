---
weight: 800
title: "1.8 - Open-Source-Bemühungen"
description: "Kriterium 1.8 des RGESN: warum und wie der Quellcode eines digitalen Dienstes unter freier Lizenz veröffentlicht wird, um seine Lebensdauer und die der zugehörigen Hardware zu verlängern."
icon: "share"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Hat der digitale Dienst Open-Source-Bemühungen unternommen?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Strategie |
| **Kriterium** | 1.8 |
| **Phase** | Alle Phasen |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Projektleitung, Leitung Entwicklung, Leitung Recht |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.8/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

**Open Source** ermöglicht die Wiederverwendung des Codes in anderen Projekten und vermeidet so eine **Verschwendung der dafür eingesetzten Ressourcen**. Wird der Quellcode eines digitalen Dienstes frei veröffentlicht, kann dies **die Lebensdauer des Dienstes verlängern**, da sich in Zusammenarbeit mit Entwicklungs- und Forschungsgemeinschaften etwaige Mängel beheben oder neue Funktionen hinzufügen lassen. Das stärkt auch seine **Überprüfbarkeit** und **Transparenz**, auch in ökologischer Hinsicht.

Open Source ist außerdem ein Hebel, um **die Lebensdauer der Hardware zu verlängern**, die mit der Nutzung eines digitalen Dienstes verbunden ist. So können offene Anwendungen oder Treiber für ein vernetztes Objekt (Lautsprecher, Smartwatch usw.) oder ein Peripheriegerät (Drucker usw.) das Lebensende „proprietärer“ Programme ausgleichen, die für deren Nutzung nötig sind.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

**Den Quellcode des digitalen Dienstes** unter freier Lizenz **veröffentlichen**, soweit er **keinen Vertraulichkeitspflichten unterliegt**, und innerhalb der Grenzen der geltenden **Rechte des geistigen Eigentums**.

Wo es möglich ist, sollte bei Konzeption und Entwicklung des Dienstes bevorzugt **Open-Source-Code verwendet werden**.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Der **Quellcode** des digitalen Dienstes ist als Open Source veröffentlicht, sofern er keinen Vertraulichkeitsbeschränkungen oder Rechten des geistigen Eigentums unterliegt.

Sind bestimmte Teile des Codes des digitalen Dienstes **nicht als Open Source veröffentlicht**, müssen die Gründe dafür **in der Ökodesign-Erklärung des digitalen Dienstes dargelegt** werden, damit Dritte sie überprüfen können. Gegebenenfalls muss der Anbieter **Bemühungen nachweisen, seinen Quellcode ganz oder teilweise zu öffnen**. Wo es möglich ist, sollte der digitale Dienst für seinen eigenen Betrieb **Open-Source-Code verwenden**.

Das Kriterium ist **erfüllt**, wenn der Code des Dienstes unter freier Lizenz veröffentlicht ist **oder** wenn die diesbezüglichen Entscheidungen und Bemühungen in der Ökodesign-Erklärung des digitalen Dienstes begründet sind.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Leitung Entwicklung, Leitung Recht

**1. Wiederverwenden, bevor entwickelt wird**, wie es das Kriterium ebenfalls verlangt: im [SILL](https://code.gouv.fr/sill/) (auf Französisch) oder auf [code.gouv.fr](https://code.gouv.fr/fr/) (auf Französisch; Tab [„code.gouv.fr / DINUM“](#sources-codegouvfr-dinum)) nach einem vorhandenen freien Baustein suchen, dann in den üblichen Paketverzeichnissen, und dabei Lizenz und Wartung prüfen (Datum des letzten Commits, Zahl der Maintainer). Die Wahl der Komponenten gehört auch zu [Kriterium 3.1](../../architecture/3-1_architecture-composants/).

Um den Code dann zu veröffentlichen, sind die drei von Les e-novateurs genannten Hürden (siehe die [„Praxisbeispiele“](#plus-loin-retours-dexperience)), API-Schlüssel, Git-Verlauf und README, in dieser Reihenfolge zu bearbeiten.

**2. Nach Geheimnissen suchen**, in den Dateien und im gesamten Verlauf, mit [Gitleaks](https://github.com/gitleaks/gitleaks) (Open Source):

```sh
gitleaks dir -v .                       # aktuelle Dateien
gitleaks git -v --log-opts="--all" .    # Verlauf aller Branches
```

Die Option `--redact` maskiert die Geheimnisse im Bericht, was in der Continuous Integration nützlich ist.

**3. Jedes gefundene Geheimnis widerrufen**, noch vor jeder Umschreibung. Die Dokumentation von git-filter-repo erinnert daran: Ein widerrufener Schlüssel gibt keinen Zugang mehr, und das kann genügen, ohne den Verlauf anzutasten.

**4. In einem neuen Repository veröffentlichen**, statt das private öffentlich zu machen. Die Plattformen behalten Referenzen, die sich nicht umschreiben lassen (`refs/pull/*`, `refs/merge-requests/*`) und die alte Commits aufbewahren ([git-filter-repo](https://github.com/newren/git-filter-repo/blob/main/Documentation/git-filter-repo.txt)). Zwei Möglichkeiten.

**Ohne den Verlauf**, wenn er die Bereinigung nicht lohnt:

```sh
git checkout --orphan veroeffentlichung
git commit -m "Publication initiale"
git push https://git.beispiel.de/digitaler-dienst.git veroeffentlichung:main
```

Getestet am 30. Oktober 2026 mit Git 2.54 in einem Test-Repository: Das veröffentlichte Repository enthält nur einen Commit, ohne die zuvor entfernte Datei `.env`. Die aktuellen Dateien müssen `gitleaks dir` bestanden haben.

**Mit dem Verlauf**, indem sensible Dateien und Zeichenketten in einem frischen Klon entfernt werden, mit [git-filter-repo](https://github.com/newren/git-filter-repo) 2.47 oder neuer:

```sh
git filter-repo --sensitive-data-removal --invert-paths --path .env
git filter-repo --sensitive-data-removal --replace-text geheimnisse.txt
```

Die Datei `geheimnisse.txt` enthält eine Zeichenkette pro Zeile, die durch `***REMOVED***` ersetzt wird.

**5. Die Lizenz in jeder Datei angeben.** Nach der Wahl der Lizenz (Tab [„code.gouv.fr / DINUM“](#sources-codegouvfr-dinum)) fügt das Werkzeug [REUSE](https://reuse.software/) der FSFE jeder Datei einen SPDX-Header hinzu, lädt den Lizenztext herunter und prüft, ob nichts fehlt:

```sh
reuse annotate --copyright "Beispielministerium" --license EUPL-1.2 --recursive src/
reuse download --all
reuse lint
```

**6. Das README schreiben**: was der Dienst tut, wie er installiert und lokal gestartet wird, wie man beiträgt, an wen man sich wendet.

**7. Das Repository verzeichnen lassen.** Französische Verwaltungen melden ihr Organisationskonto auf code.gouv.fr an: an floss@numerique.gouv.fr schreiben oder eine Ergänzung der Datei [`comptes-organismes-publics.yml`](https://github.com/codegouvfr/codegouvfr-data/blob/main/comptes-organismes-publics.yml) vorschlagen. Persönliche Konten werden nicht aufgenommen.

**8. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die Adresse des Repositorys, die Lizenz und die nicht veröffentlichten Teile mit Begründung (Vertraulichkeit, geistiges Eigentum Dritter), wie es die Prüfmethode verlangt.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="code.gouv.fr / DINUM" %}}

Betroffene Rollen: Projektleitung, Leitung Recht

Für eine öffentliche Einrichtung in Frankreich ist die Öffnung des Quellcodes nicht nur eine gute Ökodesign-Praxis, sondern eine **gesetzliche Pflicht**. Seit dem Gesetz für eine digitale Republik ({{< lang fr >}}loi pour une République numérique{{< /lang >}}) ist der von einer Verwaltung erstellte Quellcode ein **der Öffentlichkeit zugängliches Verwaltungsdokument**, für das dieselben Öffnungspflichten gelten wie für öffentliche Datenbanken. Laut der [Dokumentation von code.gouv.fr](https://code.gouv.fr/documentation/) (auf Französisch) betrifft diese Pflicht Gebietskörperschaften mit mehr als 3500 Einwohnern und öffentliche Einrichtungen mit mehr als 50 Beschäftigten, und zwar für „abgeschlossenen“ Code, dessen geistiges Eigentum bei der Einrichtung liegt.

Die [Stelle für Open Source und digitale Gemeingüter der DINUM](https://code.gouv.fr/fr/) (auf Französisch), die diese Politik seit dem Rundschreiben des Premierministers vom 27. April 2021 steuert, bietet mehrere direkt nutzbare Ressourcen (auf Französisch):

- [code.gouv.fr](https://code.gouv.fr/fr/) verzeichnet die von den Verwaltungen veröffentlichten Quellcodes und Bibliotheken, um ihre **Wiederverwendung** statt einer Neuentwicklung zu fördern (siehe die [„Umsetzung“](#rgesn-mise-en-oeuvre) des Kriteriums);
- der [Leitfaden zu freien Lizenzen](https://code.gouv.fr/fr/doc/licences-libres-dinum/) nennt für öffentlichen Quellcode die Lizenzen, die sowohl von der FSF als auch von der OSI anerkannt sind: permissive (**MIT**, **Apache 2.0**, **BSD**) oder mit Copyleft (**GPL v3**, **AGPL v3**, **LGPL v3**, **MPL 2.0**, **EPL 2.0**, **EUPL 1.2**). Hinzu kommt die französische Familie **CeCILL** (CEA, CNRS, Inria), die jeweils nur von einer der beiden anerkannt ist: CeCILL 2.1 von der OSI, CeCILL-B und CeCILL-C von der FSF;
- der [ministerienübergreifende Grundbestand freier Software (SILL)](https://code.gouv.fr/sill/) verzeichnet die für die Verwaltung empfohlene freie Software, die bei der Wahl von Drittkomponenten vorzuziehen ist.

{{% /tab %}}

{{% tab tabName="beta.gouv.fr" %}}

Betroffene Rollen: Projektleitung

Das [Manifest von beta.gouv.fr](https://beta.gouv.fr/manifeste) (auf Französisch) macht Open Source zu einem Grundprinzip statt zu einer Option: „Als Gegenleistung für diese Autonomie sorgt das Team für größtmögliche Transparenz über seine Arbeit (**offener Quellcode**, öffentliche Wirkungsmessung, offenes Budget, häufige Vorführungen, leicht zugängliche Dokumentation).“ Die staatlichen Start-ups veröffentlichen ihren Code daher standardmäßig, in der Organisation [github.com/betagouv](https://github.com/betagouv) (724 öffentliche Repositorys am 12. Dezember 2026) oder in der ihrer Verwaltung, wie DiaLog auf [github.com/MTES-MCT/dialog](https://github.com/MTES-MCT/dialog).

Dieses Prinzip „Open Source als Standard“ veranschaulicht den Geist des Kriteriums 1.8: Die Öffnung des Codes wird nicht als einmalige, nachträglich zu begründende Bemühung behandelt, sondern als Vorgabe für die Konzeption von Projektbeginn an.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Projektleitung, Leitung Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C gehen in [**„{{< lang en >}}Use and contribute to open source{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-and-contribute-to-open-source) über die Nutzung freier Software hinaus: eine Open-Source-Richtlinie festlegen (Auswahl, Freigabe und Veröffentlichung der Komponenten), die Wiederverwendung fördert und Doppelarbeit vermeidet, und regelmäßig zu Community-Projekten beitragen, „{{< lang en >}}through code, time, or financial support{{< /lang >}}“.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Drei öffentliche Ökodesign-Erklärungen (auf Französisch) zeigen, wie dieses Kriterium ausgehen kann:

- [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025) führt dieses Kriterium als **„Nicht erfüllt“**, mit folgender Begründung: „Der digitale Dienst veröffentlicht seinen Quellcode bislang nicht unter einer Open-Source-Lizenz.“ Das ist eine ehrlich dokumentierte Nichtkonformität.
- [Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung) führen dieses Kriterium ebenfalls als **„Nicht erfüllt“**, aber mit einer Begründung, die eine begonnene Arbeit zeigt statt fehlender Bemühungen: „Der Quellcode ist auf GitHub verfügbar, jedoch privat. Um ihn öffentlich zu machen, müssen die API-Schlüssel und der Git-Verlauf bereinigt und das README überarbeitet werden.“ – die drei konkreten Hürden (versehentlich eingecheckte Geheimnisse, zu bereinigender Verlauf, zu schreibende Dokumentation), an denen die Öffnung eines bestehenden Repositorys am häufigsten scheitert.
- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) dagegen wendet das Prinzip „Open Source als Standard“ von [„beta.gouv.fr“](#sources-betagouvfr) an und erfüllt das Kriterium: „Der digitale Dienst veröffentlicht seinen gesamten Code als Open Source unter der Lizenz GPL v3“, ohne nachträglichen Anpassungsaufwand.

Dieser Gegensatz erinnert daran, dass sich dieses Kriterium mit der Schwierigkeit „Hoch“ **von Anfang an** viel leichter erfüllen lässt (Lizenz und öffentliches Repository schon beim Projektstart wählen) als **nachträglich** bei Code, der ohne diese Vorgabe geschrieben wurde – dann bleiben Fragen des geistigen Eigentums, in den Code eingeflossene Geschäftsgeheimnisse oder proprietäre Abhängigkeiten, die vor der Veröffentlichung herauszulösen sind.

Der Bericht [„Beiträge freier Software zur Langlebigkeit von Geräten“](https://code.gouv.fr/docs/2023_01_RapportIndiceDurabilite.pdf) (Pierre-Yves Gibello/OW2 für die DINUM, Januar 2023, auf Französisch) dokumentiert mit Berichten von Unternehmen und Vereinen den direkten Zusammenhang zwischen diesem Kriterium und der **Verlängerung der Lebensdauer der Hardware**, die das Ziel des RGESN-Merkblatts anspricht:

- **Fairphone** hat sein 2015 erschienenes Fairphone 2 auf Android 9 aktualisiert und das System selbst kompiliert, „{{< lang en >}}without any support from chip-maker Qualcomm{{< /lang >}}“, was der offene Code von Android ermöglicht. Freie Systeme wie /e/OS, das [Murena](https://murena.com/) mit Support vertreibt, verlängern ebenso das Leben von Smartphones.
- **ATF** (Unternehmen der Sozial- und Solidarwirtschaft, 350 000 aufbereitete Computer pro Jahr): Der frühere Entwicklungsleiter berichtet – „auf einem alten Core 2 Duo läuft Windows nicht mehr, und unter Linux funktioniert er sehr gut“ – und führt das Problem auf eine gemeinsame Strategie geplanter Obsoleszenz von Herstellern und Anbietern proprietärer Betriebssysteme zurück.
- **Fréco / Electrocycle** schätzt, dass 100 % der gängigen Computer von 2004 bis 2015 mit einem freien System weiter nutzbar und aktuell bleiben, gegenüber 0 % mit Windows.
- Das Netzwerk **Ordi3.0** (302 zertifizierte Einrichtungen im Jahr 2025, 300 000 aufbereitete Computer pro Jahr) nennt eine seiner Einrichtungen, die Geräte dank eines Open-Source-Betriebssystems und einer Open-Source-Bürosoftware bis zu **18 Jahre** lang nutzt.

Unabhängig von diesem Bericht nennt die ADEME [Emmabuntüs](https://emmabuntus.org/) (auf Französisch), eine GNU/Linux-Distribution, die Vereinen die Aufbereitung gebrauchter Computer erleichtern soll ([ADEME, Bestandsaufnahme und Perspektiven von Low-Tech-Ansätzen – Blatt „Digitales“](https://librairie.ademe.fr/economie-circulaire-et-dechets/5421-demarches-low-tech.html), 2021, auf Französisch).

Diese Beispiele zeigen indirekt, warum dieses Kriterium über die reine Transparenz des Codes hinausgeht: Open Source ist hier ein **konkreter Hebel für materielle Suffizienz**, weil ein noch funktionierendes Gerät nicht mangels Softwareunterstützung ersetzt werden muss.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Projektleitung, Leitung Entwicklung

- [Kriterium 1.9](../1-9_technologies-standard/) (Standardtechnologien): Offener Code und Standardformate stärken einander;
- [Kriterium 1.10](../1-10_api-materiel/) (offene APIs für Hardware): dieselbe Offenheit, angewendet auf Hardware;
- [Kriterium 3.1](../../architecture/3-1_architecture-composants/) (Komponenten mit Ökodesign): einen freien Baustein wiederverwenden, statt ihn zu entwickeln;
- [Kriterium 2.7](../../specifications/2-7_maintenance-decommissionnement/) (Wartung und Stilllegung): Veröffentlichter Code kann nach dem Ende des Dienstes übernommen werden.

{{% /tab %}}
{{< /tabs >}}
