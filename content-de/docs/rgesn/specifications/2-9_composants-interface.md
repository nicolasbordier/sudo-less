---
weight: 900
title: "2.9 - Gebrauchsfertige Oberflächenkomponenten"
description: "Kriterium 2.9 des RGESN: warum und wie die Umweltauswirkungen gebrauchsfertiger Oberflächenkomponenten und Designsysteme verglichen werden."
icon: "widgets"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Hat der digitale Dienst die Umweltauswirkungen der verwendeten gebrauchsfertigen Oberflächenkomponenten berücksichtigt?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.9/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.9 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf gebrauchsfertigen Oberflächenkomponenten beruht |
| **Betroffene Rollen** | Design, Entwicklung, IT-Leitung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.9/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Umweltauswirkungen der im digitalen Dienst verwendeten Oberflächenkomponenten (Schaltflächen, Formulare …) und der Designsysteme kennen, die eine zusätzliche Schicht über den Oberflächen des Betriebssystems bilden.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die Umweltauswirkungen der im digitalen Dienst verwendeten gebrauchsfertigen Oberflächenkomponenten vergleichen, um die sparsamsten Lösungen einsetzen zu können. Zum Beispiel ihr Gewicht in Bezug auf die Ressourcennutzung messen und vergleichen (Dateigröße, übertragene Datenmenge).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Prüfen, ob die verwendeten Oberflächenkomponenten so gestaltet sind, dass sie ihre Umweltauswirkungen verringern.

Dazu gegebenenfalls Vergleichsmessungen zwischen ähnlichen Komponenten berücksichtigen oder durchführen und diejenigen mit der besten Umweltleistung wählen. Folgendes kann berücksichtigt werden: Einsatz wirksamer Komprimierungsmethoden, Optimierung der Ressourcen, Minimierung der Datenübertragung, Einsatz schlanker Gestaltungstechniken usw.

Das Kriterium ist erfüllt, wenn die Mehrheit der vom Dienst verwendeten Oberflächenkomponenten als ökologisch leistungsfähig eingeschätzt wird, insbesondere unter Berücksichtigung der genannten Kriterien, sofern sie auf die jeweilige Funktion anwendbar sind. Die getroffenen Entscheidungen und die Minimierung des ökologischen Fußabdrucks der Komponenten sollten auch in der Ökodesign-Erklärung dokumentiert werden.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Design

**1. Den tatsächlich genutzten Anteil jeder Komponente messen.** Das Panel **Abdeckung** (Coverage) der Entwicklerwerkzeuge von Chrome zeigt für jede CSS- und JavaScript-Datei den Anteil, den die Seite nutzt. Messungen vom 12. Dezember 2026 beim Laden von drei öffentlichen Seiten, die mit dem Designsystem des französischen Staates (DSFR) erstellt sind, bei 1366 × 768 px. Die Dateien von code.gouv.fr und service-public.gouv.fr sind die der Version 1.14 des DSFR:

| Seite | Datei | Rohgröße | Beim Laden genutzter Anteil |
|---|---|---|---|
| code.gouv.fr | `dsfr.min.css` | 715 KB | 14,9 % |
| code.gouv.fr | `utility.min.css` (Symbole und Hilfsklassen) | 345 KB | 0,3 % |
| service-public.gouv.fr | `dsfr.min.css` | 715 KB | 15,7 % |
| service-public.gouv.fr | `utility.min.css` (Symbole und Hilfsklassen) | 345 KB | 0,3 % |
| DiaLog | Haupt-Stylesheet | 457 KB | 21,4 % |

Die Messung zählt nur die beim Laden angewendeten Regeln, ohne Hover, geöffnetes Menü oder andere Bildschirmbreite: Sie unterschätzt die tatsächliche Nutzung, aber die Größenordnung ist eindeutig.

**2. Mit den Alternativen vergleichen**, wie es die Prüfmethode verlangt. Größe der vollständigen, von jsDelivr ausgelieferten Dateien, mit gzip übertragen, am selben Tag gemessen:

| Designsystem | CSS | JavaScript |
|---|---|---|
| [Pico CSS](https://picocss.com/) 2.1.1 | 11,7 KB | keines |
| [Bootstrap](https://getbootstrap.com/) 5.3.8 | 30,7 KB | 23,8 KB |
| [Bulma](https://bulma.io/) 1.0.4 | 65,0 KB | keines |
| [DSFR](https://www.systeme-de-design.gouv.fr/) 1.15.4 | 93,7 KB | 29,9 KB |

Diese Systeme leisten nicht dasselbe: Das DSFR, für Websites des französischen Staates vorgeschrieben (siehe die [„Praxisbeispiele“](#plus-loin-retours-dexperience)), bringt Barrierefreiheit und das Erscheinungsbild des Staates mit. Der Vergleich dient dann eher dazu, zu wählen, was importiert wird, als das System zu wechseln.

**3. Nur importieren, was gebraucht wird.** Das DSFR veröffentlicht seine Symbole nach Kategorien: In Version 1.15.4 ist `icons-system.min.css` 42 KB groß (Rohgröße), gegenüber 356 KB für `icons.min.css`, das alle zusammenfasst. Bei Bootstrap lassen sich die Sass-Module einzeln importieren statt des vollständigen Stylesheets. Nach dem Build entfernt ein Werkzeug wie [PurgeCSS](https://purgecss.com/) die Regeln, die keine Seite nutzt. Vor dem Hinzufügen einer Komponente prüfen, was der Browser bereits bietet ([Kriterium 4.5](../../ux-ui/4-5_composants-natifs/)): `<dialog>`, `<details>`, `<input type="date">`.

**4. Eine Obergrenze pro Datei in der Continuous Integration festlegen**, mit einem Werkzeug wie [size-limit](https://github.com/ai/size-limit), das den Build fehlschlagen lässt, wenn eine Datei die festgelegte Größe überschreitet, zusätzlich zum Budget pro Bildschirm des [Kriteriums 6.1](../../frontend/6-1_poids-requetes-ecran/).

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die verwendeten Komponenten, ihr gemessenes Gewicht, die verglichenen Alternativen und was entfernt oder verschlankt wurde.

{{% /tab %}}

{{% tab tabName="Messwerkzeuge" id="Outils de mesure" %}}

Betroffene Rollen: Entwicklung, Design

Um das Gewicht von Oberflächenkomponenten vor der Einbindung objektiv zu vergleichen, statt es erst im Produktivbetrieb zu entdecken:

- [Bundlephobia](https://bundlephobia.com/) zeigt für jedes npm-Paket die minifizierte und mit gzip komprimierte Größe, die geschätzte Downloadzeit, die Unterabhängigkeiten und die Eignung für Tree Shaking – nützlich, um vor der Wahl zwei Komponentenbibliotheken zu vergleichen (z. B. eine umfangreiche Date-Picker-Bibliothek mit einer leichteren Alternative).
- [Import Cost](https://marketplace.visualstudio.com/items?itemName=wix.vscode-import-cost) (VS-Code-Erweiterung nach demselben Prinzip wie Bundlephobia) zeigt direkt im Editor, Zeile für Zeile, das tatsächliche Gewicht jedes Imports – unter Berücksichtigung des Tree Shakings, also der tatsächlich importierten Komponente statt der ganzen Bibliothek.

Diese beiden Werkzeuge messen nur npm-Pakete. Für Python zeigt [python-package-size](https://pypi.org/project/python-package-size/) die Größe eines Pakets samt Abhängigkeiten auf der Festplatte (letzte Version vom November 2023); für Java und Android findet das [Dependency Analysis Gradle Plugin](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) ungenutzte oder falsch deklarierte Abhängigkeiten. Diese Werkzeuge beantworten die Frage aus dem Tab [„INR - GR491“](#sources-inr-gr491): Ein vollständiges Designsystem, das für eine einzige Komponente importiert wird, deutet auf eine nicht optimierte Abhängigkeit hin.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Design

Kriterium 2.9 entspricht der [Empfehlung Nr. 3 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Umgebungen und Werkzeuge verwenden, mit denen sich die Auswirkungen begrenzen lassen“, mit Fragen, die sich direkt auf Designsysteme und Komponentenbibliotheken übertragen lassen: „Lassen sich aus den verwendeten Bibliotheken nur die tatsächlich nützlichen Komponenten übernehmen?“, „Werden ungenutzte Abhängigkeiten erkannt und entfernt?“, „Ließe sich die gewünschte Funktion nicht mit den nativen Fähigkeiten des Browsers umsetzen?“.

Die letzte Frage ist die des [Kriteriums 4.5](../../ux-ui/4-5_composants-natifs/) (native Komponenten).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Design, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) enthalten eine eigene Empfehlung zu Designsystemen, [**„{{< lang en >}}Use a design system for interface consistency{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-a-design-system-for-interface-consistency): bei großen Projekten oder mehreren Mitwirkenden ein Designsystem einsetzen, auf wiederverwendbare Komponenten auf Basis der Webstandards setzen, auf jeder Seite oder für jede Funktion nur die tatsächlich nötigen Komponenten laden und das System mit klarer Steuerung pflegen (Zuständigkeit, Versionierung, aktuelle Dokumentation).

Eine zweite Empfehlung, [**„{{< lang en >}}Use optimized web typography{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-optimized-web-typography), ergänzt das Kriterium in einem genauen und bei Designsystemen oft vergessenen Punkt: Zahl und Komplexität der geladenen Schriften begrenzen und die Achsen variabler Schriften auf den tatsächlichen Bedarf des Projekts beschränken, um die Datei zu verkleinern.

{{% /tab %}}

{{% tab tabName="RWP (GreenIT)" %}}

Betroffene Rollen: Design, Entwicklung

Bei WordPress ist die schwerste gebrauchsfertige Komponente oft der **Page Builder**. Das [RWP](https://rwp.greenit.fr/) (auf Französisch), die WordPress-Variante des RWEB-Referenzrahmens vom Collectif GreenIT, widmet ihm zwei Blätter (auf Französisch):

- [**RWP 3.12 – „Den Page Builder Gutenberg verwenden“**](https://rwp.greenit.fr/fr/fiches/RWP_3.12-utiliser-le-constructeur-de-pages-gutenberg): Ein zusätzlicher Page Builder wie Elementor oder Divi wird „das Gewicht der Seiten durch überladenes CSS ganz erheblich erhöhen“. Der native Editor Gutenberg bietet bereits die gängigen Blöcke (Überschriften, Bilder, Spalten, Schaltflächen);
- [**RWP 3.08 – „Das Theme auswählen“**](https://rwp.greenit.fr/fr/fiches/RWP_3.08-choisir-son-theme): ein mit Gutenberg kompatibles Theme, das „nicht mehr bietet, als Sie brauchen“, ohne überflüssigen Page Builder oder Erweiterungen.

Um die Prüfmethode anzuwenden, eine typische Seite einmal mit dem Page Builder und einmal mit Gutenberg messen: Das ist der Vergleich, den das Kriterium verlangt.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“**: „Der digitale Dienst verwendet gebrauchsfertige Komponenten auf Basis von Bootstrap 4. Zur Minimierung der Umweltauswirkungen dieser Technologie wurden keine Informationen gefunden.“

Das weit verbreitete Bootstrap wird hier als Standard verwendet, ohne Vergleich mit leichteren Alternativen oder den nativen Komponenten des Browsers. Das Kriterium verlangt nicht, Bootstrap aufzugeben, sondern zu zeigen, dass diese Wahl geprüft wurde.

Umgekehrt zeigt das [DSFR (Designsystem des französischen Staates)](https://www.systeme-de-design.gouv.fr/) (auf Französisch), seit Juli 2023 für Websites des Staates vorgeschrieben, den Ansatz auf der Seite des Anbieters eines Designsystems statt auf der des nutzenden Dienstes. In einem [Interview mit der Mission Numérique écoresponsable](https://ecoresponsable.numerique.gouv.fr/actualites/parolesdexperts-episode7-DSFR/) (auf Französisch) erklärt Maxime Beaugrand (verantwortlich für das DSFR): „Wir werden mit dem für das RGESN zuständigen Team zusammenarbeiten, um es Komponente für Komponente und Kriterium für Kriterium auf das Designsystem anzuwenden.“ Genannt wird ein für eine künftige Version 2 geplantes Vorhaben (Interview vom 7. Januar 2025, die aktuelle Version ist 1.15): die Einführung einer **variablen Schrift**, damit die Nutzenden des DSFR nicht mehr 3 oder 4 verschiedene Schriftdateien laden müssen, sondern nur noch eine einzige Datei für alle Schriftstärken und -größen – eine Optimierung, die auch das W3C empfiehlt (Tab [„{{< lang en >}}W3C - Web Sustainability Guidelines{{< /lang >}}“](#sources-w3c-web-sustainability-guidelines)).

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (Website der ADEME, Audit durch Conserto, auf Französisch) hat ein eigenes Theme entwickelt, mit „quelloffenen und gut optimierten“ Komponenten, doch das Audit stellt fest, dass eine Drittkomponente, der Rechner impactco2.fr, eine Seite deutlich schwerer macht (siehe die [„Praxisbeispiele“](../2-10_services-tiers/#plus-loin-retours-dexperience) des Kriteriums 2.10).

Folge 12 der Talkshow [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (auf Französisch) erzählt von einer hinterfragten Komponente: Der Fachbereich wünschte auf der Startseite einer öffentlichen Website eine gebrauchsfertige interaktive Frankreichkarte von **3 MB**, die alle Besuchenden der meistbesuchten Seite laden mussten. Das Team hat die Karte behalten, da der Bedarf bestand, lädt sie aber nur noch auf Wunsch: Nur wer sie nutzt, lädt die 3 MB herunter.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Design, Entwicklung

- [Kriterium 4.5](../../ux-ui/4-5_composants-natifs/) (native Komponenten): vor einer gebrauchsfertigen Komponente prüfen, was der Browser bereits bietet;
- [Kriterium 3.1](../../architecture/3-1_architecture-composants/) (Komponenten mit Ökodesign): dieselbe Bewertung für die Architekturbausteine;
- [Kriterium 6.5](../../frontend/6-5_chargement-ressources/) (nur nützliche Ressourcen laden): nur die Komponenten der Bibliothek laden, die gebraucht werden;
- [Kriterium 4.8](../../ux-ui/4-8_polices-caracteres/) (Schriftarten): die Schriften, die ein Designsystem mitbringt.

{{% /tab %}}
{{< /tabs >}}
