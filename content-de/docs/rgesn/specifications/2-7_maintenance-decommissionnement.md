---
weight: 700
title: "2.7 - Wartung und Stilllegung"
description: "Kriterium 2.7 des RGESN: warum und wie eine Strategie für die Wartung und die Stilllegung ungenutzter technischer Umgebungen vorgesehen wird."
icon: "delete_sweep"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Hat der digitale Dienst eine Strategie für Wartung und Stilllegung vorgesehen?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.7 |
| **Phase** | Lebensende |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | IT-Leitung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.7/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

**Technische Umgebungen, die noch aktiv sind, aber nicht mehr genutzt werden**, ausmustern: Produktion, QA (Quality Assurance), Test, Entwicklungsumgebung, Backup usw. Diese Umgebungen können **unnötig IT-Ressourcen** belegen.

Vorzusehen ist auch das **mögliche Lebensende** des gesamten Dienstes oder von Teilen davon.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Eine **Strategie für Wartung und Stilllegung** der Umgebungen sowie Erinnerungstermine festlegen und regelmäßig aktualisieren.

Allgemeiner ist bei Nichtnutzung oder stark sinkender Nutzung zu fragen, **ob Teile des Dienstes** (oder der ganze Dienst) **eingestellt werden sollten**, um seine Auswirkungen zu verringern; dabei sind die **darunterliegenden Geräte** zu berücksichtigen, die **neu zuzuweisen** sind, um ihre Lebensdauer zu verlängern.

Bei einer Stilllegung ist **der Hardware und den frei gewordenen Ressourcen ein neues Leben zu geben** (Wiederverwendung, Aufbereitung, Recycling ...), und die Zukunft der **erhobenen nicht personenbezogenen Daten** ist zu planen, zum Beispiel ihre Löschung oder ihre Veröffentlichung als **Open Data**. Endet das Leben eines proprietären digitalen Dienstes, wird empfohlen, eine **Veröffentlichung** des Quellcodes **als Open Source** vorzusehen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die **aktiven Funktionen, Komponenten und Umgebungen** auflisten und ihren Nutzungsstand angeben.

Das Kriterium ist **erfüllt**, wenn für den Dienst eine Strategie für Wartung und Stilllegung festgelegt ist, die **Erinnerungstermine** für nicht genutzte Elemente und die **geplanten Maßnahmen** enthält, um das zweite Leben oder das Lebensende der bei einer Stilllegung frei werdenden Ressourcen zu optimieren. Die Ergebnisse sind in der **Ökodesign-Erklärung** zu dokumentieren.

Endet der Dienst ganz oder teilweise, ist der Umgang mit den nicht personenbezogenen Daten und den für den Dienst genutzten Geräten so zu planen, dass die damit verbundenen Umweltauswirkungen sinken.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: IT-Leitung, Softwarearchitektur

**1. Das Inventar erstellen**, das die Prüfmethode verlangt: aktive Funktionen, Komponenten und Umgebungen mit ihrem Nutzungsstand. Ein Beispiel für einen fiktiven Dienst:

| Element | Art | Nutzungsstand | Quelle | Erinnerungstermin | Geplante Maßnahme |
|---|---|---|---|---|---|
| CSV-Export | Funktion | 3 Nutzungen in 6 Monaten | Reichweitenmessung | 31.03.2027 | Entfernung, wenn die Nutzung bei null bleibt |
| Staging der v1 | Umgebung | kein Deployment seit September 2026 | Verlauf der Continuous Integration | 15.01.2027 | Löschung nach Archivierung der Datenbank |
| Öffentliche API v1 | Komponente | 2 % der Aufrufe | Serverprotokolle | 30.06.2027 | Abschaltung, den Clients sechs Monate vorher angekündigt |

Der Nutzungsstand wird gemessen statt behauptet: Reichweitenmessung pro Funktion ([Kriterium 1.2](../../strategie/1-2_cibles-utilisatrices/#complement-mise-en-oeuvre)), Abrechnung und Auslastung der Ressourcen ([„FinOps / GreenOps“](#complement-finops-greenops)), tatsächliche Aufrufe zwischen Diensten ([„Abhängigkeiten kartieren“](#complement-cartographie-des-dependances)).

**2. Eine Standardregel festlegen**, damit die Erinnerungstermine nicht von einer manuellen Durchsicht abhängen. Zum Beispiel: Jede Umgebung außerhalb der Produktion, die seit 90 Tagen kein Deployment hatte, wird zur Löschung vorgeschlagen. Das Datum an der Ressource selbst vermerken, mit einem Label (`expire-le: 2027-01-15`), das eine geplante Aufgabe ausliest, oder in einem Ticket mit Fälligkeitsdatum. Bei Review-Umgebungen erledigt GitLab das mit `auto_stop_in` ([Kriterium 3.7](../../architecture/3-7_environnements-developpement-test/#complement-mutualisation-environnements-a-la-demande)).

**3. Den Plan für das Lebensende schreiben, bevor er gebraucht wird**: was aus Code, nicht personenbezogenen Daten und Hardware wird. Der Tab [„Lebensende von Code, Daten und Hardware“](#complement-fin-de-vie-du-code-des-donnees-et-du-materiel) nennt die Schritte.

**4. Das Inventar bei jedem Review** nach [Kriterium 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) **überprüfen**: Jeder erreichte Erinnerungstermin endet mit einer schriftlichen Entscheidung (behalten, verkleinern oder abschalten).

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: das zusammengefasste Inventar, die Erinnerungstermine und die geplanten Maßnahmen für die frei werdenden Ressourcen, wie es die Prüfmethode verlangt.

{{% /tab %}}

{{% tab tabName="Lebensende von Code, Daten und Hardware" id="Fin de vie du code, des données et du matériel" %}}

Betroffene Rollen: Softwarearchitektur, IT-Leitung

Der Text des Kriteriums empfiehlt beim Lebensende eines proprietären Dienstes eine **Veröffentlichung** des Quellcodes **als Open Source**, ebenso wie [Kriterium 1.8](../../strategie/1-8_efforts-open-source/) und der [Leitfaden zu freien Lizenzen](https://code.gouv.fr/fr/doc/licences-libres-dinum/) der DINUM (auf Französisch). Den Code **vor** der Abschaltung des Dienstes zu veröffentlichen, ist die einzige Maßnahme, die einer Community eine echte Chance gibt, ihn zu übernehmen (siehe die [„Praxisbeispiele“](../../strategie/1-8_efforts-open-source/#plus-loin-retours-dexperience) des Kriteriums 1.8).

Bei nicht personenbezogenen Daten entspricht die Veröffentlichung als **Open Data** der bedachten Erhebung aus [Kriterium 1.6](../../strategie/1-6_collecte-donnees/): Daten, die der Dienst nicht mehr braucht, können für andere noch wertvoll sein, sofern dieses zweite Leben vor der endgültigen Löschung eingeplant wird.

Für die frei gewordene **Hardware** (Wiederverwendung, Aufbereitung, Recycling) nennt die Seite [Werkzeuge > Lebensende](../../../outils/par-phase-projet/fin-de-vie/) die Wege, darunter das Netzwerk [Ordi3.0](https://www.ordi3-0.fr/) (auf Französisch) und freie mobile Betriebssysteme.

Für die Abschaltung selbst schlägt die Broschüre [„{{< lang fr >}}Je code : les bonnes pratiques en écoconception de service numérique à destination des développeurs de logiciels{{< /lang >}}“](https://hal.science/hal-03009741) (EcoInfo und Netzwerk DevLOG, Version 6, Februar 2026, CC BY-SA 4.0) eine Checkliste vor, damit weder Software noch Daten als „Zombies“ zurückbleiben. Hier eine Bearbeitung davon:

1. **Die Nutzenden informieren** und prüfen, dass die Abschaltung sie nicht zu einer energieintensiveren Lösung drängt.
2. **Archivieren, was zu archivieren ist**: den Code in [Software Heritage](https://www.softwareheritage.org/) und im Cold Storage die Daten, die wertvoll oder gesetzlich aufzubewahren sind.
3. **Die Daten** nach der Archivierung **löschen**: Datenbanken und Dateien.
4. **Die Software** aus allen Umgebungen **deinstallieren**: Entwicklung, Staging, Produktion und gegebenenfalls Arbeitsplätze.
5. **Die technischen Dienste abschalten**, die nur ihr dienten (Webserver, Datenbank …), ebenso wie nicht gemeinsam genutzte virtuelle Maschinen und Container, und deren Images löschen. So lässt sich unter Umständen ein Teil der physischen Server abschalten.
6. **Die Backups** für den Notfallplan **löschen**.
7. **Den Dienst aus dem Monitoring nehmen**, samt seinen Protokollen.
8. **Gemeinsame Abhängigkeiten prüfen** (Bibliotheken, JavaScript- oder CSS-Dateien): Nutzt sie kein Dienst mehr, ebenfalls löschen.
9. **Die Support-Werkzeuge** (Warteschlangen, Versionsverfolgung) und **die Dokumentation** bereinigen und dort das Lebensende vermerken.
10. **Die Anwendungslandkarte aktualisieren** (siehe [„Abhängigkeiten kartieren“](#complement-cartographie-des-dependances)).

{{% /tab %}}

{{% tab tabName="FinOps / GreenOps" %}}

Betroffene Rollen: IT-Leitung, Softwarearchitektur

Für die Verfolgung der Umgebungen selbst ermöglichen die Werkzeuge zur laufenden Überwachung auf der Seite [Werkzeuge > Betrieb](../../../outils/par-phase-projet/run/) (Kepler, Cloud Carbon Footprint, eigene Dashboards der Cloud-Anbieter), Umgebungen mit geringer Auslastung konkret zu erkennen, die für eine Stilllegung infrage kommen – eine **GreenOps**-Logik, die auf der laufenden Verfolgung des CO2-Fußabdrucks beruht statt auf den Kosten.

Auch ein **FinOps**-Ansatz hilft, diese schlafenden Ressourcen an der Quelle zu erkennen: Bei AWS ermitteln [Trusted Advisor](https://aws.amazon.com/trustedadvisor/) und [Compute Optimizer](https://aws.amazon.com/de/compute-optimizer/) wenig ausgelastete oder überdimensionierte Ressourcen (z. B. eine EC2-Instanz, deren Last seit Wochen gering ist) und können eine Benachrichtigung auslösen – eine konkrete Möglichkeit, Kandidaten für die Stilllegung ohne manuelle Durchsicht zu finden. Die Prüfungen auf geringe Auslastung von Trusted Advisor setzen allerdings einen kostenpflichtigen Supportplan voraus (Business oder höher). [Azure Advisor](https://learn.microsoft.com/de-de/azure/advisor/advisor-overview) und der [Recommender](https://cloud.google.com/recommender/docs/overview) von Google Cloud erfüllen dieselbe Aufgabe bei Microsoft und Google, und die [FinOps Foundation](https://www.finops.org/) dokumentiert die Praxis anbieterunabhängig.

FinOps (Kostensignal) und GreenOps (CO2-Signal) weisen oft auf dieselben Ressourcen: Eine überdimensionierte Instanz ist teuer **und** verbraucht mehr als nötig – zwei unabhängige Gründe, sie für eine Stilllegung vorzusehen.

{{% /tab %}}

{{% tab tabName="Abhängigkeiten kartieren" id="Cartographie des dépendances" %}}

Betroffene Rollen: Softwarearchitektur, IT-Leitung

Um einen Dienst zu finden, dessen Lebensende ansteht – und vor allem, um ihn stillzulegen, ohne einen anderen, noch abhängigen Dienst zu beschädigen –, lautet die Schlüsselfrage: **Wer ruft wen auf?** Drei Ansätze, vom einfachsten zum verlässlichsten:

- **Excel oder Draw.io**: ausreichend für eine einmalige Bestandsaufnahme oder eine kleine Organisation, aber das sind **statische**, von Hand gepflegte Dokumente – sie veralten schon mit der ersten nicht dokumentierten Abhängigkeit oder der ersten nicht übertragenen Änderung, was gerade dann riskant ist, wenn man sich bei einer Stilllegung darauf stützt.
- **CMDB** (Configuration Management Database): eine robustere Lösung, um die Abhängigkeiten zwischen Diensten dauerhaft zu kartieren. Mit [GLPI](https://www.glpi-project.org/) oder [iTop](https://www.itophub.io/) (beide Open Source) lassen sich Komponenten und ihre Beziehungen erfassen – sofern das Inventar aktuell gehalten wird, denn es beruht auf manuellen Angaben.
- **Automatische Kartierung anhand echter Daten**: Statt die Abhängigkeiten vorab zu dokumentieren, beobachtet ein Werkzeug für verteiltes Tracing wie [OpenTelemetry](https://opentelemetry.io/) zusammen mit [Grafana Tempo](https://grafana.com/oss/tempo/) (oder Jaeger) die **tatsächlichen** Aufrufe zwischen den Diensten in der Produktion. Dieser Ansatz erkennt auch nicht dokumentierte Abhängigkeiten – oft die wahre Ursache, wenn eine Stilllegung einen vergessenen anderen Dienst beschädigt.

Ein [Service Catalog](https://backstage.io/) wie Backstage (CNCF, Open Source) führt ein Verzeichnis der Dienste und ihrer Zuständigen; Plugins können es mit Tracing-Daten anreichern.

Dieses Abhängigkeitssignal lässt sich mit [„FinOps / GreenOps“](#complement-finops-greenops) kombinieren: Eine Ressource, die wenig ausgelastet ist **und** keinen erkennbaren Aufrufer hat, vereint zwei unabhängige Hinweise und ist damit ein sichererer Kandidat für die Stilllegung.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: IT-Leitung, Softwarearchitektur

Kriterium 2.7 entspricht der [Empfehlung Nr. 3 des Themenbereichs Hosting](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Die Nutzung der technischen Geräte an den Bedarf anpassen“, die auch die Seite [Werkzeuge > Betrieb](../../../outils/par-phase-projet/run/) zitiert: Werden Server und Router abgeschaltet, wenn sie nicht genutzt werden? Erfolgen Bereitstellung und Freigabe dynamisch je nach Last? Passt die Größe des physischen Bestands weiterhin zur Zahl der tatsächlich genutzten virtuellen Maschinen?

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: IT-Leitung, Softwarearchitektur

Seit seiner 5. Auflage (2025) veröffentlicht der [RWEB-Referenzrahmen des Collectif GreenIT](https://rweb.greenit.fr/en) eine offizielle Zuordnung zu den RGESN-Kriterien. Das Blatt [**RWEB 0115 – „Einen Plan für das Lebensende der Website aufstellen“**](https://rweb.greenit.fr/en/fiches/RWEB_0115-have-an-end-of-life-strategy-for-the-website) ist dort ausdrücklich dem Kriterium **2.7** (und [5.8](../../contenus/5-8_archivage-suppression/)) zugeordnet.

Es geht von derselben Feststellung aus wie das RGESN-Merkblatt – „meistens wird das Lebensende eines digitalen Dienstes nicht eingeplant“ –, enthält aber eine praktischere Checkliste der Ressourcen, die der Stilllegungsplan abdecken muss: Server, Speicher, Middleware, Konfigurationen, **Quellcode**, Dokumentationen und vor allem die oft vergessenen Elemente aus der Entwicklung – Messaging-Kanäle, Jobs der Continuous Integration, Testumgebungen.

Es veranschaulicht das Vorgehen auch an einem konkreten Beispiel (Lebensende einer Ausstellungswebsite: Datenbanken, Anwendungsserver, URL-Weiterleitungen, Dokumentationen, Multimediadateien) und empfiehlt, jedem Element des Plans eine **zuständige Person und ein Datum** zuzuordnen, damit aus der Strategie wirklich verfolgte Aufgaben werden.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: IT-Leitung, Softwarearchitektur

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken beide Teile des Kriteriums ab:

- [**„{{< lang en >}}Avoid maintaining unnecessary virtualized environments or containers{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-maintaining-unnecessary-virtualized-environments-or-containers) verlangt, ungenutzte oder redundante virtuelle und physische Umgebungen („{{< lang en >}}unused or redundant virtual and physical environments{{< /lang >}}“) abzuschalten oder zu löschen, einschließlich Containern und virtuellen Maschinen, ohne die erforderlichen Garantien für Sicherheit, Isolation oder Konformität zu mindern;
- [**„{{< lang en >}}Plan for a digital product or service's care and end-of-life{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#plan-for-a-digital-product-or-service-s-care-and-end-of-life) verlangt, das Ende eines Projekts zu dokumentieren und die Nutzenden darüber zu informieren, was mit ihren Daten geschieht, mit schriftlichen Vorgaben für das Lebensende („{{< lang en >}}data disposal, archiving, file deletion{{< /lang >}}“).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“**, mit einer Begründung in einem Satz: „Bislang wurde keine Strategie festgestellt.“

[SNE – das nationale System zur Erfassung von Anträgen auf Sozialwohnungen](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/) (auf Französisch), das auch [Kriterium 1.1](../../strategie/1-1_evaluation-utilite/) nennt, dokumentiert eine Stilllegung: Bei einer vom INR begleiteten Erprobung des RGESN wurde ein **Modul, das zweckentfremdet wurde**, stillgelegt, statt es einfach weiterzuführen. Das ist eine Einzelentscheidung: Der Bericht beschreibt keine Strategie mit Erinnerungsterminen, wie sie die Prüfmethode verlangt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium als „Erfüllt“. Ihre Erklärung listet die Umgebungen auf: weder Staging noch Test, nur lokale Entwicklungsumgebungen und private GitHub-Repositorys. Der Stilllegungsplan ist bewusst einfach und der Größe des Dienstes angemessen: „Es genügt, das Projekt auf GitHub als Open Source freizugeben und den einzigen Produktivserver abzuschalten, den wir haben.“ Er enthält jedoch weder Erinnerungstermine noch den Nutzungsstand der Funktionen, die die Prüfmethode für die Erfüllung des Kriteriums verlangt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: IT-Leitung, Softwarearchitektur

- [Kriterium 1.1](../../strategie/1-1_evaluation-utilite/) (Bewertung des Nutzens): Die Entscheidung zur Stilllegung geht von einem Nutzen aus, der nicht mehr nachgewiesen ist;
- [Kriterium 5.8](../../contenus/5-8_archivage-suppression/) (Archivierung und Löschung von Inhalten): die Inhalte, die am Ende des Dienstes zu archivieren oder zu löschen sind;
- [Kriterium 7.2](../../backend/7-2_durees-conservation/) (Aufbewahrungsfristen): die Daten, die am Ende des Dienstes zu archivieren oder zu löschen sind;
- [Kriterium 3.7](../../architecture/3-7_environnements-developpement-test/) (Entwicklungs- und Testumgebungen): die Umgebungen, die mit dem Dienst abzuschalten sind.

{{% /tab %}}
{{< /tabs >}}
