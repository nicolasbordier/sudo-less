---
weight: 100
title: "3.1 - Architektur, Ressourcen und Komponenten mit Ökodesign"
description: "Kriterium 3.1 des RGESN: warum und wie geprüft wird, ob Architektur, Frameworks und Komponenten selbst so gestaltet sind, dass sie ihre Umweltauswirkungen verringern."
icon: "extension"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Beruht der digitale Dienst auf einer Architektur, auf Ressourcen oder auf Komponenten, die so gestaltet sind, dass sie ihre eigenen Umweltauswirkungen verringern?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Architektur |
| **Kriterium** | 3.1 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst nicht auf Komponenten beruht |
| **Betroffene Rollen** | Systemarchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.1/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Der digitale Dienst kann von einer Architektur oder von Komponenten abhängen, die nicht vom selben Team entwickelt oder von Produktionsframeworks bereitgestellt werden. Dann ist sicherzustellen, dass auch diese Abhängigkeiten so gestaltet sind, dass sie ihre eigenen Umweltauswirkungen verringern.

Manche Komponenten verbrauchen besonders viel Energie und Ressourcen und sollten vermieden werden (zum Beispiel: Mining, virtuelle/erweiterte Realität, die ein eigenes Endgerät erfordert, bestimmte Lernalgorithmen …).

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Sicherstellen, dass die Architektur, die Ressourcen und die Komponenten des digitalen Dienstes, insbesondere die Frameworks für Frontend und Backend, bewusst so gestaltet sind, dass sie ihre Umweltauswirkungen minimieren. Erfüllen sie die Kriterien des Referenzrahmens? Im Einzelnen:

- **Bewertung der Frameworks**: die für die Entwicklung von Frontend und Backend verwendeten Frameworks unter dem Gesichtspunkt des Ökodesigns untersuchen. Die Analyse kann insbesondere berücksichtigen: die effiziente Nutzung von Hardware und Energie, den Einsatz wirksamer Komprimierungstechniken, die Optimierung der Client-Server-Anfragen.
- **Bewertung der Komponenten**: prüfen, ob die internen und externen Komponenten Ökodesign-Prinzipien folgen. Die Analyse kann insbesondere berücksichtigen: die effiziente Nutzung von Hardware und Energie, den Einsatz wirksamer Komprimierungstechniken, die Optimierung der Client-Server-Anfragen.

Siehe auch die Kriterien 2.9 und 2.10 zur Berücksichtigung der Auswirkungen von Oberflächenkomponenten und Drittanbieterdiensten.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Umsetzung prüfen, indem der ökologische Fußabdruck analysiert und optimiert wird, um die Energieleistung der Komponenten und Frameworks zu bewerten. Insbesondere sicherstellen, dass der Dienst nicht auf besonders energie- und ressourcenintensiven Technologiebausteinen beruht (vor allem maschinelles Lernen, Mining, Metaversum). Wird eine solche Technologie eingesetzt, ist standardmäßig die ressourcensparendste Lösung zu verwenden, und die Wahl ist in der Ökodesign-Erklärung des digitalen Dienstes zu dokumentieren.

Die Wahl von Architektur und Komponenten ist in der Ökodesign-Erklärung im Hinblick auf die Umweltauswirkungen zu dokumentieren (insbesondere mit der Prüfung, ob diese Elemente die Kriterien 2.9 und 2.10 dieses Referenzrahmens erfüllen), einschließlich eines Vergleichs mit den anderen möglichen Optionen.

Das Kriterium ist erfüllt, wenn die Frameworks und Komponenten der Architektur unter Berücksichtigung ihres ökologischen Fußabdrucks und des Ökodesigns gewählt wurden und dies in der Ökodesign-Erklärung des Dienstes dokumentiert ist.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

**1. Die Bausteine der Architektur** mit ihrer Version **erfassen**: Frontend- und Backend-Frameworks, Laufzeitumgebung, Datenbank, Middleware, Oberflächenkomponenten ([Kriterium 2.9](../../specifications/2-9_composants-interface/#complement-mise-en-oeuvre)) und Drittanbieterdienste ([Kriterium 2.10](../../specifications/2-10_services-tiers/#complement-mise-en-oeuvre)). Von Anfang an die kennzeichnen, auf die die Prüfmethode zielt: maschinelles Lernen ([Themenbereich Algorithmik](../../algorithmie/)), Mining und Konsensmechanismen ([Kriterium 7.4](../../backend/7-4_mecanisme-consensus/)), virtuelle oder erweiterte Realität. Sind sie vorhanden, ist standardmäßig die sparsamste Lösung nötig und eine schriftliche Begründung.

**2. Für jede strukturierende Entscheidung mindestens zwei Optionen vergleichen**, da die Prüfmethode „einen Vergleich mit den anderen möglichen Optionen“ verlangt. Allgemeine Ranglisten (Tabs [„Studie zum Energieverbrauch nach Sprache“](#sources-etude-energie-par-langage) und [„Benchmarks von API-Frameworks“](#complement-benchmarks-frameworks-api)) geben eine Orientierung; den Ausschlag gibt eine Messung an einem Prototyp der häufigsten Funktion:

| Messung | Frontend | Backend |
|---|---|---|
| Ressourcen | übertragene Datenmenge und Anfragen des ersten Bildschirms ([Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/)) | Prozessor und Arbeitsspeicher unter fester Last, mit dem k6-Szenario aus [Kriterium 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) und `docker stats` |
| Rechenaufwand | JavaScript-Ausführungszeit (Tab **Leistung** der Entwicklerwerkzeuge) | von CodeCarbon geschätzte Energie bei einer Python-Verarbeitung (Tab [„Messwerkzeuge“](#complement-outils-de-mesure)) |
| Datenaustausch | Komprimierung der Ressourcen ([Kriterium 6.3](../../frontend/6-3_compression-ressources/)) | Format und Zahl der Aufrufe ([Kriterium 3.3](../3-3_evolution-protocoles/#complement-protocoles-dechange-de-donnees)) |

In den Vergleich gehört auch die Wartungsdauer jeder Option: Eine Version ohne Langzeitunterstützung erzwingt häufigere Migrationen ([Kriterium 3.5](../3-5_dissociation-mises-a-jour/#complement-support-a-long-terme-lts)).

**3. Die gewählte Option einstellen, bevor man sie wechselt**: Build im Produktionsmodus, neueste stabile Version von Sprache und Framework (Blatt RWEB 0029, Tab [„RWEB (GreenIT)“](#sources-rweb-greenit)), Server-Cache ([Kriterium 7.1](../../backend/7-1_cache-serveur/)), statische oder serverseitig gerenderte Seiten, wenn die Interaktivität keine Single-Page-Anwendung rechtfertigt.

**4. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die gewählten Bausteine, den Vergleich mit den verworfenen Optionen und deren Messwerte, den Stand der Kriterien 2.9 und 2.10 und die Begründung jedes energieintensiven Bausteins, wie es die Prüfmethode verlangt.

{{% /tab %}}

{{% tab tabName="Messwerkzeuge" id="Outils de mesure" %}}

Betroffene Rollen: Entwicklung, Systemarchitektur

Um den Verbrauch einer Komponente oder eines Algorithmus zu messen, statt sich auf eine allgemeine Rangliste zu verlassen:

- [CodeCarbon](https://github.com/mlco2/codecarbon), ursprünglich von Freiwilligen des Instituts Mila und von Data For Good entwickelt, ist ein Python-Paket, das mit `pip install codecarbon` installiert und mit dem Decorator `@track_emissions` auf die zu messende Funktion angewendet wird. Unter Linux liest es die Energiezähler des Prozessors (RAPL) aus, wenn sie zugänglich sind, und schätzt den Verbrauch sonst anhand der Last. Das Ergebnis rechnet es nach der CO2-Intensität des lokalen Stroms in CO2-Äquivalente um. Es eignet sich für die „Lernalgorithmen“, die das Ziel des Kriteriums nennt.
- [Scaphandre](https://github.com/hubblo-org/scaphandre) misst den Verbrauch jedes Prozesses, unabhängig von der Sprache: Damit lassen sich zwei Backend-Frameworks unter gleicher Last vergleichen (siehe die Seiten [Werkzeuge > Backend](../../../outils/par-metier/dev-back/) und [Werkzeuge > Betrieb](../../../outils/par-phase-projet/run/)).

{{% /tab %}}

{{% tab tabName="Benchmarks von API-Frameworks" id="Benchmarks frameworks API" %}}

Betroffene Rollen: Entwicklung, Systemarchitektur

Ist die Sprache gewählt, kann auch der Unterschied zwischen zwei Frameworks **desselben** Ökosystems erheblich sein. Die [TechEmpower Framework Benchmarks](https://github.com/TechEmpower/FrameworkBenchmarks) bleiben die umfassendste Referenz für den Vergleich von API-Frameworks untereinander (Plaintext, JSON-Serialisierung, Datenbankabfragen): Sie umfassen unter anderem [Actix](https://actix.rs/), [Axum](https://github.com/tokio-rs/axum) und [Rocket](https://rocket.rs/) für Rust, Quarkus für Java, [FastAPI](https://fastapi.tiangolo.com/) für Python sowie mehrere Go-Frameworks. Zu beachten: Das Projekt wurde **im März 2026 archiviert** – die zuletzt veröffentlichten Ergebnisse eignen sich weiterhin, um Größenordnungen zwischen Frameworks eines Ökosystems zu vergleichen, werden aber nicht mehr aktualisiert.

Speziell bei Java verändert das mit [GraalVM](https://www.graalvm.org/) nativ kompilierte [Quarkus](https://quarkus.io/) die Lage gegenüber einem klassischen JVM-Deployment: Die offizielle Quarkus-Dokumentation nennt als Beispiel eine Anwendung `getting-started`, die im nativen Modus in **0,012 s** startet (gegenüber mehreren Sekunden mit einer herkömmlichen JVM), da die eingebettete JVM verkleinert ist und die Klassenmetadaten bei der Kompilierung statt zur Laufzeit aufgelöst werden. Natives Quarkus verhält sich damit bei Startzeit und Speicherbedarf eher wie ein kompiliertes Binary, ähnlich wie Go oder Rust, als wie eine herkömmliche JVM.

Ein höherer Durchsatz an Anfragen ist nicht streng gleichbedeutend mit geringerem Energieverbrauch (das hängt auch vom Lastprofil und von der Hardware ab), doch mehr Anfragen mit derselben CPU zu verarbeiten, weist grundsätzlich in dieselbe Richtung wie die [Studie von Pereira et al.](#sources-etude-energie-par-langage): Weniger CPU-Zeit pro Anfrage bedeutet weniger Energie für dieselbe Leistung.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Systemarchitektur

Kriterium 3.1 entspricht der [Empfehlung Nr. 2 des Themenbereichs Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Technische Komponenten verwenden, die verantwortungsvolle Digitalisierung, Sicherheit und Leistung verbessern“, die die Frage der „Bewertung der Frameworks“ in direkt umsetzbare Kriterien aufgliedert: „Gibt es ein leichteres Framework bzw. eine leichtere Bibliothek, die den funktionalen Bedarf deckt?“, „Ist für den funktionalen Bedarf eine Open-Source-Lösung verfügbar?“, „Lassen sich die Abhängigkeiten mit einer alternativen Komponente verringern?“, „Wurde der Abhängigkeitsbaum der eingebundenen Komponenten bewertet?“

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Systemarchitektur

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ist für dieses Kriterium die Quelle mit den meisten Entsprechungen (insgesamt 13 Blätter). Drei davon sind für Kriterium 3.1 besonders typisch:

- [**RWEB 0029 – „Die neueste Version von Sprache und Plattform verwenden“**](https://rweb.greenit.fr/en/fiches/RWEB_0029-use-the-latest-language-version-of-the-langage-and-the-platform): Jede neue Version einer Serversprache bringt Gewinne bei Leistung und Speicherverwaltung – genanntes Beispiel: PHP 8.0 mit seinem JIT-Compiler (Just in Time), der bestimmte Teile des Codes kompiliert und zwischenspeichert und so Leistung und Speicherverwaltung verbessert.
- [**RWEB 0068 – „Bestimmte ‚leistungsorientierte‘ Forks von Anwendungen verwenden“**](https://rweb.greenit.fr/fr/fiches/RWEB_0068-utiliser-certains-forks-applicatifs-orientes-performance) (auf Französisch): Ein optimierter Fork einer Open-Source-Software bietet in der Regel denselben Funktionsumfang bei geringerem Ressourcenverbrauch – genanntes Beispiel: [KeyDB](https://docs.keydb.dev/) (Multithread-Fork von Redis) statt Redis selbst. KeyDB hat allerdings seit Oktober 2023 keine Version mehr veröffentlicht; der aktiv gepflegte Redis-Fork ist heute [Valkey](https://valkey.io/) unter dem Dach der Linux Foundation.
- [**RWEB 0086 – „Einen asynchronen Server verwenden“**](https://rweb.greenit.fr/en/fiches/RWEB_0086-using-an-asynchronous-server): Asynchrone Server ([Nginx](https://nginx.org/), Node.js …) müssen nicht für jede Anfrage einen Prozess oder Thread erzeugen. Genannte Zahl: Nginx liefert 2-mal mehr Anfragen pro Sekunde aus als [Apache](https://httpd.apache.org/).

{{% /tab %}}

{{% tab tabName="Studie zum Energieverbrauch nach Sprache" id="Étude énergie par langage" %}}

Betroffene Rollen: Entwicklung, Systemarchitektur

Um die Wahl einer Sprache oder eines Backend-Frameworks zu objektivieren, misst die Referenzstudie [„{{< lang en >}}Ranking Programming Languages by Energy Efficiency{{< /lang >}}“](https://haslab.github.io/SAFER/scp21.pdf) (Pereira et al., Science of Computer Programming, Elsevier, 2021) den Energieverbrauch von 27 Sprachen in identischen Benchmarks. Ergebnisse, normiert auf die effizienteste Sprache (C = 1,00): Rust 1,03, Java 1,98, JavaScript 4,45, Python 75,88 und Perl 79,58, das den letzten Platz belegt.

Diese Rangliste ist umstritten. Die Studie [„{{< lang en >}}It's Not Easy Being Green: On the Energy Efficiency of Programming Languages{{< /lang >}}“](https://arxiv.org/abs/2410.05460) (van Kempen, Kwon, Nguyen und Berger, University of Massachusetts, vorgestellt auf der Konferenz ASE 2025) zeigt, dass bei gleicher Prozessorauslastung der Energieverbrauch proportional zur Ausführungszeit ist, unabhängig von der Sprache. Es zählen also die Rechenzeit und die Zahl der Kerne, die das reale Programm belegt, mehr als der Name der Sprache: Genau das misst der Vergleich am Prototyp in Schritt 2 der [„Umsetzung“](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) enthalten drei Empfehlungen, die sich direkt mit Kriterium 3.1 decken:

- [**„{{< lang en >}}Use the latest stable language version{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-latest-stable-language-version): die neueste stabile Version der gewählten Sprache und des gewählten Frameworks verwenden, wie das Blatt [RWEB 0029](#sources-rweb-greenit).
- [**„{{< lang en >}}Use dependencies sparingly and maintain them{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-dependencies-sparingly-and-maintain-them): die Abhängigkeiten regelmäßig durchsehen, um ungenutzte Bibliotheken zu entfernen, externe Abhängigkeiten auf das unbedingt Nötige begrenzen und bewährte Sicherheitsbibliotheken nicht im Namen der Sparsamkeit durch Eigenentwicklungen ersetzen.
- [**„{{< lang en >}}Use the most efficient solution for your service{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-most-efficient-solution-for-your-service): den für den tatsächlichen Bedarf leistungsfähigsten Ansatz bevorzugen und dabei den Entwicklungsaufwand gegen Leistung und Umweltauswirkungen abwägen – gut beherrschter Eigencode ist nicht immer sparsamer als eine bestehende, bereits optimierte Lösung.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“** und nennt seinen Technologie-Stack genau: „Die Entwicklung von Backend und Frontend stützt sich auf Spring Boot (Java 8) und Angular 17. Es liegt keine Studie vor, die ein Engagement dieser Frameworks für Ökodesign belegt.“

Das Kriterium beurteilt nicht die Sprache, sondern verlangt eine verglichene und dokumentierte Wahl: Das fehlt FACE, ebenso wie bei den Kriterien [2.6](../../specifications/2-6_revue-conception-code/) und [2.7](../../specifications/2-7_maintenance-decommissionnement/) derselben Erklärung. Die genannten Versionen werfen ein weiteres Problem auf. Angular 17 wird seit Mai 2025 nicht mehr gepflegt, und Spring Boot läuft mit Java 8 nur in seinem Zweig 2.x, dessen Open-Source-Wartung 2023 endete. Darauf zielen das Blatt [RWEB 0029](#sources-rweb-greenit) und die Empfehlung des W3C zur neuesten stabilen Version, und die Supportdauer gehört in den Vergleich aus Schritt 2 der [„Umsetzung“](#complement-mise-en-oeuvre).

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) erfüllt dieses Kriterium und begründet die Wahl: Symfony und die Template-Engine Twig erzeugen die Seiten auf dem Server, und die Hotwire-Bibliotheken (Turbo, Stimulus) ergänzen Interaktivität nur dort, wo sie gebraucht wird, „wodurch die Menge an JavaScript, die an die Endgeräte gesendet, dort kompiliert und ausgeführt wird, erheblich sinkt“. Das ist das Gegenteil der Single-Page-Anwendung mit Angular bei FACE. Es fehlt jedoch, was die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt: ein gemessener Vergleich mit den verworfenen Optionen.

Das Beratungsunternehmen [Davidson](https://www.davidson.fr/blog/on-a-reussi-a-mesurer-une-pratique-deco-conception) (auf Französisch) hat einen solchen Vergleich durchgeführt: dieselbe Anwendung, einmal als PHP/MySQL-Monolith und einmal als Rust-Microservices, gemessen über 20 Durchläufe (Energie, Netzübertragung, Speicher). Rust verbraucht deutlich weniger Energie als PHP, aber die Microservices erhöhen den Netzverkehr, da der interne Austausch des Monolithen zu Aufrufen zwischen Diensten wird. Davidson stellt auch die Frage nach der **CO2-Rendite**: Eine Neuentwicklung, die ein Team ein Jahr lang bindet, um einige Watt zu sparen, muss lange laufen, bevor sie ihren eigenen Aufwand ausgleicht.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Systemarchitektur, Leitung CSR/digitale Nachhaltigkeit

- [Kriterium 2.9](../../specifications/2-9_composants-interface/) (Oberflächenkomponenten): die gebrauchsfertigen Komponenten der Oberfläche, deren Stand die Prüfmethode verlangt;
- [Kriterium 2.10](../../specifications/2-10_services-tiers/) (Drittanbieterdienste): die eingebundenen externen Dienste, die die Prüfmethode ebenfalls nennt;
- [Kriterium 3.5](../3-5_dissociation-mises-a-jour/) (Trennung der Updates): die Supportdauer der gewählten Versionen;
- [Kriterium 7.4](../../backend/7-4_mecanisme-consensus/) (Konsensmechanismus): einer der energieintensiven Bausteine, auf die die Prüfmethode zielt.

{{% /tab %}}
{{< /tabs >}}
