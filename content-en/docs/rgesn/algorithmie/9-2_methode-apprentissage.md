---
weight: 200
title: "9.2 - The leanest learning method"
description: "RGESN criterion 9.2: start with the simplest learning method, measure its accuracy and cost, and only move on to a more complex model if the gain is proven."
icon: "scatter_plot"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-30"
draft: false
toc: true
---

---

## Does the digital service use a training phase with a minimised level of complexity proportionate to the actual use of the service?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Algorithms |
| **Criterion** | 9.2 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not include a training phase |
| **Occupations concerned** | Project leader, Data Scientist, Software architect, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The aim is to question the choice of training method used for the digital service and to choose the one that is the most frugal, adequate and proportionate to the use of the service.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Choose frugality by favouring simple methods, such as regression or, failing that, simple neural networks, over deep learning technologies that consume more computing resources.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verify the energy and hardware resources consumed by the digital service’s training method, which must be tested or recognised as low in energy and resource consumption.

If the service is not based on regression or other inexpensive methods (low-complex, low-cost), substantiate the need for more energy-intensive methods in the Ecodesign declaration of conformity by referencing a state of the art detailing the target use case’s need for more complex methods.

The criterion is validated if the choice of the learning method is the most sustainable alternative available according to the state of the art and the service’s characteristics, and if these choices are documented in the associated Ecodesign declaration of conformity and auditable by a third party.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Data Scientist, Software architect

**1. Establish a simple baseline**: logistic or linear regression, Naive Bayes, decision tree. It is trained in a few seconds on an ordinary computer.

**2. Compare with the level of satisfaction** set under [criterion 9.1](../9-1_necessite-entrainement/). If the baseline reaches it, stop.

**3. Increase complexity in stages**: random forest, small network, then deep learning. At each stage, measure the accuracy gained and the energy spent, with CodeCarbon for example ([criterion 9.3](../9-3_quantite-entrainement/)).

**4. Keep the table of trials**, like the one in the [“A test: simple method or neural network”](#complement-un-test-simple-ou-reseau-de-neurones) tab: method, accuracy, duration, energy. It makes the choice “auditable by a third party”, as the testing method requires.

**5. Document** in the ecodesign declaration: the method chosen, the alternatives tested and the state-of-the-art reference if the method is complex.

{{% /tab %}}

{{% tab tabName="A test: simple method or neural network" id="Un test : simple ou réseau de neurones" %}}

Occupation(s) concerned: Data Scientist

Tested on 16 December 2026 with scikit-learn 1.10.0, on the public **20 Newsgroups** dataset, without the headers, signatures and quotes in the messages. The task is to classify messages into 20 topics: 11,314 training texts, 7,532 test texts, represented by the 39,423 terms present in at least two texts (TF-IDF). Accuracy is the share of test messages classified correctly. Energy is the estimate by CodeCarbon 3.3.3, based on the load of an AMD Ryzen 7 7735HS processor.

| Method | Accuracy | Training | Estimated energy |
|---|---:|---:|---:|
| Naive Bayes (ComplementNB) | **71.4%** | less than 0.1 s | less than 0.001 Wh |
| Logistic regression | 67.5% | 10 s | 0.2 Wh |
| Neural network (one hidden layer of 256, early stopping) | 71.0% | 140 s | 1.4 Wh |

**The simplest method is the most accurate here.** The neural network takes more than a thousand times longer than Naive Bayes, for slightly lower accuracy, and seven times more energy than logistic regression. The latter, more costly than Naive Bayes, is the least accurate of the three: only measurement makes it possible to rank the methods.

The result depends on the dataset: on images or long, ambiguous texts, a network may do better. This is precisely what the measurement must show, before making a choice.

The test script, to repeat it or adapt it to other data:

```python
import time
from codecarbon import OfflineEmissionsTracker
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import ComplementNB
from sklearn.neural_network import MLPClassifier

without = ("headers", "footers", "quotes")   # headers, signatures, quotes
train = fetch_20newsgroups(subset="train", remove=without)
test = fetch_20newsgroups(subset="test", remove=without)
tfidf = TfidfVectorizer(min_df=2)            # terms present in at least two texts
X, X_test = tfidf.fit_transform(train.data), tfidf.transform(test.data)

for model in (ComplementNB(), LogisticRegression(max_iter=1000),
              MLPClassifier(hidden_layer_sizes=(256,), early_stopping=True, random_state=0)):
    tracker = OfflineEmissionsTracker(country_iso_code="FRA", output_methods=[], log_level="warning")
    tracker.start()
    start = time.perf_counter()
    model.fit(X, train.target)
    duration = time.perf_counter() - start
    tracker.stop()
    print(type(model).__name__, f"{model.score(X_test, test.target):.1%}", f"{duration:.1f} s",
          f"{tracker.final_emissions_data.energy_consumed * 1000:.3f} Wh")
```

Duration and energy vary from one run and one machine to another; accuracy figures, on the other hand, are reproduced identically.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Occupation(s) concerned: Data Scientist, Software architect

[AFNOR Spec 2314](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) approaches 9.2 from the angle of the **efficiency** of the system: for the same need, the model that consumes the least.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Occupation(s) concerned: Data Scientist, Project leader

The Collectif GreenIT's [RIA](https://ria.greenit.fr/) (in French), in its factsheet [0002, on not using generative AI if a lighter algorithm can meet the need](https://ria.greenit.fr/fr/fiches/RIA_0002-envisager-un-algorithme-plus-leger), notes that conventional business rules or other machine learning methods are often more efficient. It is based on the study by Luccioni et al. presented in the [“The state of the art”](#sources-letat-de-lart) tab. Its validation rule: no generative AI feature without a search for a technical alternative.

{{% /tab %}}

{{% tab tabName="The state of the art" id="L'état de l'art" %}}

Occupation(s) concerned: Data Scientist

The testing method asks for any complex method to be justified by “a state of the art”. One study answers the question for large models.

In [**“Power Hungry Processing: Watts Driving the Cost of AI Deployment?”**](https://arxiv.org/abs/2311.16863) (FAccT 2024), Alexandra Sasha Luccioni, Yacine Jernite and Emma Strubell measured the energy of 1,000 inferences on many tasks. Their conclusion: multi-purpose generative architectures are “orders of magnitude more expensive than task-specific systems”, “even when controlling for the number of model parameters”.

To classify texts, extract information or detect a topic, a specialised model is therefore the starting baseline. A large generative model, trained or fine-tuned for a simple task, must prove what more it brings.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Data Scientist, Software architect

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026), in the guideline [**“Establish responsible practices around AI and emerging or disruptive technologies”**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), ask to “Prioritize approaches that minimize negative environmental impacts”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed on 16 December 2026.

| Site | Declaration |
|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not applicable |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Not applicable |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not applicable |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) | “Machine learning” family at 100% (self-assessment of December 2025) |

None of the services reviewed trains a model: the criterion does not apply. compar:IA, a service by the French Ministry of Culture, only publishes the family score, without details for each criterion. The test in the [“A test: simple method or neural network”](#complement-un-test-simple-ou-reseau-de-neurones) tab shows the approach expected of a service that would train one.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Data Scientist

- [criterion 9.1](../9-1_necessite-entrainement/) (need): the level of satisfaction that sets a limit for the choice;
- [criterion 9.3](../9-3_quantite-entrainement/) (amount of training): measure the consumption of each trial;
- [criterion 9.7](../9-7_strategie-inference/) (inference): a simple model also costs less at each use.

{{% /tab %}}
{{< /tabs >}}
