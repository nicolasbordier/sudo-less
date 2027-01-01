---
weight: 200
title: "8.2 - Sustainable management of the hosting provider's equipment"
description: "RGESN criterion 8.2: choose a hosting provider that publishes the lifespan of its equipment, aims for more than eight years, repairs and reuses, and traces the end of life of its hardware."
icon: "recycling"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a hosting provider that provides a sustainable management policy for its equipment?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.2 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not use hosting |
| **Occupations concerned** | Web hosting manager, CSR/digital sustainability manager, Purchasing manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Prefer a hosting provider that has made sustainable equipment management commitments: environmental impacts of procuring this equipment, purchasing policy (sustainable purchasing, repairable), use policy (upgrade, repair for instance) and end-of-life policy (reuse and management of WEEE, Waste Electrical and Electronic Equipment).

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Select a hosting provider or ask for commitments from a hosting provider with a transparent and sustainable policy for its equipment management. Communication on the lifespan of equipment (servers, network switches, firewalls, routers, etc.) and on the management of the life cycle of its fleet. It would be useful, for instance, for the hosting provider to indicate a total lifespan of its equipment that is more than eight years old (or future targets if the host's installations are less than eight years old).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Check the hosting provider’s implementation of a sustainable IT equipment management plan. The plan should cover information on the lifespan of the equipment, the sustainable purchasing policy and the actions put in place to minimise the environmental footprint of the life cycle of the equipment used by the hosting provider. To validate the criterion, this plan must be referenced in the digital service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Purchasing manager, Web hosting manager

**1. Ask for the equipment management plan**, which the testing method requires to be referenced. It must answer five questions:

| Question | What to obtain |
|---|---|
| How long does the equipment remain in service? | The average lifespan by type (servers, storage, network), and the target |
| How is it purchased? | The purchasing criteria: warranty, availability of parts, repairability |
| Is it repaired? | The repair rate, as the GR491 requests |
| What becomes of its components? | The share reused. OVHcloud, for example, [announces](https://corporate.ovhcloud.com/en/newsroom/press-kit/sustainability/) 20 to 30% of server components reused each year |
| Where does it end up? | The refurbishment or recycling channel, with supporting documents |

**2. Compare with the eight-year target** of the RGESN. An average lifespan that is not published, or that is less than eight years without a target, does not make it possible to validate the criterion.

**3. Act on your own share.** The service does not choose the hosting provider's servers, but it chooses how many it occupies. Sizing instances to actual needs ([criterion 3.2](../../architecture/3-2_architecture-elastique/)) and switching off unused environments ([criterion 3.7](../../architecture/3-7_environnements-developpement-test/)) reduce the share of hardware used.

**4. Document** in the ecodesign declaration the link to the hosting provider's plan, the lifespan announced and its date.

{{% /tab %}}

{{% tab tabName="Why eight years" id="Pourquoi huit ans" %}}

Occupation(s) concerned: CSR/digital sustainability manager

The [Boavizta API](https://api.boavizta.org/) (version 3.0.0, queried on 13 December 2026) estimates, for a Dell PowerEdge R740 type server:
- manufacturing at **1,200 kgCO2e**, excluding end of life, within a range of 634 to 2,102 kg;
- an average consumption of **557 W**, i.e. about 4,900 kWh per year.

Boavizta counts French electricity at 98 gCO2e/kWh, a value published in 2021. With 46 g, the 2025 value of ADEME's Base Empreinte for the average mix consumed, including upstream ([used by Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone), in French), use emits about 225 kgCO2e per year, excluding cooling:

| Lifespan | Manufacturing | Use | Total per year |
|---|---:|---:|---:|
| 4 years | 1,200 kg | 898 kg | 525 kg |
| 8 years | 1,200 kg | 1,797 kg | 375 kg |

Over 4 years, manufacturing accounts for more than half of the server's footprint (57%). Keeping it for 8 years reduces its annual footprint by almost 30%. A new server consuming 20% less would only save 45 kg per year, i.e. 27 years to offset its manufacture.

The calculation only covers the climate. Manufacturing weighs even more heavily on the depletion of abiotic resources, which [8.1](../8-1_demarche-hebergeur/) also asks to monitor.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Web hosting manager, CSR/digital sustainability manager

[Recommendation 4 of the Hosting family](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=4) of the [GR491](https://gr491.isit-europe.org/en/) (INR) follows the life cycle of the hardware:
- [“Is the equipment repaired rather than replaced?”](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-the-repairability-of-equipment-and-the-effective-bec25d) (**Medium** priority), with one test: “Is the repair rate communicated?”;
- [“Is the end-of-life equipment recycled or upcycled (sale / donation / recycling, etc.)?”](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-the-renewal-of-the-technical-park-is-cab234), with the test “Is the chain traceable?”.

A third piece of advice seems to point in the opposite direction: [“Are servers and routers renewed when technologies allow better energy efficiency?”](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-technological-advances-and-the-efficiency-of-technical-1825e4) In France, where electricity is low-carbon, a more efficient server rarely offsets the manufacture of its replacement ([“Why eight years”](#complement-pourquoi-huit-ans) tab).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Purchasing manager, Web hosting manager

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link the factsheet [**RWEB 0096 — “Choose an eco-friendly web-host”**](https://rweb.greenit.fr/en/fiches/RWEB_0096-choose-an-eco-friendly-web-host) to 8.2; two of its points relate to equipment: the management of electronic waste (WEEE) and a responsible purchasing policy. It does not mention lifespan, which is at the heart of 8.2.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Purchasing manager, Web hosting manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) make the lifespan of hardware a success criterion, “Equipment longevity”, in the guideline [**“Use sustainable hosting”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting): “Extend the lifespan of hardware”, and buy new hardware from suppliers that make commitments on lifespan, updates and repair.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed on 13 December 2026.

| Site | Declaration | Published lifespan |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not validated | No |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validation in progress | No |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validated | No |

**DiaLog** (beta.gouv.fr) repeats Scalingo's answer: “Outscale does not have a policy for the sustainable management of equipment”. Repair is the priority, then cloud hardware is “sold on to a service provider”. The criterion is therefore not validated.

**Musée d'arts de Nantes** (Nantes Métropole) describes Ecritel's plan: it covers the “average lifespan of the equipment fleet”, the impact of purchasing and end of life. The sustainable purchasing policy is “being drafted”. The plan exists, but the declaration gives neither the link to it nor the lifespan: they would need to be added to validate the criterion.

**FACE** (Regional Planning, Ecology and Housing ministries) validates the criterion with three commitments from its hosting, including “extending the lifespan of hardware” on an infrastructure “more than 5 years old”. Yet the testing method asks for the plan to be referenced in the declaration, which is not the case.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Web hosting manager, Purchasing manager

- [criterion 8.1](../8-1_demarche-hebergeur/) (hosting provider's strategy): the equipment management plan is one part of it;
- [criterion 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (suppliers): the same questions, put to all suppliers;
- [criterion 2.2](../../specifications/2-2_anciens-terminaux/) (older devices): the same lifespan logic, on the user side.

{{% /tab %}}
{{< /tabs >}}
