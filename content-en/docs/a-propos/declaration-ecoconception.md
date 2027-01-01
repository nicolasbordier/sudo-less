---
weight: 300
title: "Ecodesign declaration"
description: "Ecodesign declaration of sudo-less.dev according to the RGESN 2024: progress score, result for each criterion and action plan."
icon: "fact_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

This page is **sudo-less.dev**'s own ecodesign declaration, written according to the [RGESN](../../rgesn/). Are you looking to write your own instead? See the [full guide](../../declaration/) (mandatory content, official templates, score calculation formula).

*This page is translated from French. Measurements made before December 2026 only cover the French pages.*

| | |
|---|---|
| **Service assessed** | sudo-less.dev, published at [https://sudo-less.dev](https://sudo-less.dev/) |
| **Date written** | 31 October 2026 |
| **Last update** | 1 January 2027 |
| **Framework applied** | RGESN, 2024 version |
| **Method** | Self-assessment by the site's maintainer, with measurements in Chromium 155 and 159 and a footprint assessment with the Boavizta API |
| **Ecodesign contact** | The site's maintainer, through the [issues of the GitHub repository](https://github.com/nicolasbordier/sudo-less/issues) |

---

## Progress score

| Current score | Previous score | Target score (October 2028) |
|---|---|---|
| **76%** | None, first declaration | 80% |

**42 criteria validated out of 54 applicable**; 24 criteria do not apply to the site. The score weights each criterion by its priority:

| Priority | Weighting | Applicable criteria | Validated criteria |
|---|---:|---:|---:|
| Top priority | 1.5 | 20 | 14 |
| Recommended | 1.25 | 24 | 18 |
| Moderate | 1 | 10 | 10 |

Score = (14 × 1.5 + 18 × 1.25 + 10 × 1) / (20 × 1.5 + 24 × 1.25 + 10 × 1) = 53.5 / 70 = **76%**.

It was 77% until 31 December 2026. Since the illustration was removed from the home page, the site no longer displays any raster image: criteria 5.1 and 5.2, which were validated, no longer apply and therefore no longer count towards the score.

On 1 January 2027, the site moved from GitHub Pages to OVHcloud. The score does not reflect this yet: criteria 2.8 and 8.1 to 8.7 will be reassessed once the data centre hosting the site is known.

This score measures progress within the framework, not the site's environmental impact. The target score assumes that actions 1 to 3 of the action plan are carried out; it does not count the hosting criteria, which are still to be reassessed.

---

## Utility of the service {id="utilité-du-service"}

Teams that are new to ecodesign do not know where to start. The frameworks (RGESN, GR491, RWEB, W3C…) overlap, each with its own structure and vocabulary, and describe the expected result more often than how to achieve it. sudo-less starts from the RGESN and, for each criterion, brings together what the other frameworks say about it, with implementation examples to copy and adapt. This need was gathered from the target audiences (see [Target audiences and needs](#publics-visés-et-besoins)).

**Sustainable Development Goals.** The site passes on the knowledge needed for sustainable development, which is the aim of three targets of the [SDGs](https://sdgs.un.org/goals):

- **4.7**: ensuring that all learners acquire the knowledge and skills needed to promote sustainable development;
- **12.8**: ensuring that everyone has the information and knowledge needed for sustainable development;
- **13.3**: improving education, awareness-raising and individual and institutional capacity on climate change mitigation.

**Existing solutions**, listed on the [Other frameworks](../../autres-referentiels/) page:

| Solution | Limitation for this need |
|---|---|
| The RGESN alone, online or as a PDF (131 pages) | It describes the expected result and how to check it, rarely the configuration that achieves it. |
| The other frameworks, one by one: GR491, RWEB, Web Sustainability Guidelines, Designers Éthiques guide… | Some show their correspondence with the RGESN (RWEB, RIA, REIPRO), but none of those listed brings together, criterion by criterion, what the others say. |
| Training and support | They answer questions live, but only reach their participants, for the duration of the session. Implementation questions often arise afterwards, on the project. |
| Printed books and guides | Frozen at their publication date, while frameworks, tools and server versions change. |

**Answers to the questions of the testing method for criterion 1.1:**

1. **Is the use of digital technology necessary?** Yes. The target audiences design digital services, and what they are looking for is copied: configurations, commands, links to sources and tools. A web page can be corrected with each new version of a framework or tool, and remains free for everyone.
2. **Are there other, non-digital solutions?** Training and books (table above). The site does not replace training: it extends it, when implementation questions arise on the project.
3. **What are the real needs that justify creating the service?** Finding the relevant good practices among overlapping frameworks, knowing how to put them into practice, and automating measurement. See [Target audiences and needs](#publics-visés-et-besoins).
4. **Does the added value of the service justify the resources used?** The resources are known: 1.6 to 1.8 g CO2e per factsheet read, 16 to 18 kg CO2e per year for an assumed 10,000 reads, and the maintainer's time. The added value is not measured: it is assessed at each annual review, based on the [visit statistics](#statistiques-de-visite), feedback from training participants, issues and the case studies suggested. If the site is no longer used, its [end of life](#maintenance-et-fin-de-vie) is planned.
5. **Are we creating more value than we are destroying?** Probably, without being able to prove it: the benefit depends on what teams then apply to their own services, which is not tracked. The negative consequences, including rebound effects, are described in the [consequence tree](../revue-conception/#arbre-des-conséquences).
6. **For each feature, is it really necessary?** The [design review](../revue-conception/) examines eight features. All are kept; the home page has been made lighter, and search is only loaded when typing starts.
7. **What would happen if we did not have it?** Teams would start from the RGESN PDF, look for the additional frameworks themselves, site by site, and find the configuration on their own, often by trial and error. This is the [reference scenario](../revue-conception/#scénario-de-référence) of the design review.

---

## Target audiences and needs {id="publics-visés-et-besoins"}

**How the needs were gathered.** The site's maintainer has been training and supporting teams in the ecodesign of digital services since 2020: around 1,000 participants, in organisations of all sizes, from multinational groups to SMEs, and in a variety of sectors: insurance, banking, energy, transport, luxury goods, television, aerospace, IT services companies, web agencies. These training courses are Qualiopi-certified (the French quality certification for training providers): each one begins by gathering each participant's expectations, and discussions during the session bring up the questions that have remained unanswered.

**Target audiences:**

- **primary**: teams that are new to ecodesign, i.e. project leaders, UX designers, frontend, backend and mobile developers, ops and architects. They make up most of the participants in the training courses. The [Getting started](../../getting-started/) section guides them by role;
- **secondary**: CSR or digital sustainability managers, who steer the approach, trainers and consultants, who can reuse the content under the CC BY-SA licence, and teams building an AI agent for ecodesign, based on the [Markdown version of the factsheets](../contribuer/#agents-ia). This last audience is an assumption made by the maintainer, to be checked during training courses.

**Needs expressed and choices made by the site:**

| Recurring question in training | The site's answer |
|---|---|
| Where can we find the most relevant good practices, when many frameworks overlap? | The RGESN is the guiding thread: each factsheet brings together what the other frameworks say about the same criterion, and the [Other frameworks](../../autres-referentiels/) page presents them by field. The Getting started section shows where to begin, by role and by project phase. |
| How can we put them into practice? The frameworks describe the expected result, for example requests over HTTP/2 as a minimum, rarely the configuration that achieves it. | Technical implementation tabs, to copy and adapt: for example “Enabling HTTP/2 and HTTP/3” for Nginx and Apache, in factsheet [3.3](../../rgesn/architecture/3-3_evolution-protocoles/). The [case studies](../../retours-experience/) show what real services have done. |
| How can we automate footprint measurement and block a version that exceeds a threshold? | Factsheets [1.4](../../rgesn/strategie/1-4_revue-ecoconception/) and [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/) automate audits and block a version that exceeds the budget, with Lighthouse CI in GitHub Actions. Factsheet [1.5](../../rgesn/strategie/1-5_objectifs-environnementaux/) assesses the footprint, and the [Tools](../../outils/) page lists the tools by role and by phase. |

**Limitations.** The needs were gathered during training courses, by the maintainer, and not in dedicated interviews. The participants are people whose organisation has already committed them to the approach: those who have never been trained are less well represented. The needs are re-examined at each annual review, in October, based on the questions asked in training, the issues in the repository and the [visit statistics](#statistiques-de-visite).

---

## Visit statistics {id="statistiques-de-visite"}

Since 1 January 2027, the maintainer has monitored visits to the site with the statistics included in the hosting plan, OVHcloud Web Statistics. They are drawn from the server logs: no script, cookie or request is added to the pages. OVHcloud [anonymises and aggregates this data](https://docs.ovhcloud.com/en/guides/web-cloud/web-hosting/hosting-technical-specificities), and does not locate visits more precisely than the region.

Only four indicators are recorded, because each of them can change a decision:

| Question | Indicator | Decision that depends on it |
|---|---|---|
| Is the site used? | Number of page views | Continue the site or prepare its [end of life](#maintenance-et-fin-de-vie); replace the assumption of 10,000 reads per year |
| In which languages is it read? | Page views per language, based on their address (`/en/`, `/es/`, `/de/`) | Keep, improve or remove a translation |
| Which content is useful? | Most viewed pages, pages not found | Review the most read factsheets first; fix broken links |
| Where do visits come from? | Countries and regions | Check that the languages offered match the readers |

**Rules of use.** The indicators are recorded once a quarter, then examined at the annual review in October. Only totals are noted, with no individual tracking. The raw logs, which contain the IP addresses, are only used for security and troubleshooting. An indicator that has not informed any decision in a year is no longer recorded.

**Limitations.** A page viewed is not necessarily read. A page viewed again from the browser cache is not counted, whereas bots may be.

---

## Critical paths and functional units assessed

Four user journeys were tested on 29 December 2026 in Chromium 159, in French, English, Spanish and German, on three screens: 1,366 × 768, 1,200 × 720 and 390 × 844 pixels. They all work. The first was tested again on 31 December 2026, with the new home page.

1. Arriving on the home page.
2. Opening an RGESN factsheet from the menu, and switching from one tab to another.
3. Searching for a term, here “cache”, and opening a result.
4. Viewing the summary pages “Case studies” and “Other frameworks”.

Weight of the French pages, with the cache disabled and the page fully scrolled, rounded up to the nearest KB. The built site was served locally, compressed with gzip; the files sent by OVHcloud weigh the same, to within 2%. The corresponding English, Spanish and German pages weigh the same, to within 1 KB.

| Page | Requests | Weight transferred |
|---|---:|---:|
| Home | 6 | 30 KB |
| Documentation contents | 7 | 62 KB |
| Factsheet [6.5](../../rgesn/frontend/6-5_chargement-ressources/) | 7 | 74 KB |
| Case studies | 7 | 72 KB |
| Other frameworks | 7 | 73 KB |

On a factsheet, this weight breaks down into 21 KB of HTML, 15 KB of CSS, 24 KB of JavaScript (Bootstrap 19 KB, theme 5 KB) and 12.7 KB for the icon font. The first input in the search field also downloads the FlexSearch library and the search index: 394 KB compressed, around 1.2 MB once decompressed (425 KB and 1.3 MB in French).

---

## Environmental footprint and budget per page

Detailed on the [Environmental footprint of the site](../empreinte-environnementale/) page, assessed on 1 November 2026 and updated on 29 December 2026:

- **Footprint**: reading a factsheet emits 1.6 to 1.8 g CO2e, more than 95% of it from the manufacture of the reader's device; 16 to 18 kg CO2e per year for an assumed 10,000 reads.
- **Goals**: 1.8 g CO2e at most per read until 2030; −50% per publication by October 2027. The first was raised by 13% on 26 December 2026, because the factsheets have become longer. The footprint of a publication has hardly fallen ([details](../empreinte-environnementale/#objectifs)).
- **Budget per page**, checked on each publication: 100 KB transferred, 10 requests and 1,500 DOM elements at most.

---

## Maintenance and end of life {id="maintenance-et-fin-de-vie"}

Inventory of the site's features, components and environments as at 31 October 2026; content and scripts updated on 31 December 2026, build tools and hosting on 1 January 2027. It is reviewed every year in October, with this declaration; the site build flags this page if it has not been updated for 12 months.

| Item | Usage status | Maintenance |
|---|---|---|
| Features in the [design review](../revue-conception/): factsheets, search, summary pages, declaration, home page, dark mode, Markdown version of the factsheets | Used, except for the Markdown version, which is too recent to tell. Their use is estimated at each review based on the [visit statistics](#statistiques-de-visite), the user tests carried out in training, the issues and the feedback received. | A feature to be removed goes through the design review; its code and files are deleted. |
| Content | 136 pages in each of the four languages, 50 MB once the site is built | Lifespan described on the [Contribute](../contribuer/#durée-de-vie-des-contenus) page. |
| Production: OVHcloud, free 100 MB web hosting | Used since 1 January 2027. GitHub Pages now only redirects the old address. | See family 8. Hosting. |
| Build: GitHub Actions | Used on each publication | The deployment archive expires after 1 day, the cache after 7 days without use, the logs after 30 days. |
| Development: `hugo server` on the maintainer's computer | Used | No preproduction environment. |
| Build tools: Hugo 0.171, Go, Dart Sass 1.108, Python and 9 scripts | Used | Versions pinned in the build, updated at each review. |
| Lotus Docs 0.3.0 theme and Bootstrap 5.3 | Used. The latest version of the theme dates from April 2026; it uses functions that Hugo has deprecated, and Bootstrap 5 uses Sass rules that Dart Sass 3 will remove. | At each review, check their compatibility with Hugo and Dart Sass. If the theme is no longer maintained, freeze it in the repository or replace it. |

Removed on 31 October 2026, because they were unused: the GitLab security analysis (the repository is only on GitHub), the installation of Node.js in the build (no JavaScript dependency), LibSass, replaced with Dart Sass, which was installed but not used, the CSS source maps published for no purpose (1.7 MB) and Bootstrap's JavaScript on the home page, which has no tabs. The home page illustration was removed on 31 December 2026.

**End of life of the service.** If the site receives no publication for 12 months, if its maintainer discontinues it or if the RGESN is replaced:

1. a banner on each page states that the site is no longer maintained, and since when;
2. the GitHub repository is archived as read-only, and a copy deposited with [Software Heritage](https://www.softwareheritage.org/);
3. the site is unpublished 12 months later.

The code (MIT) and content (CC BY-SA 4.0) therefore remain reusable, including to take over the project. The site does not hold any personal data, and no equipment is dedicated to it: there is nothing to refurbish.

---

## Results by criterion

{{< tabs tabTotal="9">}}

{{% tab tabName="1. Strategy" id="1. Stratégie" %}}

| Criterion | Status | Justification |
|---|---|---|
| [1.1](../../rgesn/strategie/1-1_evaluation-utilite/) Utility assessment | Validated | Utility study in the [Utility of the service](#utilité-du-service) section: SDGs 4.7, 12.8 and 13.3, existing solutions, answers to the questions of the criterion's testing method. The consequence tree is in the [design review](../revue-conception/). The site's benefit for its readers' services is not measured. |
| [1.2](../../rgesn/strategie/1-2_cibles-utilisatrices/) Target users | Validated | Primary and secondary audiences, needs gathered from around 1,000 participants in the maintainer's training courses since 2020, and the site's choices that meet them: [Target audiences and needs](#publics-visés-et-besoins) section. The needs were not gathered in dedicated interviews. |
| [1.3](../../rgesn/strategie/1-3_referent-ecoconception/) Ecodesign supervisor | Validated | Contact: the site's maintainer, through the issues of the GitHub repository. |
| [1.4](../../rgesn/strategie/1-4_revue-ecoconception/) Ecodesign review | Not validated | This declaration is the first self-assessment. The next one will be carried out with each major change to the site, and by October 2027 at the latest. Regular performance audits are still missing; load tests would make no sense for a static site served by shared hosting. |
| [1.5](../../rgesn/strategie/1-5_objectifs-environnementaux/) Environmental goals | Validated | Footprint assessed on the four priority indicators, per factsheet read, per publication and per year (16 to 18 kg CO2e for 10,000 reads, an assumption), according to ADEME's framework and with the Boavizta API. Goals: 1.8 g CO2e at most per read until 2030 (ceiling raised in December 2026), −50% per publication by October 2027. Reassessed every year in October. See the [Environmental footprint of the site](../empreinte-environnementale/) page. Water only covers electricity, for lack of open data on the manufacture of devices. |
| [1.6](../../rgesn/strategie/1-6_collecte-donnees/) Data collection | Validated | The site does not set any cookies, does not load any audience measurement script and has no form or account. Like any web server, OVHcloud's logs visits: [IP address, page requested, browser](https://docs.ovhcloud.com/en/guides/web-cloud/web-hosting/hosting-technical-specificities). The maintainer only uses the anonymised statistics that OVHcloud draws from them: four indicators, recorded once a quarter, whose use is described in the [Visit statistics](#statistiques-de-visite) section. |
| [1.7](../../rgesn/strategie/1-7_niveau-chiffrement/) Encryption level | Not applicable | No encryption beyond HTTPS. |
| [1.8](../../rgesn/strategie/1-8_efforts-open-source/) Open source efforts | Validated | Code under the MIT licence and content under CC BY-SA 4.0, in a [public repository](https://github.com/nicolasbordier/sudo-less). The site itself is based on free software: Hugo, the Lotus Docs theme, Bootstrap and FlexSearch. |
| [1.9](../../rgesn/strategie/1-9_technologies-standard/) Standard and interoperable technologies | Validated | Static website in standard HTML, CSS and JavaScript, with the same interface on all devices. |
| [1.10](../../rgesn/strategie/1-10_api-materiel/) Open APIs for hardware | Not applicable | No connected device. |

{{% /tab %}}

{{% tab tabName="2. Specifications" id="2. Spécifications" %}}

| Criterion | Status | Justification |
|---|---|---|
| [2.1](../../rgesn/specifications/2-1_profils-materiels/) Hardware profiles | Validated | Minimum profile established by analysing the code served: any device with Chrome or Edge 88 (January 2021), Firefox 89 (June 2021) or Safari 15.4 (March 2022), versions required by the CSS property `aspect-ratio` and, for Safari, by `:focus-visible`, which shows the element selected with the keyboard. Search works from Chrome 85, Firefox 79 and Safari 14 (2020), because of the `??=` operator. On iPhone, Safari 15.4 is available from the iPhone 6s (2015). No change is planned. |
| [2.2](../../rgesn/specifications/2-2_anciens-terminaux/) Older device models | Validated | Tested on 31 October 2026 on a desktop computer with an Intel Core i5 760 processor (2010), running Linux Mint 22.3 with Firefox 158: the essential user journeys work. |
| [2.3](../../rgesn/specifications/2-3_connexion-bas-debit/) Low-speed or offline connection | Validated | Measured on 29 December 2026 on the live site, hosted by GitHub Pages at the time, in French, with the speed limited in Chromium. At 512 kbit/s (100 ms latency), a factsheet is displayed in 0.8 s, and search gives its results 7.3 s after being opened. At 400 kbit/s (400 ms latency), 1.3 s and 9.5 s. Minimum speed tested: 400 kbit/s. |
| [2.4](../../rgesn/specifications/2-4_anciennes-versions-os/) Older OS and browser versions | Validated | Tested on 31 October 2026 on Chrome 120 (December 2023) and Firefox 115 ESR (July 2023), in versions without automatic updates: the essential user journeys work. Safari has not been tested yet. The minimum versions of criterion 2.1 are still estimated by analysing the code. |
| [2.5](../../rgesn/specifications/2-5_terminaux-affichage/) Display devices | Validated | Tested on 29 December 2026 on the site's 552 pages, in French, English, Spanish and German, at widths of 1,200, 768 and 390 pixels: no page overflows, as wide tables scroll within their own frame. The side menu is opened with a button and its sections are links: it can be used with a keyboard as well as with a mouse or finger. |
| [2.6](../../rgesn/specifications/2-6_revue-conception-code/) Design and code review | Validated | Design review: the [consequence tree](../revue-conception/) of each feature, according to level 1 of ADEME's Empreinte Projet method (31 October 2026). Code review: the maintainer reviews each commit, whether code or content, and each external contribution before merging it, according to the points described on the [Contribute](../contribuer/) page. |
| [2.7](../../rgesn/specifications/2-7_maintenance-decommissionnement/) Maintenance and decommissioning | Validated | Inventory and strategy in the [Maintenance and end of life](#maintenance-et-fin-de-vie) section: reviewed every year in October, with an automatic reminder; five unused items removed on 31 October 2026; at end of life, repository archived and site unpublished 12 months later. |
| [2.8](../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) Suppliers and environmental impacts | Not validated | Two suppliers. OVHcloud (hosting and domain name) was chosen on 1 January 2027, after comparing several hosting providers on the criteria of family 8, to be confirmed once the data centre is known. GitHub (repository and site build) was chosen without any documented environmental criterion. |
| [2.9](../../rgesn/specifications/2-9_composants-interface/) Off-the-shelf interface components | Validated | The Lotus Docs theme brings in Bootstrap 5, made lighter when the site is built. Since 31 October 2026, the CSS has been reduced to the rules that apply to the pages: 15 KB compressed on a factsheet, instead of 43 KB. Bootstrap's JavaScript (19 KB) is limited to five components, only one of which is not used on any page: the tooltip. The icon font is reduced to the icons used (12.7 KB), and the search index is only downloaded on demand. |
| [2.10](../../rgesn/specifications/2-10_services-tiers/) Third-party services | Not validated | Two third-party services: OVHcloud (hosting) and GitHub Actions (site build). Their progress on criteria 1.4 and 1.5 has not been checked. |

{{% /tab %}}

{{% tab tabName="3. Architecture" %}}

| Criterion | Status | Justification |
|---|---|---|
| [3.1](../../rgesn/architecture/3-1_architecture-composants/) Ecodesigned architecture, resources and components | Validated | Static site generated by Hugo: nothing runs on a server when a page is viewed, and the browser only runs 24 KB of JavaScript. This choice is compared with another static generator, a generator that hydrates a JavaScript framework, a CMS and a hosted platform, and each component (theme, search, icons, hosting) with its alternatives, in the [design review](../revue-conception/#comparaison-darchitecture). No energy-intensive building block. Criterion 2.9 is validated; 2.10 is not, because the progress of the third-party services has not been checked. |
| [3.2](../../rgesn/architecture/3-2_architecture-elastique/) Elastic architecture and resource adaptation | Validated | No server resource is reserved for the site: its static files are served by OVHcloud's shared web hosting. |
| [3.3](../../rgesn/architecture/3-3_evolution-protocoles/) Evolution of protocols | Validated | The site responds over HTTPS (HTTP redirected), with TLS 1.3, HTTP/2 and IPv6, protocols suited to static files. Since 31 October 2026, the home page no longer loads the Ecoindex badge, which came from a server without IPv6: no resource comes from a third-party service any more. |
| [3.4](../../rgesn/architecture/3-4_mises-a-jour-correctives/) Corrective updates for equipment | Not applicable | No device sold with the service. |
| [3.5](../../rgesn/architecture/3-5_dissociation-mises-a-jour/) Separating patch and feature updates | Not applicable | Website, with no update to install. |
| [3.6](../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) Incremental updates | Not applicable | Website, with no update to install. |
| [3.7](../../rgesn/architecture/3-7_environnements-developpement-test/) Optimising development, preproduction and test environments | Validated | Local development with `hugo server`, without a preproduction environment. GitHub Actions only builds the site on each publication, on an ephemeral machine. |

{{% /tab %}}

{{% tab tabName="4. UX/UI" %}}

| Criterion | Status | Justification |
|---|---|---|
| [4.1](../../rgesn/ux-ui/4-1_lecture-automatique/) Disabling autoplay | Validated | No autoplay, no animation longer than 4 seconds. |
| [4.2](../../rgesn/ux-ui/4-2_defilement-infini/) No infinite scroll | Validated | Each page is displayed in full; search limits its results to 10. |
| [4.3](../../rgesn/ux-ui/4-3_parcours-navigation/) Optimised clickstream | Not validated | The visit statistics (criterion 1.6) show the pages viewed, not the user journeys. These will be tested with participants in the training courses led by the maintainer, according to the [protocol](../revue-conception/#tests-utilisateurs) in the design review, and these tests will provide the usage statistics. The technical indicators for the user journeys are in place: budget checked on each publication, display time at low speed (criterion 2.3). The criterion will be validated after the first test campaign. |
| [4.4](../../rgesn/ux-ui/4-4_activation-service-tiers/) User's choice to enable a third-party service | Validated | No third-party service is loaded without an action by the user: since 31 October 2026, the Ecoindex badge on the home page has been replaced with a simple link to the result. |
| [4.5](../../rgesn/ux-ui/4-5_composants-natifs/) Native functional components | Validated | Links, buttons, lists, tables and headings are in native HTML. The following rely on JavaScript: search (FlexSearch) and, with Bootstrap, the factsheet tabs, the search panel, the language menu and the page contents menu on small screens. The native `popover` attribute could replace these two menus, but the browsers in the minimum profile (criterion 2.1) do not support it. |
| [4.6](../../rgesn/ux-ui/4-6_contenu-porteur-information/) Informative video, audio and animated content | Validated | No decorative video, sound or animation. |
| [4.7](../../rgesn/ux-ui/4-7_choix-sobre-format/) Choice of the leanest format | Validated | Text content, with no video, sound or animation. |
| [4.8](../../rgesn/ux-ui/4-8_polices-caracteres/) Limiting downloaded fonts | Validated | Only one font downloaded, the icon font (12.7 KB). The text uses system fonts. |
| [4.9](../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) Limiting server requests during user input | Validated | Search runs in the browser: no request to the server during input, and only one download of the index per page. |
| [4.10](../../rgesn/ux-ui/4-10_format-saisie/) Information about the expected input format | Not applicable | No form sent to the server; the search field remains local. |
| [4.11](../../rgesn/ux-ui/4-11_poids-formats-fichiers/) Information on expected file size and formats | Not applicable | No file upload or download. |
| [4.12](../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) Information on features with a high environmental impact | Validated | The heaviest feature, search, announces its weight as soon as it is opened: “Search downloads the site index, 394 KB, when you start typing.” (425 KB in French). Nothing is downloaded before then. This weight, around five times that of a page, is recalculated on each publication. |
| [4.13](../../rgesn/ux-ui/4-13_notifications/) Limiting notifications | Validated | No notifications. |
| [4.14](../../rgesn/ux-ui/4-14_dark-patterns/) No manipulative techniques (dark patterns) | Validated | Interface reviewed against the examples in article 25 of the DSA: no countdown, pre-ticked box, consent banner or encouragement to register. |
| [4.15](../../rgesn/ux-ui/4-15_controle-usages/) Control of usage and lean mode | Validated | **Information**: since 1 November 2026, each factsheet displays the footprint of reading it under its title, at 0.23 g CO2e per minute according to the method on the [Environmental footprint of the site](../empreinte-environnementale/) page; each page displays its weight and number of requests in the footer. **Lean mode by default**: the site has no separate mode, because it is lean for all its readers. Its settings: a budget of 100 KB and 10 requests per page, checked on each publication; no video; search downloaded only when typing starts, with its weight announced as soon as it is opened. **Savings**: a page viewed without searching avoids 394 KB, i.e. at most 0.004 g CO2e, 0.3% of a read on a mobile network. No mode would noticeably reduce the footprint of a read: more than 95% comes from the manufacture of the device, in proportion to reading time, which the [Contribute](../contribuer/) page limits to 10 minutes per factsheet. Dark mode is not counted as a lean mode: it does not reduce the weight of the pages, and only saves screen energy on an OLED smartphone, by 39 to 47% at full brightness and 3 to 9% between 30 and 50%, according to a [Purdue University study](https://www.purdue.edu/research/features/stories/dark-mode-may-not-save-your-phones-battery-life-as-much-as-you-think-but-there-are-a-few-silver-linings) (2021). |

{{% /tab %}}

{{% tab tabName="5. Content" id="5. Contenus" %}}

| Criterion | Status | Justification |
|---|---|---|
| [5.1](../../rgesn/contenus/5-1_format-images/) File format suited to each image | Not applicable | Since 31 December 2026, the pages no longer display any raster image: the logos and flags are drawn in SVG or CSS, and the icons come from a font. Two uses remain outside the pages: the tab icon, in SVG with PNG and ICO versions for old browsers, and a PNG image for link previews on social networks. |
| [5.2](../../rgesn/contenus/5-2_compression-images/) Compression level suited to each image | Not applicable | No raster image in the pages (criterion 5.1). |
| [5.3](../../rgesn/contenus/5-3_definition-videos/) Video definition suited to the content and the device | Not applicable | No video. |
| [5.4](../../rgesn/contenus/5-4_compression-videos/) Efficient and suitable video compression | Not applicable | No video. |
| [5.5](../../rgesn/contenus/5-5_ecoute-seule/) “Audio-only” mode for videos | Not applicable | No video. |
| [5.6](../../rgesn/contenus/5-6_compression-audio/) Suitable audio compression | Not applicable | No audio content. |
| [5.7](../../rgesn/contenus/5-7_format-documents/) File format suited to each document | Not applicable | No document to download. |
| [5.8](../../rgesn/contenus/5-8_archivage-suppression/) Archiving and deleting obsolete content | Validated | Strategy described on the [Contribute](../contribuer/#durée-de-vie-des-contenus) page: each page is reviewed no later than 12 months after its last update, then updated, merged or withdrawn, and each factsheet follows the current version of the RGESN. The site build automatically flags the pages to be reviewed. Withdrawn pages remain in the repository history. |

{{% /tab %}}

{{% tab tabName="6. Frontend" %}}

| Criterion | Status | Justification |
|---|---|---|
| [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/) Maximum weight and request limit per screen | Validated | Budget per page, detailed on the [Environmental footprint of the site](../empreinte-environnementale/#budget-par-page) page: 100 KB transferred, 10 requests and 1,500 elements at most, when the page loads, not including search. All the pages meet it: 79 KB, 7 requests and 1,179 elements at most. It is checked on each publication: if a page exceeds it, the site is not put online. |
| [6.2](../../rgesn/frontend/6-2_cache-navigateur/) User-side caching | Validated | The cache duration depends on the file: 1 year for the CSS, the JavaScript and the search index, whose names change with their content; 1 day for the icon font and the site icons; 1 hour for the pages. Within the hour, viewing a factsheet again requires no download. Beyond that, only the page is downloaded again, 24 KB at most: the hosting service does not send its modification date, which would allow it to be revalidated. The other files are revalidated without being downloaded (304 response). |
| [6.3](../../rgesn/frontend/6-3_compression-ressources/) Compression of transferred resources | Validated | All text files arrive compressed with gzip. OVHcloud's server does not offer Brotli. |
| [6.4](../../rgesn/frontend/6-4_dimensions-images/) Image dimensions suited to the display | Validated | All the images in the pages are vector images: the first of the three categories accepted by the test method. Contributors cannot add images from the site. |
| [6.5](../../rgesn/frontend/6-5_chargement-ressources/) Loading only useful resources | Validated | Since 31 October 2026, each resource loaded is used on the page: the search library and its index are only downloaded when typing starts, the home page no longer loads Bootstrap's JavaScript, the CSS is reduced to the rules used and the icon font to the icons used. Only Bootstrap's tooltip module remains unused, in a file that is otherwise used (criterion 2.9). |
| [6.6](../../rgesn/frontend/6-6_capteurs-terminaux/) Use of sensors limited to the needs of the service | Not applicable | No sensor. |
| [6.7](../../rgesn/frontend/6-7_domaine-unique/) Static resources on a single domain | Validated | All the site's resources come from its own domain, over HTTP/2. |

{{% /tab %}}

{{% tab tabName="7. Backend" %}}

| Criterion | Status | Justification |
|---|---|---|
| [7.1](../../rgesn/backend/7-1_cache-serveur/) Server cache for the most popular data | Validated | Static site: each page is computed only once, at build time, then served as is. The server therefore has nothing to recompute, and each publication replaces the files that have changed. |
| [7.2](../../rgesn/backend/7-2_durees-conservation/) Data retention periods | Validated | The site itself does not store any visitor data. OVHcloud keeps the access logs (criterion 1.6) for a period that the documentation consulted does not state. Content is reviewed no later than 12 months after its last update (criterion 5.8). At GitHub, the archive of each deployment expires after 1 day, the build cache after 7 days without use, and the build logs after 30 days. On 31 December 2026, the built site weighs 50 MB, including 5.0 MB for the search indexes of the four languages and 4.9 MB for the Markdown version of the factsheets and its index; this weight is recorded with each update of this declaration. |
| [7.3](../../rgesn/backend/7-3_traitement-arriere-plan/) Information about processing in progress | Validated | Only long process: loading the search index. The message “Loading the search index…” is displayed, and typing during loading does not restart the download. |
| [7.4](../../rgesn/backend/7-4_mecanisme-consensus/) Resource-efficient consensus mechanism | Not applicable | No blockchain. |

{{% /tab %}}

{{% tab tabName="8. Hosting" id="8. Hébergement" %}}

Since 1 January 2027, the site has been hosted by OVHcloud, on a free 100 MB shared web hosting plan, without a CDN. OVHcloud publishes [indicators for each data centre](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf), but the documentation for this plan does not say which one hosts the site. Criteria 8.1 to 8.7 therefore remain not validated, pending this information.

| Criterion | Status | Justification |
|---|---|---|
| [8.1](../../rgesn/hebergement/8-1_demarche-hebergeur/) Hosting provider committed to reducing its footprint | Not validated | OVHcloud publishes its environmental indicators and [participates in the European Code of Conduct](https://corporate.ovhcloud.com/en/sustainability/environment/) for data centres. To be checked for the site's data centre. |
| [8.2](../../rgesn/hebergement/8-2_gestion-equipements/) Sustainable management of the hosting provider's equipment | Not validated | OVHcloud [states](https://corporate.ovhcloud.com/en/sustainability/environment/) that it reuses refurbished components, and that its servers last 4.5 years on average and up to 9 years. To be reassessed. |
| [8.3](../../rgesn/hebergement/8-3_pue/) Hosting PUE | Not validated | PUE published for fiscal year 2025: 1.30 in Roubaix, 1.21 in Gravelines, 1.19 in Strasbourg. The site's data centre is still to be confirmed. |
| [8.4](../../rgesn/hebergement/8-4_wue/) Hosting WUE | Not validated | WUE published for fiscal year 2025: 0.29 L/kWh in Roubaix, 0.20 in Gravelines, 0.39 in Strasbourg. The site's data centre is still to be confirmed. |
| [8.5](../../rgesn/hebergement/8-5_electricite-renouvelable/) Electricity from renewable sources | Not validated | OVHcloud publishes a renewable energy rate of 100% for all the data centres on its list (fiscal year 2025). The origin of this electricity, long-term contracts or guarantees of origin, was not found. |
| [8.6](../../rgesn/hebergement/8-6_localisation/) Hosting location | Not validated | The site's IP address is the [French address](https://docs.ovhcloud.com/en/guides/web-cloud/web-hosting/clusters-and-shared-hosting-ip) of its shared server. OVHcloud offers it for geolocation purposes: it does not prove where the server is, which is still to be confirmed. |
| [8.7](../../rgesn/hebergement/8-7_chaleur-fatale/) Management of the heat produced by servers | Not validated | To be reassessed with the site's data centre: without heat recovery, the criterion requires a PUE below 1.3. |
| [8.8](../../rgesn/hebergement/8-8_donnees-chaudes-froides/) Hot and cold data hosted separately | Not applicable | The built site weighs 50 MB, far below the 10 TB threshold. |
| [8.9](../../rgesn/hebergement/8-9_duplication-donnees/) Data duplication according to need | Not validated | No service level defined: redundancy is OVHcloud's. The site can be rebuilt at any time from its repository. |
| [8.10](../../rgesn/hebergement/8-10_decalage-asynchrone/) Asynchronous computing and transfers at the right time | Not applicable | No asynchronous computing or transfer. The site build is launched on each publication. |

{{% /tab %}}

{{% tab tabName="9. Algorithms" id="9. Algorithmie" %}}

| Criterion | Status | Justification |
|---|---|---|
| [9.1](../../rgesn/algorithmie/9-1_necessite-entrainement/) Need for a training phase | Validated | No machine learning: search uses a full-text index. |
| [9.2](../../rgesn/algorithmie/9-2_methode-apprentissage/) to [9.7](../../rgesn/algorithmie/9-7_strategie-inference/) | Not applicable | No model training or inference. |

{{% /tab %}}

{{< /tabs >}}

---

## Action plan {id="plan-davancement"}

The actions are listed from the simplest to the longest.

| Action | Criteria |
|---|---|
| 1. Test the user journeys on a version of Safari more than two years old, to complete criterion 2.4 | 2.4 |
| 2. Test the user journeys with at least five participants in a training course, according to the protocol in the design review | 4.3 |
| 3. Repeat this assessment with each major change, and by October 2027 at the latest | 1.4 |
| 4. Ask OVHcloud which data centre hosts the site and how it buys its renewable electricity, then reassess the criteria concerned; define the site's service level | 2.8, 2.10, 8.1 to 8.9 |
