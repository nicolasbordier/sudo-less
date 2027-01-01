---
weight: 200
title: "1.2 - Target users"
description: "RGESN criterion 1.2: how to define the target users of a digital service, their job-related needs and their actual expectations."
icon: "person_search"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---
## Has the digital service defined its target users, the target users’ actual job-related needs and expectations?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.2 |
| **Phase** | Exploration |
| **Priority** | Top priority |
| **Difficulty** | Low |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Project leader, Product marketing manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

To satisfy the needs of the digital service’s users as fully as possible, **having knowledge of one’s targets, their usage patterns, needs and behaviours** is crucial, to avoid overloading digital services with features and content, or stripping them down to the point of failing to meet expectations. If primary and secondary user categories are not identified, it is hard to design the digital service properly.

Uncertainties often lead to extrapolating needs beyond actual expectations. One might also fail to meet “right needs” due to a lack of knowledge of one’s users, or only doing what the project owner requested. All of this ends up being a waste of resources, of time and has a negative impact on the environment. **All non-essential features must be avoided**. In addition, it is important to **check that one or several other services do not already satisfy this need**, to avoid duplicating them.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

To **define target users**, mobilise the tools and components of the UX Research phase: competition analysis, analysis of existing products, define user personas, conduct user interviews or surveys, observation, etc.

These could be the stages used to identify target users’ job-related needs:

- **interviews** with the different stakeholders and occupations affected;
- **UX research** with target users;
- **define primary and secondary users**;
- adjunct practice: agile methodologies;
- **observation of usage statistics** in the case of an existing service.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Give access to these research stage reference documents: user interviews, UX research, benchmarks, user personas, marketing studies, etc. that make it possible to obtain a detailed definition of target users. Based on these elements, research, observations, surveys, etc. should also be accessible to be able to obtain an accurate expression of job-related needs and target users’ other actual expectations.

To validate this criterion, the **target user profile that analyses users’ job-related needs and expectations should be clearly detailed in the digital service’s Ecodesign declaration of conformity**, along with the choices made in this area.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Project leader, Product marketing manager

**1. Look for an existing service first**, as the goal of the criterion requires. In the French public sector, consult the catalogue of [State startups](https://beta.gouv.fr/startups/) and the software published on [code.gouv.fr](https://code.gouv.fr/); elsewhere, use the competition analysis and the organisation's application map. For each service found, note the needs it covers and what it lacks. This survey is also useful for [criterion 1.1](../1-1_evaluation-utilite/).

**2. Write down your assumptions about the targets** before carrying out any research: primary users, who use the service, and secondary users, who receive its output or administer it. The proto-personas from the [DesignGouv workshop](#sources-designgouv) serve this step. Each assumption becomes a question to check in the field.

**3. Ask target users what they do, not what they would like.** Have them describe the last time the need arose (tool used, time spent, difficulty encountered) rather than asking whether a feature would interest them: the answer to that question is almost always yes, and that is how the never-used features described by the [RWEB](#sources-rweb-greenit) pile up. Along the way, note the devices and connections used: they feed into [criterion 2.1](../../specifications/2-1_profils-materiels/).

**4. Link each feature to an observed need.** A matrix is enough. Anything that is not linked to a documented need leaves the scope, or waits for evidence. For example, for a fictional service:

| Feature | Observed need | Target | Evidence | Decision |
|---|---|---|---|---|
| Search by municipality | find local information | primary | 9 interviews out of 12 | kept |
| PDF export | pass on to management | secondary | 2 interviews out of 12 | replaced by a sharing link |
| News feed | none | — | request from the project owner | rejected |

**5. For an existing service, measure the use of each feature** with the analytics tool already in place, within the limits of [criterion 1.6](../1-6_collecte-donnees/#complement-mise-en-oeuvre), then remove what is not used (RWEB factsheet 0003 in the [“RWEB (GreenIT)”](#sources-rweb-greenit) tab).

**6. Document** in the ecodesign declaration: the primary and secondary targets, the method (number of interviews, period, other sources), the needs selected and the features rejected, with the reason. The testing methods also ask for “access” to the documents from the research stage: keep them, anonymised, available to an auditor.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Project leader, Product marketing manager

The Designers Éthiques ecodesign guide devotes a whole step to defining the need, before any design work: [Defining the essential and eliminating the superfluous](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/2-define-the-must-haves-and-eliminate-the-non-essential).

It points out that a large share of the features requested are never used (see the figures from RWEB factsheet 0001 in the [“RWEB (GreenIT)”](#sources-rweb-greenit) tab), which shows how important it is to know the usage patterns, needs and behaviours of target users before designing a service.

To illustrate this, the guide contrasts Google's uncluttered home page (a logo, a search field) with Yahoo!'s historical one (weather, stock market, news, horoscope, adverts…): a good knowledge of actual needs prevents feature overload.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Project leader, Product marketing manager

Three factsheets from the [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) relate to this criterion:

- [RWEB 0001 — “Eliminate non-essential features”](https://rweb.greenit.fr/en/fiches/RWEB_0001-eliminate-non-essential-features): up to 45% of the features requested are never used and 70% can be considered non-essential; reducing the functional scope from the design stage limits the environmental impact and improves usability.
- [RWEB 0002 — “Accurately quantify the dimensions of features and components”](https://rweb.greenit.fr/en/fiches/RWEB_0002-accurately-quantify-the-dimensions-of-features-and-components): put a precise figure on each functional dimension (image compression rate, maximum response time, number of items displayed…) in light of the actual job-related need, rather than sticking to default values, so as not to oversize the service.
- [RWEB 0003 — “Delete unused features”](https://rweb.greenit.fr/en/fiches/RWEB_0003-delete-unused-features): measure the actual use of features in production and disable or remove those that are rarely or never used, to lighten the application and its footprint (computing, storage, network, maintenance).

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Project leader

RGESN criterion 1.2 directly takes up one of the questions in [recommendation 1](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=1) of the [GR491](https://gr491.isit-europe.org/en/) (INR): “Define and validate the needs and challenges of the project in order to anticipate the impacts”.

This recommendation offers a broader set of questions than criterion 1.2 alone, including:

- Has the target user group (primary and secondary) been defined, to clarify the business need?
- Are the users' materials identified? *(useful in particular to anticipate the constraints of device obsolescence and accessibility)*
- Is the business need expressed?
- Can the need be covered differently, by avoiding digital?

{{% /tab %}}

{{% tab tabName="DesignGouv" %}}

Occupation(s) concerned: Project leader, Product marketing manager

[DesignGouv](https://design.numerique.gouv.fr/), the French government's interministerial unit for the design of digital public services, offers free training courses (in French) to help define target users:

- [Introduction to user research](https://design.numerique.gouv.fr/formations/recherche-utilisateur/introduction-recherche-utilisateur/): the basics (why, when and how to carry out user research);
- [Scoping user research](https://design.numerique.gouv.fr/formations/recherche-utilisateur/atelier-cadrer-recherche-utilisateur/): a practical workshop to define precise research goals, build proto-personas and prioritise the user segments to study.

French public sector teams can also request free support from user research experts through the [Commando UX](https://design.numerique.gouv.fr/commando-ux/) scheme.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Project leader, Product marketing manager

In [**“Understand user requirements or constraints”**](https://www.w3.org/TR/web-sustainability-guidelines/#understand-user-requirements-or-constraints), the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) ask teams to identify “the primary and secondary users, and affected communities”, then to rely on research, testing, analytics and feedback to understand their needs. They add that users should be involved for the whole duration of the project (“Involve users throughout the project”).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="3" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

Examples of digital services that have documented their target users as part of an ecodesign approach:

- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr): the ecodesign declaration explicitly distinguishes primary users (public officials publishing traffic regulations, third-party services integrating them) from end beneficiaries (road users consulting the information through their navigation tool).
- [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (ecology ministries): “The identification of the people using this digital service has been the subject of UX research since it was first designed; job-related needs and actual expectations are studied”, with a target narrowed down to public officials at work.
- [RGESN case studies - Numérique écoresponsable (MiNumEco)](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/): a collection of case studies from organisations that have applied the RGESN, including how they identified their target users.

{{% /tab %}}

{{% tab tabName="International standards" id="Normes internationales" %}}

Occupation(s) concerned: Project leader

The technical specification [ISO/IEC TS 20125-1](https://www.iso.org/standard/86105.html) (February 2026) devotes its first stage, “Requirements gathering, definition and prioritisation”, to identifying users and their needs: see the [“International standards”](../1-1_evaluation-utilite/#plus-loin-normes-internationales) tab of criterion 1.1.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Project leader, Product marketing manager

- [criterion 1.1](../1-1_evaluation-utilite/) (utility assessment): the needs of the targets underpin the utility assessment;
- [criterion 2.1](../../specifications/2-1_profils-materiels/) (device profiles): the targets determine which devices and connections to support;
- [criterion 4.3](../../ux-ui/4-3_parcours-navigation/) (navigation paths): paths are designed from the needs of the targets;
- [criterion 9.1](../../algorithmie/9-1_necessite-entrainement/) (need for training): machine learning is only justified by a documented need of these targets.

{{% /tab %}}
{{< /tabs >}}
