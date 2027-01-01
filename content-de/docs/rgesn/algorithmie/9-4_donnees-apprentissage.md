---
weight: 400
title: "9.4 - Trainingsdaten auf das Nötige begrenzt"
description: "Kriterium 9.4 des RGESN: vorhandene Datensätze wiederverwenden, mit einer Lernkurve die wirklich nützliche Datenmenge messen und Cache, Komprimierung und Aufbewahrungsfristen auf die Trainingsdaten anwenden."
icon: "dataset"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-31"
draft: false
toc: true
---

---

## Begrenzt der digitale Dienst die Menge der für die Lernphase verwendeten Daten auf das strikt Nötige?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Algorithmik |
| **Kriterium** | 9.4 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Trainingsphase umfasst |
| **Betroffene Rollen** | Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit, Leitung Datenschutz, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Es geht darum, die erhobenen Daten zu hinterfragen und die mit ihrer Erhebung und Verarbeitung für die Trainingsphase verbundenen Umweltauswirkungen zu minimieren, indem vorhandene Daten bevorzugt werden und die Erhebung neuer Daten begrenzt wird. Dieses Kriterium ist für die Lernphase relevant, die meist durch ein schnelles Veralten der verwendeten Datenbanken gekennzeichnet ist.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Darauf achten, möglichst vorhandene (insbesondere lizenzfreie) Daten wiederzuverwenden, um die Erhebung neuer Daten und die für die inkrementelle Datenanalyse nötige Rechenleistung zu begrenzen. Den Umweltfußabdruck der Anschaffung neuer Speicherhardware gegen den des systematischen Herunterladens der Daten bei Bedarf abwägen.

Darauf achten, die Erfassung neuer Daten für die Lernphase zu begrenzen.

Die Kriterien 7.1 und 7.2 für die Einführung von Cache, Komprimierung und Verwaltungsregeln für die Daten der Lernphase anwenden.

Wie der Bericht der CNIL „Daten, Fußabdruck und Freiheiten“ (2023) hervorhebt, decken sich bestimmte Anforderungen an den Schutz der Privatsphäre mit Zielen des Ökodesigns.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Vorhandene Datenbanken für das Training des digitalen Dienstes verwenden. Prüfen, dass die Datenerhebung minimiert ist, und die umgesetzten Methoden in der Ökodesign-Erklärung des digitalen Dienstes angeben.

Ebenfalls untersuchen, ob die Kriterien 7.1 und 7.2 für die Einführung von Cache, Komprimierung und Verwaltungsregeln für die in der Lernphase verwendeten Daten umgesetzt sind.

Das Kriterium ist erfüllt, wenn der Dienst, wo immer möglich, vorhandene Datenbanken verwendet und die Kriterien 7.1 und 7.2 auf die Lernphase anwendet und dabei seine Datenverwaltung und die Berücksichtigung der Suffizienz in seiner Ökodesign-Erklärung dokumentiert.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Data Science, Entwicklung

**1. Vorhandene Daten suchen, bevor neue erhoben werden**: offene Datensätze von [data.gouv.fr](https://www.data.gouv.fr/) (auf Französisch), Kataloge von Datensätzen für maschinelles Lernen (der Tab [„RIA (GreenIT)“](#sources-ria-greenit) nennt mehrere), Daten, die der Dienst bereits besitzt.

**2. Die Lernkurve** aus dem Tab [„Wie viele Daten reichen aus?“](#complement-combien-de-donnees-suffisent) **zeichnen**, um die nützliche Menge zu kennen.

**3. Nur die Felder erheben, die dem Modell dienen**, gemeinsam mit [Kriterium 1.6](../../strategie/1-6_collecte-donnees/) und den Datenschutzbeauftragten. Ein Feld, das die Genauigkeit nicht verbessert, hat im Trainingsdatensatz nichts zu suchen.

**4. Einmal herunterladen, danach wiederverwenden.** Die Bibliotheken behalten die Datensätze in einem lokalen Cache: `data_home` in scikit-learn, `HF_HOME` bei den Bibliotheken von Hugging Face. Diesen Cache zwischen den Versuchen und den Teammitgliedern zu teilen, erspart es, bei jedem Training dieselben Daten herunterzuladen ([Kriterium 7.1](../../backend/7-1_cache-serveur/)).

**5. Die Trainingsdatensätze komprimieren und datieren**: ein komprimiertes Format wie Parquet für die Speicherung, eine Aufbewahrungsfrist für jede Version und die Löschung der Versionen, die nicht mehr gebraucht werden ([Kriterium 7.2](../../backend/7-2_durees-conservation/)).

**6. In der Ökodesign-Erklärung dokumentieren**: die wiederverwendeten Datensätze, die erhobenen Daten und den Grund dafür, die gewählte Menge und die Aufbewahrungsregel.

{{% /tab %}}

{{% tab tabName="Wie viele Daten reichen aus?" id="Combien de données suffisent ?" %}}

Betroffene Rollen: Data Science

Die Genauigkeit steigt nicht im Verhältnis zu den Daten. Getestet am 16. Dezember 2026 am Datensatz **20 Newsgroups**, mit dem Modell Naive Bayes und den Einstellungen aus [Kriterium 9.2](../9-2_methode-apprentissage/). Das Modell wird mit einem wachsenden Anteil der Texte trainiert, den ersten des bereits gemischten Datensatzes, und die TF-IDF-Darstellung wird nur aus diesen Texten neu erstellt, als stünden nur sie zur Verfügung:

| Anteil der Daten | Texte | Genauigkeit |
|---:|---:|---:|
| 10 % | 1131 | 57,5 % |
| 25 % | 2828 | 64,9 % |
| 50 % | 5657 | 69,0 % |
| 75 % | 8485 | 70,2 % |
| 100 % | 11 314 | 71,4 % |

Die zweite Hälfte der Daten bringt nur 2,4 Punkte. Liegt das in [Kriterium 9.1](../9-1_necessite-entrainement/) festgelegte Zufriedenheitsniveau bei 68 %, genügt die Hälfte der Texte: nur halb so viele Daten, die zu erheben, zu speichern und zu verarbeiten sind.

Diese Lernkurve wird vor jeder neuen Erhebung gezeichnet, anhand der bereits verfügbaren Daten. Verläuft sie flach, nützt es nichts, mehr zu erheben.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Betroffene Rollen: Data Science, Softwarearchitektur

Das [RIA](https://ria.greenit.fr/) des Collectif GreenIT (auf Französisch) will in seinem Blatt [0020 „Die Größe der Trainingsdatensätze minimieren“](https://ria.greenit.fr/fr/fiches/RIA_0020-minimiser-la-taille-des-jeux-de-donnees-d-entrainement) (auf Französisch) kein Training, bei dem Größe und Qualität des Datensatzes nicht bestimmt wurden. Es nennt offene Datensätze, die vor einer Erhebung wiederzuverwenden sind: die von Kaggle, Hugging Face und TensorFlow sowie das Open-Data-Portal der ADEME.

{{% /tab %}}

{{% tab tabName="CNIL" %}}

Betroffene Rollen: Leitung Datenschutz, Data Science

Der vom RGESN zitierte Bericht ist das neunte Heft der Reihe Innovation und Zukunft der CNIL (französische Datenschutzbehörde), [**„Daten, Fußabdruck und Freiheiten“**](https://www.cnil.fr/sites/cnil/files/2023-07/cnil_cahier_ip9_0.pdf) (Juni 2023, auf Französisch). Er zeigt, dass mehrere Grundsätze der DSGVO auch den Fußabdruck verringern: die **Minimierung** der Daten, die Begrenzung der **Aufbewahrungsfristen** und die Begrenzung der **Zwecke**. Die **Datenschutzbeauftragten** und die Data Scientists verfolgen hier also dasselbe Ziel.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Data Science, Leitung CSR/digitale Nachhaltigkeit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen im Erfolgskriterium „{{< lang en >}}AI and data collection{{< /lang >}}“ des Blatts [**„{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies) Datensätze, die „{{< lang en >}}no larger than necessary for the task{{< /lang >}}“ sind.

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

**compar:IA** steht aufseiten derer, die Daten bereitstellen. Die gestellten Fragen und die Bewertungen werden unter offener Lizenz auf [data.gouv.fr](https://www.data.gouv.fr/datasets/compar-ia) (auf Französisch) und auf [Hugging Face](https://huggingface.co/datasets/ministere-culture/comparia-fr-arena) veröffentlicht, wo der Zugriff ein Konto und die Annahme von Bedingungen voraussetzt. Laut der Beschreibung des Datensatzes auf Hugging Face sind Gespräche davon ausgeschlossen, in denen eine automatische Erkennung personenbezogene Daten gefunden hat. Der Dienst stellt diese Daten als Ressource vor, um Konversations-KI auf Französisch zu verbessern. Für einen Dienst, der ein Modell an das Französische anpassen will, ist das ein vorhandener Datensatz, der sich wiederverwenden lässt, statt eine Erhebung zu starten.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Data Science, Leitung Datenschutz

- [Kriterium 1.6](../../strategie/1-6_collecte-donnees/) (Datenerhebung): dieselbe Minimierung, für den gesamten Dienst;
- die Kriterien [7.1](../../backend/7-1_cache-serveur/) (Cache) und [7.2](../../backend/7-2_durees-conservation/) (Aufbewahrungsfristen), die laut 9.4 auf die Trainingsdaten anzuwenden sind;
- [Kriterium 9.3](../9-3_quantite-entrainement/) (Trainingsmenge): Weniger Daten bedeuten auch weniger Berechnungen.

{{% /tab %}}
{{< /tabs >}}
