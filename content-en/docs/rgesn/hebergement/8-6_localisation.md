---
weight: 600
title: "8.6 - Hosting location"
description: "RGESN criterion 8.6: host the service in a country whose electricity emits less than 100 gCO2eq/kWh, preferably near the users, check where the servers really are and quote the source of the carbon intensity."
icon: "location_on"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a hosting provider whose geographical location is consistent with its operations, and which minimises its environmental footprint?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.6 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not use a hosting service |
| **Occupations concerned** | Web hosting manager, CSR/digital sustainability manager, Logistics manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.6/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The goal is, first, to prefer hosting in a country where carbon intensity is low and, second, in a region where the majority of customers are located, to reduce the distance travelled by the data and thereby reduce the network infrastructure mobilised and its environmental footprint.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Choose a hosting provider whose servers are located in a country with low-carbon electricity (source: [Electricity Maps](https://app.electricitymaps.com/map)). Whenever possible, it is also advisable to prioritise a hosting provider located close to identified users and businesses (this does not mean adopting Edge Computing technologies but rather choosing a data centre close to the service’s users).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Identify users’ and the servers’ location.

The hosting company used to supply the digital service is located in a country whose electricity consumption has a carbon intensity that complies with the SBTi trajectory for reducing greenhouse gas emissions required by the Paris Agreement (the threshold of 100 gCO₂eq/kWh for the maximum annual carbon intensity can be used up to 2030, then of 80 gCO₂eq/kWh up to 2040 and 0 gCO₂eq/kWh thereafter – source: [Quick start guide for electric utilities](https://files.sciencebasedtargets.org/production/legacy/2020/06/SBTi-Power-Sector-15C-guide-FINAL.pdf) (PDF – 2 MB)) and, if possible (not necessary for validation of this criterion), in the country where the majority of its users are located.

Document the cities where the digital service is hosted in the Ecodesign declaration of conformity.

*Editor's note: the French original sets the threshold of 80 gCO₂eq/kWh from 2030 and that of 0 gCO₂eq/kWh from 2050, not 2040. It also asks for the country, not just the city, to be documented.*

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Web hosting manager

**1. Locate the users**, with the service's audience measurement: country and, if necessary, region.

**2. Locate the servers.** The hosting provider states the region chosen (for example `osc-fr1` at Scalingo). To check who owns a site's address and in which country it is registered:

```sh
ip=$(dig +short example.com | tail -n 1)
curl -sL "https://rdap.db.ripe.net/ip/$ip" | jq -r '.name, .country'
```

The RDAP query was tested on 30 October and 13 December 2026 on the sites in the case studies. For an address registered outside Europe, the query is redirected to the registry concerned, which does not always state the country. The country displayed is the one where the address is registered, not necessarily that of the server. Behind a CDN, the address is that of the cache server closest to the visitor, and the hosting provider must be asked for the origin.

To locate the data centre itself, Hubblo's [DCWatch map](https://datacenters.hubblo.org/) lists more than 2,200 European data centres in operation, with their operator and contact details, as open data under the ODbL licence.

**3. List everything that computes for the service**: scheduled tasks, continuous integration, third-party processing services. A task that runs somewhere other than at the declared hosting provider has its own location (see the [“Case studies”](#plus-loin-retours-dexperience) tab).

**4. Check the country's carbon intensity** on [Electricity Maps](https://app.electricitymaps.com/map): annual average, below 100 gCO2eq/kWh.

**5. Document** in the ecodesign declaration: country and city of the servers, country of the users, and carbon intensity with its source, year and method.

{{% /tab %}}

{{% tab tabName="Which carbon intensity?" id="Quelle intensité carbone ?" %}}

Occupation(s) concerned: CSR/digital sustainability manager

The 100 gCO2eq/kWh threshold applies to the country's annual average. For France, the sources give different values, depending on what they count:

| Source | Year | What is counted | Intensity |
|---|---|---|---:|
| [Electricity Maps](https://www.electricitymaps.com/grid-in-review-2025/france) | 2024 | Electricity consumed, including imports | 33.5 g |
| Electricity Maps | 2025 | Electricity consumed, including imports | 32.0 g |
| [RTE](https://analysesetdonnees.rte-france.com/en/annual-review-2025/ghg-emissions) (the French transmission system operator) | 2025 | Electricity produced, direct emissions | 19.6 g |
| RTE | 2025 | Electricity produced, life cycle | 29.0 g |
| ADEME's Base Empreinte, [used by Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone) (in French) | 2025 | Electricity consumed, including upstream fuel emissions and power plant construction | 46.1 g |

All of them are well below the 100 g threshold, and the 80 g threshold that will apply from 2030. The gap between them matters when comparing countries: compare values from the same source, the same year and the same method.

The RGESN's link to the SBTi guide, from which these thresholds come, starts with `chrome-extension://`: it only opens in the browser of the person who copied it. The direct address is given in the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) tab.

{{% /tab %}}

{{% tab tabName="Close to users" id="Proche des utilisateurs" %}}

Occupation(s) concerned: Web hosting manager

Proximity is secondary for validation, but it is still useful. For a French audience, hosting in France reduces the distance travelled by the data and the response time. It also avoids a global CDN, which multiplies copies of resources without any benefit for a local audience.

Proximity must not take precedence over carbon intensity. A neighbouring data centre, in a country whose electricity emits 300 g/kWh, emits ten times more than a more distant one at 30 g, for the same work.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Web hosting manager, Logistics manager

The [GR491](https://gr491.isit-europe.org/en/) (INR) adds an argument specific to the **logistics manager**: [“Is the data center located near the main activity?”](https://gr491.isit-europe.org/en/crit.php?id=2-hosting-physical-trips-to-datacenters-are-by-nature-e27365). Technical teams sometimes have to go on site, and the distance “must be minimised to reduce the impacts of this travel”. A related piece of advice asks whether the journeys are possible “by public transport or active travel”.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Web hosting manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) ask, in the guideline [**“Use sustainable hosting”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), to measure carbon intensity with local grid data (“Low-carbon electricity”). The guideline [**“Use Content Delivery Networks (CDNs) when beneficial”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) also advises, in its “Global CDNs” success criterion, to prefer geographically close hosting to a CDN for a purely local audience (see [criterion 6.7](../../frontend/6-7_domaine-unique/)).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed and the addresses of the sites checked on 13 December 2026.

| Site | Declaration | Network of the address (RDAP) | Declared location | Declared carbon intensity |
|---|---|---|---|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) | Validated | Outscale, France | Île-de-France | 33 g |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validated | Ecritel, France | Clichy | 56 g, “in 2023” |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validated | Not verifiable (login required) | Grenoble, three data centres | 53 g |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Not detailed | Ministry for the Ecological Transition, France | — | — |
| [RGESN site](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | Non-compliant (RGESN 2022) | GitHub, United States | “Don't know” | — |

**DiaLog, the museum and FACE validate the criterion, with three values** for the same country: 33, 53 and 56 g. They date from different years and do not all state their method. The criterion is validated in all three cases, because they are all below 100 g.

**DiaLog** (beta.gouv.fr) has some of its computations somewhere other than at Outscale. According to its [source code](https://github.com/MTES-MCT/dialog), the import of orders from Litteralis runs every working day on a GitHub Actions server (`runs-on: ubuntu-latest`), which then connects to the database at Scalingo. The location of this server is neither chosen nor declared.

**The RGESN site** is served by GitHub Pages. Its [ecodesign declaration](https://ecoresponsable.numerique.gouv.fr/declaration-ecoconception/), published on 28 February 2023 based on the 2022 version of the framework, considers the location criterion, then numbered 8.8, “non-compliant” in its [diagnostic table](https://ecoresponsable.numerique.gouv.fr/docs/2023/NumEcoDiag-site-ecoresponsable-numerique-gouv-fr-2023-02-28.ods), with “Don't know” as justification, like the eleven other hosting criteria. The address is registered in the United States, but the response comes from a cache in Paris (`X-Served-By: cache-par-…`). For a static site, it is this cache that serves French visitors; the origin is not published.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Web hosting manager

- [criterion 8.5](../8-5_electricite-renouvelable/) (renewable electricity): low-carbon electricity is not necessarily renewable;
- [criterion 8.4](../8-4_wue/) (WUE): water stress also depends on the location;
- [criterion 6.7](../../frontend/6-7_domaine-unique/) (single domain): a CDN is only useful if it provides a clear benefit;
- [criterion 8.10](../8-10_decalage-asynchrone/) (deferred processing): beyond the location, the time of the computation also makes carbon intensity vary.

{{% /tab %}}
{{< /tabs >}}
