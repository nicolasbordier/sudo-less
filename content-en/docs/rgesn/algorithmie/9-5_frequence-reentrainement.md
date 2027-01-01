---
weight: 500
title: "9.5 - Model retraining frequency"
description: "RGESN criterion 9.5: trigger retraining on a measured signal (drop in quality, data drift, user feedback, legal constraint) rather than on a fixed schedule, and document these conditions."
icon: "event_repeat"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Does the digital service optimise model updates and retraining according to its own needs and those of target users?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Algorithms |
| **Criterion** | 9.5 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not include a training phase |
| **Occupations concerned** | Project leader, Data Scientist, Product marketing manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.5/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The goal is to examine the frequency of updates and retraining of the models underlying the digital service with respect to the service’s actual needs (in terms of quality and verifiability) and the needs of its target users. Each update and new training consumes resources and generates greenhouse gas emissions.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Establish the parameters for triggering model retraining at the service design stage. These parameters will have to take into account the actual needs of the service and the users, particularly in terms of quality, reliability and verifiability. Analyse digital service usage data to continuously adjust model update needs. Take into account user feedback, technological developments and changes in the competitive environment to determine the optimal frequency for updates and retraining. Minimise the retraining of the service's algorithmic models as much as possible.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Set the conditions for triggering the retraining or updating of the service's algorithmic models based on the actual needs of the service and its users, and possible legal constraints. Minimise the frequency of these operations as part of a sustainability strategy. Document these parameters and the choices made in the service’s Ecodesign declaration of conformity, substantiating the consideration of ecodesign principles. The criterion is validated if it is demonstrated that the frequency of retraining is proportionate to the needs of the service and its target users, and is minimised as much as possible by the ongoing monitoring of indicators (performance, satisfaction and resource consumption).

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Data Scientist, Project leader

**1. Build up a control sample**: a few hundred recent inputs, labelled and regularly renewed. This is what shows whether the model is deteriorating.

**2. Write down the trigger conditions**, following the table in the [“Triggering on a signal”](#complement-declencher-sur-un-signal) tab, with their thresholds, before going into production.

**3. Monitor the three families of indicators** mentioned by the testing method: performance (accuracy on the sample), satisfaction (feedback, corrections) and consumption (energy of each training run, measured for example with [CodeCarbon](https://github.com/mlco2/codecarbon) as under [criterion 9.3](../9-3_quantite-entrainement/)).

**4. Prefer fine-tuning to full retraining** when a signal is triggered: the model learns the new data, with a sample of the old data so as not to forget what it knew. For a pre-trained neural network, [LoRA](https://arxiv.org/abs/2106.09685), available in Hugging Face's [PEFT](https://github.com/huggingface/peft) library, only trains a small part of the parameters: for GPT-3, its authors report 10,000 times fewer trainable parameters and 3 times less GPU memory than full fine-tuning.

**5. Schedule training at the right time**, when electricity is low-carbon ([criterion 8.10](../../hebergement/8-10_decalage-asynchrone/)).

**6. Document** in the ecodesign declaration: the trigger conditions, the thresholds, and the date and reason of the latest retraining runs.

{{% /tab %}}

{{% tab tabName="Triggering on a signal" id="Déclencher sur un signal" %}}

Occupation(s) concerned: Data Scientist, Product marketing manager

Retraining “every month” is triggered even when the model still works. The RGESN, on the contrary, asks for **trigger conditions**, set from the design stage. An example, to be adapted:

| Signal | Measurement | Trigger threshold |
|---|---|---|
| Drop in quality | Accuracy on a recent sample, labelled every month | Below the level of satisfaction from [criterion 9.1](../9-1_necessite-entrainement/) |
| Data drift | Share of inputs unknown to the model: new terms, new categories | Above a share set at the design stage, 10% for example |
| User feedback | Error reports, manual correction rate | Lasting increase over several weeks |
| Legal constraint | New regulations, data to be withdrawn | As soon as it applies |

A **technological development**, such as the publication of a new model, is only a signal if it brings a measured gain on one of these rows. The [“RIA (GreenIT)”](#sources-ria-greenit) tab suggests other triggers.

**The product marketing manager** has a role here, because competitive pressure encourages more frequent updates. The RGESN mentions it among the factors to be considered, but asks to minimise the frequency: a new version must bring a gain that users notice.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Occupation(s) concerned: Data Scientist, Product marketing manager

The Collectif GreenIT's [RIA](https://ria.greenit.fr/) (in French) suggests similar triggers in its factsheet [0019, on defining strict criteria to justify retraining](https://ria.greenit.fr/fr/fiches/RIA_0019-definir-des-criteres-stricts-justifiant-un-reentrainement): data of much better quality, user feedback, new audiences or new features. Its validation rule: no training without its return on investment having been assessed. It links this factsheet to criterion 9.3, but it relates to 9.5.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Project leader, Data Scientist

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) set a similar rule for data, in the guideline [**“Define the frequency of data refreshes”**](https://www.w3.org/TR/web-sustainability-guidelines/#define-the-frequency-of-data-refreshes): set the refresh rate “based on user needs, accuracy requirements, and resource efficiency”. 9.5 applies the same logic to models.

In the guideline [**“Establish responsible practices around AI and emerging or disruptive technologies”**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), the “Environmental responsibilities” criterion asks to measure impacts “throughout their lifecycle”: each retraining run is part of it.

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

None of the services reviewed trains or retrains a model. **compar:IA**, a service by the French Ministry of Culture, asks itself the same question for the list of models it offers: its [ecodesign declaration](https://arene.comparia.beta.gouv.fr/eco-design) mentions “the selection and monitoring of the models offered” among its actions.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Data Scientist

- [criterion 9.3](../9-3_quantite-entrainement/) (amount of training): each retraining run is measured like the first one;
- [criterion 9.4](../9-4_donnees-apprentissage/) (data): fine-tuning only needs new or corrected data, and a sample of the old data;
- [criterion 8.10](../../hebergement/8-10_decalage-asynchrone/) (deferred processing): retraining can almost always wait a few hours.

{{% /tab %}}
{{< /tabs >}}
