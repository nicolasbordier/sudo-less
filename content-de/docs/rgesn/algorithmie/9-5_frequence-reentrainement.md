---
weight: 500
title: "9.5 - Häufigkeit des erneuten Trainings der Modelle"
description: "Kriterium 9.5 des RGESN: ein erneutes Training auf ein gemessenes Signal hin auslösen (Qualitätsverlust, Datendrift, Rückmeldungen der Nutzenden, rechtliche Vorgabe) statt nach einem festen Kalender und diese Bedingungen dokumentieren."
icon: "event_repeat"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Optimiert der digitale Dienst die Häufigkeit der Aktualisierung und des erneuten Trainings der Modelle nach seinen Bedürfnissen und den Zielgruppen?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Algorithmik |
| **Kriterium** | 9.5 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Trainingsphase umfasst |
| **Betroffene Rollen** | Projektleitung, Data Science, Produktmarketing |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.5/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Es geht darum, die Häufigkeit der Aktualisierungen und erneuten Trainings der dem digitalen Dienst zugrunde liegenden Modelle zu hinterfragen, im Hinblick auf die tatsächlichen Bedürfnisse des Dienstes (bei Qualität und Überprüfbarkeit) und die Bedürfnisse der Zielgruppen. Jede Aktualisierung und jedes neue Training verbraucht Ressourcen und verursacht Treibhausgasemissionen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Schon bei der Konzeption des Dienstes die Parameter festlegen, die ein erneutes Training des Modells auslösen. Diese Parameter müssen die tatsächlichen Bedürfnisse des Dienstes und der Nutzenden berücksichtigen, insbesondere bei Qualität, Zuverlässigkeit und Überprüfbarkeit. Die Nutzungsdaten des digitalen Dienstes auswerten, um den Bedarf an Aktualisierungen der Modelle laufend anzupassen. Rückmeldungen der Nutzenden, technische Entwicklungen und Veränderungen im Wettbewerbsumfeld berücksichtigen, um die optimale Häufigkeit der Aktualisierungen und erneuten Trainings zu bestimmen. Das erneute Training der algorithmischen Modelle des Dienstes so weit wie möglich minimieren.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Bedingungen festlegen, die das erneute Training oder die Aktualisierung der algorithmischen Modelle des Dienstes auslösen, gestützt auf die tatsächlichen Bedürfnisse der Nutzenden oder auf etwaige rechtliche Vorgaben. Die Häufigkeit dieser Vorgänge im Sinne der Suffizienz minimieren. Diese Rahmenbedingungen und die getroffenen Entscheidungen in der Ökodesign-Erklärung des Dienstes dokumentieren und begründen, wie die Grundsätze des Ökodesigns berücksichtigt wurden.

Das Kriterium ist erfüllt, wenn nachgewiesen ist, dass die Häufigkeit des erneuten Trainings im Verhältnis zu den Bedürfnissen des Dienstes und der Zielgruppen steht und so weit wie möglich minimiert ist, dank der Verfolgung von Indikatoren (für Leistung, Zufriedenheit und Ressourcenverbrauch).

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Data Science, Projektleitung

**1. Eine Kontrollstichprobe zusammenstellen**: einige Hundert neuere, annotierte Eingaben, regelmäßig erneuert. Sie zeigt, ob das Modell schlechter wird.

**2. Die Auslösebedingungen aufschreiben**, nach dem Muster der Tabelle aus dem Tab [„Auf ein Signal hin auslösen“](#complement-declencher-sur-un-signal), mit ihren Schwellenwerten, vor dem Release.

**3. Die drei Gruppen von Indikatoren verfolgen**, die die Prüfmethode nennt: Leistung (Genauigkeit auf der Stichprobe), Zufriedenheit (Rückmeldungen, Korrekturen) und Verbrauch (Energie jedes Trainings, zum Beispiel wie in [Kriterium 9.3](../9-3_quantite-entrainement/) mit [CodeCarbon](https://github.com/mlco2/codecarbon) gemessen).

**4. Eine Feinabstimmung einem vollständigen erneuten Training vorziehen**, wenn ein Signal auslöst: Das Modell lernt die neuen Daten, zusammen mit einer Stichprobe der alten, um nicht zu vergessen, was es konnte. Bei einem vortrainierten neuronalen Netz trainiert [LoRA](https://arxiv.org/abs/2106.09685), verfügbar in der Bibliothek [PEFT](https://github.com/huggingface/peft) von Hugging Face, nur einen kleinen Teil der Parameter: Für GPT-3 geben die Autoren 10 000-mal weniger trainierbare Parameter und 3-mal weniger GPU-Speicher an als bei einer vollständigen Feinabstimmung.

**5. Das Training zum richtigen Zeitpunkt einplanen**, wenn der Strom CO2-arm ist ([Kriterium 8.10](../../hebergement/8-10_decalage-asynchrone/)).

**6. In der Ökodesign-Erklärung dokumentieren**: die Auslösebedingungen, die Schwellenwerte sowie Datum und Grund der letzten erneuten Trainings.

{{% /tab %}}

{{% tab tabName="Auf ein Signal hin auslösen" id="Déclencher sur un signal" %}}

Betroffene Rollen: Data Science, Produktmarketing

Ein erneutes Training „jeden Monat“ läuft auch dann, wenn das Modell noch funktioniert. Das RGESN verlangt dagegen **Auslösebedingungen**, die schon bei der Konzeption festgelegt sind. Ein Beispiel, zum Anpassen:

| Signal | Messung | Auslöseschwelle |
|---|---|---|
| Qualitätsverlust | Genauigkeit auf einer neueren, monatlich annotierten Stichprobe | Unter dem Zufriedenheitsniveau aus [Kriterium 9.1](../9-1_necessite-entrainement/) |
| Datendrift | Anteil der dem Modell unbekannten Eingaben: neue Begriffe, neue Kategorien | Über einem bei der Konzeption festgelegten Anteil, zum Beispiel 10 % |
| Rückmeldungen der Nutzenden | Fehlermeldungen, Quote manueller Korrekturen | Anhaltender Anstieg über mehrere Wochen |
| Rechtliche Vorgabe | Neue Vorschrift, zu entfernende Daten | Sobald sie gilt |

Eine **technische Entwicklung**, etwa ein neu veröffentlichtes Modell, ist nur dann ein Signal, wenn sie in einer dieser Zeilen einen gemessenen Gewinn bringt. Der Tab [„RIA (GreenIT)“](#sources-ria-greenit) schlägt weitere Auslöser vor.

**Das Produktmarketing** spielt hier eine Rolle, denn der Wettbewerbsdruck drängt zu häufigeren Aktualisierungen. Das RGESN nennt ihn unter den zu berücksichtigenden Punkten, verlangt aber, die Häufigkeit zu minimieren: Eine neue Version muss einen Gewinn bringen, den die Nutzenden wahrnehmen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Betroffene Rollen: Data Science, Produktmarketing

Das [RIA](https://ria.greenit.fr/) des Collectif GreenIT (auf Französisch) schlägt in seinem Blatt [0019 „Strenge Kriterien festlegen, die ein erneutes Training rechtfertigen“](https://ria.greenit.fr/fr/fiches/RIA_0019-definir-des-criteres-stricts-justifiant-un-reentrainement) (auf Französisch) ähnliche Auslöser vor: Daten von deutlich besserer Qualität, Rückmeldungen der Nutzenden, neue Zielgruppen oder neue Funktionen. Sein Validierungsprinzip: kein Training, dessen Return on Investment nicht bestimmt wurde. Es ordnet dieses Blatt Kriterium 9.3 zu, es gehört aber zu 9.5.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Projektleitung, Data Science

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) stellen im Blatt [**„{{< lang en >}}Define the frequency of data refreshes{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#define-the-frequency-of-data-refreshes) eine ähnliche Regel für Daten auf: den Aktualisierungsrhythmus „{{< lang en >}}based on user needs, accuracy requirements, and resource efficiency{{< /lang >}}“ festlegen. 9.5 wendet dieselbe Logik auf Modelle an.

Im Blatt [**„{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies) verlangt das Kriterium „{{< lang en >}}Environmental responsibilities{{< /lang >}}“, die Auswirkungen „{{< lang en >}}throughout their lifecycle{{< /lang >}}“ zu messen: Jedes erneute Training gehört dazu.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 16. Dezember 2026 erneut gelesen.

| Website | Erklärung |
|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht anwendbar |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | Nicht anwendbar |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht anwendbar |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) (auf Französisch) | Themenbereich „Maschinelles Lernen“ zu 100 % (Selbstdiagnose vom Dezember 2025) |

Keiner der erfassten Dienste trainiert ein Modell oder trainiert es erneut. **compar:IA** stellt dieselbe Frage für die Liste der angebotenen Modelle: Seine [Ökodesign-Erklärung](https://arene.comparia.beta.gouv.fr/eco-design) (auf Französisch) nennt „die Auswahl und Verfolgung der angebotenen Modelle“ unter seinen Maßnahmen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Data Science

- [Kriterium 9.3](../9-3_quantite-entrainement/) (Trainingsmenge): Jedes erneute Training wird wie das erste gemessen;
- [Kriterium 9.4](../9-4_donnees-apprentissage/) (Daten): Eine Feinabstimmung braucht nur die neuen oder korrigierten Daten und eine Stichprobe der alten;
- [Kriterium 8.10](../../hebergement/8-10_decalage-asynchrone/) (zeitversetzte Verarbeitung): Ein erneutes Training kann fast immer einige Stunden warten.

{{% /tab %}}
{{< /tabs >}}
