---
weight: 400
title: "1.4 - Ecodesign review"
description: "RGESN criterion 1.4: how to set up regular reviews and measurement tools to check, over time, that the ecodesign strategy is being followed."
icon: "checklist"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Does the digital service perform regular reviews to ensure compliance with its ecodesign strategy?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.4 |
| **Phase** | All phases |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | CSR/digital sustainability manager, IT Manager, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Depending on the context, a **digital service can evolve**: the team changes, users add content, increasingly resource-hungry processing, etc.

To ensure that this ecodesign approach is sustained over time, **reviews need to be performed on a regular basis**.

The **publication of an Ecodesign declaration of conformity** also leads to greater transparency on digital service’ environmental performance for users and stakeholders.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

**Conducting a regular review, self-assessment or audit, by applying this policy framework**. Moreover, performing **performance audits** and **load tests** on the application/component/micro-service, identifying bottlenecks, resources used, etc. The frequency of these procedures should be tailored to the size and nature of the digital service.

Providing an account of this (self) assessment in the Ecodesign declaration of conformity, which must be updated regularly, at least when any significant change is made to the service. The **Ecodesign declaration of conformity** should also **list the actions planned to improve the service’s environmental performance**.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate this criterion, **implement a process of regular review or self-assessment applying this policy framework** and **providing an account of it in the service’s Ecodesign declaration of conformity**. Conduct regular **performance audits** and **load tests**.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="6" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: IT Manager, Developer

**1. Set the pace.** The criterion does not set a frequency. A common pace: a full RGESN self-assessment every year and at every significant change (redesign, major feature, change of hosting provider), and automatic measurements at every release. In an information system with many services, Boavizta's [EROOM quick diagnosis](https://boavizta.org/eroom/diagnostic-rapide) (16 questions, 10 to 15 minutes per service) helps choose which ones to review first, before the full self-assessment.

**2. Automate the performance audit** on a few representative paths, the most visited and the heaviest. The Lighthouse CI assertions from [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) block a version that exceeds the budget. To spot the drift caused by content added between two versions as well, run the same measurements every week. With GitHub Actions:

```yaml
on:
  release:
    types: [published]   # at every release
  schedule:
    - cron: "0 6 * * 1"  # and every Monday at 6 am UTC
```

**3. Add a load test**, which the criterion also requires. With [k6](https://grafana.com/docs/k6/latest/) (Grafana Labs, open source), the scenario is written in JavaScript, with thresholds that make the test fail:

```js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '1m', target: 50 },  // ramp up to 50 concurrent users
    { duration: '3m', target: 50 },
    { duration: '1m', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'],  // 95% of responses in under 500 ms
    http_req_failed: ['rate<0.01'],    // less than 1% errors
  },
};

export default function () {
  const res = http.get(`${__ENV.BASE_URL}/map`);
  check(res, { 'status 200': (r) => r.status === 200 });
  sleep(1);
}
```

```sh
K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=load-2026-10.html \
  k6 run -e BASE_URL=https://staging.example.com load.js
```

The exported HTML report keeps a record of each review. The number of concurrent users is derived from the peak recorded by the analytics, not from an arbitrary figure. Run the test on a staging environment; on production, notify the hosting provider first.

**4. Find the bottleneck.** During the test, record the CPU and memory of each container (`docker stats`) or the power per process with Scaphandre ([“Backend application (API, batch…)”](#complement-application-backend-api-batch) tab). The resource that saturates first points to the next optimisation: slow SQL query, missing server cache ([criterion 7.1](../../backend/7-1_cache-serveur/)), processing to be deferred.

**5. Document** in the ecodesign declaration: the date of the review and the RGESN score, the paths measured and their results, the load scenario and the bottleneck identified, then the actions planned, as the [“Implementation”](#rgesn-mise-en-oeuvre) section of the criterion requires. The templates are in the [“Ecodesign declaration”](#complement-declaration-decoconception) tab.

{{% /tab %}}

{{% tab tabName="Website" id="Site Web" %}}

Occupation(s) concerned: Developer, IT Manager

The “**Assessing the impact of the user journey**” chapter of the [Assessing and measuring](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/3-assessing-and-measuring) page in the **Designers Éthiques** guide explains how to assess a site's footprint periodically with [`GreenIT-Analysis`](https://github.com/cnumr/GreenIT-Analysis) ([Chrome](https://chromewebstore.google.com/detail/greenit-analysis/mofbfhffeklkbebfclfaiifefjflcpad?pli=1), [Firefox](https://addons.mozilla.org/en-US/firefox/addon/greenit-analysis/)), the [Collectif GreenIT](https://collectif.greenit.fr/index_en.html) extension.

Built into the developer tools, it calculates the page's **EcoIndex** score from three measurements: the **complexity of the DOM**, the **weight transferred** and the **number of requests**. It gives a mark out of 100, a letter from A to G and an estimate of the water consumed and the greenhouse gases emitted. As it runs in the browser, it can also measure a **path behind a login**. For details of the algorithm: [Under the hood of the measurement (Pierrick Crepy, in French, 2021)](https://blog.octo.com/sous-le-capot-de-la-mesure-ecoindex). The [EcoIndex badge](https://github.com/cnumr/ecoindex_badge) by Collectif Numérique Responsable displays this score on the page itself, cached for 7 days, with a link to the details of the measurement; it adds a request to a third-party service on every display.

Even before any code is written, the Figma plugin [EcoSimulateur](https://www.figma.com/community/plugin/1430170108116488365/ecosimulateur) (Adveris) predicts the EcoIndex score of a mock-up.

To automate the review:

- [EcoIndex CLI](https://github.com/cnumr/EcoIndex_python/tree/main/projects/ecoindex_cli), by [Collectif Numérique Responsable](https://github.com/cnumr), calculates the same score on the command line for a list of URLs, the sitemap or the whole site, with a CSV or JSON export: it is up to a CI script to compare it with the budget;
- [EcoSonar](https://github.com/green-code-initiative/EcoSonar), by the [Green Code Initiative](https://www.greencodeinitiative.org/), combines EcoIndex, Lighthouse and the W3C validator with **static code analysis** in SonarQube: a good option for a team that already uses it;
- [Fruggr](https://www.fruggr.io/en/), by [Digital4Better](https://digital4better.com/), a **paid** solution, measures the footprint through a **life cycle assessment** of the whole system, broader than the EcoIndex ([Carenews](https://www.carenews.com/carenews-pro/news/fruggr-la-tech-au-service-de-la-reduction-de-l-impact-numerique), in French);
- [**Lighthouse CI**](https://github.com/GoogleChrome/lighthouse-ci) fails a build that exceeds a **performance budget**. Lighthouse measures perceived experience, not environmental impact directly, but the two are correlated;
- the [**Core Web Vitals**](https://web.dev/articles/vitals) (LCP, INP, CLS) can be tracked as **field data**, from real visitors, in the [Search Console](https://support.google.com/webmasters/answer/9205520): useful for spotting a gradual drift.

{{% /tab %}}

{{% tab tabName="Mobile application" id="Application mobile" %}}

Occupation(s) concerned: Developer

The weight of a page is not enough for a native application: the **actual consumption on the device** has to be measured (CPU, battery, network).

[Greenspector](https://greenspector.com/en/consulting/software-ecodesign/), a French software publisher, measures applications on real smartphones and tablets. It places [14 RGESN criteria among those that “rely on measurement”](https://greenspector.com/ressources/blog/greenspector-studio-et-rgesn/) (in French), including 1.4. Its Greenspector Studio tool automates representative paths, tracks a **performance budget over time** and integrates into CI/CD.

Without a test bench, free tools can measure a **functional unit** that can be replayed in every sprint:

- [Maestro](https://maestro.dev/) ([open source](https://github.com/mobile-dev-inc/maestro)) automates a path, for example “add an item to the basket”, on an emulator or a real device;
- [Proxyman](https://proxyman.com/) captures the HTTP traffic of this path to quantify its volume;
- [Flashlight](https://flashlight.dev/) ([open source](https://github.com/bamlab/flashlight)) measures CPU, memory and smoothness on Android, by [replaying Maestro flows](https://docs.flashlight.dev/test/maestro/);
- on iOS, [py-ios-device](https://github.com/YueChen-C/py-ios-device) retrieves these metrics on the command line, but relies on a reverse-engineered private Apple protocol: test it before depending on it.

The profilers in [Android Studio](https://developer.android.com/studio/profile/power-profiler) and [Xcode](https://developer.apple.com/documentation/Xcode/measuring-your-app-s-power-use-with-power-profiler) are used to investigate a regression, by hand.

For a published application:

- [Android Vitals](https://developer.android.com/google/play/vitals) (Play Console) reports **excessive partial wake locks** from real devices: [a cumulative 2 hours or more over 24 hours](https://developer.android.com/google/play/vitals/excessive-wakelock), with the application in the background. Since 1 March 2026, an application with 5% of its sessions above this threshold may display a battery consumption warning on the Play Store ([BleepingComputer](https://www.bleepingcomputer.com/news/security/google-to-flag-android-apps-with-excessive-battery-use-on-the-play-store/));
- the [pre-launch report](https://support.google.com/googleplay/android-developer/answer/9842757) tests each build on real devices before release;
- [MetricKit](https://developer.apple.com/documentation/MetricKit) reports CPU, memory, network and **energy impact** metrics every day on iOS.

To review the code itself, the [creedengo](https://github.com/green-code-initiative/creedengo-rules-specifications/blob/main/RULES.md) SonarQube extensions flag, at each analysis, some of the defects listed in the CNUMR's [Best Practices Mobile](https://github.com/cnumr/best-practices-mobile) guidelines: long-lasting wake locks (rule GCI508), sensors or location never stopped (see [criterion 6.6](../../frontend/6-6_capteurs-terminaux/)).

{{% /tab %}}

{{% tab tabName="Backend application (API, batch…)" id="Application Backend (API, batch …)" %}}

Occupation(s) concerned: Developer

For an API or a batch process, consumption must be measured **at process level**, not just at machine level.

[Scaphandre](https://github.com/hubblo-org/scaphandre), an open source agent by [Hubblo](https://hubblo.org/), measures in real time the power consumed by the machine and by **each process**, on a physical server, a VM or Kubernetes. Exported to Prometheus and Grafana, it turns the one-off review into **continuous monitoring**. [PowerAPI](https://powerapi.org/) (Inria, University of Lille), an open source Python framework, similarly estimates the consumption of a process, a container or a VM from the CPU's counters, without a wattmeter.

[GreenFrame](https://greenframe.io/) ([open source CLI](https://github.com/marmelab/greenframe-cli), by [Marmelab](https://marmelab.com/)) measures **before release**: it starts the stack in Docker containers, replays a scenario and estimates the consumption in Wh. In CI, it can block a pull request that exceeds an **emissions threshold**.

{{% /tab %}}

{{% tab tabName="Infrastructure / Architecture" %}}

Occupation(s) concerned: IT Manager

For a regular review of the infrastructure:

- [Boavizta](https://boavizta.org/), an open working group, provides an API ([Boaviztapi](https://boavizta.org/en/blog/empreinte-de-la-fabrication-d-un-serveur)) that uses **life cycle assessment** to estimate the manufacturing and usage footprint of a server or a cloud instance. [Cloud Scanner](https://www.sfeir.dev/cloud/surveillez-limpact-environnemental-de-vos-instances-ec2-avec-cloud-scanner-de-boavizta/) applies it to AWS EC2 instances, and [Datavizta](https://dataviz.boavizta.org/) compares equipment before a choice is made;
- [Cloud Carbon Footprint](https://www.cloudcarbonfootprint.org/) (Thoughtworks, open source) estimates emissions from billing data, with a **multi-cloud** view (AWS, Azure, GCP);
- the cloud providers' dashboards, [AWS](https://aws.amazon.com/sustainability/tools/console/), [Google Cloud](https://cloud.google.com/carbon-footprint) and [Azure](https://learn.microsoft.com/en-us/azure/carbon-optimization/overview), are handy for a quick review, but less precise than Boavizta for deciding between two technical options;
- among European hosting providers, [OVHcloud Impact Tracker](https://www.ovhcloud.com/en/about-us/environmental-impact-tracker/) (scopes 1 to 3) and [Scaleway's calculator](https://www.scaleway.com/en/environmental-footprint-calculator/) (carbon **and** water, ADEME method) detail the footprint per product. [Infomaniak](https://www.infomaniak.com/en/ecology) shows it on the invoice.

{{% /tab %}}

{{% tab tabName="Ecodesign declaration" id="Déclaration d'écoconception" %}}

Occupation(s) concerned: CSR/digital sustainability manager

The ecodesign declaration serves as evidence for this criterion (documented review) and for [criterion 1.5](../1-5_objectifs-environnementaux/) (goals tracked over time). Arcep and Arcom offer **official templates**:

- **without score calculation**: [Word](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.docx), [OpenDocument](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.odt), [HTML](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.html) or [plain text](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.txt), or the spreadsheets without a score, in French only ([xlsx](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_outil_declaration_ecoconception_sans_score.xlsx), [ods](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_outil_declaration_ecoconception_sans_score.ods));
- **with automatic score calculation**: [Excel](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.xlsx) or [OpenDocument](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.ods) spreadsheet.

The [NumEcoDiag](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/numecodiag/) browser extension (MiNumEco) guides the self-assessment through the RGESN criteria and produces an export to include in the declaration.

In the spreadsheet with a score, each criterion is ticked, family by family, as compliant, non-compliant or not applicable. The progress score sheet then calculates a weighted score:

```
Score = [ (validated Top priority criteria × 1.5) + (validated Recommended criteria × 1.25) + (validated Moderate criteria × 1) ]
        ÷ [ (applicable Top priority criteria × 1.5) + (applicable Recommended criteria × 1.25) + (applicable Moderate criteria × 1) ]
        × 100
```

A “Top priority” criterion, such as 1.4, therefore carries more weight than a “Moderate” one. The spreadsheet's PDF export produces a 14-page declaration ready for publication, with the scores of previous assessments: enough to show the regular review from one version to the next.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: CSR/digital sustainability manager, IT Manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) match this criterion in two guidelines:

- [**“Implement continuous improvement procedures”**](https://www.w3.org/TR/web-sustainability-guidelines/#implement-continuous-improvement-procedures): with each change, say what is changing, why, and whether the environmental impact is improving; regularly review all features to decide whether to keep, change or remove them according to their impact;
- [**“Ensure transparent sustainability reporting”**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-transparent-sustainability-reporting): publish, at least once a year, an impact report that compares the results with previous ones and with the goals, without double counting or cherry-picking data. For a service, the ecodesign declaration plays this role.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[Territoires en Transitions](https://beta.gouv.fr/startups/territoires-en-transitions.html) (beta.gouv.fr, ADEME) builds the review into the development cycle: “**All pages are tested at the end of each sprint (every 2 weeks) to track how the product evolves**”, with the page weight, the number of requests and DOM elements, and speed indicators ([RGESN case studies](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/)).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) trigger the review at every release: [Playwright](https://playwright.dev/) tests check the main pages, then an **EcoIndex** score above 50 is required on the home page, a new article and the list of articles.

By contrast, [Extia's audit for Vamos](https://www.extia-group.com/fr-fr/blog/audit-d-ecoconception-d-un-service-numerique-existant-l-exemple-de-vamos-1) (in French) is a **one-off audit**: a good starting point for prioritising actions, but one that does not validate the criterion without a recurring review behind it.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: CSR/digital sustainability manager, IT Manager

- [criterion 1.3](../1-3_referent-ecoconception/) (ecodesign supervisor): the person who organises the reviews;
- [criterion 1.5](../1-5_objectifs-environnementaux/) (environmental goals): each review measures the gap with the goals;
- [criterion 2.6](../../specifications/2-6_revue-conception-code/) (design and code review): the technical review, as development progresses;
- [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) (weight and requests per screen): simple indicators to record at each review.

{{% /tab %}}
{{< /tabs >}}

