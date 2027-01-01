---
weight: 500
title: "1.5 - Environmental goals"
description: "RGESN criterion 1.5: how to assess the environmental footprint of a digital service and set quantified reduction goals that are tracked over time."
icon: "target"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## Has the digital service set itself goals to reduce or limit its own environmental impacts?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.5 |
| **Phase** | Exploration |
| **Priority** | Top priority |
| **Difficulty** | High |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | CSR/digital sustainability manager, Project leader |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.5/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Measuring and reducing the digital service’s environmental footprint. This implies having a global understanding of the digital service’s impact, at **each stage** (beginning, operation, end), and incorporating the environmental impacts of the **equipment used** in the **product** and **use of this digital service**.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Define environmental indicators to be tracked, if possible following a diagnosis based on a multicriteria **life cycle assessment analysis** (LCA) methodology, to identify those indicators that create the ability to document the majority of the service’s or the organisation’s environmental footprint (see the European Commission’s [“Product Environmental Footprint” and “Organisation Environmental Footprint” methodologies](https://eplca.jrc.ec.europa.eu/EnvironmentalFootprint.html) and [ISO 14040](https://www.iso.org/standard/37456.html) and [ISO 14044](https://www.iso.org/standard/38498.html) standards). The environmental impact indicators to be considered as top priority – according to available data – are primary energy consumption, GHG emissions, Blue Water footprint (i.e. direct consumption of surface and groundwater) and abiotic resource (at least metals and minerals) depletion. The scope of the LCA can be expanded, for instance to include production methods: environmental impact of design equipment, online services used (test and QA environments…), team members’ travel, etc.

Set (short, medium and long-term) reduction targets for the digital service’s environmental footprint based on the projected number of users. The top priority monitored indicators must pertain to primary energy consumption, GHG emissions, Blue Water footprint and abiotic resource depletion. Depending on the context, it should be stipulated whether the indicators are in absolute (kg CO2e) or relative (kg CO2e/user) value.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Environmental **indicators** have been identified to obtain information on the digital service’s environmental footprint. If data availability permits, these environmental indicators should be based on the LCA methodology. Pay particular attention to the following questions when reviewing the document:

- What indicators have been defined? At the very least, the top priority indicators listed in the implementation section must be included.
- How will these indicators be monitored?
- Will they be published/openly available and, if yes, where?
- Is the methodology for assessing the monitored indicators publicly accessible?

At what regularity will the assessment be performed? Moreover, **environmental footprint reduction targets** are set for the service for the monitored environmental indicators. They will concern, at least, primary energy consumption, GHG emissions, Blue Water footprint and abiotic (metal/mineral) resource depletion. These targets can be part of the trajectory set at the system or organisational level. For some environmental issues such as climate change, trajectories must be aligned with the Paris Agreement (e.g. based on SBTi standards, or Recommendation ITU-T L.1470 for ICT).

The **criterion is validated** if the service’s environmental footprint has been **assessed** – using a recognised methodology, if possible a (multicriteria) LCA assessing the service’s impacts across its life cycle – and if the service has impact **reduction targets**. These elements must be **monitored regularly** and be recorded in a public and auditable document, e.g. the service’s **Ecodesign declaration of conformity**.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

**1. Choose the unit and the scope.** Each indicator is tracked in absolute value (per year) and in relative value (per user or per visit), as specified in the [“Implementation”](#rgesn-mise-en-oeuvre) section of the criterion. The scope covers the manufacture and use of the hosting, the network and the devices.

**2. Estimate the hosting** with the [Boavizta API](https://api.boavizta.org/), which uses life cycle assessment to calculate three of the four top priority indicators. For a Scaleway instance located in France, used at 30%, over one year (8,760 hours):

```sh
curl -s -X POST 'https://api.boavizta.org/v1/cloud/instance?verbose=false&duration=8760&criteria=gwp&criteria=pe&criteria=adpe' \
  -H 'Content-Type: application/json' \
  -d '{"provider": "scaleway", "instance_type": "pop2-2c-8g", "usage": {"usage_location": "FRA", "time_workload": 30}}'
```

| Indicator | Manufacture | Use |
|---|---:|---:|
| GHG emissions (`gwp`) | 3.4 kg CO2e | 2.8 kg CO2e |
| Primary energy (`pe`) | 44 MJ | 690 MJ |
| Mineral and metal resources (`adpe`) | 9.8 × 10⁻⁵ kg Sb eq. | 3 × 10⁻⁶ kg Sb eq. |

Tested on 1 November 2026 (API version 2.5.0). The API counts French electricity at 98 gCO2e/kWh, a value from 2021. Use is recalculated here with 46 g, the 2025 value from ADEME's Base Empreinte for the average mix consumed, upstream included ([quoted by Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone), in French): the instance consumes 61 kWh per year (`avg_power` field with `verbose=true`). For a cloud instance, the API ignores the factor passed in `usage.elec_factors`; for a server or a device, `"elec_factors": {"gwp": 0.0461}` is enough. Water is not covered: the `wu` indicator is not calculated for use, and its manufacturing value, taken from generic data, is negative. Scaleway's calculator, mentioned in the [“Infrastructure / Architecture”](../1-4_revue-ecoconception/#complement-infrastructure-architecture) tab of criterion 1.4, does give the water figure.

**3. Add the devices and the network.** The API also covers devices (`/v1/terminal/laptop`, `/v1/terminal/smartphone`…), with generic data from ADEME's Base IMPACTS, but without the primary energy used in manufacturing. It does not cover the network: the 2022 [ADEME-Arcep study](https://www.arcep.fr/uploads/tx_gspublication/etude-numerique-environnement-ademe-arcep-volet02-synthese_janv2022.pdf) (in French) gives its consumption per GB. ADEME's [product category rules (PCR) for digital services](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) (in French, version 2, June 2026) set out, in order of priority, the rules for allocating a share of their footprint to the service. For a device, a physical criterion (storage, computing power) comes before the time of use relative to its lifespan. For the network, the first-choice rule adds to the volume of data transported a fixed share, allocated according to the time spent using the service relative to that of the subscription; volume alone is only a simplified rule. The PCR also require the country's average electricity mix, like the 46 g value in step 2, and do not count guarantees of origin ([“ADEME PCR”](../../hebergement/8-5_electricite-renouvelable/#sources-rcp-de-lademe) tab of criterion 8.5).

**4. Set a quantified trajectory.** For each indicator: the starting value and its date, the goal, the deadline and the method. Aligning with ITU-T L.1470, i.e. −45% between 2020 and 2030 ([“SBTi & ITU-T L.1470”](#sources-sbti-itu-t-l1470) tab), amounts to a reduction of about 6% per year:

```
annual reduction = 1 − (1 − 0.45)^(1/10) ≈ 5.8%
```

The technical budgets of [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) then act as milestones, checked at every release, between two full assessments.

**5. Document** in the ecodesign declaration: the values, the trajectory and the method, with the tool, its version and the assumptions (lifespan, utilisation rate, location). The testing methods ask the question: “Is the methodology for assessing the monitored indicators publicly accessible?”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

When an LCA is not the first option, the Designers Éthiques guide offers two alternatives:

1. **Assess** the environmental footprint with a measurement tool (see [criterion 1.4](../1-4_revue-ecoconception/)).
2. **Set an environmental budget** based on technical indicators, which are easier to measure than environmental ones: page weight, number of requests per page, loading time, minimum network speed required, minimum OS version or [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals).

For a website, the [PerformanceBudget](https://www.performancebudget.io/) tool helps set these values. Read in full: the “Environmental budgeting” chapter of the [“Assessing and measuring”](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/3-assessing-and-measuring) page.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

RGESN criterion 1.5 echoes [recommendation 3](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=3) of the [GR491](https://gr491.isit-europe.org/en/) (INR), on planning the capacity to monitor the sustainable IT components of projects and to build on them. Among other things, it asks:

- **Identification**: are the indicators that measure the effectiveness of the sustainable IT approach identified and monitored?
- **Tooling**: are the tools to measure this effectiveness identified and communicated to the teams?
- **Coverage**: do the indicators cover measuring, evaluating, managing, improving and controlling the level of sustainable IT maturity?
- **Time horizon**: is the project's lifetime defined? (information needed to set the boundaries of a life cycle assessment or a reduction trajectory)

{{% /tab %}}

{{% tab tabName="SBTi & ITU-T L.1470" %}}

Occupation(s) concerned: CSR/digital sustainability manager

To align reduction goals with a recognised climate trajectory rather than an arbitrary percentage, two complementary frameworks, already mentioned in the RGESN factsheet for this criterion, deserve a closer look:

- The [Science Based Targets initiative (SBTi)](https://sciencebasedtargets.org/) translates the IPCC's conclusions into measurable goals adapted to each sector, based on the GHG Protocol. An organisation submits its reduction trajectory (scopes 1, 2 and 3), which SBTi experts assess against strict scientific criteria, to check that it is compatible with limiting global warming to 1.5°C.
- Recommendation [ITU-T L.1470](https://www.itu.int/rec/T-REC-L.1470), developed with GeSI, the GSMA and the SBTi itself, applies this approach **specifically to the ICT sector**, with trajectories for mobile network, fixed network and data centre operators: it sets a sector-wide target of a **45% reduction in GHG emissions between 2020 and 2030** ([ITU, 2020](https://www.itu.int/en/mediacentre/Pages/PR04-2020-ICT-industry-to-reduce-greenhouse-gas-emissions-by-45-percent-by-2030.aspx)). These are the first ICT-specific sector targets validated by the SBTi. The version in force dates from January 2020.

These two frameworks are mostly relevant at the level of an organisation or a large programme; for a single service, they serve more as a **benchmark** (a digital service on its own can hardly obtain individual SBTi validation) than as a directly applicable goal.

Moreover, they only deal with climate. The other top priority indicators deserve goals of their own. According to [GreenIT.fr's life cycle assessment of digital technology in Europe (PDF, 2021)](https://www.greenit.fr/wp-content/uploads/2021/12/EU-Study-LCA-7-DEC-EN.pdf), based on 2019 data, digital technology takes up 40.7% of the EU's share of the planetary boundaries for climate, and 39.3% for mineral and metal resources. These resources are mainly consumed by the manufacture of devices: a goal limited to climate may simply shift the impact onto them.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) spread this criterion over three guidelines:

- [**“Calculate the environmental impact”**](https://www.w3.org/TR/web-sustainability-guidelines/#calculate-the-environmental-impact): carry out a life cycle assessment per functional unit, compare the service's impact with that of comparable alternatives, and count the impact of the third-party tools and services used;
- [**“Define clear organizational sustainability goals and metrics”**](https://www.w3.org/TR/web-sustainability-guidelines/#define-clear-organizational-sustainability-goals-and-metrics): publish measurable goals and report on progress;
- [**“Define performance, environmental, and human budgets”**](https://www.w3.org/TR/web-sustainability-guidelines/#define-performance-environmental-and-human-budgets): budgets that cover the whole life cycle, from creation to decommissioning, a baseline measurement, and proven progress (“Require that improvement claims are supported by evidence”).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

In practice, the ecodesign declarations published by French digital public services rely more often on **proxy technical budgets** (option 2 in the [“Designers Éthiques”](#sources-designers-ethiques) tab) than on a full multicriteria LCA:

- The [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) sets a precise proxy technical budget, with the criterion marked “Validated”: no more than 3 seconds to load a page (measured on a Samsung Galaxy S10, Wi-Fi), no more than 750 KB of data transferred on first load, no more than 30 requests per page. Under [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/), it adds looser regression thresholds (1 MB, 50 requests) to detect a drift before it becomes critical.
- [Alt Impact](https://altimpact.fr/ecoconception-du-site/) (a site run by ADEME) combines a technical budget with named measurement tools and a quantified goal: [Fruggr](https://www.fruggr.io/en/) (Digital4Better) assessed at the end of each sprint with a goal of 80/100, Lighthouse (Google) with a goal of 90% on each page, and a budget of 5 MB / 50 requests at most per page — a rare example that documents both the measurement tool used and how often the assessment is made (at each sprint, not just at launch).
- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr) marks the criterion **“Not validated”**: it estimated its footprint with GreenIT-Analysis, without a reduction goal. It does, however, set a **budget per screen** under criterion 6.1 (900 KB and 40 requests at most) and an **RGESN score goal**: from 71% in March 2025 to 80% in June 2026. These goals on means do not replace a goal for reducing the impacts themselves.
- [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (ecology ministries) follows the same technical budget approach (2 MB of compressed network transfer per page, 120 requests and 5 domain names at most) and publishes a page on how its environmental impact changes over time, but without a published quantified reduction goal.

This contrast illustrates a practical limit of criterion 1.5: tracking a **proxy technical budget over time** is currently more widespread and more accessible than publishing a trajectory aligned with LCA indicators (SBTi, ITU-T L.1470). Yet the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require reduction targets covering at least primary energy, GHG emissions, water and abiotic resources. A technical budget serves as a milestone between two assessments, as in step 4 of the [“Implementation”](#complement-mise-en-oeuvre) tab, without replacing these goals.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

- [criterion 1.1](../1-1_evaluation-utilite/) (utility assessment): the starting point for the goals;
- [criterion 1.4](../1-4_revue-ecoconception/) (ecodesign review): tracking the goals over time;
- [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) (weight and requests per screen): a quantified goal that can be checked on each screen;
- [criterion 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (suppliers): the service's goals extend to its suppliers.

{{% /tab %}}
{{< /tabs >}}
