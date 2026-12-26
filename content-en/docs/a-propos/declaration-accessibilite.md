---
weight: 200
title: "Accessibility statement"
description: "Accessibility statement for sudo-less.dev: the French pages fully comply with the RGAA 4.1.2 (internal audit of 19 December 2026); the English pages have not been audited yet."
icon: "accessibility"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

**sudo-less.dev** is committed to making its website accessible. The site is not subject to the legal accessibility obligation in article 47 of French Act no. 2005-102 of 11 February 2005, which covers public bodies and large companies. It voluntarily applies the French general accessibility improvement framework (RGAA) and publishes this statement according to the official template.

This accessibility statement applies to the sudo-less.dev website, published at [nicolasbordier.github.io/sudo-less](https://nicolasbordier.github.io/sudo-less/).

**The English pages have not been audited yet.** The compliance status and results below, translated from French, only cover the French pages. The English pages use the same templates and components, but their content has not been checked against the RGAA.

- **Compliance status**: fully compliant (French pages)
- **Compliance rate**: 100% of the RGAA criteria met (French pages)
- **Date of the audit**: 19 December 2026
- **Framework applied**: RGAA, version 4.1.2

---

## Compliance status

The French pages of sudo-less.dev are **fully compliant** with the French general accessibility improvement framework (RGAA), version 4.1.2.

## Test results

The compliance audit carried out internally on 19 December 2026 shows that **100% of the [RGAA criteria](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/) are met**: the 60 criteria that apply to the site are compliant. All the pages in the sample reach 100%.

This audit follows the one of 16 December 2026, which gave 75%. The 14 cases of non-compliance found then have been corrected: alternatives for icons, contrast in code blocks, headings, lists, page landmarks, quotations, language of passages in English, 404 error page, menu and sitemap.

On 19 December 2026, after this audit, the side menu was redesigned: only the section of the page displayed is expanded, the sections are links to their page, and the page displayed is indicated to assistive technologies. Some pages were also renamed, so that no two pages have the same title. The 18 pages in the sample were checked again: automated analysis, keyboard navigation, reflow at 320 pixels and text spacing. The result is unchanged. On the same day, the tables in the Tools section were rewritten from a single catalogue, and an “All tools, from A to Z” page was added. These pages were checked in the same way. Only one defect was found and corrected: in dark mode, code placed in a link had a contrast of only 4.4:1 (criterion 3.2).

This result comes from a self-assessment, without a test with a screen reader: its limitations are detailed in the [“How this statement was drawn up”](#établissement-de-cette-déclaration) section.

Result by criterion:

- **Compliant (60)**: 1.1, 1.2, 1.3, 1.8, 3.1, 3.2, 3.3, 5.3, 5.6, 5.7, 6.1, 6.2, 7.1, 7.3, 7.4, 7.5, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9, 9.1, 9.2, 9.3, 9.4, 10.1, 10.2, 10.3, 10.4, 10.5, 10.6, 10.7, 10.8, 10.9, 10.10, 10.11, 10.12, 11.1, 11.2, 11.3, 11.9, 12.1, 12.2, 12.3, 12.4, 12.5, 12.6, 12.7, 12.8, 12.9, 12.10, 12.11, 13.2, 13.5, 13.9, 13.11.
- **Non-compliant**: none.
- **Not applicable (46)**: all the other criteria. The site contains no frame, video, sound, layout table or office document produced by itself, and its only form is the search engine.

## Content that is not accessible

### Non-compliance

No non-compliance was found on the pages in the sample.

### Exemptions for disproportionate burden

None.

### Content not subject to the accessibility obligation

- The third-party documents and websites to which the pages link, such as the frameworks, studies and declaration templates in PDF, Word or spreadsheet format published by Arcep, the DINUM or other organisations: sudo-less.dev does not produce or control them.
- The site's GitHub repository, used for contributions and reports: its accessibility is GitHub's responsibility.

## How this statement was drawn up {id="établissement-de-cette-déclaration"}

This statement was drawn up on 16 December 2026 and updated on 19 December 2026, after a new audit. As the RGAA provides, it will be updated with each redesign of the site, and no later than 18 months after the publication of the next version of the framework. RGAA 5, announced for the end of 2026, had not been published at the date of the audit.

### Technologies used to build the site

- HTML5, CSS, JavaScript and WAI-ARIA;
- the Hugo static site generator, with the Lotus Docs theme, based on Bootstrap 5;
- the FlexSearch library for the search engine.

### Test environment

The checks were carried out with the Chromium 159 browser on Fedora Linux 45, without a graphical interface and controlled remotely. They covered the accessibility tree computed by the browser and keyboard navigation. They covered screen widths of 1,366, 390 and 320 pixels, as well as light and dark modes.

**Limitation**: no tests were carried out with a screen reader. The RGAA provides for them on its reference combinations, such as NVDA with Firefox or VoiceOver with Safari. The criteria that depend on them, in particular those in the Scripts topic, were assessed on the code and the accessibility tree.

### Tools for assessing accessibility

- Chromium's code inspector and accessibility tree;
- automated analysis scripts: contrast according to the WCAG formula, order and visibility of the focus, reflow at a width of 320 pixels, text spacing, validity of the HTML code with the html5lib parser;
- the French and English Hunspell spelling dictionaries, to spot passages in English whose language is not indicated. The passages found were then checked one by one.

### Pages of the site checked for compliance

The sample contains 18 pages, all in French. Factsheets 1.3 and 4.3 were drawn at random during the first audit and kept for this one. The links below lead to their English version.

1. Home page
2. [Documentation contents](../../../docs/), with the search engine
3. [Getting started](../../getting-started/)
4. [Frontend developer: RGESN criteria](../../getting-started/par-metier/dev-front/)
5. [RGESN criteria](../../rgesn/)
6. [Contents of the Algorithms topic](../../rgesn/algorithmie/)
7. [Factsheet 9.7, Lean inference strategy](../../rgesn/algorithmie/9-7_strategie-inference/)
8. [Data Scientist: tools](../../outils/par-metier/data-scientist/)
9. [Case studies](../../retours-experience/)
10. [Other frameworks](../../autres-referentiels/)
11. [Writing my declaration](../../declaration/)
12. [Contribute](../contribuer/), which serves as a contact page
13. [Ecodesign declaration](../declaration-ecoconception/)
14. Accessibility statement, this page
15. 404 error page
16. [Factsheet 1.3, Ecodesign supervisor](../../rgesn/strategie/1-3_referent-ecoconception/)
17. [Factsheet 4.3, Optimised clickstream](../../rgesn/ux-ui/4-3_parcours-navigation/)
18. [Sitemap](../plan-du-site/)

The site has no legal notice page, help page or authentication page.

---

## Feedback and contact {id="retour-dinformation-et-contact"}

If you are unable to access content or a service on this site, you can contact the person responsible for the site to be directed to an accessible alternative or to obtain the content in another form.

- **Report a problem**: open an [issue on the site's GitHub repository](https://github.com/nicolasbordier/sudo-less/issues). The [Report a problem](../signaler-un-probleme/) page details the procedure and the useful information.

This channel requires a GitHub account. The RGAA expects an email address or an accessible form: this is a limitation of this statement.

## Remedies

This procedure is to be used in the following case: you have reported to the person responsible for the site an accessibility defect that prevents you from accessing content or one of the site's services, and you have not received a satisfactory response.

You can:

- Write a message to the [Defender of Rights](https://www.defenseurdesdroits.fr/) (Défenseur des droits, the French equality and rights ombudsman)
- Contact the [Defender of Rights' delegate in your region](https://www.defenseurdesdroits.fr/carte-des-delegues) (in French)
- Send a letter by post *(free of charge, do not affix a stamp)*: Défenseur des droits, Libre réponse 71120, 75342 Paris CEDEX 07
