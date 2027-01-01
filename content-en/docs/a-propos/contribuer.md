---
weight: 100
title: "Contribute"
description: "How to contribute to sudo-less.dev: report an error, suggest a case study or a tool, improve a factsheet."
icon: "handshake"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

**sudo-less.dev** is an open source project — contributions are welcome. You can:

- **Report an error, a broken link or an accessibility problem** through an issue: the [Report a problem](../signaler-un-probleme/) page explains how.
- **Suggest a case study or a missing tool** through a [pull request](https://github.com/nicolasbordier/sudo-less/pulls).
- **Improve an existing factsheet**: clarify an implementation, correct a source, add a real example.

---

## Review of contributions

Each contribution is reviewed by the project's maintainer before being merged, as is each of their own commits. The review checks in particular:

- **the content**: sources are cited and dated; each measurement states its date, tool and conditions; the measured examples concern external services, not this site; a factsheet can be read in 10 minutes at most;
- **the code**: no new third-party service, font or library without justification; the weight and number of requests of the pages concerned are compared before and after the change; a resource is only loaded if it is used.
- **accessibility**: quotations are written in quotation marks, which the publishing process marks up as HTML quotations; in the French pages, passages in English, including quotations, are wrapped in the `{{</* lang en */>}}…{{</* /lang */>}}` shortcode, so that a screen reader pronounces them in English; proper nouns, such as the names of tools, do not need it. In a translated page, titles left in French are wrapped in `{{</* lang fr */>}}…{{</* /lang */>}}`. The numbered steps of a factsheet start with `**1. …**`, `**2. …**`: the publishing process turns them into a list. The first column of a table names what each row describes, because it is used as the row header.

A new feature also goes through the [design review](../revue-conception/), which describes its environmental consequences before it is developed.

---

## Adding or correcting a tool

The tables in the [Tools](../../outils/) section are not written in the pages: they are built from data files.

- `data/outils/catalogue.yaml` describes each tool only once: name, address, publisher, category, whether it is free and, where applicable, its status (archived project, at a standstill).
- `data/outils/par-metier/` and `data/outils/par-phase-projet/` contain one file per page. Each file lists the page's priority tools and then its additional tools, referring to the identifiers in the catalogue, with what each tool provides and the RGESN criterion it serves.

To add a tool, enter it in the catalogue, then add a row in each page concerned. A correction made in the catalogue, such as a new address, applies to all the pages that mention the tool. The [All tools](../../outils/tous-les-outils/) page updates itself. An identifier missing from the catalogue stops the site from being built: an incorrectly referenced tool cannot be published. Preferably, the tool is also presented in the factsheet of the criterion it serves.

---

## Translating a page

The French pages are in `content/`, their English translation in `content-en/`, their Spanish translation in `content-es/` and their German translation in `content-de/`. A page that has not been translated yet remains accessible: the links in the translated pages then lead to the French version, with the words “in French”, “{{< lang es >}}en francés{{< /lang >}}” or “{{< lang de >}}auf Französisch{{< /lang >}}”.

- **Location**: the translation keeps the path and file name of the French page. The address is therefore the same, preceded by `/en/`, `/es/` or `/de/`.
- **Date**: in `source_lastmod`, the header repeats the `lastmod` date of the French version that was translated, for example `source_lastmod: "2026-12-26"`. On each publication, the site build lists the translations whose French page has changed since.
- **Tabs**: in `id`, each translated tab is given the name of the French tab, for example `{{%/* tab tabName="Implementation" id="Mise en œuvre" */%}}`. A link to a tab therefore works in all languages.
- **Official text**: the “RGESN factsheet” tabs repeat [Arcep's English translation](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) word for word. When its meaning departs from the French text, a note beginning with “Editor's note” says so. There is no official Spanish or German version: these tabs are translated from French, and each factsheet states that this translation is unofficial.
- **Quotations**: they are written in English quotation marks (“ ”) in English, in guillemets without spaces («») in Spanish and in German quotation marks („ “) in German; passages left in French are wrapped in the `{{</* lang fr */>}}…{{</* /lang */>}}` shortcode.

The interface texts are in `i18n/`, those of the home page in `data/accueil/` and those of the tool tables in `data/outils-en/`, `data/outils-es/` and `data/outils-de/`. The latter follow the French files: the catalogue only contains the translated fields, and each page keeps the same rows, in the same order. On each publication, the site build flags the tables whose rows have changed in French.

---

## Content lifespan {id="durée-de-vie-des-contenus"}

Outdated content is misleading, and it makes the site heavier: each page is added to the search index and to the menu of all the others. Each factsheet shows the version and date of the official text it covers, along with the date of its own last update. Between two reviews, the pages are enriched as new material appears: tools, case studies, sources.

| Content | Kept as long as… | Then |
|---|---|---|
| RGESN factsheet | the criterion exists in the current version of the RGESN | When the RGESN changes, the factsheet is updated within 3 months. If the criterion is removed, the factsheet is withdrawn and redirects to the closest criterion; if criteria are merged, so are their factsheets. |
| Any page | it was last updated less than 12 months ago | The page is reviewed: text of the criterion, links, tools and case studies. It is then updated, merged with another page or withdrawn. |
| Tool mentioned | its website responds and the tool is maintained | The tool is removed during the review if its website has disappeared. If it is archived or has not published any version for 2 years, it is removed, unless there is no maintained equivalent: it then stays among the additional tools, with its status written before its description. |
| Case study | its source is online | The source is replaced by its copy on the [Web Archive](https://web.archive.org/) if there is one; otherwise, the case study is removed. It is also removed when a more recent case study from the same organisation replaces it. |
| Dated measurement | it is less than 2 years old | The measurement is repeated, or removed. |

- **Update date**: the `lastmod` date in the front matter only changes if the content changes: text, source, measurement, tool or example. Fixing a typo, changing the formatting or editing the menu does not change it. At the top of a factsheet, this date is followed by a link to the history of its file, where the text published on a given date can be found.
- **Automatic flagging**: on each publication, the site build lists the pages last updated more than 12 months ago. The maintainer decides for each one: update, merge or withdraw.
- **Archiving**: the site only publishes the current version of each page. Previous versions and withdrawn pages remain in the [repository history](https://github.com/nicolasbordier/sudo-less/commits/main/), with no other copy online.
- **Technical data**: the site does not store any visitor data. At GitHub, the archive of each deployment expires after 1 day, the build cache is deleted after 7 days without use, and the build logs after 30 days.
- **Monitoring**: with each update of the [ecodesign declaration](../declaration-ecoconception/), the weight of the built site and that of the search index are recorded there.

---

## Reusing the factsheets with an AI agent {#agents-ia}

The 78 RGESN factsheets also exist in formats made for programs: AI agent, in-house assistant, document base. These files are produced on each publication, from the same texts as the pages, in all four languages.

| File | Address | Content |
|---|---|---|
| **Criteria index** | <a href="../../rgesn/index.json">en/docs/rgesn/index.json</a> | For each criterion: question, theme, phase, priority, difficulty, occupations, date of last update and address of the factsheet's Markdown version. One criterion per line, so that it can be read in parts |
| **Factsheet in Markdown** | That of the factsheet, followed by `index.md`, for example for <a href="../../rgesn/ux-ui/4-1_lecture-automatique/index.md">factsheet 4.1</a> | The full text, tabs included, preceded by the same data, the address of the factsheet and the licence |

- **With an AI agent**: give it the address of the index. It selects the relevant criteria there, then reads only the factsheets concerned. For example: “Read the index of the RGESN criteria [address of the index]. Select those that help to review a form, ten at most, and read the Markdown version of their factsheets. Then review the code of my form. For each comment, give the criterion number and the address of the factsheet.”
- **In a document base**: copy the files once, then fetch only those whose `updated` date has changed, rather than downloading them for each question.
- **In all cases**: an AI can distort what it reads. Keep the address of the factsheet in its answers, so that the text and its sources can be checked.

---

## Licences {#licences}

This project uses a dual licence:

| Scope | Licence | File |
|---|---|---|
| **Code** (templates, configuration, technical assets, and code samples written for the factsheets) | [MIT](https://opensource.org/licenses/MIT) | [LICENSE](https://github.com/nicolasbordier/sudo-less/blob/main/LICENSE) |
| **Editorial content** (factsheets, texts, analyses in `content/`, `content-en/`, `content-es/` and `content-de/`, except code samples) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en) | [LICENSE-CONTENT](https://github.com/nicolasbordier/sudo-less/blob/main/LICENSE-CONTENT) |

In short: you are free to reuse, modify and redistribute the code and content, including for commercial purposes, provided that you credit sudo-less.dev and share your changes to the editorial content under the same CC BY-SA 4.0 licence. You can copy a code sample into any software, even proprietary, without having to publish its code.

**Quoted texts.** Excerpts from other sources, code included, keep their original licence, in the pages and in the Markdown versions alike. Licences checked on 31 December 2026:

| Source | Licence |
|---|---|
| RGESN, French text | [Licence Ouverte 2.0](https://github.com/etalab/licence-ouverte/blob/master/open-licence.md) (French government open licence) |
| RGESN, English translation by Arcep | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en) |
| GR491 (INR) | [Licence Ouverte 2.0](https://gr491.isit-europe.org/mentions-legales) |
| Designers Éthiques ecodesign guide | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en) |
| Web Sustainability Guidelines (W3C) | [W3C software and document licence](https://www.w3.org/copyright/software-license-2023/) |
| RWEB and RIA (GreenIT) | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en): no changes, no commercial use |

For any other source, check the licence on its site.
