---
weight: 900
title: "2.9 - Off-the-shelf interface components"
description: "RGESN criterion 2.9: why and how to compare the environmental impacts of off-the-shelf interface components and design systems."
icon: "widgets"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Has the digital service considered the environmental impacts of the off-the-shelf interface components used?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.9 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | High |
| **Applicability** | N/A if the digital service does not rely on OTS UI components |
| **Occupations concerned** | Designer, Developer, IT Manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.9/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Know the environmental impacts of interface components (buttons, forms, etc.), and the design systems that are overlays to operating system interfaces, used in the digital service.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Compare the environmental impacts of off-the-shelf interface components used in the digital service. For instance, measuring and comparing their weight in terms of resources (file size, amount of data transferred).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verify that the interface components used are designed to reduce their environmental impacts. To do this, take into account or carry out, where appropriate, comparative measurements between the different similar components and choose those with the best environmental performance. The following criteria can be taken into account: the use of efficient compression methods, the optimisation of resources, the minimisation of data transfers, the use of lightweight design techniques, etc.

The criterion is validated if the majority of the interface components used by the service are considered to be environmentally efficient, taking into account the above-mentioned criteria in particular, when applicable to the targeted feature. The choices made and the minimisation of the components’ environmental footprint should also be documented in the Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Designer

**1. Measure how much of each component is really used.** For each CSS and JavaScript file, the **Coverage** panel in Chrome's developer tools shows the share that the page uses. Measurements made on 12 December 2026, on loading three public pages built with the French State Design System (DSFR), at 1,366 × 768 px. The files on code.gouv.fr and service-public.gouv.fr come from DSFR version 1.14:

| Page | File | Raw weight | Share used on loading |
|---|---|---|---|
| code.gouv.fr | `dsfr.min.css` | 715 KB | 14.9% |
| code.gouv.fr | `utility.min.css` (icons and utility classes) | 345 KB | 0.3% |
| service-public.gouv.fr | `dsfr.min.css` | 715 KB | 15.7% |
| service-public.gouv.fr | `utility.min.css` (icons and utility classes) | 345 KB | 0.3% |
| DiaLog | main stylesheet | 457 KB | 21.4% |

The measurement only counts the rules applied on loading, without any hover, open menu or other screen width: it underestimates actual use, but the order of magnitude is clear.

**2. Compare with the alternatives**, as the testing methods require. Weight of the complete files distributed by jsDelivr, transferred with gzip, measured on the same day:

| Design system | CSS | JavaScript |
|---|---|---|
| [Pico CSS](https://picocss.com/) 2.1.1 | 11.7 KB | none |
| [Bootstrap](https://getbootstrap.com/) 5.3.8 | 30.7 KB | 23.8 KB |
| [Bulma](https://bulma.io/) 1.0.4 | 65.0 KB | none |
| [DSFR](https://www.systeme-de-design.gouv.fr/) 1.15.4 | 93.7 KB | 29.9 KB |

These systems do not provide the same services: the DSFR, mandatory for French government sites (see the [“Case studies”](#plus-loin-retours-dexperience)), includes accessibility and the government's visual identity. The comparison then helps to choose what to import, more than to change systems.

**3. Import only what is needed.** The DSFR publishes its icons by category: in version 1.15.4, `icons-system.min.css` weighs 42 KB raw, compared with 356 KB for `icons.min.css`, which contains them all. Bootstrap makes it possible to import its Sass modules one by one rather than its complete stylesheet. After the build, a tool such as [PurgeCSS](https://purgecss.com/) removes the rules that no page uses. Before adding a component, check what the browser already offers ([criterion 4.5](../../ux-ui/4-5_composants-natifs/)): `<dialog>`, `<details>`, `<input type="date">`.

**4. Set a ceiling per file in continuous integration**, with a tool such as [size-limit](https://github.com/ai/size-limit), which fails the build when a file exceeds the weight set, in addition to the budget per screen from [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/).

**5. Document** in the ecodesign declaration the components used, their measured weight, the alternatives compared and what has been removed or made lighter.

{{% /tab %}}

{{% tab tabName="Measurement tools" id="Outils de mesure" %}}

Occupation(s) concerned: Developer, Designer

To compare the weight of interface components objectively before integrating them, rather than discovering it once the service is in production:
- [Bundlephobia](https://bundlephobia.com/) gives, for any npm package, its minified and gzipped size, its estimated download time, its sub-dependencies and its compatibility with tree-shaking — useful for comparing two component libraries before choosing (e.g. a complete date-picker library against a lighter alternative).
- [Import Cost](https://marketplace.visualstudio.com/items?itemName=wix.vscode-import-cost) (a VS Code extension based on the same principle as Bundlephobia) displays directly in the editor, line by line, the real weight of each import — taking tree-shaking into account, and therefore the component actually imported rather than the whole library.

These two tools only measure npm packages. For Python, [python-package-size](https://pypi.org/project/python-package-size/) gives the disk weight of a package with its dependencies (last version published in November 2023); for Java and Android, the [Dependency Analysis Gradle Plugin](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) spots unused or incorrectly declared dependencies. These tools answer the question raised in the [“INR - GR491”](#sources-inr-gr491) tab: a complete design system imported for a single component is the sign of a dependency that has not been optimised.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Designer

Criterion 2.9 echoes [recommendation 3 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Use environments and tools that limit impacts”, which asks questions that apply directly to design systems and component libraries: “Do the libraries used allow you to take only the components that are actually useful?”, “Are unused dependencies identified and removed?”, “Couldn't the expected functionality be implemented with the native capabilities of the browser?”.

This last question is the one in [criterion 4.5](../../ux-ui/4-5_composants-natifs/) (native components).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Designer, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) devote a guideline to design systems, [**“Use a design system for interface consistency”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-a-design-system-for-interface-consistency): use a design system for large projects or those with several contributors, relying on reusable components based on web standards, loading only the components each page or feature really needs, and maintaining the system through clear governance (ownership, versioning, up-to-date documentation).

A second guideline, [**“Use optimized web typography”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-optimized-web-typography), complements the criterion on a specific and often overlooked aspect of design systems: limit the number and complexity of the fonts loaded, and restrict the axes of variable fonts to the project's real needs in order to reduce the file size.

{{% /tab %}}

{{% tab tabName="RWP (GreenIT)" %}}

Occupation(s) concerned: Designer, Developer

In WordPress, the heaviest off-the-shelf component is often the **page builder**. The [RWP](https://rwp.greenit.fr/), the WordPress version of the RWEB guidelines by the Collectif GreenIT (in French), devotes two factsheets to it:
- [**RWP 3.12 — on using the Gutenberg page builder**](https://rwp.greenit.fr/fr/fiches/RWP_3.12-utiliser-le-constructeur-de-pages-gutenberg): an added builder, such as Elementor or Divi, will “very substantially increase the weight of pages by overloading the CSS”. The native editor, Gutenberg, already offers the usual blocks (headings, images, columns, buttons);
- [**RWP 3.08 — on choosing a theme**](https://rwp.greenit.fr/fr/fiches/RWP_3.08-choisir-son-theme): a theme compatible with Gutenberg, which “offers no more than what you need”, without a builder or superfluous extensions.

To apply the testing methods, measure a typical page built with the page builder, then with Gutenberg: this is the comparison the criterion asks for.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**: “The digital service uses off-the-shelf components based on Bootstrap 4. No information was found on minimising the environmental impact of this technology.”

Bootstrap, which is widely adopted, is used here by default, without comparison with lighter alternatives or with the browser's native components. The criterion does not ask teams to give up Bootstrap, but to show that this choice has been examined.

By contrast, the [DSFR (French State Design System)](https://www.systeme-de-design.gouv.fr/), mandatory for French government sites since July 2023, illustrates the approach from the side of the design system's supplier rather than that of the service that uses it. In an [interview given to the government's sustainable digital unit](https://ecoresponsable.numerique.gouv.fr/actualites/parolesdexperts-episode7-DSFR/) (in French), Maxime Beaugrand (head of the DSFR) explains: “we are going to work with the team in charge of the RGESN to be able to apply it to the design system, component by component and criterion by criterion.” The interview mentions work planned for a future version 2 (it was published on 7 January 2025, and the current version is 1.15): the integration of a **variable font**, so that DSFR users no longer have to load 3 or 4 different font files but a single file covering every weight and size — an optimisation also recommended by the W3C ([“W3C - Web Sustainability Guidelines”](#sources-w3c-web-sustainability-guidelines) tab).

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (a site run by ADEME, audited by Conserto) developed its own theme, with “open source and well optimised” components, but the audit points out that a third-party component, the impactco2.fr calculator, makes one page much heavier (see the [“Case studies”](../2-10_services-tiers/#plus-loin-retours-dexperience) of criterion 2.10).

Episode 12 of the French talk show [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (in French) tells the story of a component that was called into question: for the home page of a public site, the business team asked for an off-the-shelf interactive map of France weighing **3 MB**, loaded by every visitor to the site's most visited page. The team kept the map, as the need was real, but now only loads it when the user asks for it: only the visitors who use it download the 3 MB.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Designer, Developer

- [criterion 4.5](../../ux-ui/4-5_composants-natifs/) (native components): before using an off-the-shelf component, check what the browser already offers;
- [criterion 3.1](../../architecture/3-1_architecture-composants/) (ecodesigned components): the same assessment, for architectural building blocks;
- [criterion 6.5](../../frontend/6-5_chargement-ressources/) (loading only useful resources): only load the components of the library that are used;
- [criterion 4.8](../../ux-ui/4-8_polices-caracteres/) (fonts): the fonts that come with a design system.

{{% /tab %}}
{{< /tabs >}}
