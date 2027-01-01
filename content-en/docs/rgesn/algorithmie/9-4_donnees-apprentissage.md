---
weight: 400
title: "9.4 - Training data limited to what is necessary"
description: "RGESN criterion 9.4: reuse existing datasets, measure the amount of data that is really useful with a learning curve, and apply caching, compression and retention periods to training data."
icon: "dataset"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-31"
draft: false
toc: true
---

---

## Does the digital service limit the amount of data used for the training phase to what is strictly necessary?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Algorithms |
| **Criterion** | 9.4 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not include a training phase |
| **Occupations concerned** | Data Scientist, Software architect, CSR/digital sustainability manager, Data protection manager, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The goal is to question the data collected and to minimise the environmental impacts associated with their collection and processing for the training phase, by favouring existing data and by limiting the collection of new data. As highlighted in the CNIL report “Data, Footprint and Liberties” (2023), certain imperatives of respect for private life and eco-design objectives are aligned. This criterion is relevant for the learning phase, which is most often characterised by a high obsolescence of the databases used.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Ensure that existing data (including royalty-free data) is reused whenever possible to limit the collection of new data and the incremental computing power required for data analysis. Compare the environmental footprint created by the acquisition of new storage equipment versus that of systematically downloading data when necessary.

Be sure to limit the capture of new data for the learning phase.

Apply criteria 7.1 and 7.2 for setting up a caching, compression, and management policy for data in the training phase.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Use existing databases to train the digital service. Verify that data collection is minimised and list the methods implemented in the digital service’s Ecodesign declaration of conformity.

Verify the implementation of criteria 7.1 and 7.2 for the implementation of a cache, compression and management policy for the data used for the training phase.

The criterion is validated if the service uses existing databases and applies criteria 7.1. and 7.2 for the learning phase, as soon as possible, while documenting its data management and including its sustainability issues, in its Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Data Scientist, Developer

**1. Look for existing data before collecting any**: open datasets on [data.gouv.fr](https://www.data.gouv.fr/) (the French open data platform), catalogues of datasets for machine learning (the [“RIA (GreenIT)”](#sources-ria-greenit) tab mentions several), data already held by the service.

**2. Plot the learning curve** from the [“How much data is enough?”](#complement-combien-de-donnees-suffisent) tab, to find out the useful amount.

**3. Only collect the fields that are used by the model**, with [criterion 1.6](../../strategie/1-6_collecte-donnees/) and the data protection officer. A field that does not improve accuracy has no place in the training set.

**4. Download once, then reuse.** Libraries keep datasets in a local cache: `data_home` in scikit-learn, `HF_HOME` for the Hugging Face libraries. Sharing this cache between trials and team members avoids downloading the same data at each training run ([criterion 7.1](../../backend/7-1_cache-serveur/)).

**5. Compress and date the training sets**: a compressed format such as Parquet for storage, a retention period for each version, and deletion of versions that are no longer used ([criterion 7.2](../../backend/7-2_durees-conservation/)).

**6. Document** in the ecodesign declaration: the datasets reused, the data collected and why, the amount chosen and the retention rule.

{{% /tab %}}

{{% tab tabName="How much data is enough?" id="Combien de données suffisent ?" %}}

Occupation(s) concerned: Data Scientist

Accuracy does not increase in proportion to the data. Tested on 16 December 2026 on the **20 Newsgroups** dataset, with the Naive Bayes model and the settings of [criterion 9.2](../9-2_methode-apprentissage/). The model is trained on an increasing share of the texts, the first ones in the set, which is already shuffled, and the TF-IDF representation is rebuilt on these texts only, as if they were the only ones available:

| Share of the data | Texts | Accuracy |
|---:|---:|---:|
| 10% | 1,131 | 57.5% |
| 25% | 2,828 | 64.9% |
| 50% | 5,657 | 69.0% |
| 75% | 8,485 | 70.2% |
| 100% | 11,314 | 71.4% |

The second half of the data only brings 2.4 points. If the level of satisfaction set under [criterion 9.1](../9-1_necessite-entrainement/) is 68%, half the texts are enough: half as much data to collect, store and process.

This learning curve is plotted before any new collection, on the data already available. If it is flat, collecting more will not help.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Occupation(s) concerned: Data Scientist, Software architect

The Collectif GreenIT's [RIA](https://ria.greenit.fr/) (in French), in its factsheet [0020, on minimising the size of training datasets](https://ria.greenit.fr/fr/fiches/RIA_0020-minimiser-la-taille-des-jeux-de-donnees-d-entrainement), does not want any training without having assessed the size and quality of the dataset. It mentions open datasets to reuse before collecting: those of Kaggle, Hugging Face and TensorFlow, and ADEME's open data portal.

{{% /tab %}}

{{% tab tabName="CNIL" %}}

Occupation(s) concerned: Data protection manager, Data Scientist

The report mentioned by the RGESN is the ninth “Innovation and Foresight” report by the CNIL, the French data protection authority, [**“Data, Footprint and Freedoms”**](https://www.cnil.fr/sites/cnil/files/2023-07/cnil_cahier_ip9_0.pdf) (in French, June 2023). It shows that several GDPR principles also reduce the footprint: data **minimisation**, limits on **retention periods** and **purpose** limitation. The **data protection officer** and the data scientist are therefore pursuing the same goal here.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Data Scientist, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) ask, in the “AI and data collection” success criterion of the guideline [**“Establish responsible practices around AI and emerging or disruptive technologies”**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), for datasets “no larger than necessary for the task”.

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

**compar:IA**, a service by the French Ministry of Culture, is one of those that supply the data. The questions asked and the votes are published under an open licence on [data.gouv.fr](https://www.data.gouv.fr/datasets/compar-ia) (in French) and on [Hugging Face](https://huggingface.co/datasets/ministere-culture/comparia-fr-arena), where access requires an account and the acceptance of conditions. According to the dataset card on Hugging Face, conversations in which automatic detection has spotted personal data are excluded. The service presents these data as a resource for improving conversational AI in French. For a service that wants to adapt a model to French, this is an existing dataset to reuse rather than a collection to launch.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Data Scientist, Data protection manager

- [criterion 1.6](../../strategie/1-6_collecte-donnees/) (data collection): the same minimisation, for the whole service;
- criteria [7.1](../../backend/7-1_cache-serveur/) (cache) and [7.2](../../backend/7-2_durees-conservation/) (retention periods), which 9.4 asks to apply to training data;
- [criterion 9.3](../9-3_quantite-entrainement/) (amount of training): less data also means less computation.

{{% /tab %}}
{{< /tabs >}}
