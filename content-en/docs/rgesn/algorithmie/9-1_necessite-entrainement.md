---
weight: 100
title: "9.1 - Need for a training phase"
description: "RGESN criterion 9.1: before training a model, check that there is a proven need, try a solution without machine learning or an existing model, and set a sufficient level of satisfaction."
icon: "quiz"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-06"
draft: false
toc: true
---

---

## Has the digital service questioned the need for a training phase to avoid unsubstantiated and unreasonable usage?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Algorithms |
| **Criterion** | 9.1 |
| **Phase** | Exploration |
| **Priority** | Top priority |
| **Difficulty** | Low |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Project leader, R&D manager, CSR/digital sustainability manager, Data Scientist |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.1/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The training (aka learning) phase is based on a digital infrastructure which, in some cases, may require the use of a large volume of data and calculations. Widely used in the field of artificial intelligence, the training phase can consume a great deal of energy and resources. The goal is therefore to reduce the environmental footprint of the learning phase by choosing a method that is adapted and proportionate to the digital service’s characteristics.

It will therefore be necessary to question the need to include a training phase in the digital service. Do not include a training phase if it is not required to improve the service.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Identify target users and their needs (see implementation of criterion 1.2) with regard to the digital service. List the service’s features that are essential to meeting these needs and question whether it is necessary to include a training phase.

Regularly question the hoped-for added value from the training phase: does the addition of a training phase significantly improve the digital service’s ability to meet the needs of its targets? Is the improvement actually noticeable and useful to the user?

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Do not include a training phase until there is proven need for one, and prefer classic research methods or existing, already trained solutions. If necessary, target audiences and associated needs: make available the reference documents that draw on studies, interviews, research, and personas that have enabled the definition of target users and their needs.

Substantiate the link with the service’s features and the reasons for the need (if applicable) to include a training phase in the digital service in the Ecodesign declaration of conformity. If the needs are clearly established, define a sufficient level of satisfaction and choose a proportionate training frequency. Substantiate the addition of a training phase in the service in terms of the added value for the service’s users. The criterion is validated if the service does not include unwarranted learning and therefore follows, in the event of the implementation of a learning phase, the above-mentioned documentation criteria demonstrating the utility of the training phase and that it is proportionate to the needs of these targets and the features concerned.

*Editor's note: the French original asks for a proportionate amount of training (“{{< lang fr >}}quantité d'entraînement{{< /lang >}}”), not a proportionate training frequency.*

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Project leader, R&D manager

**1. Start from documented needs**: the studies, interviews and personas from [criterion 1.2](../../strategie/1-2_cibles-utilisatrices/). The testing method asks for them to be made available.

**2. Write down the value hypothesis** of each machine learning feature: what it improves for the user, and how this will be measured.

**3. First test the alternative without machine learning**, from the [“Before training”](#complement-avant-dentrainer) tab, and measure what it lacks.

**4. Set a sufficient level of satisfaction** before starting: for example, “90% of requests directed to the right department”. It will then set a limit for the method ([criterion 9.2](../9-2_methode-apprentissage/)) and the amount of training ([criterion 9.3](../9-3_quantite-entrainement/)).

**5. Question the need again** at each ecodesign review ([criterion 1.4](../../strategie/1-4_revue-ecoconception/)): is the feature used? Is the improvement noticed?

**6. Document** in the ecodesign declaration. Without machine learning: “The service does not use machine learning.” With it: the link to the needs, the alternative tested and the target level of satisfaction.

{{% /tab %}}

{{% tab tabName="Before training" id="Avant d'entraîner" %}}

Occupation(s) concerned: Project leader, Data Scientist

For each feature that seems to require machine learning, ask the questions in order, and stop at the first positive answer:

| Question | If yes |
|---|---|
| Is the need absent from user research ([criterion 1.2](../../strategie/1-2_cibles-utilisatrices/))? | Do not develop the feature |
| Do a rule, a form or a conventional search meet the need? | Use them |
| Does an already trained model, or an existing service, meet it? | Use it ([criterion 9.3](../9-3_quantite-entrainement/)) |
| Otherwise | Train, with the simplest method that is sufficient ([criterion 9.2](../9-2_methode-apprentissage/)) |

Some examples of alternatives without machine learning:

| Need | Without machine learning |
|---|---|
| Finding a document | A full-text search (that of PostgreSQL, or an engine such as Meilisearch) |
| Directing a request to the right department | A form that asks for the category, or rules based on keywords |
| Answering frequently asked questions | A structured FAQ and its search |
| Spotting inconsistent data | Input checks and business rules |

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

RWEB does not link any factsheet to the Algorithms family, and the GR491 has no family devoted to machine learning. The sources for the Algorithms family are therefore mainly AFNOR's framework on frugal AI, the Collectif GreenIT's RIA, devoted to generative AI, EcoInfo's scoping document and the W3C's Web Sustainability Guidelines.

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

[**AFNOR Spec 2314, “General framework for frugal AI”**](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) (June 2024, 100 pages, free to consult) stems from an initiative by the French ministry for the ecological transition, as a continuation of the RGESN. Published by AFNOR, the French standards body, it proposes a method for assessing impacts over the whole life cycle and best practice factsheets. It distinguishes the **frugality** of an AI service, which questions the need and the use, from the **efficiency** of the technical system. 9.1 relates to the former.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Occupation(s) concerned: Project leader, Data Scientist

The Collectif GreenIT's [RIA](https://ria.greenit.fr/) (in French) asks the same questions for generative AI: do not use it if the need can be met without AI, through business rules, statistics or human assistance ([0001](https://ria.greenit.fr/fr/fiches/RIA_0001-envisager-de-se-passer-d-ia)), or with a lighter algorithm ([0002](https://ria.greenit.fr/fr/fiches/RIA_0002-envisager-un-algorithme-plus-leger)). Their validation rule: no generative AI feature without a search for an alternative.

{{% /tab %}}

{{% tab tabName="EcoInfo (CNRS)" %}}

Occupation(s) concerned: Project leader, R&D manager

The [scoping document on the environmental assessment of projects involving AI methods](https://hal.science/hal-03853135) (in French) by EcoInfo (CNRS, the French National Centre for Scientific Research, version of 15 March 2022) was written at the request of the same ministry, for its calls for projects. It first asks for the choice of AI to be justified: is it suited to the context, and what benefits and impacts does it bring compared with other methods? When a project claims an environmental benefit, it also asks for two scenarios to be compared, one without AI, the other with it. It then asks for the possible effects of the project to be listed: obsolescence, direct or indirect rebound effects, transformations of society. For each one, it asks for a countermeasure and the effectiveness expected from it; carbon offsetting is not one. These questions complement those in the [“Before training”](#complement-avant-dentrainer) tab, which are about the need.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) make this a success criterion, “Environmental responsibilities”, in the guideline [**“Establish responsible practices around AI and emerging or disruptive technologies”**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies): “Evaluate the need for AI and emerging or disruptive technologies before implementation to avoid unnecessary resource use.”

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed on 16 December 2026.

| Site | Declaration | Justification |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not applicable | “no use of AI at present”, for the whole family |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validated | “The site does not include any machine learning mechanism.” |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validated | — |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) | “Machine learning” family at 100% (self-assessment of December 2025) | — (family score only) |

**Musée d'arts de Nantes** (Nantes Métropole) applies the criterion as intended: a service without machine learning validates it, by saying so.

**DiaLog** (beta.gouv.fr) declares the whole family not applicable. This is right for criteria [9.2](../9-2_methode-apprentissage/) to [9.7](../9-7_strategie-inference/), which presuppose training or inference. 9.1, however, is “applicable to all services”: it is validated as long as the service does not use unjustified machine learning.

**compar:IA**, a service by the French Ministry of Culture, has users compare two existing conversational models and collects their votes. It does not train any model itself. Its votes, published as datasets, can be used by others to fine-tune their models (see [criterion 9.4](../9-4_donnees-apprentissage/)).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Project leader

- [criterion 1.1](../../strategie/1-1_evaluation-utilite/) (utility): the same question, asked about the whole service;
- [criterion 1.2](../../strategie/1-2_cibles-utilisatrices/) (target users): the needs that justify, or do not justify, machine learning;
- [criterion 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (impacts of features): inform users when a feature is costly;
- criteria [9.2](../9-2_methode-apprentissage/) and [9.3](../9-3_quantite-entrainement/): the next steps, once the need is established.

{{% /tab %}}
{{< /tabs >}}
