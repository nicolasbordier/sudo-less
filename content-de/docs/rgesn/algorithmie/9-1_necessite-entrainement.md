---
weight: 100
title: "9.1 - Notwendigkeit einer Trainingsphase"
description: "Kriterium 9.1 des RGESN: vor dem Training eines Modells prüfen, dass der Bedarf nachgewiesen ist, eine Lösung ohne maschinelles Lernen oder ein vorhandenes Modell ausprobieren und ein ausreichendes Zufriedenheitsniveau festlegen."
icon: "quiz"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-06"
draft: false
toc: true
---

---

## Hat der digitale Dienst die Notwendigkeit einer Trainingsphase hinterfragt, um eine ungerechtfertigte und unüberlegte Nutzung zu vermeiden?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Algorithmik |
| **Kriterium** | 9.1 |
| **Phase** | Exploration |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Projektleitung, Leitung F&E, Leitung CSR/digitale Nachhaltigkeit, Data Science |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.1/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Lern- oder Trainingsphase beruht auf einer digitalen Infrastruktur, die in manchen Fällen ein großes Volumen an Daten und Berechnungen erfordern kann. Die Trainingsphase ist im Bereich der künstlichen Intelligenz weit verbreitet und kann einen hohen Verbrauch an Energie und Ressourcen verursachen. Ziel ist es daher, den Umweltfußabdruck der Lernphase zu verringern, indem auf diese Techniken verzichtet wird, wenn der Bedarf nicht nachgewiesen ist, oder indem eine Methode gewählt wird, die den Bedürfnissen und Eigenschaften des digitalen Dienstes angepasst ist und zu ihnen im Verhältnis steht.

Es geht also darum, zu hinterfragen, ob eine Trainingsphase im digitalen Dienst notwendig ist.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Keine Trainingsphase in den Dienst einbauen, solange der Bedarf nicht nachgewiesen ist. Um diesen Bedarf festzustellen, die Zielgruppen und ihre Bedürfnisse (siehe „Umsetzung“ von Kriterium 1.2) gegenüber dem digitalen Dienst ermitteln. Die für diese Bedürfnisse wesentlichen Funktionen des Dienstes auflisten und sich fragen, ob eine Trainingsphase nötig ist oder nicht.

Der von der Trainingsphase erhoffte Mehrwert ist regelmäßig zu hinterfragen: Verbessert eine zusätzliche Trainingsphase den digitalen Dienst deutlich darin, die Bedürfnisse seiner Zielgruppen zu erfüllen? Ist die Verbesserung für die Nutzenden tatsächlich wahrnehmbar und nützlich?

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Keine Trainingsphase einbauen, solange der Bedarf nicht belegt ist, und gegebenenfalls klassische Suchmethoden oder vorhandene, bereits trainierte Lösungen vorziehen.

Um den Bedarf einer Trainingsphase zu belegen, sind Zielgruppen und die zugehörigen Bedürfnisse zu bestimmen und Referenzdokumente zugänglich zu machen, die die Studien, Interviews, Untersuchungen und Personas darlegen, mit denen die Zielgruppen und ihr Bedarf bestimmt wurden.

In der Ökodesign-Erklärung den Zusammenhang mit den Funktionen des Dienstes und die Gründe darlegen, die (falls zutreffend) die Notwendigkeit einer Trainingsphase im digitalen Dienst erklären, insbesondere im Hinblick auf den Mehrwert für die Nutzenden. Sind die Bedürfnisse klar festgestellt, ist ein ausreichendes Zufriedenheitsniveau festzulegen und eine verhältnismäßige Trainingsmenge zu wählen.

Das Kriterium ist erfüllt, wenn der Dienst kein ungerechtfertigtes maschinelles Lernen einsetzt. Wird eine Lernphase eingerichtet, müssen für die Erfüllung des Kriteriums auch die oben genannten Dokumentationskriterien eingehalten werden, die den Nutzen der Trainingsphase und ihre Verhältnismäßigkeit im Hinblick auf ihre Zielgruppen und die betroffenen Funktionen belegen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Projektleitung, Leitung F&E

**1. Von den dokumentierten Bedürfnissen ausgehen**: den Studien, Interviews und Personas aus [Kriterium 1.2](../../strategie/1-2_cibles-utilisatrices/). Die Prüfmethode verlangt, sie zugänglich zu machen.

**2. Die Wertannahme** jeder Funktion mit maschinellem Lernen **aufschreiben**: was sie für die Nutzenden verbessert und wie das gemessen wird.

**3. Zuerst die Alternative ohne maschinelles Lernen testen**, aus dem Tab [„Vor dem Training“](#complement-avant-dentrainer), und messen, was ihr fehlt.

**4. Ein ausreichendes Zufriedenheitsniveau festlegen**, bevor es losgeht: zum Beispiel „90 % der Anfragen an die richtige Stelle geleitet“. Es begrenzt danach die Methode ([Kriterium 9.2](../9-2_methode-apprentissage/)) und die Trainingsmenge ([Kriterium 9.3](../9-3_quantite-entrainement/)).

**5. Den Bedarf** bei jedem Ökodesign-Review ([Kriterium 1.4](../../strategie/1-4_revue-ecoconception/)) **erneut hinterfragen**: Wird die Funktion genutzt? Wird die Verbesserung wahrgenommen?

**6. In der Ökodesign-Erklärung dokumentieren.** Ohne maschinelles Lernen: „Der Dienst verwendet kein maschinelles Lernen.“ Mit maschinellem Lernen: der Link zu den Bedürfnissen, die getestete Alternative und das angestrebte Zufriedenheitsniveau.

{{% /tab %}}

{{% tab tabName="Vor dem Training" id="Avant d'entraîner" %}}

Betroffene Rollen: Projektleitung, Data Science

Für jede Funktion, die maschinelles Lernen zu erfordern scheint, die Fragen der Reihe nach stellen und bei der ersten positiven Antwort aufhören:

| Frage | Wenn ja |
|---|---|
| Kommt der Bedarf in den Nutzerstudien ([Kriterium 1.2](../../strategie/1-2_cibles-utilisatrices/)) nicht vor? | Die Funktion nicht entwickeln |
| Decken eine Regel, ein Formular oder eine klassische Suche den Bedarf? | Diese verwenden |
| Deckt ihn ein bereits trainiertes Modell oder ein vorhandener Dienst? | Diese verwenden ([Kriterium 9.3](../9-3_quantite-entrainement/)) |
| Sonst | Trainieren, mit der einfachsten Methode, die genügt ([Kriterium 9.2](../9-2_methode-apprentissage/)) |

Einige Beispiele für Alternativen ohne maschinelles Lernen:

| Bedarf | Ohne maschinelles Lernen |
|---|---|
| Ein Dokument finden | Eine Volltextsuche (die von PostgreSQL oder eine Suchmaschine wie Meilisearch) |
| Eine Anfrage an die richtige Stelle leiten | Ein Formular, das die Kategorie abfragt, oder Regeln auf Basis von Schlüsselwörtern |
| Häufige Fragen beantworten | Strukturierte FAQ mit Suche |
| Widersprüchliche Daten erkennen | Eingabeprüfungen und Geschäftsregeln |

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

RWEB ordnet dem Themenbereich Algorithmik kein Blatt zu, und das GR491 hat keinen Themenbereich zum maschinellen Lernen. Die Quellen des Themenbereichs Algorithmik sind daher vor allem der AFNOR-Referenzrahmen für frugale KI, das RIA des Collectif GreenIT zur generativen KI, das Rahmendokument von EcoInfo und die Web Sustainability Guidelines des W3C.

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Betroffene Rollen: Projektleitung, Leitung CSR/digitale Nachhaltigkeit

Die [**AFNOR Spec 2314 „Allgemeiner Referenzrahmen für frugale KI“**](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) (Juni 2024, 100 Seiten, kostenlos einsehbar) geht auf eine Initiative des französischen Umweltministeriums zurück und knüpft an das RGESN an. Sie schlägt eine Methode zur Bewertung der Auswirkungen über den gesamten Lebenszyklus und Blätter mit guten Praktiken vor. Sie unterscheidet die **Frugalität** eines KI-Dienstes, die Bedarf und Nutzung hinterfragt, von der **Effizienz** des technischen Systems. 9.1 gehört zur ersten.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Betroffene Rollen: Projektleitung, Data Science

Das [RIA](https://ria.greenit.fr/) des Collectif GreenIT (auf Französisch) stellt für generative KI dieselben Fragen: sie nicht verwenden, wenn sich der Bedarf ohne KI decken lässt, durch Geschäftsregeln, Statistik oder menschliche Unterstützung ([0001](https://ria.greenit.fr/fr/fiches/RIA_0001-envisager-de-se-passer-d-ia), auf Französisch), oder mit einem leichteren Algorithmus ([0002](https://ria.greenit.fr/fr/fiches/RIA_0002-envisager-un-algorithme-plus-leger), auf Französisch). Ihr Validierungsprinzip: keine Funktion mit generativer KI ohne Suche nach einer Alternative.

{{% /tab %}}

{{% tab tabName="EcoInfo (CNRS)" %}}

Betroffene Rollen: Projektleitung, Leitung F&E

Das [Rahmendokument „Umweltbewertung von Projekten mit KI-Methoden“](https://hal.science/hal-03853135) von EcoInfo (CNRS, Fassung vom 15. März 2022) wurde im Auftrag desselben Ministeriums für dessen Projektaufrufe verfasst. Zuerst lässt es die Wahl der KI begründen: Passt sie zum Kontext, und welchen Nutzen und welche Auswirkungen bringt sie im Vergleich zu anderen Methoden? Kündigt ein Projekt einen Umweltnutzen an, lässt es außerdem zwei Szenarien vergleichen, eines ohne KI, eines mit. Danach lässt es die möglichen Effekte des Projekts auflisten: Obsoleszenz, direkte oder indirekte Rebound-Effekte, Veränderungen der Gesellschaft. Für jeden verlangt es eine Gegenmaßnahme und die davon erwartete Wirksamkeit; eine CO2-Kompensation ist keine. Diese Fragen ergänzen die aus dem Tab [„Vor dem Training“](#complement-avant-dentrainer), die den Bedarf betreffen.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Projektleitung, Leitung CSR/digitale Nachhaltigkeit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) machen daraus ein Erfolgskriterium, „{{< lang en >}}Environmental responsibilities{{< /lang >}}“, im Blatt [**„{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies): „{{< lang en >}}Evaluate the need for AI and emerging or disruptive technologies before implementation to avoid unnecessary resource use.{{< /lang >}}“

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 16. Dezember 2026 erneut gelesen.

| Website | Erklärung | Begründung |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht anwendbar | „derzeit keine Verwendung von KI“, für den ganzen Themenbereich |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | Erfüllt | „Die Website enthält keinen Mechanismus des maschinellen Lernens.“ |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Erfüllt | — |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) (auf Französisch) | Themenbereich „Maschinelles Lernen“ zu 100 % (Selbstdiagnose vom Dezember 2025) | — (nur Punktzahl des Themenbereichs) |

**Das Kunstmuseum Nantes** wendet das Kriterium wie vorgesehen an: Ein Dienst ohne maschinelles Lernen erfüllt es, indem er dies angibt.

**DiaLog** erklärt den ganzen Themenbereich für nicht anwendbar. Das stimmt für die Kriterien [9.2](../9-2_methode-apprentissage/) bis [9.7](../9-7_strategie-inference/), die ein Training oder eine Inferenz voraussetzen. 9.1 dagegen gilt „für alle Dienste“: Es ist erfüllt, sobald der Dienst kein ungerechtfertigtes maschinelles Lernen einsetzt.

**compar:IA**, ein Dienst des französischen Kulturministeriums, lässt zwei vorhandene Konversationsmodelle vergleichen und sammelt die Bewertungen der Nutzenden. Er trainiert selbst kein Modell. Seine Bewertungen, als Datensätze veröffentlicht, können anderen zur Feinabstimmung ihrer Modelle dienen (siehe [Kriterium 9.4](../9-4_donnees-apprentissage/)).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Projektleitung

- [Kriterium 1.1](../../strategie/1-1_evaluation-utilite/) (Nutzen): dieselbe Frage, an den gesamten Dienst gestellt;
- [Kriterium 1.2](../../strategie/1-2_cibles-utilisatrices/) (Zielgruppen): die Bedürfnisse, die maschinelles Lernen rechtfertigen oder nicht;
- [Kriterium 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (Auswirkungen der Funktionen): die Nutzenden informieren, wenn eine Funktion aufwendig ist;
- die Kriterien [9.2](../9-2_methode-apprentissage/) und [9.3](../9-3_quantite-entrainement/): die nächsten Schritte, sobald der Bedarf feststeht.

{{% /tab %}}
{{< /tabs >}}
