---
weight: 300
title: "4.3 - Optimierung der Nutzungswege"
description: "Kriterium 4.3 des RGESN: warum und wie der Nutzungsweg jeder Hauptfunktion optimiert wird, gestützt auf datenschutzfreundliche Nutzungsstatistiken."
icon: "route"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Optimiert der digitale Dienst den Nutzungsweg für jede Hauptfunktion?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.3 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst nicht auf einem Navigationspfad beruht |
| **Betroffene Rollen** | Entwicklung, UX/UI-Design, Qualitätsmanagement |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.3/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Zeit, die Nutzende im digitalen Dienst verbringen, minimieren und die Umweltauswirkungen der Hauptfunktionen des Dienstes beherrschen, bei zugleich besserer User Experience.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

In der Konzeptionsphase nicht wesentliche Funktionen streichen und den oder die Nutzungswege für jede wichtige funktionelle Einheit des digitalen Dienstes optimieren. Danach die Besuchs- und Nutzungsstatistiken zusammen mit UX-Beobachtungsmethoden (User Experience) auswerten, um diese Optimierung zu verbessern. Dabei ist darauf zu achten, dass jede Funktion nützlich ist und genutzt wird. Eine wichtige funktionelle Einheit des Dienstes kann zum Beispiel sein: „ein Ticket buchen“, „einen Begriff suchen“, „eine Adresse finden“, „den Support kontaktieren“, „chatten“ usw.

Zunächst geht es um eine qualitative Analyse, die durch eine quantitative ergänzt werden kann:

- Die wichtigsten funktionellen Einheiten des Dienstes (im Sinne der Ökobilanz) klar festlegen.
- Alle verfügbaren UX-Ressourcen und -Werkzeuge nutzen, um die Nutzungsweisen möglichst gut zu verstehen, insbesondere die Nutzungswege jeder wichtigen funktionellen Einheit.
- Ein nicht aufdringliches und datenschutzfreundliches Analysesystem einrichten, um die typischen Wege im digitalen Dienst zu erkennen. Diese Statistiken von Zeit zu Zeit auswerten, um die User Experience und die Umweltauswirkungen dieser „kritischen Pfade“ zu verbessern.
- Auch die technischen Kennzahlen der ermittelten Wege messen: Zahl der Anfragen, Gewicht der heruntergeladenen Ressourcen.

Auf Grundlage dieser Analyse einen optimierten Nutzungsweg und tatsächlich genutzte Funktionen gestalten und pflegen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Prüfen, ob UX-Werkzeuge für Konzeption, Optimierung und laufende Kontrolle eingesetzt werden: Card Sorting, Umfragen, Interviews, Nutzerbefragungen, Nutzertests usw.

Kontrollieren, ob Markierungen eingerichtet sind, die Informationen für Nutzungsstatistiken sammeln und die Nutzungswege verfolgen: zum Beispiel mit Werkzeugen zur Reichweitenanalyse, die Auskunft über besuchte Seiten, Verweildauer auf jeder Seite, ausgeführte Aktionen usw. geben.

Wichtig ist, technische Kennzahlen für die ermittelten Wege festzulegen und zu prüfen, ob Nutzungsweg und Funktionen im Hinblick auf Bedarf und Nutzung optimiert sind.

Das Kriterium ist erfüllt, wenn (kumulative Bedingungen):

- die Nutzungswege nach den eingesetzten UX-Werkzeugen und Nutzungsstatistiken optimiert und auf die wesentlichen Funktionen ausgerichtet sind;
- technische Kennzahlen für die ermittelten Wege eingerichtet wurden oder gerade eingerichtet werden, um den Nutzungsweg anhand der gesammelten Rückmeldungen dauerhaft zu optimieren.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

**1. Die wichtigsten funktionellen Einheiten und ihren Endpunkt festlegen**: „ein Ticket buchen“ endet mit der Buchungsbestätigung, „den Support kontaktieren“ mit dem Absenden der Nachricht. Dieser Endpunkt dient als Ziel im Werkzeug zur Reichweitenanalyse und als Ende des Weges bei den technischen Messungen.

**2. Jeden Weg durchgehend messen**, ab seinem üblichen Einstieg (Startseite, Suchmaschinenergebnis). Im Tab **Netzwerk** der Entwicklerwerkzeuge **Protokoll beibehalten** ankreuzen, um die Anfragen aller Seiten zu summieren, und **Cache deaktivieren**, um einen Erstbesuch zu simulieren; dann die Zahl der Seiten, der Aktionen (Klicks, Eingaben), der Anfragen und die übertragene Datenmenge notieren. Ein Beispiel für einen fiktiven Dienst:

| Weg „einen Termin vereinbaren“ | Seiten | Aktionen | Anfragen | Übertragene Datenmenge |
|---|---:|---:|---:|---:|
| Vorher | 7 | 14 | 182 | 4,1 MB |
| Nachher | 4 | 8 | 96 | 1,9 MB |

**3. Die tatsächlichen Wege beobachten.** Den Endpunkt im Werkzeug zur Reichweitenanalyse als Ziel angeben ([„Datenschutzfreundliche Analysewerkzeuge“](#complement-outils-danalyse-respectueux-de-la-vie-privee)): Die Conversion-Rate und die Zahl der Seitenaufrufe vor dem Ziel zeigen, wo Nutzende sich verlieren. Der Bericht **Übergänge** (Transitions) von Matomo zeigt für eine Seite, woher die Besuchenden kommen und wohin sie danach gehen. Nutzertests ergänzen das: Laut der [Nielsen Norman Group](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/) genügen fünf Teilnehmende, um die meisten Probleme eines Weges aufzudecken.

**4. Verkürzen**: ungenutzte Schritte und Funktionen entfernen, Bildschirme zusammenfassen, bereits Bekanntes vorausfüllen, von der Startseite direkt zu den häufigen Aufgaben führen. Dann die Messung aus Schritt 2 wiederholen.

**5. Ein Budget pro Weg** in der Continuous Integration **festlegen**, damit er nicht wieder länger wird (siehe [„Verlängerte Nutzungswege technisch erkennen“](#complement-detection-technique-dun-allongement-de-parcours)).

**6. In der Erklärung dokumentieren**: die funktionellen Einheiten, die eingesetzten UX-Werkzeuge, die technischen Kennzahlen jedes Weges vor und nach der Optimierung und die Häufigkeit ihrer Überprüfung.

{{% /tab %}}

{{% tab tabName="Datenschutzfreundliche Analysewerkzeuge" id="Outils d'analyse respectueux de la vie privée" %}}

Betroffene Rollen: Entwicklung, Qualitätsmanagement

Für das „nicht aufdringliche und datenschutzfreundliche Analysesystem“, das die [„Umsetzung“](#rgesn-mise-en-oeuvre) des Kriteriums ausdrücklich verlangt, werden häufig zwei Alternativen zu Google Analytics genannt:

- [**Matomo**](https://matomo.org/): eine selbst hostbare Open-Source-Lösung mit voller Kontrolle über die erhobenen Daten. Sie lässt sich so konfigurieren, dass sie die [Bedingungen der CNIL für die Ausnahme von der Einwilligungspflicht](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience) (auf Französisch) einhält: Zweck auf die Reichweitenmessung beschränkt, anonyme Statistiken, keine Verknüpfung mit anderen Verarbeitungen und keine Verfolgung über mehrere Websites. Die Ausnahme hängt von dieser Konfiguration ab, nicht vom Werkzeug selbst.
- [**Plausible Analytics**](https://plausible.io/): setzt keine Cookies und erzeugt keine dauerhafte Kennung. Besuchende werden einen Tag lang anhand eines Hashs aus IP-Adresse, User-Agent, Domain der Website und einem Salt wiedererkannt, der alle 24 Stunden erneuert und gelöscht wird; IP-Adresse und User-Agent selbst werden nie gespeichert. Die Daten werden in der Europäischen Union gehostet und verarbeitet.

Beide Werkzeuge liefern die vom Kriterium verlangten Statistiken zu Nutzungswegen (besuchte Seiten, Verweildauer, ausgeführte Aktionen) ohne Drittanbieter-Cookies und ohne dauerhaften Fingerabdruck.

{{% /tab %}}

{{% tab tabName="Verlängerte Nutzungswege technisch erkennen" id="Détection technique d'un allongement de parcours" %}}

Betroffene Rollen: Entwicklung, Qualitätsmanagement

Zusätzlich zu den [Werkzeugen zur Reichweitenanalyse](#complement-outils-danalyse-respectueux-de-la-vie-privee) verlangt das Kriterium auch, „technische Kennzahlen für die ermittelten Wege“ zu messen und über die Zeit zu verfolgen. Drei Werkzeuge erfüllen genau diesen Teil, in verschiedenen Phasen des Lebenszyklus:

- [**Lighthouse CI**](https://github.com/GoogleChrome/lighthouse-ci) (Google, Open Source) wird in die Pipeline der Continuous Integration eingebunden und lässt den Build fehlschlagen, wenn LCP, TBT oder das Gewicht der Ressourcen ein festgelegtes Budget überschreiten. Es misst einzelne Seiten: Für einen Weg über mehrere Seiten reihen die [„{{< lang en >}}User Flows{{< /lang >}}“](https://github.com/GoogleChrome/lighthouse/blob/main/docs/user-flows.md) von Lighthouse die Schritte eines geskripteten Weges aneinander, in einem Node-Skript, das die Pipeline ausführen kann. So wird eine Verlängerung **vor** dem Release erkannt.
- [**WebPageTest**](https://www.webpagetest.org/) spielt einen geskripteten Weg von mehreren Standorten aus nach. Wiederkehrende Tests und Warnmeldungen gehören zu den kostenpflichtigen Angeboten des Herstellers Catchpoint.
- [**PostHog**](https://posthog.com/) (Open Source, selbst hostbar) analysiert die tatsächlichen Wege der Nutzenden („Paths“). Seine Sitzungsaufzeichnung erfasst dagegen das Verhalten aller Besuchenden und braucht deren Einwilligung: Sie erfüllt die Anforderung eines „nicht aufdringlichen und datenschutzfreundlichen“ Systems nicht.

Die ersten beiden testen einen Weg vor dem Release, das dritte beobachtet die tatsächlichen Wege.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Kriterium 4.3 entspricht der [Empfehlung Nr. 7 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=7) des [GR491](https://gr491.isit-europe.org/en/) (INR), „‚{{< lang en >}}Barebone Iteration{{< /lang >}}‘: Ihre Lösung bis zum für Ihre Nutzenden ‚akzeptablen‘ Minimalismus iterieren“, von deren Fragen vier direkt auf den Nutzungsweg anwendbar sind:

- „Wurde vorab ein Prototyp der Lösung erstellt, einschließlich Nutzungsweg und Interaktionen?“
- „Wurden Verhalten und Rückmeldungen der Nutzenden untersucht, um ihren Bedarf besser zu decken?“
- „Ist der Zugangsweg zum Dienst der schnellste und einfachste, der möglich ist?“
- „Wurde ein Prozess der kontinuierlichen Verbesserung eingerichtet?“

Darin findet sich das iterative Vorgehen (Prototypen, Beobachtung der Nutzung, kontinuierliche Verbesserung) aus der [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN wieder.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) deckt dieses Kriterium mit dem Blatt [**RWEB 0005 – „Den Nutzungsweg optimieren“**](https://rweb.greenit.fr/en/fiches/RWEB_0005-optimizing-the-user-journey) ab, das sowohl bei den Umweltauswirkungen als auch bei der Priorität mit **5/5** bewertet ist. Laut dem Blatt ist die Zeit, die Nutzende an ihrem Endgerät verbringen, der zweitgrößte Posten der Umweltauswirkungen eines Webdienstes.

Seine Methode: die häufigsten Wege auswählen, die Zahl der Schritte verringern, Überflüssiges entfernen, Reibungspunkte ermitteln und klare Fehlermeldungen ausgeben. Validierungsprinzip: Die Zahl der ermittelten Reibungspunkte muss auf null sinken.

Es nennt vier Beispiele: wiederholte Bestellungen aus dem Verlauf heraus erleichtern, einen Kauf ohne verpflichtendes Kundenkonto ermöglichen, eine direkte Eingabe statt eines Dateiimports zulassen und die meistgenutzten Filter und Felder hervorheben.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt **Kriterium 4.3 ausdrücklich** in seinem Abschnitt [**4. Den Nutzungsweg vereinfachen und die Erfahrung flüssiger machen**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/4-simplify-the-customer-experience): „Den Nutzungsweg für jede Hauptfunktion zu optimieren, erfüllt Kriterium 4.3“ des RGESN.

Der Leitfaden fasst das Vorgehen in vier Fragen zusammen:

- Was ist die funktionelle Einheit?
- Wie viele Schritte sind nötig?
- Ist der Weg barrierefrei?
- Wie lässt sich die Conversion-Rate steigern und zugleich der Weg verkürzen?

Der Leitfaden nennt ein Beispiel: Auf der Website der britischen Regierung ([GOV.UK](https://www.gov.uk/)) lässt sich eine Steuerinformation auf nur **4 Seiten** finden, die im [EcoIndex](https://www.ecoindex.fr/) (auf Französisch) jeweils mit A oder B bewertet sind.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

In einem [Interview mit den Designers Éthiques](https://livre-ethique-numerique.designersethiques.org/content/interviews/interview-gauthier_roussilhe.html) (auf Französisch) erzählte [Gauthier Roussilhe](https://gauthierroussilhe.com/en) 2019: „Wenn ich an Workshops mit UX-Designern teilnehme, bitte ich sie gern, eine Website für 3 Wattstunden bei 1000 Besuchen zu gestalten. Sie können das nicht.“ Einen Nutzungsweg durch ein Energiebudget zu begrenzen, setzt bezifferte Anhaltspunkte voraus, die in der Designausbildung nicht vorkommen. Das ist der Gedanke von Kriterium 4.3, das verlangt, neben den UX-Kennzahlen auch „technische Kennzahlen“ (Anfragen, Gewicht) zu verfolgen.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken dieses Kriterium mit zwei sich ergänzenden Empfehlungen ab:

- [**„{{< lang en >}}Design efficient and streamlined user journeys{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#design-efficient-and-streamlined-user-journeys): „{{< lang en >}}Design user journeys that are clear and efficient. Use established design patterns that people already understand.{{< /lang >}}“ Dasselbe Blatt empfiehlt bei komplexen Diensten eine für Menschen lesbare Sitemap und eine klare Navigation, mit der sich gesuchte Inhalte schnell finden lassen.
- [**„{{< lang en >}}Audit and test for bugs or issues requiring resolution{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#audit-and-test-for-bugs-or-issues-requiring-resolution), Erfolgskriterium „{{< lang en >}}Performance testing{{< /lang >}}“: „{{< lang en >}}Identify and resolve bottlenecks or issues in the underlying code or infrastructure which could impact sustainability and performance to encourage a smooth, frictionless user journey. Account for both simulated and real-world metrics. Monitor performance across every release cycle using appropriate tooling or through research and auditing.{{< /lang >}}“ Diese Verfolgung bei jeder Veröffentlichung entspricht der dauerhaften Verfolgung, die die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“**: „Bislang wurde keine UX-Analyse des Produkts im Produktivbetrieb festgestellt.“ Das Kriterium lässt sich nicht durch eine Inspektion des Dienstes prüfen: Es verlangt ein dauerhaft verfolgtes Vorgehen (UX-Studien, Statistiken, technische Kennzahlen), und genau das fehlt.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt es als **„Erfüllt“**. Der Hauptweg, eine Verkehrsanordnung zu erstellen und zu veröffentlichen, beruht auf schrittweiser Anzeige: So sind die Felder für Ausnahmen „nur sichtbar, wenn man auf ‚Eine Ausnahme festlegen‘ klickt“. Die technischen Kennzahlen werden mit GreenIT-Analysis gemessen. Matomo wurde dagegen gerade erst installiert: Die dauerhafte statistische Verfolgung, die die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt, hat noch nicht begonnen.

Auch das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als erfüllt: Ticketverkauf und Öffnungszeiten sind „oben auf jeder Seite hervorgehoben“, und die Optimierung der Wege wird „durch Messungen überprüft“. Diese Messungen sind nicht veröffentlicht, sodass Dritte sie nicht nachprüfen können.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als erfüllt, mit „wenigen Hauptfunktionen“, deren „Funktionsweise klar angegeben ist“ (Bewertung vom 28. Mai 2024), ohne Messung oder Statistik.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

- [Kriterium 1.2](../../strategie/1-2_cibles-utilisatrices/) (Zielgruppen): Die wesentlichen Wege ergeben sich aus dem Bedarf der Zielgruppen;
- [Kriterium 4.2](../4-2_defilement-infini/) (Endlos-Scrollen): eine Seitennummerierung oder eine Schaltfläche „Mehr anzeigen“ statt einer endlosen Liste;
- [Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/) (Gewicht und Anfragen pro Bildschirm): Jeder Bildschirm des Weges hat sein Budget;
- [Kriterium 4.14](../4-14_dark-patterns/) (manipulative Verfahren): Ein absichtlich verlängerter Weg ist eines davon.

{{% /tab %}}
{{< /tabs >}}
