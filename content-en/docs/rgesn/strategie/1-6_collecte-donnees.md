---
weight: 600
title: "1.6 - Data collection"
description: "RGESN criterion 1.6: how to collect, store and retain a digital service's data responsibly and judiciously, beyond GDPR obligations alone."
icon: "database"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service collect data in a responsible and judicious manner?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.6 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Data Scientist, Chief legal officer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.6/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The purpose of this practice is to encourage responsible and judicious data collection to complement the legal obligation to comply with the principle of “data minimisation” set forth in the General Data Protection Regulation (GDPR) with respect to personal data.

As underscored by the CNIL report “[{{< lang fr >}}Données, empreinte et libertés{{< /lang >}}/Data, footprint and freedoms](https://www.cnil.fr/sites/cnil/files/2023-07/cnil_cahier_ip9_0.pdf)” (2023), some data privacy imperatives and ecodesign goals overlap.

The aim, then, is to work on **decreasing the amount of data that are collected**, processed and stored by the service, including **non-personal data and metadata**, to optimise the use of IT resources. To limit resource-hungry user profiling, the criterion also seeks to **restrict the collection and processing of metadata used for tracking**.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Clearly define the **data needed** for the service to operate, consistent with **target users** and their **expectations** as defined in criterion 1.2 of this policy framework. If a **datum does not contribute** directly to improving the user experience or the service’s operation, consider **not collecting it**. The **collection of metadata** for the purpose of user profiling should be **avoided**.

For each type of data deemed essential to the service’s operation and to users’ needs, **define collection terms and conditions** that comply explicitly with **GDPR** provisions regarding personal data. For **non-personal data**, their **conservation period** must also be **minimised** to reduce excessive data storage.

The implementation of complete information, the right to refuse and/or the need to obtain explicit consent to use all of the collected data, including non-personal data, must be systematic.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Monitor the **type** and **quantity of data** that are collected, processed and stored by the service.

Regarding personal data, independent of ecodesign issues, the minimisation of this data collection is a GDPR imperative and must be strictly monitored by the data controller.

From a broader perspective, for all of the collected data (including non-personal), **substantiate the need for this collection in the service’s Ecodesign declaration of conformity** with respect to its target users (criterion 1.2), limiting their processing and period of conservation, and document the tools used to obtain consent, if applicable. As concerns personal data, a referral could be made back to the records of processing activities on personal data stipulated in the GDPR.

Do not collect metadata used to profile users, unless this collection process is vital to meeting the needs of the service’s end users (criterion 1.2) or its operation, and provided the user has given their express and informed consent, and can disable this collection at any time. If applicable, these elements must be documented in the digital service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Data Scientist, Chief legal officer

**1. Keep an inventory of the data collected**, versioned with the code: one row per item of data, personal or not, metadata included.

| Data | Purpose | Retention |
|---|---|---|
| Email address | Newsletter, with consent | Until the user unsubscribes |
| Access logs (IP, URL, date) | Security | 6 months to 1 year ([CNIL](https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation)) |
| Analytics | Visitor statistics | 13 months for the tracker, 25 months at most for the data ([CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience)) |

Data without a row has no reason to be collected. Retention periods are applied with the mechanisms of [criterion 7.2](../../backend/7-2_durees-conservation/). The periods above are those of the CNIL, the French data protection authority: check those of your own country.

**2. Reduce granularity in the form itself**, as the CNIL suggests ([“CNIL”](#sources-cnil) tab): the year of birth rather than the full date.

```html
<label for="year">Year of birth</label>
<input id="year" name="birth_year" type="number" inputmode="numeric" autocomplete="bday-year">
```

**3. A single analytics tool** (RWEB factsheet 0111 in the [“RWEB (GreenIT)”](#sources-rweb-greenit) tab), without cookies if possible. With Matomo, one line placed before `trackPageView` disables cookies ([Matomo](https://matomo.org/faq/general/faq_157/)):

```js
var _paq = window._paq = window._paq || [];
_paq.push(['disableCookies']);
_paq.push(['trackPageView']);
```

With a cookie, the tool can be exempt from consent in France if it meets the [CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience)'s conditions (page dated 4 July 2025): purpose limited to audience measurement, on behalf of the publisher only, anonymous statistical data, no tracking from one site to another.

**4. Check what the service stores on the device**, without accepting anything in the banner, in a private browsing window. Once the page has loaded, paste this into the console:

```js
({
  cookies: document.cookie ? document.cookie.split('; ').map((c) => c.split('=')[0]) : [],
  localStorage: Object.keys(localStorage),
  sessionStorage: Object.keys(sessionStorage),
  indexedDB: (await indexedDB.databases()).map((b) => b.name),
})
```

`HttpOnly` cookies are not listed: Chromium's **Application** tab or Firefox's **Storage** tab shows them all. The third-party domains contacted can be recorded with the script from [criterion 6.7](../../frontend/6-7_domaine-unique/).

Tested on 30 October 2026 in Chromium 155, before any choice in the banners:

- **DiaLog** stores nothing;
- **Les e-novateurs** store a language cookie and one from Wysistat, their analytics tool;
- **Musée d'arts de Nantes** stores, in addition to its banner's cookie, three Piano Analytics cookies valid for 13 months, including a browser identifier. One of them records the “essential” mode, which [Piano](https://docs.piano.io/en/compliance/consent-management) provides for consent-exempt measurement;
- **SPOTE** stores an `SRV` cookie on its own domain and on `audience-sites.din.developpement-durable.gouv.fr`.

**5. Document** in the ecodesign declaration: the inventory, or a reference to the records of processing activities for personal data, as the testing methods allow; the analytics tool and its settings; the cookies stored without consent and their justification.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Data Scientist

Three factsheets from the [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) give concrete, quantified validation rules for this criterion:

- [RWEB 0111 — on limiting analytics tools and the data collected](https://rweb.greenit.fr/fr/fiches/RWEB_0111-limiter-les-outils-d-analytics-et-les-donnees-collectees) (in French) *(impact 4/5, priority 4/5)*: do not use more than **a single analytics tool**. The factsheet illustrates a common anti-pattern: Google Analytics, Matomo and ContentSquare coexisting on the same service to satisfy “the habits of each member of the team” in marketing, each adding requests, JavaScript files and cookies.
- [RWEB 0023 — “Reduce stored data volume to the bare minimum”](https://rweb.greenit.fr/en/fiches/RWEB_0023-reduce-stored-data-volume-to-the-bare-minimum) *(impact 4/5, priority 5/5)*: only store what is essential or legally required, through cold archiving after an initial access period, then deletion after the retention period, and regular deletion of duplicates and obsolete records. Its “18 months” period is not a general rule: the GDPR does not set a duration, it is derived from the purpose of the processing (see [criterion 5.8](../../contenus/5-8_archivage-suppression/)). Validation criterion: data stored with no use for the service must be brought down to zero.
- [RWEB 0062 — “Optimise cookie size”](https://rweb.greenit.fr/en/fiches/RWEB_0062-optimise-cookie-size): only store in cookies the data strictly necessary for the service to operate (a session identifier, for example), not complete business objects.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Data Scientist, Chief legal officer

RGESN criterion 1.6 echoes [recommendation 1 of the Backend family](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1) of the [GR491](https://gr491.isit-europe.org/en/) (INR): “Reduce the impact of data from its storage and access”. It takes the questions further than the volume stored alone, including:

- **Real utility**: is the data collected really useful?
- **Sensitive data**: is the sensitive data collected essential?
- **Life cycle**: does the data have a planned deletion date? Is obsolete data actually deleted?
- **Differentiated management**: are “live” and “dead” data handled differently (e.g. in-memory caching of live data, cold archiving of dead data)?
- **Replication**: is database replication sized according to sensitivity and the actual availability requirement, rather than by default?

{{% /tab %}}

{{% tab tabName="CNIL" %}}

Occupation(s) concerned: Chief legal officer

The CNIL, the French data protection authority, published [Cahier IP no. 9, “{{< lang fr >}}Données, empreinte et libertés{{< /lang >}}”](https://linc.cnil.fr/cahier-ip9-donnees-empreinte-et-libertes) (LINC - CNIL, 2023, in French). Already mentioned in the RGESN factsheet for this criterion, it documents in detail where data protection and digital sufficiency converge — and where they **conflict**:

- **Convergence**: data minimisation, storage limitation and purpose limitation (already required by the GDPR) directly match the goals of digital sufficiency — a form of “digital hygiene” common to both issues.
- **Tension**: conversely, some data protection obligations **increase** the environmental footprint of processing — the use of cryptography to secure personal data being the example the report documents most. Data protection and ecodesign are therefore not always aligned, and an explicit trade-off may be needed.

The CNIL's practical guide on [minimising the data collected](https://www.cnil.fr/fr/minimiser-les-donnees-collectees) (in French) completes this framework with operational questions that can be directly transposed to this criterion: is this data necessary for *all* categories of users or only some? Can its granularity be reduced (e.g. year of birth rather than full date) without harming the feature? Is there an automatic deletion system at the end of the retention period?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Chief legal officer, Data Scientist

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) cover this criterion in [**“Promote responsible data practices”**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices): only collect and retain personal data “for a defined purpose and for no longer than necessary”. The guideline also asks that deletion and withdrawal of consent apply everywhere, including backups and caches, and that outdated content and data be archived or deleted according to a published schedule.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

Unlike for the other criteria in the Strategy family, the ecodesign declarations consulted give few details on their collection policy. [DiaLog](https://dialog.beta.gouv.fr/ecoconception) and [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) validate the criterion in two sentences: no “collection of metadata for advertising purposes”, and personal data processed in line with the GDPR. Neither mentions the number of analytics tools or the data retention period. This silence is in itself telling: in practice, data minimisation remains better documented from the GDPR angle (records of processing activities, DPIA) than from the ecodesign angle.

The [ecodesign declaration of the Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, on v2 of the RGESN) is an exception: the criterion is marked “Validation in progress”, with explicit self-criticism rather than a claim of full compliance — “Personal data is collected in compliance with the GDPR. […] The integration of YouTube requires the collection of additional data that is subject to users' consent. In this light, the use of YouTube should be called into question.” The service thus identifies its own weak point rather than passing over it in silence — a rare example of transparency about an unresolved compromise.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion “Validated” in their declaration updated on 21 September 2026. Their analytics rely on Wysistat, “under the conditions for exemption from consent set by the CNIL”: anonymous statistics, with no tracking from one site to another. Email addresses are only collected with consent, for the newsletter, and reader accounts are limited to what is “strictly necessary”, with no password stored thanks to a single-use login link.

The anti-pattern in RWEB factsheet 0111, described in the [“RWEB (GreenIT)”](#sources-rweb-greenit) tab, is reason enough to check this criterion at every ecodesign review ([criterion 1.4](../1-4_revue-ecoconception/)).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Data Scientist, Chief legal officer

- [criterion 7.2](../../backend/7-2_durees-conservation/) (retention periods): data that is collected must also have an end date;
- [criterion 5.8](../../contenus/5-8_archivage-suppression/) (archiving and deleting content): the same logic for published content;
- [criterion 1.7](../1-7_niveau-chiffrement/) (encryption level): less sensitive data means less data to protect;
- [criterion 6.6](../../frontend/6-6_capteurs-terminaux/) (device sensors): sensor data is collected data like any other;
- [criterion 9.4](../../algorithmie/9-4_donnees-apprentissage/) (training data): the same minimisation for training models.

{{% /tab %}}
{{< /tabs >}}
