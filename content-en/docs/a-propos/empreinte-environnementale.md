---
weight: 320
title: "Environmental footprint of the site"
description: "Environmental footprint of sudo-less.dev: method, results per read and per year, assumptions, limitations, reduction goals and budget per page."
icon: "footprint"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

This page details the environmental footprint of **sudo-less.dev**, its goals and its budget per page. It complements the [ecodesign declaration](../declaration-ecoconception/), for criteria 1.5, 4.15 and 6.1.

*This page is translated from French. The footprint is that of the French factsheets; the budget per page is measured in the four languages.*

## Method

Assessed on 1 November 2026 and updated on 29 December 2026, for criterion 1.5. This is a simplified assessment, not a full life cycle assessment: it is based on generic data, including for hosting. It follows ADEME's [PCR for digital services](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) (in French, version 2, June 2026), reread on 12 December 2026 without changing the calculations. The share of a device is allocated by usage time, that of the network by volume of data transferred: these are second-choice rules in the PCR, justified in the [limitations](#limites). The manufacturing impacts of devices come from ADEME's Base IMPACTS, through the [Boavizta API](https://api.boavizta.org/) 3.0.0, and not from manufacturers' declarations, whose scopes differ. Lifespans, consumption and the network come from the 2022 [ADEME-Arcep study](https://www.arcep.fr/uploads/tx_gspublication/etude-numerique-environnement-ademe-arcep-volet02-synthese_janv2022.pdf) (in French). The [`scripts/estimate-footprint.py`](https://github.com/nicolasbordier/sudo-less/blob/main/scripts/estimate-footprint.py) script repeats the whole calculation.

**Functional unit: reading an entire RGESN factsheet**, in France, on a laptop connected to a home router or on a smartphone over 4G. A factsheet takes 7.6 minutes to read on average (78 factsheets in French, reading time displayed under their title). The calculation counts 100 KB transferred: the [budget per page](#budget-par-page).

## Per factsheet read {id="par-lecture-dune-fiche"}

| Per factsheet read | Laptop | Smartphone |
|---|---:|---:|
| Greenhouse gas emissions | 1.8 g CO2e | 1.6 g CO2e |
| Primary energy | 39 kJ | 24 kJ |
| Abiotic resources (minerals and metals) | 83 µg Sb eq. | 39 µg Sb eq. |
| Blue water, for electricity only | 1.3 mL | 0.19 mL |

The manufacture of the device accounts for 96% of the emissions of a read on a laptop, and 99% on a smartphone. The rest comes almost entirely from the device's electricity: the network accounts for less than 0.1%, hosting for less than 0.01%. The footprint of a read therefore depends on its duration, not on the weight of the page. A 10-minute factsheet, the longest allowed, emits 2.4 g CO2e on a laptop. Each factsheet displays the footprint of reading it under its title, next to its reading time: 0.23 g CO2e per minute, the average of the laptop and smartphone (criterion 4.15).

## Annual projection

Visits have only been monitored since 1 January 2027 ([visit statistics](../declaration-ecoconception/#statistiques-de-visite)): the projection assumes 10,000 factsheet reads per year, to be replaced by an observed value at the October 2027 review.

| Per year | Greenhouse gases | Primary energy | Abiotic resources | Water, electricity only |
|---|---:|---:|---:|---:|
| 10,000 reads, all on a laptop | 18 kg CO2e | 390 MJ | 827 mg Sb eq. | 13 L |
| 10,000 reads, all on a smartphone | 16 kg CO2e | 237 MJ | 394 mg Sb eq. | 1.9 L |
| Building and publishing the site: 153 publications in 12 months, since 1 July 2026 | 0.027 kg CO2e | 0.7 MJ | 0.12 mg Sb eq. | Not assessed |

Depending on the share of smartphones, the site would therefore emit 16 to 18 kg CO2e per year, around 4% of the annual digital footprint of a person living in France (434 kg CO2e in 2022, according to the [update of the ADEME-Arcep study](https://ecoresponsable.numerique.gouv.fr/docs/2024/etude-ademe-impacts-environnementaux-numerique.pdf) published in January 2025, in French). Publications account for less than 0.2% of this. A publication on GitHub Actions lasts 193 seconds and emits 0.29 g CO2e, 8.0 kJ and 1.3 µg Sb eq. Checking the budget per page takes up 143 seconds of it. These values, recorded on 29 December 2026, before the change of hosting provider, are the average of the four publications of the site in its four languages, which lasted from 182 to 207 seconds (see the [goals](#objectifs)).

## Assumptions

| Item | Assumption | Source |
|---|---|---|
| Laptop | 181 kg CO2e for manufacture, 5-year lifespan, 29.1 kWh per year | ADEME's Base IMPACTS through the Boavizta API, ADEME-Arcep |
| Smartphone | 84 kg CO2e for manufacture, 2.5-year lifespan, 3.9 kWh per year | ADEME's Base IMPACTS through the Boavizta API, ADEME-Arcep |
| Use of a device | 7.2 hours per day. A read is allocated a share of manufacture and consumption in proportion to its duration. | Boavizta (default value), ADEME's PCR (time criterion) |
| Electricity in France | Per kWh: 46 g CO2e, for the average mix consumed in 2025, required by the PCR, including upstream fuels and power plant construction; 11.3 MJ of primary energy; 0.9 L of water, i.e. the cooling water of power plants (12% of the 4.1 billion m³ of fresh water consumed each year in France) divided by the 542 TWh generated per year from 2010 to 2018 | ADEME's Base Empreinte, [as used by Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone) (GHG); Boavizta (primary energy); [SDES](https://www.statistiques.developpement-durable.gouv.fr/leau-en-france-ressource-et-utilisation-synthese-des-connaissances-en-2021) and RTE (water) |
| Network | 0.034 kWh per GB on the fixed network, excluding the home router; 0.24 kWh per GB on the mobile network | ADEME-Arcep |
| Hosting | Upper bound: an entire server, busy sending the page at 1 Gbit/s | Boavizta (default server) |
| Build | GitHub Actions machine with 4 processors and 16 GB of memory, half loaded, in the United States | Boavizta (Azure d4ads_v5 instance) |
| Audience | 10,000 factsheet reads per year | Assumption, until the October 2027 review |

## Limitations {id="limites"}

- **Primary energy**: the API does not calculate it for the manufacture of devices. The “fossil resources” indicator (`adpf`), which includes uranium, replaces it. In the ADEME-Arcep study, the two indicators differ by 3% for the whole of French digital technology.
- **Water**: only the water consumed to generate electricity in France is counted. No open source gives the water consumed by the manufacture of devices: the Base IMPACTS value, provided by Boavizta, is negative, and the ADEME-Arcep study does not measure water. The published value is therefore a minimum, probably far below reality. The PCR lists this water consumption among the optional flow indicators; its indicator of impact on water, resource depletion, is not calculated here. The water for the build, in the United States, is not assessed.
- **Usage time**: the PCR places a physical criterion ahead of it, the storage and computing power that a read uses on the device, which the site does not measure. With 3.6 hours per day instead of 7.2, the share of manufacture allocated to a read doubles.
- **Network**: the fixed share of the home router, which is always on, is not counted: the PCR allows it to be neglected when the connection is used for many services. The manufacture of the network is not counted either. Even multiplied by ten, the network's share would remain below 1%.
- **Load rate**: the PCR asks for it to be taken into account. The upper bound for hosting assumes a server at full capacity while sending; with a server loaded at 10%, hosting's share would be ten times higher and would remain below 0.1%.

## Goals {id="objectifs"}

| Goal | Indicators | Start (November 2026) | Target | Means |
|---|---|---|---|---|
| Not making the reading of a factsheet heavier | All four | Laptop: 1.6 g CO2e, 34 kJ, 73 µg Sb eq., 1.1 mL. Smartphone: 1.4 g CO2e, 21 kJ, 35 µg Sb eq., 0.17 mL | Until 2030, with constant assumptions, no more than the December 2026 values: 1.8 g CO2e on a laptop and 1.6 g on a smartphone | Average reading time of factsheets of 7.6 minutes at most, 10 minutes at most for each one ([Contribute](../contribuer/) page); budget per page checked on each publication |
| Reducing the footprint of a publication | Greenhouse gases, primary energy, abiotic resources | 0.37 g CO2e, 10 kJ, 1.6 µg Sb eq. | −50% by October 2027 | Speeding up the check of the budget per page |

**The reading goal was raised on 26 December 2026.** Set in November, the first ceiling was an average of 6.7 minutes. It was not met: the content added in December, including an “Implementation” tab in 66 factsheets, raised the average to 7.6 minutes, and the footprint of a read rose accordingly, by 13%. This content helps readers apply the criteria: it is kept, and the ceiling becomes 7.6 minutes. The limit of 10 minutes per factsheet does not change, and all the factsheets meet it.

**The footprint of a publication has hardly fallen.** Assuming a half-loaded machine, it is 0.29 g CO2e, compared with 0.37 g at the start. But the processors are now fully busy during the budget check: taking this into account, it is 0.35 g, 6% less than at the start. Since 26 December 2026, several instances of Chrome have shared the pages during this check, and each page is now measured at only one screen size. The translations have absorbed most of the gain: the site has around four times as many pages as in November, and each one is checked. Before the German pages, a publication lasted 161 seconds and emitted 0.28 g with the same calculation. Locally, on 4 processors as at GitHub, the 552 pages in the four languages take 141 seconds, compared with around 13 minutes one after the other at both sizes.

For reading, the goal is a cap, not a reduction. A fall of 6% per year, in line with ITU-T L.1470, would mean shortening the factsheets every year: the manufacture of the device accounts for more than 90% of the footprint and does not depend on the site. The site does have an effect on it, however, by remaining usable on old devices (criteria 2.2 and 2.4), which extends their lifespan; this calculation does not measure that effect.

The assessment is repeated every year in October, with the ecodesign declaration: the script gives the new values, the average reading time, the average duration of the latest publications and the footprint per minute displayed under the title of the factsheets.

## Budget per page {id="budget-par-page"}

Each page of the site must meet this budget on first load: cache disabled, page fully scrolled, with no interaction.

| | Budget | Maximum measured | Heaviest page |
|---|---:|---:|---|
| Weight transferred | 100 KB | 78 KB | [Ecodesign declaration](../declaration-ecoconception/), German version |
| Requests | 10 | 7 | All pages, except the home and error pages |
| DOM elements | 1,500 | 1,179 | [Factsheet 6.5](../../rgesn/frontend/6-5_chargement-ressources/), German version |

Measured on 31 December 2026 in Chromium 159 on the site's 552 pages, in French, English, Spanish and German, including the error pages, at 1,366 × 768 and 390 × 844 pixels: all of them meet the budget. The DOM counts all the tags on the page, including those of SVG images.

The budget is checked on each publication, before going online: the built site is served locally, compressed with gzip, and each page is loaded in Chrome at 1,366 × 768 pixels. A page loads the same files at every screen size: the measurement at 390 × 844 pixels, which verifies this, is repeated every year in October (`--all-sizes` option of the `check-budget.py` script). If a page exceeds the budget, the publication fails. Each page displays its own weight and number of requests in the footer, taken from this measurement and rounded up to the nearest KB.

At 512 kbit/s, the speed tested for criterion 2.3, 100 KB are transferred in around 1.6 seconds.

The budget covers the loading of the page. It does not count search: when typing starts, search downloads its library and index, in 2 requests and 394 KB (425 KB in French), a weight announced as soon as it is opened (criterion 4.12).

With the cache, going from one page to another only downloads the HTML: 1 request and 24 KB at most. A page viewed again within the hour requires no download; beyond that, only its HTML is downloaded again (criterion 6.2).
