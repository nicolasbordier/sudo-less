---
weight: 600
title: "9.6 - Model compression"
description: "RGESN criterion 9.6: reduce the size of models by quantisation, distillation or pruning, measure quality before and after, and state the gains obtained in the ecodesign declaration."
icon: "unfold_less"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-31"
draft: false
toc: true
---

---

## Does the digital service use compression techniques for the models used during the training phase?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Algorithms |
| **Criterion** | 9.6 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not include a training phase |
| **Occupations concerned** | Data Scientist, Software architect, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.6/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Compress artificial intelligence models (reduce model complexity) to reduce environmental impact.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Compress models using the following methods:

- sparsification;
- pruning;
- unification;
- local scaling (to limit the impact of quantification);
- batch norm folding (reduce the redundancy of certain parameters);
- quantisation;
- distillation;
- ...

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the digital service justifies the implementation of model compression methods, indicating the realised gains in the digital service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

Compression takes place during or after training, but it is mainly **inference** that benefits from it: a smaller model requires less memory, less computation and often fewer graphics cards, at each use ([criterion 9.7](../9-7_strategie-inference/)).

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Data Scientist

**1. Measure the baseline** before any compression: quality on the test set, model size, response time, memory used.

**2. First try post-training quantisation**, the simplest: 8 bits, then 4 bits. The main deployment tools offer it (PyTorch, ONNX Runtime, llama.cpp, vLLM).

**3. Measure quality at each step**, on the same test set, and stop when it falls below the level of satisfaction from [criterion 9.1](../9-1_necessite-entrainement/).

**4. If the model is still too large**, consider distillation to a smaller model, or pruning. They require additional training, to be measured as under [criterion 9.3](../9-3_quantite-entrainement/).

**5. Document the gains**, as the testing method requires: method, size before and after, quality before and after, and if possible energy per inference.

{{% /tab %}}

{{% tab tabName="The methods" id="Les méthodes" %}}

Occupation(s) concerned: Data Scientist, Software architect

The main methods mentioned by the RGESN:

| Method | Principle |
|---|---|
| Quantisation | Storing and computing parameters with fewer bits: 8 or 4 instead of 16 or 32 |
| Distillation | Training a small “student” model to reproduce the answers of a large “teacher” model |
| Pruning | Removing the connections or neurons that contribute little to the result |
| Sparsification | Forcing a large share of the parameters to zero, so as to compute only the others |
| Batch norm folding | Merging normalisation layers into neighbouring layers, once training is complete |

The RGESN also mentions local scaling, which is used to limit the loss of accuracy due to quantisation. The Collectif GreenIT's RIA includes three of the methods in the table ([“RIA (GreenIT)”](#sources-ria-greenit) tab).

**A published example: distillation.** The authors of [DistilBERT](https://arxiv.org/abs/1910.01108) reduced the size of BERT “by 40%”, while retaining “97% of its language understanding capabilities” and being “60% faster”.

{{% /tab %}}

{{% tab tabName="What quantisation changes" id="Ce que la quantification change" %}}

Occupation(s) concerned: Data Scientist, CSR/digital sustainability manager

**On a small model, tested.** On 16 December 2026, the parameters of the logistic regression from [criterion 9.2](../9-2_methode-apprentissage/) (788,460 coefficients) were stored with fewer bits: as shorter floating-point numbers, then as integers, with one scale per topic to recover the order of magnitude of the original values:

| Parameter format | Model weight | Classification accuracy |
|---|---:|---:|
| Floating point, 64 bits | 6.31 MB | 67.49% |
| Floating point, 32 bits | 3.15 MB | 67.49% |
| Floating point, 16 bits | 1.58 MB | 67.49% |
| Integers, 8 bits | 0.79 MB | 67.46% |
| Integers, 4 bits | 0.39 MB | 64.92% |

With 16 bits, the model weighs four times less, without any loss of accuracy. As 8-bit integers, it weighs eight times less, for 0.03 points of accuracy. With 4 bits, it loses 2.6 points: it is the level of satisfaction from [criterion 9.1](../9-1_necessite-entrainement/) that says whether to stop before that.

**On a large language model, estimated.** According to the [EcoLogits](https://ecologits.ai/latest/) method (version 0.12.0), the number of graphics cards needed depends on the memory occupied by the model. For a model with 70 billion parameters and a response of 400 tokens:

| Quantisation | Model memory | 80 GB cards | Estimated energy per response |
|---|---:|---:|---:|
| 16 bits | 168 GB | 4 | 0.26 Wh |
| 8 bits | 84 GB | 2 | 0.13 Wh |
| 4 bits | 42 GB | 1 | 0.07 Wh |

The estimate only takes the number of cards into account: it says nothing about the quality of the responses, which may drop at 4 bits. This is the loss that needs to be measured.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Occupation(s) concerned: Data Scientist, Software architect

The Collectif GreenIT's [RIA](https://ria.greenit.fr/) (in French), in its factsheet [0021, on compressing models](https://ria.greenit.fr/fr/fiches/RIA_0021-compresser-les-modeles), includes three of the methods mentioned by the RGESN: distillation, pruning and quantisation. Its validation rule: no model used without the value of compressing it having been assessed.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Data Scientist, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) open the guideline [**“Establish responsible practices around AI and emerging or disruptive technologies”**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies) with the use of “suitably sized” data and models. Its “Environmental responsibilities” success criterion asks to “Optimize models and deployment processes for efficiency”: compression is a direct way of doing so.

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

None of the services reviewed trains a model. **compar:IA**, a service by the French Ministry of Culture, uses models trained by others, and does not choose how they are compressed. On the other hand, its [ecodesign declaration](https://arene.comparia.beta.gouv.fr/eco-design) mentions “the presentation of models of different sizes and characteristics”. Comparing a small model with a large one, on the same question, lets users judge whether the difference in size can be seen in the response.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Data Scientist

- [criterion 9.7](../9-7_strategie-inference/) (inference): this is where compression produces its gains;
- [criterion 9.2](../9-2_methode-apprentissage/) (method): a simpler model does not need to be compressed;
- [criterion 9.3](../9-3_quantite-entrainement/) (amount of training): distillation and pruning add a training run.

{{% /tab %}}
{{< /tabs >}}
