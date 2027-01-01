---
weight: 300
title: "9.3 - Die Trainingsmenge begrenzen"
description: "Kriterium 9.3 des RGESN: ein vortrainiertes Modell wiederverwenden, nur das Nötige feinabstimmen, die Energie jedes Trainings gegen seine Genauigkeit messen und dort trainieren, wo der Strom CO2-arm ist."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-06"
draft: false
toc: true
---

---

## Hat der digitale Dienst Mechanismen eingeführt, um die für seinen Betrieb nötige Trainingsmenge zu begrenzen?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Algorithmik |
| **Kriterium** | 9.3 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Trainingsphase umfasst |
| **Betroffene Rollen** | Projektleitung, Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.3/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die vom digitalen Dienst genutzte Trainingsphase begrenzen, indem bereits vorhandene, vortrainierte Modelle gewählt werden. Übertraining vermeiden, indem der Energieverbrauch des gewählten Mechanismus beherrscht wird.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Ein bereits trainiertes Modell verwenden oder andernfalls ein vortrainiertes Modell feinabstimmen (Fine-Tuning).

Werkzeuge einsetzen, die Metriken zum Ressourcenverbrauch liefern (CPU / GPU / TPU / Energie usw.), und diese mit Qualitätsmetriken (Genauigkeit usw.) in Beziehung setzen, um den Verbrauch auf das Nötige zu begrenzen.

Sicherstellen, dass effiziente CPUs, GPUs oder TPUs verwendet werden, deren geografischer Standort zu den betreffenden Aktivitäten passt und die den Umweltfußabdruck minimieren (insbesondere in einem Land mit möglichst niedriger CO2-Intensität).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Vor der Konzeption des Dienstes den Stand der Technik zu vorhandenen Modellen ermitteln, die der angestrebten Funktion nahekommen. Ein vortrainiertes Modell verwenden, falls nötig mit ergänzenden Komponenten (Fine-Tuning). Verwendet der Dienst kein bereits vorhandenes (trainiertes oder vortrainiertes) Modell, in der Ökodesign-Erklärung begründen, worin sich der Anwendungsfall von dem unterscheidet, was es nach dem Stand der Technik gibt.

Um das Kriterium zu erfüllen, sollte der Dienst außerdem Indikatoren für den Ressourcenverbrauch und die Qualität der Funktionen der Lernphase verfolgen, um die dem Betrieb des Dienstes zugrunde liegende Trainingsmenge zu optimieren.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Data Science

**1. Vor dem Start schätzen.** Das [Rahmendokument von EcoInfo](https://hal.science/hal-03853135) zu KI-Projekten (2022) nennt die Angaben dafür: Größenordnung der Parameterzahl, Zahl der über die gesamte Lebensdauer des Dienstes geplanten Trainings und Zahl der Ausführungen des Modells (eine Spanne genügt), Rechenstunden auf Prozessor und Grafikkarte, PUE und Ort des Rechenzentrums. Die Rechnung ist einfach: Die Energie ist die von Prozessor, Grafikkarte und Arbeitsspeicher, multipliziert mit dem PUE; die Emissionen sind diese Energie, multipliziert mit dem Emissionsfaktor des Stroms, der von Ort und Zeitpunkt abhängt. Der Rechner [Green Algorithms](https://calculator.green-algorithms.org/) führt diese Rechnung online durch und fügt einen Anteil der Hardwareherstellung hinzu, den CodeCarbon nicht zählt. Das Dokument erinnert daran, dass die Sparsamkeit eines Dienstes nicht an der Effizienz einer einzelnen Berechnung liegt, sondern an dieser Effizienz multipliziert mit der gesamten Nutzung: Deshalb lohnt es sich, auch die erneuten Trainings zu zählen ([Kriterium 9.5](../9-5_frequence-reentrainement/)).

**2. Jedes Training messen** und seiner Qualität gegenüberstellen. Mit CodeCarbon:

```python
from codecarbon import OfflineEmissionsTracker

# output_methods=[]: keine CSV-Datei
tracker = OfflineEmissionsTracker(country_iso_code="FRA", output_methods=[])
tracker.start()
modell.fit(X_training, y_training)
emissionen = tracker.stop()                             # kg CO2e
energie = tracker.final_emissions_data.energy_consumed  # kWh
genauigkeit = modell.score(X_test, y_test)
```

Getestet am 16. Dezember 2026 mit CodeCarbon 3.3.3 (siehe [Kriterium 9.2](../9-2_methode-apprentissage/)), das den alten Parameter `save_to_file` durch `output_methods` ersetzt. Ohne Lesezugriff auf die RAPL-Zähler des Prozessors (`/sys/class/powercap`) weicht CodeCarbon auf eine Schätzung anhand der Prozessorauslastung aus und vermerkt das in seinem Protokoll, mit dem Befehl, der diesen Zugriff gewährt. Für eine Messung muss dieser Zugriff erteilt werden.

**3. Das Training beenden, wenn die Qualität nicht mehr steigt.** Die meisten Bibliotheken ermöglichen das: `early_stopping=True` in scikit-learn, der Callback `EarlyStopping` in Keras. Das Training endet, sobald das Ergebnis auf einem Validierungsdatensatz nicht mehr besser wird.

**4. Die Genauigkeits-Energie-Kurve** der aufeinanderfolgenden Versuche **zeichnen**: Ab einem gewissen Punkt kostet jeder Prozentpunkt Genauigkeit viel mehr Energie als der vorherige. Das Zufriedenheitsniveau aus [Kriterium 9.1](../9-1_necessite-entrainement/) gibt an, wo Schluss ist.

**5. Wählen, wo und wann trainiert wird**: in einem Land mit CO2-armem Strom ([Kriterium 8.6](../../hebergement/8-6_localisation/)), auf neuerer und gut ausgelasteter Hardware und, bei Trainings, die warten können, zu dem Zeitpunkt, zu dem das Netz am CO2-ärmsten ist ([Kriterium 8.10](../../hebergement/8-10_decalage-asynchrone/)).

**6. In der Ökodesign-Erklärung dokumentieren**: das Ausgangsmodell, was trainiert wurde, die Energie und die erreichte Genauigkeit.

{{% /tab %}}

{{% tab tabName="Wiederverwenden statt trainieren" id="Réutiliser plutôt qu'entraîner" %}}

Betroffene Rollen: Data Science, Softwarearchitektur

Vom günstigsten zum teuersten Weg:

| Ansatz | Was trainiert wird |
|---|---|
| Vortrainiertes Modell unverändert verwendet | Nichts |
| Teilweise Feinabstimmung (LoRA, letzte Schichten) | Ein kleiner Teil der Parameter |
| Vollständige Feinabstimmung eines vortrainierten Modells | Alle Parameter, von einem Ausgangspunkt aus |
| Training von Grund auf | Alle Parameter, von Zufallswerten aus |

**Der Stand der Technik wird vor der Konzeption ermittelt**, wie es die Prüfmethode verlangt: Modellkataloge nach Aufgabe (zum Beispiel der Hub von Hugging Face), Fachartikel und von der Community veröffentlichte Modelle. Weitere Kataloge nennt der Tab [„RIA (GreenIT)“](#sources-ria-greenit).

**Die teilweise Feinabstimmung ändert die Größenordnung.** Für GPT-3 geben die Autoren von [LoRA](https://arxiv.org/abs/2106.09685) an, dass die Methode „{{< lang en >}}can reduce the number of trainable parameters by 10,000 times and the GPU memory requirement by 3 times{{< /lang >}}“, verglichen mit einer vollständigen Feinabstimmung.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Betroffene Rollen: Data Science, Leitung CSR/digitale Nachhaltigkeit

Die [AFNOR Spec 2314](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) schlägt eine Methode zur Bewertung der Auswirkungen über den gesamten Lebenszyklus des KI-Dienstes vor, Training eingeschlossen: Das ist der Rahmen für die Indikatoren, deren Verfolgung 9.3 verlangt.

Mistral AI hat sie auf sein Modell Mistral Large 2 angewandt, in einer am 22. Juli 2025 veröffentlichten [Ökobilanz](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai/). Die Studie wurde mit Carbone 4 und Unterstützung der ADEME durchgeführt und von den Unternehmen Resilio und Hubblo geprüft. Sie beziffert den Fußabdruck von Mistral Large 2 im Januar 2025, „nach 18 Monaten Nutzung“: 20,4 kt CO2e, 281 000 m³ verbrauchtes Wasser und 660 kg Antimon-Äquivalente. Diese Summe umfasst den gesamten Lebenszyklus des Modells bis zu diesem Zeitpunkt, Herstellung der Hardware eingeschlossen; Training und Inferenz machen zusammen 85,5 % der Emissionen aus, ohne dass der jeweilige Anteil veröffentlicht ist. Der Anbieter hält drei Indikatoren für wesentlich: die absoluten Auswirkungen des Trainings, die marginalen Auswirkungen jeder Inferenz ([Kriterium 9.7](../9-7_strategie-inference/)) und den Anteil der Inferenz an den Auswirkungen des gesamten Lebenszyklus, der zeigt, ob sich das Training ausreichend amortisiert.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Betroffene Rollen: Data Science, Softwarearchitektur

Das [RIA](https://ria.greenit.fr/) des Collectif GreenIT (auf Französisch) widmet dem sein Blatt [0018 „Bereits trainierte Modelle verwenden“](https://ria.greenit.fr/fr/fiches/RIA_0018-utiliser-des-modeles-deja-entraines) (auf Französisch): kein Modell ohne vorherige Suche nach einem bereits trainierten Modell entwickeln, das den Bedarf deckt. Es nennt die Modellkataloge von Kaggle, Hugging Face und TensorFlow.

9.3 ordnet es auch sein Blatt 0019 zu den Kriterien zu, die ein erneutes Training rechtfertigen; dieses gehört eher zu [Kriterium 9.5](../9-5_frequence-reentrainement/).

{{% /tab %}}

{{% tab tabName="Was das Gesetz vorschreibt" id="Ce que la loi impose" %}}

Betroffene Rollen: Projektleitung, Leitung CSR/digitale Nachhaltigkeit

Die [europäische Verordnung über künstliche Intelligenz](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32024R1689) (Verordnung (EU) 2024/1689) schreibt Anbietern von KI-Modellen mit allgemeinem Verwendungszweck seit dem 2. August 2025 eine technische Dokumentation vor, die „die für das Trainieren des Modells verwendeten Rechenressourcen“ und den „bekannte[n] oder geschätzte[n] Energieverbrauch des Modells“ enthält (Artikel 53 und Anhang XI). Ist der Energieverbrauch nicht bekannt, kann er „auf Informationen über die eingesetzten Rechenressourcen gestützt werden“.

Diese Dokumentation wird dem Büro für Künstliche Intelligenz und den nationalen Behörden auf Anfrage vorgelegt; sie ist nicht öffentlich. Unter freier Lizenz veröffentlichte Modelle, Gewichte eingeschlossen, sind davon befreit, außer wenn sie ein systemisches Risiko bergen. Ein Dienst, der ein vorhandenes Modell verwendet oder feinabstimmt, ist im Allgemeinen nicht betroffen: Laut den [Leitlinien der Europäischen Kommission](https://digital-strategy.ec.europa.eu/de/faqs/guidelines-obligations-gpai-providers) (Juli 2025) wird, wer ein Modell feinabstimmt, nur dann zu dessen Anbieter, wenn die Feinabstimmung mehr als ein Drittel des Rechenaufwands des ursprünglichen Trainings beansprucht. Für die anderen bleibt die von 9.3 verlangte Verfolgung freiwillig.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Data Science, Leitung CSR/digitale Nachhaltigkeit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen im Blatt [**„{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies): „{{< lang en >}}Optimize models and deployment processes for efficiency{{< /lang >}}“. Die Auswirkungen sind „{{< lang en >}}throughout their lifecycle{{< /lang >}}“ zu messen, auch die von Dritten, mit „{{< lang en >}}credible estimates{{< /lang >}}“, wenn direkte Daten fehlen.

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

**compar:IA** veranschaulicht die erste Zeile der Tabelle aus dem Tab [„Wiederverwenden statt trainieren“](#complement-reutiliser-plutot-quentrainer): Der Dienst trainiert kein Modell und greift auf vorhandene Modelle zurück. Seine [Ökodesign-Erklärung](https://arene.comparia.beta.gouv.fr/eco-design) (auf Französisch) räumt eine Grenze ein: Die Auswirkungen des Trainings dieser Modelle, das ihre Anbieter durchführen, lassen sich nicht direkt messen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Data Science

- [Kriterium 9.2](../9-2_methode-apprentissage/) (Methode): zuerst die einfachste Methode;
- [Kriterium 9.4](../9-4_donnees-apprentissage/) (Daten): Weniger Daten bedeuten auch weniger Training;
- [Kriterium 9.5](../9-5_frequence-reentrainement/) (erneutes Training): Jedes neue Training durchläuft dieselbe Messung;
- [Kriterium 8.10](../../hebergement/8-10_decalage-asynchrone/) (zeitversetzte Verarbeitung): Ein Training ist eine asynchrone Berechnung.

{{% /tab %}}
{{< /tabs >}}
