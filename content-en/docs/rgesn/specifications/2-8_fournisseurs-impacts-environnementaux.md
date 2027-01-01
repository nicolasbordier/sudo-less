---
weight: 800
title: "2.8 - Suppliers and environmental impacts"
description: "RGESN criterion 2.8: why and how to require suppliers to have a strategy to reduce their environmental impacts."
icon: "handshake"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## Does the digital service require its suppliers to guarantee a strategy to reduce their environmental impacts?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.8 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | High |
| **Applicability** | N/A if the digital service does not use outside suppliers |
| **Occupations concerned** | Partnership manager, CSR/digital sustainability manager, Project leader |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.8/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

A project is rarely conducted with every aspect being handled in house. A great many external resources are mobilised over the course of the project’s life and must be aligned with its strategy. The ecodesign of a digital service should be based on the environmental sustainability of the entire value chain, including that of outside suppliers. It is crucial to ensure that suppliers have a strategy to reduce their environmental impacts.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Identify the necessary resources and associate them with environmental requirements. The scope of the strategy relates to the digital service’s design (not to the supplier itself).

Refer to the following documents:

- A Practical Guide to Sustainable Digital Procurement (PDF – two Mb).
- "ISO 20400, Sustainable Procurement – Guidelines", an international standard published by ISO in April 2017 that provides recommendations for achieving corporate social responsibility goals throughout the supply chain.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the environmental characteristics of the suppliers used to design the digital service are taken into account in the service’s procurement and partnership policy, with a view to the associated environmental impacts being documented in the Ecodesign declaration of conformity.

In particular, the recommendations of the Practical Guide for Sustainable Digital Procurement and/or the ISO 20400 standard may be considered.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Partnership manager, Project leader

**1. List the suppliers involved in designing the service**, since the criterion concerns the design and not the supplier as a whole: development and design contractors, outsourced maintenance, hosting provider ([criterion 8.1](../../hebergement/8-1_demarche-hebergeur/)), integrated third-party services ([criterion 2.10](../2-10_services-tiers/)), hardware suppliers.

**2. Turn requirements into verifiable clauses**, linked to the RGESN criteria rather than to general commitments. For example:

| Supplier | Requirement | Evidence expected | Check |
|---|---|---|---|
| Development | apply the RGESN to deliverables | self-assessment updated at each major version | acceptance testing |
| Development | weight and request budget per screen ([criterion 6.1](../../frontend/6-1_poids-requetes-ecran/)) | blocking check in continuous integration | every delivery |
| Outsourced maintenance | compatibility with older devices and browsers ([criteria 2.2](../2-2_anciens-terminaux/) and [2.4](../2-4_anciennes-versions-os/)) | test report | annual review |
| Hosting provider | published indicators: PUE, WUE, source of electricity ([criteria 8.3](../../hebergement/8-3_pue/) to [8.5](../../hebergement/8-5_electricite-renouvelable/)) | annual values per site | contract renewal |
| Hardware | ecolabel ([“Supplier assessment tools”](#complement-outils-devaluation-fournisseurs)) | certificate | receipt of goods |

**3. In a public contract, make it an award criterion**, which is now mandatory in France (see [“Practical guide / ISO 20400”](#sources-guide-pratique-iso-20400)). Score the method the bidder proposes for this particular service: how it will apply the RGESN, and with which measurement tools.

**4. Monitor performance of the contract**: the evidence expected is one of the deliverables, just like the code, and a requirement that is not met is handled as a defect found in acceptance testing.

**5. Document** in the ecodesign declaration the suppliers concerned, the requirements placed on each one and their status, as the testing methods require.

{{% /tab %}}

{{% tab tabName="Supplier assessment tools" id="Outils d'évaluation fournisseurs" %}}

Occupation(s) concerned: Partnership manager, CSR/digital sustainability manager

To assess a supplier's environmental approach objectively, rather than relying on a declaration of intent:
- [EcoVadis](https://ecovadis.com/) is the most widely used platform for CSR ratings in the supply chain (more than 130,000 companies assessed in 180 countries): a score on 21 criteria across 4 themes (environment, labour, ethics, sustainable procurement), with medals, makes it possible to compare several bidders objectively in a call for tenders. In a French public contract, this score cannot be used on its own as an award criterion (see the [“Practical guide / ISO 20400”](#sources-guide-pratique-iso-20400) tab).
- For hardware specifically, the [TCO Certified](https://tcocertified.com/) and [EPEAT](https://www.epeat.net/) ecolabels assess the complete life cycle of equipment (energy efficiency, hazardous substances, durability) and provide a selection criterion that a third party can verify, rather than a simple declaration by the supplier.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Practical guide / ISO 20400" id="Guide pratique / ISO 20400" %}}

Occupation(s) concerned: Partnership manager, Project leader

The text of the criterion explicitly refers to two resources:
- the [Practical guide to sustainable digital procurement](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/) (French State Procurement Department, INR, Ministry for the Ecological Transition, DINUM, in French), which offers practical factsheets for each purchasing segment — office equipment, printing solutions, networks and telecoms, infrastructure and cloud, professional services, software — that can be directly turned into clauses in a call for tenders;
- the standard [ISO 20400 “Sustainable procurement — Guidance”](https://www.iso.org/standard/63026.html) (2017), a non-certifiable reference standard that structures a procurement policy taking account of environmental, social and economic issues throughout the supply chain.

**For a French public buyer, this is no longer optional.** Article 35 of the French Climate and Resilience Act has applied since 21 August 2026 (decree no. 2022-767 of 2 May 2022). It requires at least one award criterion that takes account of the environmental characteristics of the bid (article L2152-7 of the French public procurement code). Only defence and security contracts are exempt. The [factsheet from the French economy ministry's legal affairs department](https://www.economie.gouv.fr/files/files/directions_services/daj/media-document/Fiches_oui_non_article_35_loi_climat_resilience.pdf) (in French) asks buyers to “link the requirements to the services or to the conditions in which they are performed, and not to the general policy of the company”. The administrative court of Caen confirmed this for an environmental criterion (3 August 2026, no. 2602552). The questions in the P2i factsheet below are suitable for this.

For a digital service, the [“{{< lang fr >}}Prestations Intellectuelles (P2i){{< /lang >}}”](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/fiches-pratiques/prestations-intellectuelles/) factsheet (professional services, in French) is the most directly actionable: it covers development and outsourced application maintenance — exactly the type of supplier mentioned in the [FACE case study](#plus-loin-retours-dexperience). It suggests a four-step method (existing regulations, preliminary market sourcing, sample clauses to adapt, sample questionnaire) and provides standard questions that can be reused directly in a call for tenders, for example: “Are the employees assigned to the services trained in good practices for the sustainable design of digital services?” or “Do you apply good practices to ensure the sustainable design of the digital services covered by the planned purchase?”.

For the “Office equipment” segment, the guide offers a more direct lever than a questionnaire: requiring a **recognised ecolabel** in the specifications, which is easier to check than a declaration of intent. In addition to the labels in the [“Supplier assessment tools”](#complement-outils-devaluation-fournisseurs) tab, there is [Blue Angel](https://www.blauer-engel.de/en), the German ecolabel, which also covers IT and office equipment.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Project leader, Partnership manager

Criterion 2.8 echoes [recommendation 5 of the Specifications family](https://gr491.isit-europe.org/en/?famille=specifications&num_reco=5) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Prepare the monitoring of the project life cycle and performance indicators / Sustainable IT profit”, which asks almost the same question: in the procurement process (call for tenders), are external service providers required to make sustainable IT commitments? The GR491 classes this criterion as “Essential”.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Partnership manager, CSR/digital sustainability manager, Project leader

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) devote a guideline to this, [**“Work with suppliers to improve sustainability”**](https://www.w3.org/TR/web-sustainability-guidelines/#work-with-suppliers-to-improve-sustainability): apply sustainability principles when selecting and governing suppliers, with clear policies for checking and assessing potential partners, and make these partnerships and their collective impact public.

Another guideline, [**“Use sustainable hosting”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), complements the criterion on the hardware side. Its “Equipment longevity” success criterion states: “New hardware should be sourced from suppliers that commit to device longevity, patching, and repair options.” A hardware supplier is only a good choice if it makes commitments on the lifespan and repairability of its products.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**, with a justification that names the service provider concerned: “No provision consistent with the practical guide to sustainable digital procurement has been identified to date with the service provider CGI, which is responsible for the outsourced application maintenance of the FACE product.”

Here, the service has a clearly identified maintenance contractor, which makes the criterion directly actionable (an environmental clause to add when the contract is next renewed), unlike services whose suppliers are more scattered or poorly recorded.

The [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) points to a different, organisational limit, and marks the criterion “Validation in progress”: “this process should be defined at the level of Nantes Métropole and applied to all projects” — an observation that also applies to [criterion 2.10](../2-10_services-tiers/) on the same service (justified in identical terms). Unlike the FACE case, where the supplier is identified but the clause is missing, here it is **governance itself** that is lacking: without a procurement policy defined by the local authority, each project has to reinvent it on its own.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Partnership manager, CSR/digital sustainability manager

- [criterion 2.10](../2-10_services-tiers/) (third-party services): the same approach for the services integrated into the product;
- [criterion 8.1](../../hebergement/8-1_demarche-hebergeur/) (hosting provider's strategy): the hosting provider is often the first supplier to assess;
- [criterion 8.2](../../hebergement/8-2_gestion-equipements/) (hosting provider's equipment): hardware management, a question to ask every infrastructure supplier;
- [criterion 1.5](../../strategie/1-5_objectifs-environnementaux/) (environmental goals): the service's goals extend to its suppliers.

{{% /tab %}}
{{< /tabs >}}
