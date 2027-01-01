---
weight: 200
title: "9.2 - Sparsamste Lernmethode"
description: "Kriterium 9.2 des RGESN: mit der einfachsten Lernmethode beginnen, ihre Genauigkeit und ihre Kosten messen und nur dann zu einem komplexeren Modell übergehen, wenn der Gewinn belegt ist."
icon: "scatter_plot"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-30"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst eine Lernphase, deren Komplexität minimiert ist und im Verhältnis zur tatsächlichen Nutzung des Dienstes steht?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Algorithmik |
| **Kriterium** | 9.2 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Trainingsphase umfasst |
| **Betroffene Rollen** | Projektleitung, Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.2/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Wahl der Lernmethode für den digitalen Dienst hinterfragen und die sparsamste Trainingsmethode wählen, die für die Nutzung des Dienstes geeignet und verhältnismäßig ist.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Sich für Sparsamkeit entscheiden und einfache Methoden wie eine Regression oder andernfalls einfache neuronale Netze gegenüber Deep-Learning-Technologien bevorzugen, die mehr Rechenressourcen verbrauchen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Den Verbrauch an Energie und Hardwareressourcen der vom digitalen Dienst verwendeten Trainingsmethode prüfen: Diese muss getestet oder als arm an Energie- und Ressourcenverbrauch anerkannt sein.

Beruht der Dienst nicht auf Regressionsmethoden oder anderen wenig aufwendigen Methoden ({{< lang en >}}low-complex, low-cost{{< /lang >}}), in der Ökodesign-Erklärung des Dienstes den Bedarf an verbrauchsintensiveren Methoden begründen, mit einem Verweis auf einen Stand der Technik, der die Notwendigkeit komplexerer Methoden für den Anwendungsfall darlegt.

Das Kriterium ist erfüllt, wenn die gewählte Lernmethode nach dem Stand der Technik und den Eigenschaften des Dienstes die sparsamste verfügbare Alternative ist und wenn diese Entscheidungen in der zugehörigen Ökodesign-Erklärung dokumentiert und von einem Dritten überprüfbar sind.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Data Science, Softwarearchitektur

**1. Einen einfachen Bezugspunkt schaffen**: logistische oder lineare Regression, Naive Bayes, Entscheidungsbaum. Er lässt sich auf einem gewöhnlichen Computer in wenigen Sekunden trainieren.

**2. Mit dem Zufriedenheitsniveau vergleichen**, das in [Kriterium 9.1](../9-1_necessite-entrainement/) festgelegt wurde. Erreicht der Bezugspunkt es, aufhören.

**3. Die Komplexität stufenweise erhöhen**: Random Forest, kleines Netz, dann Deep Learning. Bei jeder Stufe die gewonnene Genauigkeit und die aufgewendete Energie messen, zum Beispiel mit CodeCarbon ([Kriterium 9.3](../9-3_quantite-entrainement/)).

**4. Die Tabelle der Versuche aufbewahren**, wie die aus dem Tab [„Ein Test: einfaches Verfahren oder neuronales Netz“](#complement-un-test-simple-ou-reseau-de-neurones): Methode, Genauigkeit, Dauer, Energie. Sie macht die Entscheidung „von einem Dritten überprüfbar“, wie es die Prüfmethode verlangt.

**5. In der Ökodesign-Erklärung dokumentieren**: die gewählte Methode, die getesteten Alternativen und den Verweis auf den Stand der Technik, falls die Methode komplex ist.

{{% /tab %}}

{{% tab tabName="Ein Test: einfaches Verfahren oder neuronales Netz" id="Un test : simple ou réseau de neurones" %}}

Betroffene Rollen: Data Science

Getestet am 16. Dezember 2026 mit scikit-learn 1.10.0 am öffentlichen Datensatz **20 Newsgroups**, ohne Header, Signaturen und Zitate der Nachrichten. Es geht darum, Nachrichten 20 Themen zuzuordnen: 11 314 Trainingstexte, 7532 Testtexte, dargestellt durch die 39 423 Begriffe, die in mindestens zwei Texten vorkommen (TF-IDF). Die Genauigkeit ist der Anteil der richtig zugeordneten Testnachrichten. Die Energie ist die Schätzung von CodeCarbon 3.3.3 anhand der Auslastung eines Prozessors AMD Ryzen 7 7735HS.

| Methode | Genauigkeit | Training | Geschätzte Energie |
|---|---:|---:|---:|
| Naive Bayes (ComplementNB) | **71,4 %** | weniger als 0,1 s | weniger als 0,001 Wh |
| Logistische Regression | 67,5 % | 10 s | 0,2 Wh |
| Neuronales Netz (eine verborgene Schicht mit 256 Neuronen, vorzeitiges Beenden) | 71,0 % | 140 s | 1,4 Wh |

**Die einfachste Methode ist hier die genaueste.** Das neuronale Netz braucht mehr als tausendmal so viel Zeit wie Naive Bayes, bei etwas geringerer Genauigkeit, und siebenmal so viel Energie wie die logistische Regression. Diese, aufwendiger als Naive Bayes, ist die ungenaueste der drei: Erst die Messung erlaubt es, die Methoden zu ordnen.

Das Ergebnis hängt vom Datensatz ab: Bei Bildern oder langen, mehrdeutigen Texten kann ein Netz besser abschneiden. Genau das muss die Messung zeigen, bevor die Wahl fällt.

Das Skript des Tests, um ihn zu wiederholen oder an andere Daten anzupassen:

```python
import time
from codecarbon import OfflineEmissionsTracker
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import ComplementNB
from sklearn.neural_network import MLPClassifier

ohne = ("headers", "footers", "quotes")      # Header, Signaturen, Zitate
training = fetch_20newsgroups(subset="train", remove=ohne)
test = fetch_20newsgroups(subset="test", remove=ohne)
tfidf = TfidfVectorizer(min_df=2)            # Begriffe, die in mindestens zwei Texten vorkommen
X, X_test = tfidf.fit_transform(training.data), tfidf.transform(test.data)

for modell in (ComplementNB(), LogisticRegression(max_iter=1000),
               MLPClassifier(hidden_layer_sizes=(256,), early_stopping=True, random_state=0)):
    tracker = OfflineEmissionsTracker(country_iso_code="FRA", output_methods=[], log_level="warning")
    tracker.start()
    beginn = time.perf_counter()
    modell.fit(X, training.target)
    dauer = time.perf_counter() - beginn
    tracker.stop()
    print(type(modell).__name__, f"{modell.score(X_test, test.target):.1%}", f"{dauer:.1f} s",
          f"{tracker.final_emissions_data.energy_consumed * 1000:.3f} Wh")
```

Dauer und Energie schwanken von Lauf zu Lauf und von Rechner zu Rechner; die Genauigkeiten dagegen sind immer identisch.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Betroffene Rollen: Data Science, Softwarearchitektur

Die [AFNOR Spec 2314](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) behandelt 9.2 unter dem Blickwinkel der **Effizienz** des Systems: bei gleichem Bedarf das Modell, das am wenigsten verbraucht.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Betroffene Rollen: Data Science, Projektleitung

Das [RIA](https://ria.greenit.fr/) des Collectif GreenIT (auf Französisch) stellt in seinem Blatt [0002 „Keine generative KI verwenden, wenn sich der Bedarf mit einem leichteren Algorithmus decken lässt“](https://ria.greenit.fr/fr/fiches/RIA_0002-envisager-un-algorithme-plus-leger) (auf Französisch) fest, dass klassische Geschäftsregeln oder andere Methoden des maschinellen Lernens oft wirksamer sind. Es stützt sich auf die Studie von Luccioni et al., die im Tab [„Stand der Technik“](#sources-letat-de-lart) vorgestellt wird. Sein Validierungsprinzip: keine Funktion mit generativer KI ohne Suche nach einer technischen Alternative.

{{% /tab %}}

{{% tab tabName="Stand der Technik" id="L'état de l'art" %}}

Betroffene Rollen: Data Science

Die Prüfmethode verlangt, jede komplexe Methode mit „einem Stand der Technik“ zu begründen. Eine Studie beantwortet die Frage für die großen Modelle.

In [**„{{< lang en >}}Power Hungry Processing: Watts Driving the Cost of AI Deployment?{{< /lang >}}“**](https://arxiv.org/abs/2311.16863) (FAccT 2024) haben Alexandra Sasha Luccioni, Yacine Jernite und Emma Strubell die Energie von 1000 Inferenzen bei zahlreichen Aufgaben gemessen. Ihr Ergebnis: Generative Mehrzweckarchitekturen sind „{{< lang en >}}orders of magnitude more expensive than task-specific systems{{< /lang >}}“, „{{< lang en >}}even when controlling for the number of model parameters{{< /lang >}}“.

Um Texte zu klassifizieren, Informationen zu extrahieren oder ein Thema zu erkennen, ist ein spezialisiertes Modell also der Ausgangspunkt. Ein großes generatives Modell, das für eine einfache Aufgabe trainiert oder feinabgestimmt wird, muss belegen, was es zusätzlich bringt.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Data Science, Softwarearchitektur

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen im Blatt [**„{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies): „{{< lang en >}}Prioritize approaches that minimize negative environmental impacts{{< /lang >}}“.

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

Keiner der erfassten Dienste trainiert ein Modell: Das Kriterium gilt nicht. compar:IA veröffentlicht nur die Punktzahl des Themenbereichs, ohne Einzelheiten pro Kriterium. Der Test aus dem Tab [„Ein Test: einfaches Verfahren oder neuronales Netz“](#complement-un-test-simple-ou-reseau-de-neurones) zeigt das Vorgehen, das von einem Dienst erwartet wird, der eines trainieren würde.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Data Science

- [Kriterium 9.1](../9-1_necessite-entrainement/) (Notwendigkeit): das Zufriedenheitsniveau, das die Wahl begrenzt;
- [Kriterium 9.3](../9-3_quantite-entrainement/) (Trainingsmenge): den Verbrauch jedes Versuchs messen;
- [Kriterium 9.7](../9-7_strategie-inference/) (Inferenz): Ein einfaches Modell kostet auch bei jeder Nutzung weniger.

{{% /tab %}}
{{< /tabs >}}
