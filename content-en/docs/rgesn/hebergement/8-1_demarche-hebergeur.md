---
weight: 100
title: "8.1 - Hosting provider committed to reducing its footprint"
description: "RGESN criterion 8.1: choose a hosting provider that publishes its environmental indicators, relies on verifiable frameworks such as the European Code of Conduct, and trace the whole hosting chain back to the data centre."
icon: "domain"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a hosting provider that has a strategy to reduce its environmental footprint?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.1 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not rely on a hosting company |
| **Occupations concerned** | Web hosting manager, CSR/digital sustainability manager, Purchasing manager, Systems administrator |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.1/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Data centres account for around 15% of ICT’s carbon footprint in France, and their environmental footprint is not limited to GHG emissions (ADEME-Arcep study). When choosing a hosting solution, it is therefore important to take into account how the data centre is working to curtail its environmental footprint. This means opting for a hosting provider that monitors its environmental footprint and is taking proactive steps to reduce it.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Select a hosting provider that is transparent about its environmental footprint and has made commitments to reduce it. An LCA is recommended or, at the very least, the publication of the following indicators: GHG emissions (market-based and location-based), energy consumption, water consumption, abiotic resource use (minerals/metals).

The hosting provider must also have made commitments to minimise its environmental footprint, targeting at least the following indicators: GHG emissions (market-based and location-based), energy consumption, water consumption, abiotic resource use (minerals/metals). Existing frameworks or standards must be used to verify the hosting providers’ environmental commitments, and specifically:

- European Code of Conduct for Energy Efficiency in Data Centres, established by the European Commission;
- ISO International Environmental management standards: ISO 14001…;
- environmental auditor certification: ISO 14001, LEED, BREEAM, HQE…;
- environmental impact assessment and communication via recognised standards (e.g.: Product Category Rule (PCR), Carbon audit/GHG Protocol, ISO14063, ITU standards, Carbon Disclosure Project (CDP), Science Based Targets (SBTi)…), resource pooling;
- type of cooling that minimises the consumption of refrigerants, water and energy in the technical environment;
- waste heat recovery mechanism;
- implementation of efforts to improve hosting’s energy performance via ISO 50001 certification;
- environmental impact analysis of the move to the cloud for players with on-premise servers or calculators supplied by providers prior to migration;
- data centre construction policy and minimising soil artificialisation;
- charter, certified CSR policy, etc.

Remain vigilant to greenwashing when it comes to communications regarding carbon neutrality, an internal charter, policy or roadmap, without the ability to verify implementation or without an independent third party certifying the implementation.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Choose a hosting provider that is transparent about its environmental footprint and its commitments to the environment. To verify the veracity of the information provided by data centres, it is advisable to request environmental performance certificates from the hosting companies, as well as the methodologies used based on recognised norms and standards (ISO, etc.).

Verify or request commitments from the hosting provider to reduce its environmental footprint – at least concerning the following indicators: GHG emissions (market-based and location-based), energy consumption, water consumption, abiotic resource use (minerals/metals). Ensure the ratification of the Data Centre Code of Conduct by the hosting provider (refer, if possible, to the European Commission's methodology set out in the Taxonomy Climate Delegated Act which assesses data centre compliance with this Code of Conduct) and associated actions.

Document the hosting provider’s environmental footprint and the implementation of its commitments in the service's Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Purchasing manager, Web hosting manager

**1. Trace the hosting chain.** A service on a platform (PaaS) often depends on three players: the platform, the infrastructure provider (IaaS) and the operator of the building. For DiaLog: Scalingo, then 3DS Outscale, then the data centres that Outscale rents. The 8.1 indicators come from the last link, the commitments from each of them.

**2. Ask for the items that the testing method requires**, with the method and period:

| Item | What to obtain | Point to watch |
|---|---|---|
| GHG emissions | *Location-based* and *market-based* values | The latter includes purchases of certificates and can be much lower (see [criterion 8.5](../8-5_electricite-renouvelable/#complement-bas-carbone-nest-pas-renouvelable)) |
| Energy, water, abiotic resources | Annual values, per site | A group average hides the differences between sites |
| European Code of Conduct | The name of the site in the JRC's list of participants | Membership by a parent company does not cover all its sites |
| ISO 14001, ISO 50001 | The certificate and its scope | The certificate must cover the site that hosts the service |
| “Carbon neutrality” | The share of reduction and the share of offsetting | Without verification by a third party, the RGESN sees a risk of greenwashing |

**3. Include these requests in the contract.** For public procurement, these items can be among the selection criteria. The publication requirement ([“What the law requires”](#sources-ce-que-la-loi-impose) tab) makes these values available for data centres with 500 kW of IT power or more.

**4. Document** in the ecodesign declaration: each player in the chain, its commitments, the frameworks it follows and the date of the data.

{{% /tab %}}

{{% tab tabName="Full footprint" id="Empreinte complète" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Web hosting manager

The RGESN also asks for water and abiotic resources: the electricity consumed is only part of a data centre's footprint.

**A published life cycle assessment.** In January 2026, Data4 published the [LCA of its DC19 data centre](https://www.data4group.com/wp-content/uploads/2026/01/Data4-French_LIVRE-BLANC-ACV_LONG_FINAL.pdf) in Marcoussis (Essonne, France): 5 MW of IT power over twenty years, following [ADEME's PCR for data centre hosting and cloud services](https://ecoresponsable.numerique.gouv.fr/docs/2025/RCP_datacenter_services_cloud_FR.pdf) (in French; ADEME is the French agency for ecological transition). For climate change, before the end-of-life credit:

| Phase | Share of emissions |
|---|---:|
| Operation | 48% |
| Production of materials and equipment | 39% |
| Transport to the site | 6% |
| Maintenance | 4% |
| Construction site | 3% |

Manufacturing the building and its technical equipment (structure, cooling, power supply, backup) weighs almost as much as the electricity consumed. Two limitations: servers are excluded, “due to Data4's scope of responsibility”, as provided for in the PCR; operation is calculated with a renewable mix, which corresponds to Data4's electricity purchases (see [criterion 8.5](../8-5_electricite-renouvelable/)).

**Without a published LCA.** [DCFootprint](https://dcfootprint.org/), an open source calculator by Hubblo (beta version 0.1.0), estimates the annual footprint of a data centre on several criteria, following the same PCR. It starts from the site's surface area, power, energy, load rate, country and PUE. It also gives the footprint of a rack rented in colocation. The WUE is not yet taken into account.

To find this data, Hubblo's open database [DCWatch](https://dcwatch.hubblo.org/) lists more than 2,200 data centres in operation in Europe. Its footprint estimates are based on public data that is often incomplete: they are orders of magnitude, not measurements.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Web hosting manager, CSR/digital sustainability manager

In the [Hosting family](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=1) of the [GR491](https://gr491.isit-europe.org/en/) (INR), two criteria with **High** priority cover 8.1:
- [“Does the provider subscribe to best practices for datacenters?”](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-datacenter-business-give-more-and-more-rules-f11396) asks the same question as the RGESN: does the data centre follow the European Code of Conduct? Its scoring gives 50 points to membership “in progress”;
- [“Does the supplier display all of its indicators?”](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-the-level-of-sustainable-it-maturity-of-382042), an essential recommendation, adds a reservation: “Communicating indicators does not presume that the indicators are relevant and reliable”; their method must also be published.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Web hosting manager, Purchasing manager

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) do not link any factsheet to 8.1. Their general factsheet on hosting, [**RWEB 0096 — “Choose an eco-friendly web-host”**](https://rweb.greenit.fr/en/fiches/RWEB_0096-choose-an-eco-friendly-web-host), linked to criteria [8.2](../8-2_gestion-equipements/) to [8.4](../8-4_wue/), lists six points to examine: electronic waste, PUE, CUE and WUE, purchasing, the social dimension, low-carbon electricity and carbon offsetting.

This last point runs counter to the RGESN, which warns against communications “regarding carbon neutrality” that no third party verifies. Offsetting does not reduce the data centre's emissions.

{{% /tab %}}

{{% tab tabName="What the law requires" id="Ce que la loi impose" %}}

Occupation(s) concerned: Purchasing manager, CSR/digital sustainability manager

Since European Directive 2023/1791 on energy efficiency, some of the 8.1 indicators have been mandatory. France transposed it through Act No. 2025-391 of 30 April 2025 and [Decree No. 2025-1382 of 29 December 2025](https://aida.ineris.fr/reglementation/decret-ndeg-2025-1382-291225-relatif-a-transposition-directive-ue-ndeg-20231791) (Articles L. 236-1 et seq. of the French Energy Code), according to the [law firm CMS](https://cms.law/en/fra/publication/performances-energetiques-des-data-centers-de-nouvelles-obligations) and the [website of the ministry for ecology](https://www.ecologie.gouv.fr/politiques-publiques/efficacite-energetique-centres-donnees-datacenters) (all three in French):

| Data centre | Obligation |
|---|---|
| 500 kW of installed IT power or more | Submit its annual energy and sustainability indicators on the European platform of Delegated Regulation (EU) 2024/1364, and publish them on its website, by 15 May of each year at the latest |
| 1 MW or more | Recover its waste heat (see [criterion 8.7](../8-7_chaleur-fatale/)) |

For a data centre of this size, the hosting provider therefore no longer has any reason not to provide its PUE, its WUE and its share of renewable electricity: the operator of the centre must already publish every year the data from which they are derived.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Purchasing manager, Web hosting manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover hosting in the guideline [**“Use sustainable hosting”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting). Two of its success criteria correspond to 8.1:
- “Provider selection” asks to favour providers that publish “their environmental policies and related performance indicators”: PUE, WUE, CUE, share of renewable electricity, reduction commitments and hardware maintenance practices;
- “Efficient operation” asks to monitor these indicators over time, whether hosting is external or in-house.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed on 13 December 2026.

| Site | Declaration | Hosting provider |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not validated | Scalingo, on 3DS Outscale's infrastructure |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validation in progress | Ecritel, in its suppliers' data centres |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not validated | Platform (PaaS) on ECO4 hosting |

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) describes the complete chain: Scalingo, Outscale, then Telehouse, a signatory of the European Code of Conduct. Outscale's other suppliers are not, but have signed the Climate Neutral Data Centre Pact, an industry initiative that the RGESN does not mention. Its source, [Scalingo's RGESN page](https://doc.scalingo.com/compliance/rgesn), dates from 26 May 2023, gives a PUE from 2021 and follows the questions of the previous version of the framework. An up-to-date page, based on the 2024 version, would enable Scalingo's customers to document 8.1 without having to investigate.

**Musée d'arts de Nantes** (Nantes Métropole) states: “Ecritel is not a signatory of the Code of Conduct on Data Centres. These do not belong to them and are managed by their suppliers.” The declaration adds: “Ecritel carried out our carbon assessment in June 2024, and is finalising its decarbonisation plan.” The chain therefore has two links, and the 8.1 indicators must be requested from the second.

**FACE** (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) specifies that the ECO4 hosting “is not yet a signatory of the European Code of Conduct”, and that “the process is under way for 2025”. The criterion will need to be reassessed once membership is obtained.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Web hosting manager, Purchasing manager

- [criterion 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (suppliers): the same approach, applied to all suppliers;
- criteria [8.3](../8-3_pue/) (PUE), [8.4](../8-4_wue/) (WUE) and [8.5](../8-5_electricite-renouvelable/) (electricity): the indicators to obtain, one by one;
- [criterion 8.2](../8-2_gestion-equipements/) (equipment): abiotic resources mainly come from the manufacture of hardware;
- [criterion 8.7](../8-7_chaleur-fatale/) (heat): heat recovery is one of the frameworks listed by the RGESN.

{{% /tab %}}
{{< /tabs >}}
