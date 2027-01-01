---
weight: 300
title: "9.3 - Limiting the amount of training"
description: "RGESN criterion 9.3: reuse a pre-trained model, only fine-tune what is necessary, measure the energy of each training run against its accuracy, and train where electricity is low-carbon."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-06"
draft: false
toc: true
---

---

## Has the digital service implemented mechanisms for limiting the amount of training needed for it to operate?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Algorithms |
| **Criterion** | 9.3 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | High |
| **Applicability** | N/A if the digital service does not include a training phase |
| **Occupations concerned** | Project leader, Data Scientist, Software architect, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Limit the training phase used by the digital service by choosing existing and pre-trained models. Avoid overtraining by controlling the chosen mechanism’s energy consumption.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Use a model that has already been trained or, failing that, fine-tune a pre-trained model.

Implement tools to produce resource consumption metrics (CPU/GPU/TPU/energy, etc.) and correlate them with quality metrics (accuracy, etc.) to limit consumption to only what is strictly necessary. Ensure the use of efficient CPUs, GPUs and TPUs, whose geographical location is consistent with their operation, and which minimises their environmental footprint (in particular, in a country with the lowest possible carbon intensity).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Before designing the service, make a state of the art of existing models that may be similar to the targeted feature. Use a pre-trained model, if necessary by adding supplementary components (fine-tuning). If the service does not use a pre-existing model (already trained or pre-trained), substantiate how the use case is different from what exists in the state of the art in the service’s Ecodesign declaration of conformity. In addition, to validate the criterion, the service should have set up indicator monitoring for training phase functions’ resource consumption and quality, to ensure optimisation of the amount of training underlying the service’s operation.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Data Scientist

**1. Estimate before starting.** [EcoInfo's scoping document](https://hal.science/hal-03853135) (in French) on AI projects (2022) provides the elements: order of magnitude of the number of parameters, number of training runs planned over the whole life of the service and number of times the model will be run (a range is enough), hours of computation on processors and graphics cards, PUE and location of the data centre. The calculation is simple: the energy is that of the processor, graphics card and memory, multiplied by the PUE; the emissions are this energy multiplied by the emission factor of electricity, which depends on place and time. The [Green Algorithms](https://calculator.green-algorithms.org/) calculator does this calculation online, and adds a share of hardware manufacturing, which CodeCarbon does not count. The document points out that the leanness of a service does not lie in the efficiency of a single computation, but in this efficiency multiplied by total use: hence the value of also counting retraining ([criterion 9.5](../9-5_frequence-reentrainement/)).

**2. Measure each training run** and compare it with its quality. With CodeCarbon:

```python
from codecarbon import OfflineEmissionsTracker

# output_methods=[]: no CSV file
tracker = OfflineEmissionsTracker(country_iso_code="FRA", output_methods=[])
tracker.start()
model.fit(X_train, y_train)
emissions = tracker.stop()                              # kgCO2eq
energy = tracker.final_emissions_data.energy_consumed   # kWh
accuracy = model.score(X_test, y_test)
```

Tested on 16 December 2026 with CodeCarbon 3.3.3 (see [criterion 9.2](../9-2_methode-apprentissage/)), which replaces the former `save_to_file` parameter with `output_methods`. Without read access to the processor's RAPL counters (`/sys/class/powercap`), CodeCarbon falls back on an estimate based on processor load, and says so in its log, with the command that grants this access. To obtain a measurement, it must be granted.

**3. Stop training when quality no longer improves.** Most libraries allow this: `early_stopping=True` in scikit-learn, the `EarlyStopping` callback in Keras. Training is interrupted as soon as the score on a validation set stops improving.

**4. Plot the accuracy–energy curve** of successive trials: beyond a certain point, each point of accuracy costs much more energy than the previous one. The level of satisfaction from [criterion 9.1](../9-1_necessite-entrainement/) indicates where to stop.

**5. Choose where and when to train**: in a country with low-carbon electricity ([criterion 8.6](../../hebergement/8-6_localisation/)), on recent and well-used hardware, and when the grid is least carbon-intensive for training that can wait ([criterion 8.10](../../hebergement/8-10_decalage-asynchrone/)).

**6. Document** in the ecodesign declaration: the starting model, what was trained, the energy and accuracy obtained.

{{% /tab %}}

{{% tab tabName="Reusing rather than training" id="Réutiliser plutôt qu'entraîner" %}}

Occupation(s) concerned: Data Scientist, Software architect

From the least to the most costly:

| Approach | What is trained |
|---|---|
| Pre-trained model used as is | Nothing |
| Partial fine-tuning (LoRA, last layers) | A small part of the parameters |
| Full fine-tuning of a pre-trained model | All the parameters, from a starting point |
| Training from scratch | All the parameters, from random values |

**The state of the art is consulted before designing**, as the testing method requires: catalogues of models by task (the Hugging Face Hub, for example), articles and models published by the community. Other catalogues are mentioned in the [“RIA (GreenIT)”](#sources-ria-greenit) tab.

**Partial fine-tuning changes the order of magnitude.** For GPT-3, the authors of [LoRA](https://arxiv.org/abs/2106.09685) state that the method “can reduce the number of trainable parameters by 10,000 times and the GPU memory requirement by 3 times”, compared with full fine-tuning.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Occupation(s) concerned: Data Scientist, CSR/digital sustainability manager

[AFNOR Spec 2314](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) proposes a method for assessing impacts over the whole life cycle of the AI service, including training: this is the framework for the indicators that 9.3 asks to monitor.

Mistral AI applied it to its Mistral Large 2 model, in a [life cycle analysis](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai/) published on 22 July 2025. The study was carried out with Carbone 4 and the support of ADEME, the French agency for ecological transition, and reviewed by the consultancies Resilio and Hubblo. It quantifies the footprint of Mistral Large 2 in January 2025, “after 18 months of usage”: 20.4 ktCO2eq, 281,000 m³ of water consumed and 660 kg of antimony equivalent. This total covers the whole life cycle of the model at that date, including hardware manufacturing; training and inference together account for 85.5% of its emissions, without the share of each being published. The publisher considers three indicators essential: the absolute impact of training, the marginal impact of each inference ([criterion 9.7](../9-7_strategie-inference/)), and the share of inference in the impact of the whole life cycle, which shows whether the training is sufficiently amortised.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Occupation(s) concerned: Data Scientist, Software architect

The Collectif GreenIT's [RIA](https://ria.greenit.fr/) (in French) makes this its factsheet [0018, on using already trained models](https://ria.greenit.fr/fr/fiches/RIA_0018-utiliser-des-modeles-deja-entraines): no model developed without first searching for an already trained model that meets the need. It mentions the model catalogues of Kaggle, Hugging Face and TensorFlow.

It also links its factsheet 0019 to 9.3, on the criteria that justify retraining, which relates more to [criterion 9.5](../9-5_frequence-reentrainement/).

{{% /tab %}}

{{% tab tabName="What the law requires" id="Ce que la loi impose" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

Since 2 August 2025, the European [Artificial Intelligence Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689) (Regulation (EU) 2024/1689) has required providers of general-purpose AI models to draw up technical documentation that includes “the computational resources used to train the model” and the “known or estimated energy consumption of the model” (Article 53 and Annex XI). If it is unknown, the energy consumption “may be based on information about computational resources used”.

This documentation is provided, on request, to the AI Office and national authorities; it is not public. Models published under a free and open-source licence, including their weights, are exempt, unless they present a systemic risk. A service that uses or fine-tunes an existing model is generally not concerned: according to the [European Commission's guidelines](https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-gpai-providers) (July 2025), those who fine-tune a model only become its provider if the fine-tuning uses more than a third of the compute of the initial training. For the others, the monitoring that 9.3 asks for is still a voluntary approach.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Data Scientist, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026), in the guideline [**“Establish responsible practices around AI and emerging or disruptive technologies”**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), ask to “Optimize models and deployment processes for efficiency” and to measure impacts “throughout their lifecycle”, including those of third parties, with “credible estimates” in the absence of direct data.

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

**compar:IA**, a service by the French Ministry of Culture, illustrates the first row of the table in the [“Reusing rather than training”](#complement-reutiliser-plutot-quentrainer) tab: it does not train any model and calls on existing ones. Its [ecodesign declaration](https://arene.comparia.beta.gouv.fr/eco-design) acknowledges a limitation: the impact of training these models, carried out by their publishers, cannot be measured directly.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Data Scientist

- [criterion 9.2](../9-2_methode-apprentissage/) (method): the simplest method first;
- [criterion 9.4](../9-4_donnees-apprentissage/) (data): less data also means less training;
- [criterion 9.5](../9-5_frequence-reentrainement/) (retraining): each new training run goes through the same measurement;
- [criterion 8.10](../../hebergement/8-10_decalage-asynchrone/) (deferred processing): training is an asynchronous computation.

{{% /tab %}}
{{< /tabs >}}
