---
weight: 300
title: "4.3 - Optimised clickstream"
description: "RGESN criterion 4.3: why and how to optimise the clickstream (the user's path) for each main feature, based on usage statistics that respect privacy."
icon: "route"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service optimise the clickstream for each main feature?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.3 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not use clickstreams |
| **Occupations concerned** | Developer, UX/UI designer, Quality control manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Minimise the time that users spend on the digital service and control the environmental impacts of the service’s main features, while improving the user experience.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

During the design stage, eliminate non-essential features and optimise the clickstream(s) for each of the digital service’s core functional units. Then, observe the visitor and traffic statistics, coupled with UX (user experience) monitoring, to improve clickstream optimisation. This will ensure the utility and use of each feature by the user. For instance, a service’s primary functional unit might be "book a ticket," "search for a term," "find an address," "contact support," "chat," and so on. The first step is to implement a qualitative analysis that can be completed by a quantitative analysis:

- Clearly define the service’s main functional units (as defined by the Life Cycle Assessment).
- Exploit all the UX resources and tools available to better understand user habits, particularly with regard to their browsing paths, i.e. clickstreams, through each main functional unit.
- Implement a non-intrusive and privacy compliant analysis system to identify typical clickstreams on the digital service. Analyse these statistics from time to time to be able to improve the user experience and the environmental impacts of these "critical paths".
- Also measure the technical indicators of the identified clickstreams: number of requests, weight of resources downloaded.

Based on the analysis of these elements, design and maintain an optimised clickstream and the features that users actually use.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verify the implementation of UX tools for design, optimisation and continuous control: card sorting, surveys, interviews, user surveys, useability testing, etc.

Monitor the implementation of tags intended to collect information to feed traffic statistics and track users’ clickstreams, for instance by relying on audience analysis tools that provide information on the pages visited, the time spent on each page, the actions taken, etc.

Define technical indicators for the identified paths and verify the optimisation of the clickstream and features with regard to users’ needs and habits.

The criterion is validated if (cumulative conditions):

1. Clickstreams are optimised and recentred around essential features based on UX tools and traffic statistics;
2. Technical indicators for the identified clickstreams have been or are in the process of being put in place to ensure an optimised clickstream over time, drawing on collected feedback.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: UX/UI designer, Developer

**1. Define the main functional units and their end point**: “book a ticket” ends with the booking confirmation, “contact support” with the message being sent. This end point is used as a goal in the audience analysis tool and as the end of the journey in the technical measurements.

**2. Measure each journey from start to finish**, from its usual entry point (home page, search engine result). In the **Network** tab of the developer tools, tick **Preserve log** to add up the requests of all the pages and **Disable cache** to simulate a first visit, then record the number of pages, actions (clicks, entries) and requests, and the weight transferred. For example, for a fictional service:

| “Make an appointment” journey | Pages | Actions | Requests | Weight transferred |
|---|---:|---:|---:|---:|
| Before | 7 | 14 | 182 | 4.1 MB |
| After | 4 | 8 | 96 | 1.9 MB |

**3. Observe the real journeys.** Declare the end point as a goal in the audience analysis tool ([“Privacy-friendly analytics tools”](#complement-outils-danalyse-respectueux-de-la-vie-privee)): the conversion rate and the number of pages viewed before the goal show where users get lost. Matomo's **Transitions** report shows, for a page, where visitors come from and where they go next. Complete this with user tests: according to the [Nielsen Norman Group](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/), five participants are enough to reveal most of the problems in a journey.

**4. Shorten**: remove unused steps and features, group screens together, pre-fill what is already known, lead directly to frequent tasks from the home page. Then repeat the measurement in step 2.

**5. Set a budget for each journey** in continuous integration, so that it does not get longer again (see [“Technical detection of a journey getting longer”](#complement-detection-technique-dun-allongement-de-parcours)).

**6. Document in the declaration** the functional units, the UX tools used, the technical indicators for each journey before and after optimisation, and how often they are reviewed.

{{% /tab %}}

{{% tab tabName="Privacy-friendly analytics tools" id="Outils d'analyse respectueux de la vie privée" %}}

Occupation(s) concerned: Developer, Quality control manager

For the “non-intrusive and privacy compliant analysis system” explicitly requested by the [“Implementation”](#rgesn-mise-en-oeuvre) section of the criterion, two alternatives to Google Analytics are often mentioned:
- [**Matomo**](https://matomo.org/): an open source solution that can be self-hosted, offering full control over the data collected. It can be configured to meet the [conditions for exemption from consent set by the CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience) (in French), the French data protection authority: purpose limited to audience measurement, anonymous statistics, no cross-referencing with other processing and no tracking from one site to another. The exemption depends on this configuration, not on the tool itself.
- [**Plausible Analytics**](https://plausible.io/): sets no cookies and generates no persistent identifier. A visitor is recognised for one day by a hash of their IP address, their user agent, the site's domain and a salt that is renewed and deleted every 24 hours; the IP address and user agent themselves are never stored. The data is hosted and processed in the European Union.

These two tools provide the journey statistics required by the criterion (pages visited, time spent, actions taken) without third-party cookies or persistent fingerprinting.

{{% /tab %}}

{{% tab tabName="Technical detection of a journey getting longer" id="Détection technique d'un allongement de parcours" %}}

Occupation(s) concerned: Developer, Quality control manager

In addition to [audience analysis tools](#complement-outils-danalyse-respectueux-de-la-vie-privee), the criterion also asks for “technical indicators for the identified paths” to be measured and tracked over time. Three tools address this aspect specifically, at different stages of the life cycle:
- [**Lighthouse CI**](https://github.com/GoogleChrome/lighthouse-ci) (Google, open source) fits into the continuous integration pipeline and makes the build fail if the LCP, the TBT or the weight of resources exceed a defined budget. It measures individual pages: for a journey of several pages, Lighthouse's [“user flows”](https://github.com/GoogleChrome/lighthouse/blob/main/docs/user-flows.md) chain the steps of a scripted journey, in a Node script that the pipeline can run. A longer journey is thus detected **before** going into production.
- [**WebPageTest**](https://www.webpagetest.org/) replays a scripted journey from several locations. Scheduling recurring tests and alerts are part of the paid plans of Catchpoint, its publisher.
- [**PostHog**](https://posthog.com/) (open source, can be self-hosted) analyses users' real paths (“Paths”). However, its session recording captures the behaviour of each visitor and requires their consent: it does not meet the requirement for a “non-intrusive and privacy compliant” system.

The first two test a journey before it goes into production, the third observes real journeys.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: UX/UI designer, Developer

Criterion 4.3 ties in with [recommendation 7 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=7) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “"Barebone Iteration": Iterate your solution until minimalism "acceptable" by your users”, four questions of which apply directly to the user journey:
- “Was the solution prototyped beforehand, including the user journey and interactions?”
- “Have users' behaviour and feedback been studied to better meet their needs?”
- “Is the path to the service the fastest and simplest possible?”
- “Has a continuous improvement process been put in place?”

They reflect the iterative approach (prototyping, observation of uses, continuous improvement) of the RGESN's [“Implementation”](#rgesn-mise-en-oeuvre) section.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: UX/UI designer, Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) cover this criterion with the factsheet [**RWEB 0005 — “Optimizing the user journey”**](https://rweb.greenit.fr/en/fiches/RWEB_0005-optimizing-the-user-journey), rated **5/5** both for environmental impact and for priority. The factsheet states that the time users spend on their device is the second largest source of environmental impact for a web service.

Its method: target the most frequent journeys, reduce the number of steps, eliminate superfluous elements, identify points of friction and provide clear error messages. Validation rule: the number of points of friction identified must be brought down to zero.

It gives four examples: make repeat orders easier from the order history, allow a purchase without having to create an account, allow direct input rather than a file import, and highlight the most used filters and fields.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly mentions criterion 4.3** in its section [**4. Streamlining the user experience**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/4-simplify-the-customer-experience): “Optimizing the user journey for each key feature would fulfill the recommendations of Criterion 4.3” of the RGESN.

The guide sums up the approach in four questions:
- What is the functional unit?
- How many steps are needed?
- Is the journey accessible?
- How can the conversion rate be improved while shortening the path?

The guide gives an example: the British government's website ([GOV.UK](https://www.gov.uk/)) lets users find tax information in only **4 pages**, each rated A or B on [EcoIndex](https://www.ecoindex.fr/).

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Occupation(s) concerned: UX/UI designer, Developer

In an [interview given to Designers Éthiques](https://livre-ethique-numerique.designersethiques.org/content/interviews/interview-gauthier_roussilhe.html) (in French) in 2019, [Gauthier Roussilhe](https://gauthierroussilhe.com/en) says: “When I take part in workshops with UX Designers, I like to ask them to design a website for 3 watt-hours per 1000 visits. They don't know how to do it.” Constraining a journey with an energy budget requires numerical benchmarks that are not part of designers' training. This is the spirit of criterion 4.3, which asks for “technical indicators” (requests, weight) to be tracked in addition to UX indicators.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: UX/UI designer, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover this criterion through two complementary guidelines:
- [**“Design efficient and streamlined user journeys”**](https://www.w3.org/TR/web-sustainability-guidelines/#design-efficient-and-streamlined-user-journeys): “Design user journeys that are clear and efficient. Use established design patterns that people already understand.” The same guideline recommends providing a human-readable sitemap for complex services, and clear navigation so that the content sought can be found quickly.
- [**“Audit and test for bugs or issues requiring resolution”**](https://www.w3.org/TR/web-sustainability-guidelines/#audit-and-test-for-bugs-or-issues-requiring-resolution), “Performance testing” success criterion: “Identify and resolve bottlenecks or issues in the underlying code or infrastructure which could impact sustainability and performance to encourage a smooth, frictionless user journey. Account for both simulated and real-world metrics. Monitor performance across every release cycle using appropriate tooling or through research and auditing.” This monitoring at each release corresponds to the monitoring over time required by the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**: “No UX analysis of the product in production has been identified to date.” The criterion cannot be checked by inspecting the service: it requires an approach maintained over time (UX studies, statistics, technical indicators), and this is what is missing.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks it **“Validated”**. The main journey, creating and publishing a traffic order, relies on progressive disclosure: for example, the exception fields “are only visible when you click on ‘Define an exception’”. The technical indicators are measured with GreenIT-Analysis. However, Matomo has only just been installed: the statistical monitoring over time required by the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) has not yet begun.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) also validates it: ticketing and opening hours are “highlighted at the top of each page”, and the optimisation of the journeys is “verified through measurements”. These measurements are not published, which prevents a third party from checking them.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate it with “few main features”, whose “operation is clearly indicated” (assessment of 28 May 2024), without any measurement or statistics.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: UX/UI designer, Developer

- [criterion 1.2](../../strategie/1-2_cibles-utilisatrices/) (target users): the essential journeys are deduced from the needs of the target users;
- [criterion 4.2](../4-2_defilement-infini/) (infinite scroll): pagination or a “see more” button rather than an endless list;
- [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) (weight and requests per screen): each screen in the journey has its own budget;
- [criterion 4.14](../4-14_dark-patterns/) (manipulative techniques): a journey deliberately made longer is one of them.

{{% /tab %}}
{{< /tabs >}}
