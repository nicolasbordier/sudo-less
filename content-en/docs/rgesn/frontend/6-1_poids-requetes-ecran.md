---
weight: 100
title: "6.1 - Maximum weight and request limit per screen"
description: "RGESN criterion 6.1: work out a weight and request budget from the target connection, measure it without forgetting workers and iframes, automate it in continuous integration and publish it in the ecodesign declaration."
icon: "speed"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service restrict itself to a maximum size and a request limit per screen?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Frontend |
| **Criterion** | 6.1 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service is not based on the use of a screen |
| **Occupations concerned** | Developer, UX/UI designer, Product manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.1/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce or limit the downloaded data.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

The term "screen" or display is used here to refer to "virtual screen" and not to physical one. If the digital service is a website, the screen refers to the page, for an API, the screen refers to the server's response. Define and monitor indicators for:

- maximum data volume per screen, taking into account all downloaded assets (interface components, data, content, scripts, style sheets, etc.). For example, for a web page (with all resources loaded) that weighs 2 MB, the goal would be to go down to 1 MB. Depending on the context, this target can be much lower;
- maximum client/server requests per screen, taking into account all downloaded resources (interface components, data, content, scripts, style sheets, etc.). For example, a good target for a website would be fewer than 30 requests per page instead of 100.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

In the Ecodesign declaration of conformity display:

- the defined and proportionate maximum data volume per screen, and comply with this limit;
- the maximum number of queries per defined screen. Specify whether the limits on the number of requests relates only to web page’s loading or to its operation as well (e.g. web page with an input form; does the number of requests include field control requests?).

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer

**1. Measure a screen by hand.** In the browser's developer tools, **Network** tab:
- tick **Disable cache**, to measure a first load;
- reload the page and read the bottom of the panel: number of requests, bytes **transferred** (the network weight, the one the criterion is about) and size of the resources once decompressed;
- scroll through the page and use its features: resources loaded on demand (lazy-loaded images, map, search) are added to the counter.

**2. Do not forget anything.** The RGESN asks to count “all downloaded resources”. Three pitfalls, encountered while measuring the sites in the case studies:
- **workers**: a MapLibre map loads its tiles from a Web Worker. A tool that only observes the page itself misses them. On DiaLog's map, the measurement goes from 36 to 57 requests once workers are taken into account;
- **iframes from another domain** (embedded video, map, form): these are pages in their own right, with their own requests, which count as part of the screen (see [criterion 2.10](../../specifications/2-10_services-tiers/) on third-party services);
- **anti-bot protection**: an automated tool may receive a verification page instead of the site. During the measurements for the case studies, one of the sites returned a verification page of more than 1 MB: the result said nothing about the site itself.

**3. Automate the check** in continuous integration. Lighthouse's `budget.json` file was removed in version 12; [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md) assertions on the `resource-summary` audit are still available:

```json
{
  "ci": {
    "collect": {
      "url": ["http://localhost:8080/", "http://localhost:8080/map"]
    },
    "assert": {
      "assertions": {
        "resource-summary:total:size": ["error", {"maxNumericValue": 900000}],
        "resource-summary:total:count": ["error", {"maxNumericValue": 40}]
      }
    }
  }
}
```

The weight is expressed here in **bytes**. The check fails as soon as a screen exceeds the budget, before going into production. List the heaviest screens, not just the home page, and check once by hand, in the Network tab, that the tool does count the workers and iframes of these screens. The other measurement tools are summarised on the [Tools for frontend development](../../../outils/par-metier/dev-front/) page.

**4. For an API**, the “screen” is the server's response. The budget then applies to the size of the responses: pagination with a reasonable default page size, selection of the useful fields, compression ([criterion 6.3](../6-3_compression-ressources/)).

**5. Specify the scope**, as the testing method requires: does the budget cover loading only, or the use of the screen as well? For a form, field checks send requests (see [criterion 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/)); for a map, each movement loads new tiles.

**6. Document** in the ecodesign declaration. For example: “Budget per screen, measured on first load, cache disabled, without interaction: 900 KB transferred and 40 requests at most, workers and iframes included. Form field check requests are not counted. Automatic check at each merge with Lighthouse CI on the 5 heaviest screens.”

{{% /tab %}}

{{% tab tabName="Working out your budget" id="Calculer son budget" %}}

Occupation(s) concerned: Product manager, UX/UI designer

The RGESN asks for a “proportionate” maximum weight. Designers Éthiques suggest starting from the target display time (see the [“Designers Éthiques”](#sources-designers-ethiques) tab); the calculation is simple: the weight that a connection transfers in a given time is **bitrate × duration ÷ 8**. This does not include latency, which adds a delay to each round trip:

| Connection speed | In 3 s | In 5 s | In 10 s |
|---|---:|---:|---:|
| 512 kbit/s (low-speed fixed connection from [criterion 2.3](../../specifications/2-3_connexion-bas-debit/)) | 192 KB | 320 KB | 640 KB |
| 750 kbit/s (“Regular 3G”) | 281 KB | 469 KB | 938 KB |
| 1.5 Mbit/s | 563 KB | 938 KB | 1,875 KB |

The reverse calculation is just as telling: at 512 kbit/s, a 1 MB page takes nearly **16 seconds**.

To put these values into perspective, the [HTTP Archive](https://httparchive.org/reports/page-weight) measures millions of pages every month. In November 2026, the median page weighs about **2.6 MB for 69 requests** on mobile (3 MB and 74 requests on desktop). A quarter of mobile pages weigh less than about 1.2 MB, a tenth less than 510 KB. The RGESN's examples (1 MB, 30 requests) therefore place a page among the lightest on the web, in roughly the lightest fifth.

The calculation also makes it possible to check that a published budget keeps its promises. The [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) declaration (ecology ministries) targets a service “that can be used comfortably at the ‘Regular 3G’ level, i.e. 750 kbps”, and sets 2 MB per page to achieve this. At 750 kbit/s, 2 MB take more than **21 seconds**. The budget is met (see the case studies), but it does not guarantee the comfort announced: the target should be around 470 KB for a display in 5 seconds.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Product manager

The [GR491](https://gr491.isit-europe.org/en/) (INR) raises the question of weight in [recommendation 10 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=10), with **High** priority: [“Is the size of data stored on user device limited?”](https://gr491.isit-europe.org/en/crit.php?id=10-frontend-all-items-transfered-to-user-device-have-6a7990) Its test is almost the same as the RGESN's: “Is a maximum volume of the components transferred to the user device defined?” It points out that these elements weigh twice: on network transfers and “on the processing needed to handle them on the user device”.

For requests, the advice [“Is there a follow-up of the number of requests?”](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-operations-carried-out-on-the-front-27449c), in [recommendation 6](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6), changes scale: “How many requests are used for a user journey?” A light screen can be part of a heavy journey if it takes ten screens to complete a task. This is the link with [criterion 4.3](../../ux-ui/4-3_parcours-navigation/) (clickstream).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link five factsheets to criterion 6.1, but none on page weight. Three are about requests:
- [**RWEB 0047 — “Limit the number of HTTP requests”**](https://rweb.greenit.fr/en/fiches/RWEB_0047-limit-the-number-of-http-requests), linked to criteria 6.1 and [4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/), sets a numerical threshold: **40 HTTP requests** at most per page. The RGESN gives fewer than 30 as an example. The factsheet justifies this threshold on the server side: the more requests a page makes, the fewer pages each server can serve. Its techniques (concatenating JS and CSS files, grouping icons, loading images on demand) partly date from before HTTP/2, which sends several requests over a single connection. The cost of a request has fallen on the network side, but each one is still an exchange that the server has to process.
- [**RWEB 0112 — “Avoid redirections”**](https://rweb.greenit.fr/en/fiches/RWEB_0112-avoir-redirections): each redirection is one more request, with no useful content. Validation rule: **one** redirection at most.
- [**RWEB 0062 — “Optimise cookie size”**](https://rweb.greenit.fr/en/fiches/RWEB_0062-optimise-cookie-size) points out that a cookie is included in every HTTP request: its weight is multiplied by the number of requests on the screen.

The other two are about static error pages ([RWEB 0020](https://rweb.greenit.fr/en/fiches/RWEB_0020-display-static-error-pages)) and JavaScript processes that run for too long ([RWEB 0053](https://rweb.greenit.fr/en/fiches/RWEB_0053-avoid-blocking-times-caused-by-long-running-javascript-processes)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Product manager

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 6.1 in its section [**3. Assessing and measuring**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/3-assessing-and-measuring), under the heading “Environmental budgeting”.

It suggests reasoning backwards: “Instead of designing the page and then measuring its impact”, ask yourself “what is the maximum size my page can be for it to be loaded up quickly no matter the conditions (network, device)?”. Its example is a train timetable site, viewed on a smartphone on the train, with a potentially weak network, which must be displayed in less than 3 seconds. The maximum weight follows from these conditions (see the [“Working out your budget”](#complement-calculer-son-budget) tab).

Among the questions to ask, the last one gives the criterion its meaning: “Who am I currently excluding from using my digital service if it requires the transfer of X MB in data to be used adequately?”

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French) also involves designers in the choice of the request limit, because “everything designers add to their mock-up will affect this number: font variants, images, plugins…”.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Product manager

The guideline [**“Set goals based on performance and energy impact”**](https://www.w3.org/TR/web-sustainability-guidelines/#set-goals-based-on-performance-and-energy-impact) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) asks, in its “Performance goals” success criterion, to “Set clear performance and environmental goals for the project, including limits on requests, elements rendered, or other measurable resource use”.

The W3C uses the same limits as the RGESN (requests, resources consumed) and adds one: the number of **elements rendered**. A page can be light to transfer and still be costly for the device if it contains thousands of elements to lay out. The guideline's second criterion, “Energy intensity”, points in the same direction: complex rendering, rich in scripts and media, will “increase the computational complexity of rendering”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

Three public services have published a budget per screen, presented under [criterion 1.5](../../strategie/1-5_objectifs-environnementaux/). Their pages were measured on 20 October 2026: first load in Chromium 155, cache disabled, without scrolling or interaction, workers and iframes included, on a computer screen (1366 × 768 pixels).

| Service and declared budget | Screen measured | Requests | Weight transferred |
|---|---|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/ecoconception): 40 requests, 900 KB | Home page | 36 | 1,034 KB |
| | Map of restrictions | 57 | 2,041 KB |
| | List of orders | 31 | 821 KB |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/): 30 requests, 750 KB | Home page | 53 | 1,472 KB |
| [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception): 120 requests, 2 MB, 5 domains | Home page | 46 (2 domains) | 1,039 KB |

On a smartphone screen (390 × 844), the results are similar: 37 requests and 1,034 KB for DiaLog's home page, 52 requests and 1,265 KB for that of Musée d'arts de Nantes, 46 requests and 1,030 KB for SPOTE.

- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) in fact marks the criterion **“Not validated”**: “This criterion cannot be validated at present because of the loading of the map, which requires more requests.” The measurement proves them right. The map exceeds the budget in both requests and weight, and the home page slightly exceeds the planned weight. The list of orders complies with it.
- **Musée d'arts de Nantes** (Nantes Métropole) states in its declaration “No more than 750 KB of data transferred on the first load of each page” and “No more than 30 requests”, and marks the criterion **“Validated”**. Yet its home page exceeds both limits, by about a factor of two in weight, whereas the testing method asks to “comply with this limit”.
- **SPOTE** comfortably meets its budget, but this budget is generous given the target connection (see the [“Working out your budget”](#complement-calculer-son-budget) tab).
- [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks the criterion **“Not validated”**: “No weight or request limit per screen identified.” The service, only accessible after logging in, was not measured.

A budget is only worthwhile if it is measured over time: this is the point of the automatic check in the [“Implementation”](#complement-mise-en-oeuvre) tab.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Product manager

- [criterion 1.5](../../strategie/1-5_objectifs-environnementaux/) (environmental goals): technical budgets are presented there as the most common form of quantified goal, with the budgets published by DiaLog, SPOTE, Musée d'arts de Nantes and Alt Impact;
- [criterion 2.3](../../specifications/2-3_connexion-bas-debit/) (low-speed connection): it gives the reference speed for working out the budget;
- [criterion 4.3](../../ux-ui/4-3_parcours-navigation/) (clickstream): it extends the reasoning from the screen to the journey, and also presents Lighthouse CI;
- criteria [5.1](../../contenus/5-1_format-images/) to [5.4](../../contenus/5-4_compression-videos/) (images and videos): they deal with the heaviest resources;
- [criterion 2.10](../../specifications/2-10_services-tiers/) (third-party services): their resources count in the budget of the screen;
- [criterion 6.2](../6-2_cache-navigateur/) (browser cache): a technical lever for the budget, it avoids downloading resources again from one screen to the next;
- [criterion 6.3](../6-3_compression-ressources/) (compression of transferred resources): a technical lever for the budget, it reduces the transferred weight of text resources;
- [criterion 6.4](../6-4_dimensions-images/) (image dimensions suited to the display): a technical lever for the budget, it avoids transferring pixels that will not be displayed;
- [criterion 6.5](../6-5_chargement-ressources/) (loading only useful resources): a technical lever for the budget, it removes from the screen everything that serves no purpose there.

{{% /tab %}}
{{< /tabs >}}
