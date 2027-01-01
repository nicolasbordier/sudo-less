---
weight: 300
title: "8.3 - Hosting PUE"
description: "RGESN criterion 8.3: obtain the real-world PUE of the data centre that hosts the service, with its method, category and period, and check that it is less than 1.5."
icon: "bolt"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a hosting provider with a low PUE (Power Usage Effectiveness)?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.3 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not use hosting |
| **Occupations concerned** | Web hosting manager, CSR/digital sustainability manager, Purchasing manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Know the PUE of one’s hosting provider. Reduce the energy consumption required for the proper operation and cooling of the servers required for hosting. Data centres are encouraged to reduce and limit the energy required to keep servers running and cool.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

It is recommended that the data centre’s PUE be a factor when choosing the hosting solution. For hosting providers that have been in operation for more than two years, PUE must be measured based on their "real-world" value and not "by design," and using a methodology based on internationally recognised norms and standards (e.g. ISO standards).

Select a hosting provider that indicates its PUE and the strategy implemented to reduce it. The information provided on this indicator is accompanied by information on the methodology used to measure it, based on internationally recognised standards (by ex. ISO/IEC 30134) and in particular on the type of PUE that is measured (type 1, 2 or 3).

Power usage effectiveness is an energy efficiency indicator that consists of a ratio between the total energy consumed by the entire operations centre (including cooling, air treatment, inverters, etc.) and the part that is actually consumed by the IT systems the centre operates (servers, storage, network). A PUE of close to 1 indicates excellent data centre power performance. Typically, hyperscalers have a PUE of 1.1 compared to 2 for older data centres. Improving this indicator can, however, degrade other indicators, without reducing either the overall impact or energy consumption, hence the benefit of monitoring several indicators (energy consumption, water consumption, equipment management policy, etc. see criterion 8.1.).

N.B.: Newer data centres do not yet have sufficient fill capacity for the actual PUE to be a useful indicator. For a centre with less than two years of operation, PUE by design is a better indicator to refer to, but only to avoid the risk of obsolescence.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

What is the digital service host’s PUE?

Check that the digital service’s hosting provider has published this performance indicator.

To validate the criterion, choose a hosting provider with a “real-world” PUE of less than 1.5 (or a PUE by design less than or equal to 1.3 if the host's facilities have been in operation for less than two years – in which case the criterion will have to be reassessed after the two-year period).

If possible, provide a link to or proof of the hosting provider’s PUE in the service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Purchasing manager, Web hosting manager

**1. Identify the data centre** that hosts the service, at the end of the hosting chain ([criterion 8.1](../8-1_demarche-hebergeur/)). A platform may rely on several sites, each with its own PUE.

**2. Ask for the real-world PUE of this site**, with the five points in the [“Reading a PUE”](#complement-lire-un-pue) tab. A data centre with 500 kW of IT power or more publishes the data behind its PUE every year, by 15 May at the latest (see the “What the law requires” tab of [criterion 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**3. Compare with the threshold**: less than 1.5 in real-world terms. For a recent site, 1.3 at most “by design”, with a reassessment date two years after it goes into service.

**4. Choose the offer or region.** When a hosting provider publishes a PUE for each site, the region of the service can be chosen accordingly.

**5. Document** in the ecodesign declaration: the value, the site, the period, the category, any verification and the link to the hosting provider's publication.

{{% /tab %}}

{{% tab tabName="Reading a PUE" id="Lire un PUE" %}}

Occupation(s) concerned: Web hosting manager, CSR/digital sustainability manager

A PUE of 1.5 means that for every 1 kWh consumed by the servers, the data centre consumes 0.5 more for cooling, inverters and lighting. Before comparing two values, check five points:

| Point | Why |
|---|---|
| **Real-world or “by design”** | The design value is a target. The RGESN only accepts a real-world PUE after two years of operation |
| **Period** | The PUE is calculated on the energy of a whole year: an instantaneous value, measured on a cold day, is better than it will be in summer |
| **Category** | The ISO/IEC 30134-2 standard distinguishes three categories, depending on where IT energy is measured: at the output of the inverter (1), at the output of the power distribution (2) or at the input of the equipment (3). The higher the category, the more accurate the measurement |
| **Scope** | A group or “weighted” average mixes different sites. What is needed is the PUE of the site that hosts the service |
| **Verification** | A value published without an audit report does not say whether the calculation follows the standard (ISO/IEC 30134-2, or the European EN 50600-4 series). Ask whether a third party has verified it |

**The PUE does not measure everything.** It says nothing about the efficiency of the servers themselves. It can also fall at the cost of consuming more water, through evaporative cooling ([criterion 8.4](../8-4_wue/)), or make heat recovery more difficult ([criterion 8.7](../8-7_chaleur-fatale/)).

**A ratio is not a consumption.** According to its [2026 environmental report](https://sustainability.google/google-2026-environmental-report/), Google maintained an average PUE of 1.09 in 2025. Over the same period, the electricity consumed by its data centres rose from 30.6 to 42.4 TWh, i.e. 38% more. A good PUE says nothing about the growth of the fleet.

**An example of complete publication.** [OVHcloud's 2025 indicators](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf), for the financial year ending at the end of August 2025, give for each site the PUE, its category, the WUE and the share of renewable electricity, with the history of the PUE over three years. In France: Roubaix 1.30, Gravelines 1.21, Strasbourg 1.19, all in category 2.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Web hosting manager, Purchasing manager

The [GR491](https://gr491.isit-europe.org/en/) (INR) asks for the PUE with **High** priority, with a more demanding test than the RGESN: [“Is the PUE less than or equal to 1.2?”](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-the-total-power-consumed-by-the-data-2afccb) The score goes from 100 at 1.2 or less to 0 above 1.8. A hosting solution at 1.4 validates the RGESN, which asks for less than 1.5 in real-world terms, but only scores 75 points out of 100 in the GR491.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Web hosting manager, Purchasing manager

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link the factsheet [**RWEB 0096 — “Choose an eco-friendly web-host”**](https://rweb.greenit.fr/en/fiches/RWEB_0096-choose-an-eco-friendly-web-host) to 8.3. Its validation rule asks for a hosting provider PUE of 1.5 at most, the RGESN's threshold for a real-world PUE. It does not provide for the 1.3 threshold that the RGESN sets for a PUE “by design”.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Web hosting manager, Purchasing manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) ask, in the “Provider selection” success criterion of the guideline [**“Use sustainable hosting”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), to favour providers that publish their PUE. They do not set a threshold.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed on 13 December 2026.

| Site | Declaration | Declared PUE | Method and period |
|---|---|---:|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not validated | 1.64 | Weighted average of Outscale's suppliers, 2021 |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validation in progress | — | — |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validated | 1.46 | Not specified |

**DiaLog** (beta.gouv.fr) is the most precise about the method, and this is what shows the limits of its value. According to [Scalingo's RGESN page](https://doc.scalingo.com/compliance/rgesn), this weighted PUE is “an average of the PUEs of the data centre suppliers, in proportion to the number of racks”. It dates from 2021 and exceeds the 1.5 threshold. The PUE of the site that actually hosts the service is still unknown.

**Musée d'arts de Nantes** (Nantes Métropole) writes that “The PUE depends on Ecritel's data centre suppliers”. The museum can ask them for it: for a site with 500 kW of IT power or more, the operator now publishes the PUE data every year (see [criterion 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**FACE** (Regional Planning, Ecology and Housing ministries) declares a PUE of 1.46, below the threshold, but without a period or category. Its declaration also justifies [criterion 8.7](../8-7_chaleur-fatale/) with a PUE “less than or equal to 1.2”, which contradicts this value.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Web hosting manager

- [criterion 8.1](../8-1_demarche-hebergeur/) (hosting provider's strategy): the PUE is one of the indicators to be published;
- [criterion 8.4](../8-4_wue/) (WUE): to be read together with the PUE, because one can fall at the expense of the other;
- [criterion 8.7](../8-7_chaleur-fatale/) (heat): a real-world PUE of less than 1.3 also makes it possible to validate 8.7.

{{% /tab %}}
{{< /tabs >}}
