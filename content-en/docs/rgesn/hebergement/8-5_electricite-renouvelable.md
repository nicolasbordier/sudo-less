---
weight: 500
title: "8.5 - Electricity from renewable sources"
description: "RGESN criterion 8.5: distinguish low-carbon from renewable electricity, prefer direct purchase agreements (PPAs) to guarantees of origin, and ask the hosting provider for the quantity contracted by type of supply."
icon: "solar_power"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a hosting provider whose energy source is documented, and which is primarily renewable?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.5 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Low |
| **Applicability** | N/A if the service does not use a hosting service |
| **Occupations concerned** | Web hosting manager, CSR/digital sustainability manager, Purchasing manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.5/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The objective of this criterion is to promote transparency on the origin of data centres' electricity consumption and to work towards the energy transition, in particular the development of renewable energies.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Ask the hosting provider about its policy in terms of electricity purchase. PPAs (Power Purchase Agreements) for long-term renewable energy contracts are considered to be of higher quality than certificates of origin for electricity.

See the report [Development of the EU Green Public Procurement (GPP) criteria for data centres, server rooms and cloud services](https://publications.jrc.ec.europa.eu/repository/handle/JRC118558). The annual quantity of energy contracted will thus have to be reported, including: via PPA on the French grid but off-site, via self-consumption therefore on site (potentially by PPA or full support of capital costs and others) and via guarantees of origin. For guarantees of renewable origin, additionality must be proven.

Secondarily, a standardised performance indicator can be monitored: the REF, the Renewable Energy Factor. The share of low-carbon electricity is also relevant data for understanding the environmental footprint of the hosting provider’s energy mix.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Ensure the hosting provider’s transparency in terms of renewable energy.

Ask for proof of the origin of the electricity consumed by the host (PPA – Power Purchase Agreement as a first choice, otherwise Certificate of Origin of the electricity).

The criterion is validated if the digital service’s host is transparent about its energy mix and documents a policy of majority use of renewable energies, having an actual impact in reducing demand for fossil energy. In addition to the REF indicator, the hosting provider must provide the annual quantity of energy contracted as described in the "implementation" section to document its renewable energy policy.

Document in the origin of the electricity consumed by the hosting provider service's Ecodesign declaration of conformity, e.g. by referring to their relevant detailed documentation.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Purchasing manager, Web hosting manager

**1. Ask the hosting provider for the annual quantity of electricity contracted**, broken down between the three means in the [“Low-carbon is not renewable”](#complement-bas-carbone-nest-pas-renouvelable) tab, as the testing method requires. The words “green energy contract” are not enough: this is generally a contract backed by guarantees of origin.

**2. Ask for supporting documents**: PPA contract, or guarantee of origin certificates with their country and year of production.

**3. Check the majority share** on the electricity of the site that hosts the service, not on the hosting provider's offices.

**4. Document** in the ecodesign declaration: the renewable share, its breakdown by means and the link to the hosting provider's documentation. If the share is not a majority, say so, as FACE does (see the [“Case studies”](#plus-loin-retours-dexperience) tab).

{{% /tab %}}

{{% tab tabName="Low-carbon is not renewable" id="Bas carbone n'est pas renouvelable" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Web hosting manager

In France, this distinction decides the criterion. According to [Electricity Maps](https://www.electricitymaps.com/grid-in-review-2025/france), the share of electricity consumed in France was:

| Share of electricity consumed in France | 2024 | 2025 |
|---|---:|---:|
| Low-carbon (renewable and nuclear) | 95.9% | 96.3% |
| Renewable | 28.6% | 27.9% |

A French data centre powered by the grid, without any special contract, therefore consumes very low-carbon electricity, but **not mostly renewable** electricity. It validates [criterion 8.6](../8-6_localisation/) (location), not 8.5.

To reach a majority share, the hosting provider has three means, which the RGESN asks to be detailed; it considers PPAs to be of better quality than guarantees of origin:

| Means | What it is | What to ask for |
|---|---|---|
| Off-site PPA | A long-term purchase agreement with a specific wind or solar farm, which may finance its construction | The annual quantity and the production site |
| Self-consumption | Production on the data centre site | The quantity produced and consumed on site |
| Guarantees of origin | A certificate per renewable MWh produced, bought separately from the electricity | The quantity, the origin, and proof of additionality |

The REF indicator in the ISO/IEC 30134-3 standard gives the renewable share, but not the means used: a REF of 100% obtained through guarantees of origin does not necessarily finance new production.

**Certificates also lower declared emissions.** *Market-based* emissions deduct the certificates purchased. *Location-based* emissions are based on the mix of the grid that actually supplies the site. The gap can be considerable. According to [The Guardian](https://www.theguardian.com/technology/2024/sep/15/data-center-gas-emissions-tech) (15 September 2024), from 2020 to 2022, the *location-based* emissions of the company-owned data centres of Google, Microsoft, Meta and Apple were 7.62 times higher than their official figures. In 2022, Meta declared 273 tCO2e for its data centres, compared with more than 3.8 million tonnes *location-based*. Microsoft declared 280,782 tCO2e, compared with 6.1 million. [Criterion 8.1](../8-1_demarche-hebergeur/) asks for both values.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Purchasing manager, CSR/digital sustainability manager

The [GR491](https://gr491.isit-europe.org/en/) (INR) raises the question in its [recommendation 4 of the Hosting family](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=4): “Does the electricity come from renewable energy?”

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Purchasing manager, CSR/digital sustainability manager

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link the factsheet [**RWEB 0095 — “Choose an eco-friendly electricity provider”**](https://rweb.greenit.fr/en/fiches/RWEB_0095-choose-an-eco-friendly-electricity-provider) to 8.5. It acknowledges that there is no robust mechanism to guarantee the origin of the electricity consumed. Yet its validation rule is satisfied with proof of purchase of guarantees of origin. The RGESN goes further: it places PPAs ahead of guarantees of origin and, for the latter, asks for additionality to be proven.

{{% /tab %}}

{{% tab tabName="ADEME's PCR" id="RCP de l'ADEME" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Web hosting manager

[ADEME's PCR for a digital service](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) (in French; version 2, June 2026), the LCA method for digital services drawn up by the French agency for ecological transition, does not accept the same means as 8.5. It calculates electricity with the country's average mix. Only on-site production reduces the footprint assessed: self-consumed, if none of its certificates have been sold on, or purchased through an on-site PPA. Guarantees of origin do not count. Nor do off-site PPAs: the PCR plans to allow them once a standards framework makes it possible to prove that they finance new production.

Validating 8.5 with guarantees of origin or an off-site PPA therefore does not reduce the footprint calculated according to the PCR.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: CSR/digital sustainability manager

In the guideline [**“Use sustainable hosting”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026), two success criteria frame 8.5:
- “Low-carbon electricity” asks to measure carbon intensity with local grid data (*location-based*), before any purchase of certificates;
- “Remaining emissions” accepts certificates for the remaining emissions, provided that they match “the time and location of the electricity used”, and that they are not counted twice.

An annual guarantee of origin, bought in another country, does not comply with this match of place and time.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed on 13 December 2026.

| Site | Declaration | Justification |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not validated | A “green energy contract” for Outscale's suppliers, not detailed |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validated | Data centres “100% supplied with renewable energy” |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not validated | Electricity from the French grid, low-carbon but with a minority renewable share |

**FACE** (Regional Planning, Ecology and Housing ministries) distinguishes low-carbon from renewable: France produces electricity that is “very largely low-carbon (93% over a year)”, but a “minority of it is of renewable origin (28% over a year)”. The criterion is therefore not validated, and the declaration explains why.

**DiaLog** (beta.gouv.fr) also says so: as the contract is not detailed, “it is not possible to know whether this is a majority share”. This is what Outscale must be asked: the quantity and the means.

**Musée d'arts de Nantes** (Nantes Métropole) validates the criterion on the word of its data centres, “100% supplied with renewable energy”, without specifying the means or the quantity contracted. The testing method asks for both. Without further details, this supply may rely on guarantees of origin, whose additionality would then have to be proven.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Web hosting manager

- [criterion 8.6](../8-6_localisation/) (location): the country's carbon intensity, not to be confused with the renewable share;
- [criterion 8.1](../8-1_demarche-hebergeur/) (hosting provider's strategy): *market-based* emissions take certificates into account, *location-based* ones do not;
- [criterion 8.10](../8-10_decalage-asynchrone/) (deferred processing): moving a computation to the hours when the grid is least carbon-intensive acts on the electricity actually produced.

{{% /tab %}}
{{< /tabs >}}
