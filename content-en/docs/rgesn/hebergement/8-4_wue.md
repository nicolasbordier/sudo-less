---
weight: 400
title: "8.4 - Hosting WUE"
description: "RGESN criterion 8.4: obtain the real-world WUE of the site that hosts the service, know how to read it together with the PUE and the type of cooling, and take local water stress into account."
icon: "water_drop"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a hosting provider with a low WUE (Water Usage Effectiveness)?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.4 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not use hosting |
| **Occupations concerned** | Web hosting manager, CSR/digital sustainability manager, Purchasing manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Know the hosting company’s WUE, an indicator that is often not taken into account. Reduce or limit the water consumption required to cool servers. Avoid water stress (i.e. shortage of drinking water). Local water stress can also be taken into account: a high WUE in a non-water-stressed area will be less problematic.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Select a hosting provider that indicates its WUE, and the methodology used to measure it, based on internationally recognised standards (e.g. ISO/IEC 30134). This metric is the ratio between the amount of water consumed and the total energy used by the data centre. It is measured in L/kWh. For hosting providers that have been in operation for more than two years, the WUE should be measured, if possible, based on their "real-world" value and not "by design," and using a methodology based on internationally recognised norms and standards (e.g. ISO standards).

NB: There is currently little or no open data on the subject of local water stress. As with the PUE, improving this indicator can degrade other indicators, without reducing either the overall environmental impact or energy consumption, hence the value of monitoring several indicators (energy consumption, water consumption, hardware management policy, etc.).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the digital service’s host demonstrates a strategy for minimising its water consumption by following the relevant indicators, in particular its WUE. Set a target WUE* of less than or equal to 0.4L/kWh (calculate the real world WUE if possible and, if not, consider the WUE by design, especially for data centres that have been in operation for less than two years – the criterion must therefore be reassessed this two-year period).

The calculation methodology and the type of WUE – real world or by design – must be specified with the reported value. If possible, provide a link to or proof of the hosting provider’s WUE in the service’s Ecodesign declaration of conformity.

\* Water consumption is still relatively poorly documented at the time of writing this policy framework. This means that technical specificities and possible regulatory changes that are underway will need to be taken into account when assessing this criterion, in particular with regard to the quantified target WUE.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Purchasing manager, Web hosting manager

**1. Ask for the real-world WUE of the site** that hosts the service, with its method, its period, its denominator (IT or total energy) and the water counted, withdrawn or consumed (see the [“Reading a WUE”](#complement-lire-un-wue) tab). As with the PUE, a data centre with 500 kW of IT power or more publishes the data behind it every year, by 15 May at the latest (see the “What the law requires” tab of [criterion 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**2. Ask for the type of cooling** and the origin of the water: drinking water network, borehole, rainwater or industrial water.

**3. Compare with the target of 0.4 L/kWh** and with the French average of 0.25 L/kWh IT, taking into account the PUE of the same site ([criterion 8.3](../8-3_pue/)) and local water stress.

**4. Document** in the ecodesign declaration: the value, real-world or “by design”, the method, the period and the link to the hosting provider's publication. If the WUE is not monitored, say so, with the date by which the hosting provider plans to publish it.

{{% /tab %}}

{{% tab tabName="Reading a WUE" id="Lire un WUE" %}}

Occupation(s) concerned: Web hosting manager, CSR/digital sustainability manager

**The denominator is IT energy.** The RGESN describes the WUE as a ratio with “the total energy used by the data centre”. The ISO/IEC 30134-9 standard defines it with the energy of the **IT equipment**, like the PUE: OVHcloud in fact [publishes its own](https://corporate.ovhcloud.com/en/newsroom/press-kit/sustainability/) in “L/kWh IT”. For the same site, the WUE is therefore higher with the standard, in proportion to the PUE.

**Water withdrawn or water consumed.** A data centre withdraws water, discharges part of it and consumes the rest, mainly through evaporation in cooling. According to [Hubblo's article on the water footprint of data centres](https://hubblo.org/articles/data-center-water-consumption-assessment/) (27 August 2026), consumption is measured by the water evaporated, and discharge conditions are still poorly known. A published value may relate to either: ask which one.

**The WUE only counts water on the site.** Most published WUEs are “site” WUEs. They ignore the water consumed to produce electricity, which the ISO/IEC 30134-9 standard counts in its level 3 (“source” WUE) and which is often several times greater, according to Hubblo. They also ignore the water used to manufacture the building and equipment. In the life cycle assessment of a Data4 data centre (see [criterion 8.1](../8-1_demarche-hebergeur/#complement-empreinte-complete)), direct consumption accounts for less than 0.1% of the impact on water resources, operation (mainly electricity production) 57% and the manufacture of materials and equipment 35%.

**The WUE depends on cooling.** Evaporative (adiabatic) cooling consumes water in exchange for less electricity: it improves the PUE and worsens the WUE. Dry air or closed-circuit cooling consumes little water, but more electricity. The two indicators should therefore be read together. Cooling towers, widely used in the United States, are rare in France, where they come under the regulations on facilities classified for environmental protection (heading 2921).

**A benchmark: 0.25 L/kWh IT in France.** The European Commission's [first technical report](https://op.europa.eu/en/publication-detail/-/publication/83be4c3e-5c79-11f0-a9d0-01aa75ed71a1) (July 2025) analyses the data declared in 2024 under the Energy Efficiency Directive, by about half of French data centres. It gives an average WUE for France of 0.25 L/kWh IT, weighted by energy, which only counts water on the site. The average varies with size: 0.04 from 100 to 500 kW, 0.43 from 500 kW to 1 MW, 0.34 above 10 MW.

**The same hosting provider can have very different sites.** [OVHcloud's 2025 indicators](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf) give a group WUE of 0.34 L/kWh, below the RGESN's target, but from 0.18 (Erith, United Kingdom) to 1.31 L/kWh depending on the site:

| Site | WUE (L/kWh IT) |
|---|---:|
| Gravelines | 0.20 |
| Roubaix | 0.29 |
| Strasbourg | 0.39 |
| Beauharnois (Canada) | 0.86 |
| Hillsboro (United States) | 1.31 |

**Location matters.** The same WUE weighs more where water is scarce. The RGESN notes that there is “little or no open data” on local water stress: the World Resources Institute's Aqueduct atlas gives an estimate by river basin, which the hosting provider should be asked to confirm for its site.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Web hosting manager, CSR/digital sustainability manager

[Recommendation 1 of the Hosting family](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=1) of the [GR491](https://gr491.isit-europe.org/en/) (INR) looks at water from several angles:
- [“Is WUE (Water Usage Effectiveness) available?”](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-the-total-water-consumed-by-the-data-80eb08), with **High** priority and a threshold of **1 L/kWh**, two and a half times less demanding than the RGESN's 0.4 L/kWh;
- [“Does the water used come from the drinking water supply?”](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-there-is-no-unnecessary-water-treatment-required-873ae8): cooling with drinking water means treating it for nothing;
- two pieces of advice on groundwater and the quality of the water discharged.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Web hosting manager, CSR/digital sustainability manager

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link the factsheet [**RWEB 0096 — “Choose an eco-friendly web-host”**](https://rweb.greenit.fr/en/fiches/RWEB_0096-choose-an-eco-friendly-web-host) to 8.4. It counts the WUE among the data centre's efficiency indicators, along with the PUE and CUE, but does not set a threshold for it.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Web hosting manager, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) ask, in the “Provider selection” success criterion of the guideline [**“Use sustainable hosting”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), to favour hosting providers that publish their WUE. They do not set a threshold.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed on 13 December 2026.

| Site | Declaration | Declared WUE |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not validated | “Unknown” |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validation in progress | “The WUE depends on Ecritel's data centre suppliers” |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not validated | “Studies are under way to assess the WUE and minimise it.” |

**None of the three services knows the WUE of its hosting.** The RGESN said as much: water consumption is “still relatively poorly documented”.

**DiaLog** (beta.gouv.fr) relies on [Scalingo's RGESN page](https://doc.scalingo.com/compliance/rgesn), where the WUE “is not monitored” and “may nevertheless be an area for improvement for 2023”. The page has not been updated since 26 May 2023.

For these three services, the 2025 French act provides a source: if their data centres reach 500 kW of IT power, the operator now publishes their water consumption every year (see [criterion 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Web hosting manager

- [criterion 8.3](../8-3_pue/) (PUE): to be read together with the WUE, because cooling makes them vary in opposite directions;
- [criterion 8.1](../8-1_demarche-hebergeur/) (hosting provider's strategy): water consumption is one of the four indicators that the hosting provider must monitor;
- [criterion 8.6](../8-6_localisation/) (location): water stress depends on where the data centre is.

{{% /tab %}}
{{< /tabs >}}
