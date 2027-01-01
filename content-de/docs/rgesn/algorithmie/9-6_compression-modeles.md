---
weight: 600
title: "9.6 - Komprimierung der Modelle"
description: "Kriterium 9.6 des RGESN: die Größe der Modelle durch Quantisierung, Destillation oder Pruning verringern, die Qualität vorher und nachher messen und die erzielten Einsparungen in der Ökodesign-Erklärung angeben."
icon: "unfold_less"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-31"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst Komprimierungstechniken für die in der Trainingsphase verwendeten Modelle?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Algorithmik |
| **Kriterium** | 9.6 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Trainingsphase umfasst |
| **Betroffene Rollen** | Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.6/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die KI-Modelle komprimieren (Verringerung der Komplexität der Modelle), um die Umweltauswirkungen zu verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die Modelle mit den folgenden Methoden komprimieren:

- Sparsification;
- Pruning;
- Vereinheitlichung;
- Local Scaling (um die Auswirkungen der Quantisierung zu begrenzen);
- Batch Norm Folding (die Redundanz bestimmter Parameter verringern);
- Quantisierung;
- Destillation;
- …

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn der digitale Dienst nachweist, dass Methoden zur Komprimierung von Modellen umgesetzt sind, und die erzielten Einsparungen in der Ökodesign-Erklärung des digitalen Dienstes angibt.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

Die Komprimierung erfolgt während des Trainings oder danach, aber vor allem die **Inferenz** profitiert davon: Ein kleineres Modell braucht bei jeder Nutzung weniger Arbeitsspeicher, weniger Berechnungen und oft weniger Grafikkarten ([Kriterium 9.7](../9-7_strategie-inference/)).

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Data Science

**1. Den Bezugspunkt messen**, vor jeder Komprimierung: Qualität auf dem Testdatensatz, Größe des Modells, Antwortzeit, belegter Speicher.

**2. Zuerst die Quantisierung nach dem Training ausprobieren**, die einfachste Methode: 8 Bit, dann 4 Bit. Die wichtigsten Werkzeuge für die Bereitstellung bieten sie an (PyTorch, ONNX Runtime, llama.cpp, vLLM).

**3. Die Qualität bei jedem Schritt messen**, auf demselben Testdatensatz, und aufhören, wenn sie unter das Zufriedenheitsniveau aus [Kriterium 9.1](../9-1_necessite-entrainement/) fällt.

**4. Bleibt das Modell zu groß**, die Destillation in ein kleineres Modell oder das Pruning in Betracht ziehen. Beide erfordern ein zusätzliches Training, das wie in [Kriterium 9.3](../9-3_quantite-entrainement/) zu messen ist.

**5. Die Einsparungen dokumentieren**, wie es die Prüfmethode verlangt: Methode, Größe vorher und nachher, Qualität vorher und nachher und, wenn möglich, Energie pro Inferenz.

{{% /tab %}}

{{% tab tabName="Die Methoden" id="Les méthodes" %}}

Betroffene Rollen: Data Science, Softwarearchitektur

Die wichtigsten vom RGESN genannten Methoden:

| Methode | Prinzip |
|---|---|
| Quantisierung | Die Parameter mit weniger Bit speichern und berechnen: 8 oder 4 statt 16 oder 32 |
| Destillation | Ein kleines „Schüler“-Modell darauf trainieren, die Antworten eines großen „Lehrer“-Modells nachzubilden |
| Beschneidung (*Pruning*) | Verbindungen oder Neuronen entfernen, die wenig zum Ergebnis beitragen |
| Ausdünnung (*Sparsification*) | Einen großen Teil der Parameter auf null setzen, um nur die übrigen zu berechnen |
| *Batch Norm Folding* | Die Normalisierungsschichten nach Abschluss des Trainings mit den benachbarten Schichten verschmelzen |

Das RGESN nennt auch das *Local Scaling*, das den Genauigkeitsverlust durch die Quantisierung begrenzen soll. Das RIA des Collectif GreenIT behält drei der Methoden aus der Tabelle bei (Tab [„RIA (GreenIT)“](#sources-ria-greenit)).

**Ein veröffentlichtes Beispiel: die Destillation.** Die Autoren von [DistilBERT](https://arxiv.org/abs/1910.01108) haben die Größe von BERT „{{< lang en >}}by 40%{{< /lang >}}“ verringert, dabei „{{< lang en >}}97% of its language understanding capabilities{{< /lang >}}“ erhalten und waren „{{< lang en >}}60% faster{{< /lang >}}“.

{{% /tab %}}

{{% tab tabName="Was die Quantisierung ändert" id="Ce que la quantification change" %}}

Betroffene Rollen: Data Science, Leitung CSR/digitale Nachhaltigkeit

**An einem kleinen Modell, getestet.** Am 16. Dezember 2026 wurden die Parameter der logistischen Regression aus [Kriterium 9.2](../9-2_methode-apprentissage/) (788 460 Koeffizienten) mit weniger Bit gespeichert: als kürzere Gleitkommazahlen, dann als ganze Zahlen, mit einem Skalierungsfaktor pro Thema, um die Größenordnung der ursprünglichen Werte wiederherzustellen:

| Format der Parameter | Gewicht des Modells | Genauigkeit der Klassifizierung |
|---|---:|---:|
| Gleitkommazahlen, 64 Bit | 6,31 MB | 67,49 % |
| Gleitkommazahlen, 32 Bit | 3,15 MB | 67,49 % |
| Gleitkommazahlen, 16 Bit | 1,58 MB | 67,49 % |
| Ganze Zahlen, 8 Bit | 0,79 MB | 67,46 % |
| Ganze Zahlen, 4 Bit | 0,39 MB | 64,92 % |

Mit 16 Bit wiegt das Modell nur noch ein Viertel, ohne Genauigkeitsverlust. Als ganze Zahlen mit 8 Bit wiegt es nur noch ein Achtel, für 0,03 Prozentpunkte Genauigkeit. Mit 4 Bit verliert es 2,6 Punkte: Das Zufriedenheitsniveau aus [Kriterium 9.1](../9-1_necessite-entrainement/) sagt, ob vorher Schluss ist.

**An einem großen Sprachmodell, geschätzt.** Nach der Methode [EcoLogits](https://ecologits.ai/latest/) (Version 0.12.0) hängt die Zahl der nötigen Grafikkarten vom Speicher ab, den das Modell belegt. Für ein Modell mit 70 Milliarden Parametern und eine Antwort von 400 Token:

| Quantisierung | Speicher des Modells | Karten mit 80 GB | Geschätzte Energie pro Antwort |
|---|---:|---:|---:|
| 16 Bit | 168 GB | 4 | 0,26 Wh |
| 8 Bit | 84 GB | 2 | 0,13 Wh |
| 4 Bit | 42 GB | 1 | 0,07 Wh |

Die Schätzung berücksichtigt nur die Zahl der Karten: Sie sagt nichts über die Qualität der Antworten, die bei 4 Bit sinken kann. Diesen Verlust gilt es zu messen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Betroffene Rollen: Data Science, Softwarearchitektur

Das [RIA](https://ria.greenit.fr/) des Collectif GreenIT (auf Französisch) behält in seinem Blatt [0021 „Die Modelle komprimieren“](https://ria.greenit.fr/fr/fiches/RIA_0021-compresser-les-modeles) (auf Französisch) drei der vom RGESN genannten Methoden bei: Destillation, Pruning und Quantisierung. Sein Validierungsprinzip: kein Modell verwenden, bei dem der Nutzen einer Komprimierung nicht bewertet wurde.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Data Science, Leitung CSR/digitale Nachhaltigkeit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) beginnen das Blatt [**„{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies) mit der Verwendung von Daten und Modellen, die „{{< lang en >}}suitably sized{{< /lang >}}“ sind, also von angemessener Größe. Sein Erfolgskriterium „{{< lang en >}}Environmental responsibilities{{< /lang >}}“ verlangt: „{{< lang en >}}Optimize models and deployment processes for efficiency{{< /lang >}}“. Die Komprimierung ist ein direkter Weg dazu.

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

Keiner der erfassten Dienste trainiert ein Modell. **compar:IA** verwendet von anderen trainierte Modelle und wählt deren Komprimierung nicht. Seine [Ökodesign-Erklärung](https://arene.comparia.beta.gouv.fr/eco-design) (auf Französisch) nennt dagegen „die Vorstellung von Modellen unterschiedlicher Größe und Eigenschaften“. Ein kleines Modell bei derselben Frage mit einem großen zu vergleichen, lässt die Nutzenden beurteilen, ob sich der Größenunterschied in der Antwort zeigt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Data Science

- [Kriterium 9.7](../9-7_strategie-inference/) (Inferenz): Dort bringt die Komprimierung ihre Einsparungen;
- [Kriterium 9.2](../9-2_methode-apprentissage/) (Methode): Ein einfacheres Modell muss nicht komprimiert werden;
- [Kriterium 9.3](../9-3_quantite-entrainement/) (Trainingsmenge): Destillation und Pruning fügen ein Training hinzu.

{{% /tab %}}
{{< /tabs >}}
