---
weight: 800
title: "2.8 - Anbieter und Umweltauswirkungen"
description: "Kriterium 2.8 des RGESN: warum und wie Anbieter verpflichtet werden, ihre Umweltauswirkungen zu verringern."
icon: "handshake"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## Verpflichtet der digitale Dienst seine Anbieter dazu, ihre Umweltauswirkungen nachweislich zu verringern?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.8 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf externe Anbieter zurückgreift |
| **Betroffene Rollen** | Leitung Partnerschaften, Leitung CSR/digitale Nachhaltigkeit, Projektleitung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.8/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ein Projekt wird selten vollständig innerhalb der Organisation umgesetzt. Im Laufe des Projekts werden zahlreiche externe Ressourcen eingesetzt, die mit dem Ansatz im Einklang stehen müssen. Das Ökodesign eines digitalen Dienstes sollte sich auf die Umweltverantwortung der gesamten Wertschöpfungskette stützen, einschließlich der externen Anbieter. Es ist unbedingt darauf zu achten, dass die Anbieter ihre Umweltauswirkungen verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die notwendigen Ressourcen ermitteln und ihnen Umweltanforderungen zuordnen. Der Ansatz bezieht sich auf die Konzeption des digitalen Dienstes (nicht auf den Anbieter selbst).

Folgende Dokumente heranziehen:

- {{< lang fr >}}Guide pratique pour des achats numériques responsables{{< /lang >}} (Praxisleitfaden für verantwortungsvolle digitale Beschaffung, PDF – 2 MB);
- ISO 20400, Nachhaltiges Beschaffungswesen – Leitfaden, internationale Norm, im April 2017 von der ISO veröffentlicht, mit Empfehlungen, um Ziele gesellschaftlicher Verantwortung entlang der gesamten Lieferkette zu erreichen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn die Umwelteigenschaften der Anbieter für die Konzeption des digitalen Dienstes in der Einkaufs- oder Partnerschaftspolitik des Dienstes im Hinblick auf die damit verbundenen Umweltauswirkungen berücksichtigt und in der Ökodesign-Erklärung dokumentiert sind.

Insbesondere können die Empfehlungen des Praxisleitfadens für verantwortungsvolle digitale Beschaffung und/oder der Norm ISO 20400 herangezogen werden.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Leitung Partnerschaften, Projektleitung

**1. Die Anbieter auflisten, die an der Konzeption des Dienstes beteiligt sind**, da das Kriterium die Konzeption betrifft und nicht den Anbieter insgesamt: Dienstleister für Entwicklung und Design, externe Wartung, Hosting-Anbieter ([Kriterium 8.1](../../hebergement/8-1_demarche-hebergeur/)), eingebundene Drittanbieterdienste ([Kriterium 2.10](../2-10_services-tiers/)), Hardwarelieferanten.

**2. Die Anforderungen in überprüfbare Klauseln übersetzen**, die sich auf die Kriterien des RGESN beziehen statt auf allgemeine Verpflichtungen. Zum Beispiel:

| Anbieter | Anforderung | Erwarteter Nachweis | Kontrolle |
|---|---|---|---|
| Entwicklung | das RGESN auf die Lieferergebnisse anwenden | aktuelle Selbstbewertung bei jeder Hauptversion | Abnahme |
| Entwicklung | Budget für Gewicht und Anfragen pro Bildschirm ([Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/)) | blockierende Prüfung in der Continuous Integration | jede Lieferung |
| Externe Wartung | Kompatibilität mit alten Endgeräten und Browsern ([Kriterien 2.2](../2-2_anciens-terminaux/) und [2.4](../2-4_anciennes-versions-os/)) | Testbericht | jährliches Review |
| Hosting-Anbieter | veröffentlichte Kennzahlen: PUE, WUE, Herkunft des Stroms ([Kriterien 8.3](../../hebergement/8-3_pue/) bis [8.5](../../hebergement/8-5_electricite-renouvelable/)) | Jahreswerte pro Standort | Vertragsverlängerung |
| Hardware | Umweltzeichen ([„Werkzeuge zur Anbieterbewertung“](#complement-outils-devaluation-fournisseurs)) | Zertifikat | Wareneingang |

**3. Bei einem öffentlichen Auftrag daraus ein Zuschlagskriterium machen**, das in Frankreich inzwischen vorgeschrieben ist (siehe [„Praxisleitfaden / ISO 20400“](#sources-guide-pratique-iso-20400)). Bewertet wird die Methode, die der Bieter für diese Leistung vorschlägt: wie er das RGESN anwendet und mit welchen Messwerkzeugen.

**4. Die Ausführung verfolgen**: Der erwartete Nachweis gehört ebenso zu den Lieferergebnissen wie der Code, und eine nicht eingehaltene Anforderung wird wie ein Abnahmemangel behandelt.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die betroffenen Anbieter, die Anforderungen an jeden und deren Stand, wie es die Prüfmethode verlangt.

{{% /tab %}}

{{% tab tabName="Werkzeuge zur Anbieterbewertung" id="Outils d'évaluation fournisseurs" %}}

Betroffene Rollen: Leitung Partnerschaften, Leitung CSR/digitale Nachhaltigkeit

Um den Umweltansatz eines Anbieters zu objektivieren, statt sich auf eine Absichtserklärung zu verlassen:

- [EcoVadis](https://ecovadis.com/) ist die meistgenutzte Plattform für CSR-Bewertungen in der Lieferkette (mehr als 130 000 bewertete Unternehmen in 180 Ländern): Eine Bewertung nach 21 Kriterien in 4 Themen (Umwelt, Soziales, Ethik, nachhaltige Beschaffung), mit Medaillen, ermöglicht es, mehrere Bieter in einer Ausschreibung objektiv zu vergleichen. Bei einem öffentlichen Auftrag kann diese Bewertung in Frankreich nicht allein als Zuschlagskriterium dienen (siehe den Tab [„Praxisleitfaden / ISO 20400“](#sources-guide-pratique-iso-20400)).
- Speziell für Hardware bewerten die Umweltzeichen [TCO Certified](https://tcocertified.com/) und [EPEAT](https://www.epeat.net/) den gesamten Lebenszyklus der Geräte (Energieeffizienz, gefährliche Stoffe, Langlebigkeit) und liefern ein von Dritten überprüfbares Auswahlkriterium statt einer bloßen Anbietererklärung.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Praxisleitfaden / ISO 20400" id="Guide pratique / ISO 20400" %}}

Betroffene Rollen: Leitung Partnerschaften, Projektleitung

Der Text des Kriteriums verweist ausdrücklich auf zwei Ressourcen:

- den [Praxisleitfaden für verantwortungsvolle digitale Beschaffung](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/) (zentrale Einkaufsdirektion des französischen Staates, INR, Umweltministerium, DINUM, auf Französisch) mit Praxisblättern nach Beschaffungssegment – Büroausstattung, Drucklösungen, Netze und Telekommunikation, Infrastruktur und Cloud, geistige Dienstleistungen, Software –, die sich direkt in Klauseln einer Ausschreibung übertragen lassen;
- die Norm [ISO 20400 „Nachhaltiges Beschaffungswesen – Leitfaden“](https://www.iso.org/standard/63026.html) (2017), eine nicht zertifizierbare Referenznorm, die eine Einkaufspolitik strukturiert, die ökologische, soziale und wirtschaftliche Aspekte entlang der gesamten Lieferkette einbezieht.

**Für öffentliche Auftraggeber in Frankreich ist das nicht mehr freiwillig.** Artikel 35 des Gesetzes „{{< lang fr >}}Climat et résilience{{< /lang >}}“ gilt seit dem 21. August 2026 (Dekret Nr. 2022-767 vom 2. Mai 2022). Er schreibt mindestens ein Zuschlagskriterium vor, das die Umwelteigenschaften des Angebots berücksichtigt (Artikel L2152-7 des französischen Vergabegesetzbuchs). Ausgenommen sind nur Verteidigungs- und Sicherheitsaufträge. Das [Merkblatt der Rechtsabteilung des Wirtschafts- und Finanzministeriums](https://www.economie.gouv.fr/files/files/directions_services/daj/media-document/Fiches_oui_non_article_35_loi_climat_resilience.pdf) (auf Französisch) verlangt, „die Anforderungen auf die Leistungen oder deren Ausführungsbedingungen zu beziehen und nicht auf die allgemeine Unternehmenspolitik“. Das Verwaltungsgericht Caen hat das bei einem Umweltkriterium bekräftigt (3. August 2026, Nr. 2602552). Die Fragen des nachstehenden P2i-Blatts eignen sich dafür.

Für einen digitalen Dienst ist das Blatt [„Geistige Dienstleistungen (P2i)“](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/fiches-pratiques/prestations-intellectuelles/) (auf Französisch) am direktesten umsetzbar: Es umfasst Leistungen für Entwicklung und Anwendungswartung (TMA) – genau die Art von Dienstleister, um die es im [Praxisbeispiel FACE](#plus-loin-retours-dexperience) geht. Es schlägt ein Vorgehen in vier Schritten vor (geltende Vorschriften, vorherige Markterkundung bei den Unternehmen, Musterklauseln zum Anpassen, Musterfragebogen) und liefert Musterfragen, die sich direkt in einer Ausschreibung wiederverwenden lassen, zum Beispiel: „Sind die mit der Leistung betrauten Beschäftigten in guten Praktiken für die verantwortungsvolle Konzeption digitaler Dienste geschult?“ oder „Wenden Sie gute Praktiken an, die eine verantwortungsvolle Konzeption der zu beschaffenden digitalen Dienste gewährleisten?“.

Für das Segment „Büroausstattung“ schlägt der Leitfaden einen direkteren Hebel vor als einen Fragebogen: ein **anerkanntes Umweltzeichen** im Lastenheft verlangen, das leichter zu prüfen ist als eine Absichtserklärung. Zu den Zeichen im Tab [„Werkzeuge zur Anbieterbewertung“](#complement-outils-devaluation-fournisseurs) kommt der [Blaue Engel](https://www.blauer-engel.de/de) hinzu, das deutsche Umweltzeichen, das auch IT- und Bürogeräte umfasst.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Projektleitung, Leitung Partnerschaften

Kriterium 2.8 entspricht der [Empfehlung Nr. 5 des Themenbereichs Spezifikationen](https://gr491.isit-europe.org/en/?famille=specifications&num_reco=5) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Die Verfolgung des Projektlebenszyklus und der Leistungs- und Nutzenindikatoren verantwortungsvoller Digitalisierung vorbereiten“, die die Frage fast wortgleich stellt: „Werden im Beschaffungsprozess (Ausschreibung) von externen Dienstleistern Verpflichtungen zu verantwortungsvoller Digitalisierung verlangt?“ – ein Kriterium, das das GR491 als „Unverzichtbar“ einstuft.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Leitung Partnerschaften, Leitung CSR/digitale Nachhaltigkeit, Projektleitung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) enthalten dazu eine eigene Empfehlung, [**„{{< lang en >}}Work with suppliers to improve sustainability{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#work-with-suppliers-to-improve-sustainability): Nachhaltigkeitsprinzipien bei Auswahl und Steuerung der Anbieter anwenden, mit klaren Regeln für die Prüfung und Bewertung möglicher Partner, und diese Partnerschaften sowie ihre gemeinsame Wirkung veröffentlichen.

Eine weitere Empfehlung, [**„{{< lang en >}}Use sustainable hosting{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), ergänzt das Kriterium auf der Hardwareseite. Ihr Erfolgskriterium „{{< lang en >}}Equipment longevity{{< /lang >}}“ legt fest: „{{< lang en >}}New hardware should be sourced from suppliers that commit to device longevity, patching, and repair options.{{< /lang >}}“ Ein Hardwarelieferant ist nur dann eine gute Wahl, wenn er sich zur Lebensdauer und Reparierbarkeit seiner Produkte verpflichtet.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“** und nennt den betroffenen Dienstleister genau: „Mit dem Dienstleister CGI, der die Anwendungswartung (TMA) des Produkts FACE übernimmt, wurde bislang keine Regelung im Sinne des Praxisleitfadens für verantwortungsvolle digitale Beschaffung festgestellt.“

Hier hat der Dienst einen klar benannten Dienstleister für die Anwendungswartung, was das Kriterium direkt umsetzbar macht (eine Umweltklausel bei der nächsten Vertragsverlängerung ergänzen), anders als bei Diensten mit weit verstreuten oder schlecht erfassten Anbietern.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) weist auf eine andere, organisatorische Grenze hin und führt das Kriterium als „In Prüfung“: „Dieser Prozess müsste auf der Ebene von Nantes Métropole festgelegt und auf alle Projekte übertragen werden“ – eine Feststellung, die sich mit [Kriterium 2.10](../2-10_services-tiers/) desselben Dienstes deckt (gleich begründet). Anders als bei FACE, wo der Anbieter bekannt ist, aber die Klausel fehlt, mangelt es hier an der **Steuerung selbst**: Ohne eine auf Ebene der Gebietskörperschaft festgelegte Einkaufspolitik muss jedes Projekt sie für sich neu erfinden.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Leitung Partnerschaften, Leitung CSR/digitale Nachhaltigkeit

- [Kriterium 2.10](../2-10_services-tiers/) (Drittanbieterdienste): derselbe Ansatz für die in das Produkt eingebundenen Dienste;
- [Kriterium 8.1](../../hebergement/8-1_demarche-hebergeur/) (Ansatz des Hosting-Anbieters): Der Hosting-Anbieter ist oft der erste, der zu bewerten ist;
- [Kriterium 8.2](../../hebergement/8-2_gestion-equipements/) (Geräte des Hosting-Anbieters): der Umgang mit Hardware, eine Frage an jeden Infrastrukturanbieter;
- [Kriterium 1.5](../../strategie/1-5_objectifs-environnementaux/) (Umweltziele): Die Ziele des Dienstes erstrecken sich auch auf die Anbieter.

{{% /tab %}}
{{< /tabs >}}
