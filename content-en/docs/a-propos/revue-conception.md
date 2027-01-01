---
weight: 350
title: "Design review of the site"
description: "Design review of sudo-less.dev: the consequence tree of each feature, according to level 1 of ADEME's Empreinte Projet method (RGESN criterion 2.6), the comparison of its architecture with the other possible options (criterion 3.1) and the user testing protocol for its user journeys (criterion 4.3)."
icon: "rate_review"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

This page is the design review of **sudo-less.dev**, required by criterion [2.6](../../rgesn/specifications/2-6_revue-conception-code/) of the RGESN. For each feature, it describes the environmental consequences of the site compared with a scenario without the site, then the decision made. It follows level 1, the qualitative level, of ADEME's [Empreinte Projet](https://base-empreinte.ademe.fr/empreinte-projet) method (in French). It then compares the site's architecture and components with the other possible options, as required by criterion [3.1](../../rgesn/architecture/3-1_architecture-composants/), and finally describes how its user journeys are tested with users (criterion [4.3](../../rgesn/ux-ui/4-3_parcours-navigation/)).

*This page is translated from French. The weights given are those of the French pages.*

| | |
|---|---|
| **Date** | 31 October 2026; architecture comparison and user testing protocol on 1 November 2026; home page and dark mode reviewed, Markdown version of the factsheets added on 31 December 2026 |
| **Carried out by** | The site's maintainer |
| **Next review** | With each new feature, and by October 2027 at the latest |

The tree is presented as lists rather than as a diagram: a diagram would require one more JavaScript library.

---

## Reference scenario {id="scénario-de-référence"}

Without sudo-less, a team applying the RGESN starts from the framework's PDF (131 pages, 4.18 MB) or from its criterion-by-criterion pages. It then looks for the additional frameworks (GR491, RWEB, W3C…), tools and real examples itself, site by site.

---

## Consequence tree {id="arbre-des-conséquences"}

### 1. RGESN factsheets

- **Direct consequences**
  - Each factsheet transfers around 100 KB (HTML, CSS, JavaScript and icon font), served by a CDN, with no computing on a server.
  - Each publication rebuilds the site on GitHub Actions.
- **Indirect consequences**
  - (+) Teams apply the RGESN with tested implementations and real examples, which can reduce the footprint of their own services. This is the site's purpose, but this benefit is not measured.
  - (+) For each criterion, a factsheet brings together what several frameworks say: readers do not have to look for them one by one.
  - (−) The published measurements mean loading the sites studied several times in automated browsers, at the time of writing.
  - (−) Possible rebound effect: a factsheet may encourage people to run more and more audits and measurement tools, which also consume resources.
- **Decision**: keep. Each factsheet can be read in 10 minutes at most, and each measurement is made once, dated, then cited rather than repeated.

### 2. Search

- **Direct consequences**
  - The first input downloads the search library, FlexSearch, and the index: 425 KB compressed; everything then happens in the browser, with no request to the server.
  - Opening search does not download anything: its weight is announced before typing starts.
- **Indirect consequences**
  - (+) Finding the right factsheet directly avoids opening several of them.
  - (−) For a single search, the index weighs more than four times as much as a page.
- **Decision**: keep, with the library and index loaded only when typing starts, and their weight announced as soon as search is opened, which has been the case since 31 October 2026.

### 3. Summary pages: Getting started, Tools, Case studies, Other frameworks

- **Direct consequences**
  - Around 100 KB per page, like a factsheet.
- **Indirect consequences**
  - (+) They point to the useful factsheets according to the role or project phase.
  - (−) The Tools page presents measurement tools, whose repeated use also has a cost.
- **Decision**: keep.

### 4. “Writing my declaration” and the site's declaration

- **Direct consequences**
  - Two pages of text.
- **Indirect consequences**
  - (+) They encourage people to publish a declaration, including unvalidated criteria.
  - (−) A declaration can be used for show rather than as a real approach. The site limits this risk by citing real declarations, with their unvalidated criteria.
- **Decision**: keep.

### 5. Home page

- **Direct consequences**
  - The illustration weighed 45 KB, 1,600 pixels wide for 522 displayed on a computer.
  - The Ecoindex badge was loaded from a third-party service without IPv6, to which it transmitted each visitor's IP address.
  - The nine introductory cards described the site without leading to the Getting started section.
- **Indirect consequence**
  - (+) A page that points visitors in the right direction on arrival can avoid loading intermediate pages. This gain is not measured.
- **Decision**: make it lighter, in two steps.
  - On 31 October 2026, the badge was replaced with a simple link to the result, and the illustration was offered in four widths.
  - On 31 December 2026, the illustration was removed. Direct links to the roles, project phases and themes replaced the cards. The page went from 47 to 30 KB. Two shades of midnight blue replaced the black header area and white body, whose contrast was too strong. A sample factsheet, with no image, takes the place of the illustration. Task 1 of the [user tests](#tests-utilisateurs) will show whether it guides visitors better.

### 6. Dark mode

- **Direct consequences**
  - A small script in each documentation page. The mode chosen with the button in the header is saved in the visitor's browser and is not transmitted.
- **Indirect consequences**
  - (+) On an OLED screen, a dark background uses less energy. On an LCD screen, whose backlight stays on, the gain is almost nil.
  - (−) Light text on a dark background can tire some readers, especially with long texts.
- **Decision**: keep, and display it by default since 31 December 2026.
  - This is a graphic choice: the home page is dark, and opening a factsheet in light mode created a strong contrast from one page to the next. No energy saving is counted.
  - The button in the header displays the documentation in light mode. Printing is always in light mode, to save ink and keep the text readable.

### 7. Hosting and publication

- **Direct consequences**
  - Static site hosted by OVHcloud since 1 January 2027, on a shared plan, after GitHub Pages; built on GitHub Actions on each publication.
- **Indirect consequences**
  - (+) Unlike a CMS, no application server or database runs permanently.
  - (+) The hosting provider publishes environmental indicators for each data centre, and the cache duration can be adjusted: 1 year for styles and scripts, 1 hour for pages.
  - (−) The data centre hosting the site is not yet known.
- **Decision**: keep OVHcloud, and reassess the hosting criteria once this data centre is known (action 4 of the [action plan](../declaration-ecoconception/#plan-davancement)).

### 8. Markdown version of the factsheets and index for AI agents {id="8-version-markdown-des-fiches-et-index-pour-les-agents-ia"}

- **Direct consequences**
  - 312 Markdown files and 4 JSON indexes, i.e. 4.9 MB added to a built site of 45 MB. The pages only gain one line in their header.
  - A factsheet in Markdown weighs around 6 KB compressed and the index 7 KB, compared with 73 KB for the page of a factsheet on a first visit.
- **Indirect consequences**
  - (+) An AI agent that starts from the index reads only the relevant factsheets, and relies on a dated text whose sources are cited.
  - (−) Possible rebound effect: asking an AI can replace reading a factsheet, with additional computation. This effect is not measured.
  - (−) An AI can distort a factsheet. The [Contribute](../contribuer/#agents-ia) page asks for the address of the factsheet to be kept in its answers.
- **Decision**: add on 31 December 2026, as static files.
  - An MCP server, which connects an AI agent to data, or a hosted search would keep a server running permanently. Companies can connect these files to their own tools.
  - At the next review, the export will be removed if nobody reports using it.

---

## Architecture comparison {id="comparaison-darchitecture"}

Written on 1 November 2026, after the site went online in July 2026: it sets the choices in place against the other possible options. Each option is judged on what runs on each page view, on the server and in the browser, then on what publication and maintenance require.

### Type of site

| Option | On each page view | Publication and maintenance | Decision |
|---|---|---|---|
| **Static site generated by Hugo** | The server returns files that are already built, with no computing. The browser only runs 24 KB of JavaScript: tabs, menu and dark mode. | One build per publication: 0.8 s for Hugo on the maintainer's computer. Hugo is a single executable; Go is used to fetch the theme. | Selected. |
| Another static generator without a client-side framework: Jekyll, Eleventy, MkDocs | Identical. | Only the build differs, and it already takes less than a second with Hugo. | Equivalent: nothing to gain by changing. |
| Static generator that hydrates a JavaScript framework: Docusaurus (React), VitePress (Vue) | Pages are built in advance, but the browser downloads and runs the framework to make them interactive. | Node.js and npm packages to install on each build. | Rejected: the framework would make each page heavier, with no benefit for documentation. |
| Dynamic CMS: WordPress, Drupal | The server runs PHP and queries the database for each page that is not in the cache. | An application server and a database run permanently; security updates for the CMS and its extensions. | Rejected. |
| Hosted platform: GitBook, Notion, wiki | A JavaScript application from the publisher, whose weight and third-party scripts cannot be adjusted (criteria 1.6, 2.10 and 6.1). | No build, but the content and its presentation depend on the publisher. | Rejected. |

### Components

| Component | Options compared | Choice and reason |
|---|---|---|
| Lotus Docs 0.3.0 theme, with Bootstrap 5.3: layout, menu, tabs | Custom-written theme; another Hugo documentation theme | Kept, and made lighter at build time (criterion [2.9](../../rgesn/specifications/2-9_composants-interface/)): CSS reduced to the rules used, 15 KB compressed on a factsheet; 19 KB of Bootstrap JavaScript for five components. A custom theme would be lighter, but the maintainer would have to maintain it alone. Its latest version dates from April 2026: see [Maintenance and end of life](../declaration-ecoconception/#maintenance-et-fin-de-vie). |
| FlexSearch search, provided by the theme | Third-party service, such as Algolia DocSearch; [Pagefind](https://pagefind.app/); no search | Kept, loaded when typing starts: 425 KB with the index. A third-party service would receive each query (criterion 1.6). Pagefind splits its index and only downloads the chunks needed for the query; its website announces around 100 KB for most sites. It could therefore reduce this weight: to be measured at the next review. |
| Material Symbols icon font | SVG icons embedded in each page | Kept, reduced to the icons used: 12.7 KB, cached by the browser. Embedded SVGs would add elements to the DOM of each page, the aspect of the site closest to its budget. |
| Text fonts | Web font | System fonts: no text font is downloaded. |
| OVHcloud shared hosting; built on GitHub Actions | GitHub Pages, with the Fastly CDN, used until 1 January 2027; server hosted by the maintainer | OVHcloud was selected because it publishes indicators for each data centre and allows the cache duration to be adjusted. The choice of suppliers is still to be justified (criteria [2.8](../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) and [2.10](../../rgesn/specifications/2-10_services-tiers/) not validated, action 4 of the [action plan](../declaration-ecoconception/#plan-davancement)). |
| Checks at build time: Dart Sass, Python scripts, Chromium to check the budget of each page | Not checking the budget | Kept. Checking the budget is the longest step of the publication, 143 s out of 193 on average: reducing it is the goal set per publication on the [Environmental footprint](../empreinte-environnementale/#objectifs) page. Since 26 December 2026, several instances of Chrome have shared the pages, and each page is now measured at only one screen size. |

The site does not rely on any particularly energy-intensive building block: no machine learning, blockchain, or virtual or augmented reality.

**Limitation.** Only the site itself was measured. The other options are compared on the basis of how they work: they were not built in order to be measured.

---

## User testing {id="tests-utilisateurs"}

The [visit statistics](../declaration-ecoconception/#statistiques-de-visite) show the pages viewed, not the user journeys. These are therefore tested with participants in the maintainer's training courses, who are part of the target audiences: these tests provide the usage statistics. The technical indicators for the user journeys are those of the [budget per page](../empreinte-environnementale/#budget-par-page), checked on each publication.

### Protocol

- **When**: during a training course, in around 15 minutes. A campaign brings together at least five participants, from different roles if possible. It takes place at least once a year, before the October review.
- **Conditions**: on the participant's computer, starting from the home page, without help. The participant says out loud what they are looking for.
- **Recorded** for each task: success (alone, with help or failure), time, path followed (menu, search, link) and sticking point. Only the participant's role is noted, not their name.
- **Action threshold**: a task that at least two participants out of five fail, or complete with help, is corrected before the next campaign, which checks the correction.

| Task | Need tested | Expected path |
|---|---|---|
| 1. “You are a frontend developer and new to ecodesign: where do you start?” | Knowing where to start | [Getting started](../../getting-started/), by role |
| 2. “Find out how to enable HTTP/2 on an Nginx server.” | Knowing how to implement | Factsheet [3.3](../../rgesn/architecture/3-3_evolution-protocoles/), “Enabling HTTP/2 and HTTP/3” tab, through search or the menu |
| 3. “Find out how to block, in continuous integration, a version whose pages exceed a given weight.” | Automating measurement | Factsheet [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/#complement-mise-en-oeuvre) or [1.4](../../rgesn/strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre), “Implementation” tab |
| 4. “To assess the utility of a service, find out what the GR491 adds to the RGESN.” | Overview of the frameworks | Factsheet [1.1](../../rgesn/strategie/1-1_evaluation-utilite/), “INR - GR491” tab |

**End-of-course evaluation.** The evaluation carried out for the Qualiopi certification (the French quality certification for training providers) asks two questions about the site: “Did you find what you were looking for on sudo-less? (yes, partly, no)” and “What was missing for you?”. When the training course includes a follow-up evaluation, it also asks: “Have you used sudo-less on a project since the course? Which factsheet?”

### Results

The first campaign will take place during the next training course. Its results and the corrections decided on will be published here.
