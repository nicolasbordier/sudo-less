---
weight: 700
title: "2.7 - Maintenance and decommissioning"
description: "RGESN criterion 2.7: why and how to plan a maintenance and decommissioning strategy for unused technical environments."
icon: "delete_sweep"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Has the digital service planned for a maintenance and decommissioning strategy?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.7 |
| **Phase** | End of life |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | IT Manager, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.7/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The goal is to **scrap technical environments that are still active but no longer in use**: Production, QA (Quality Assurance), Testing, Development Environment, Backup, etc. These environments can take up IT resources unnecessarily. It is also a question of planning for the **possible end of life** of all or part of the service.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Define and regularly update a **maintenance and decommissioning strategy** for environments and **callback dates**. More broadly, in the event of non-use or a significant drop in use, consider whether it is appropriate to **shut down parts of the service** (or the entire service) to reduce its impacts, taking into account the underlying equipment to be repurposed to extend its lifespan. In the event of decommissioning, it will be necessary to give a **new life to the equipment and resources freed up** (reuse, repurposing, recycling, etc.) and to anticipate the future of the **non-personal data** collected to provide, for instance, for its deletion or its release into open data. In the event of the end of life of a proprietary digital service, it is recommended that the service’s source code be **published in open source**.

*Editor's note: “callback dates” and “recall dates” both translate “{{< lang fr >}}dates de rappel{{< /lang >}}”: the dates set in advance for reviewing whether an environment is still needed.*

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

List the **features, components and active environments**, specifying their operating condition. The criterion is **validated** if a maintenance and decommissioning strategy is defined for the service that includes **recall dates** for unused items and planned actions to optimise the **second life or end-of-life** of the resources freed up in the event of decommissioning. The results must be **documented in the Ecodesign declaration of conformity**. In the event of the end of life of all or part of the service, the management of non-personal data and the equipment used for their service must be planned, in such a way as to reduce the associated environmental impacts.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: IT Manager, Software architect

**1. Draw up the inventory** required by the testing methods: features, components and active environments, with their state of use. For example, for a fictional service:

| Item | Type | State of use | Source | Review date | Planned action |
|---|---|---|---|---|---|
| CSV export | feature | 3 uses in 6 months | analytics | 31/03/2027 | removal if still unused |
| v1 staging | environment | no deployment since September 2026 | continuous integration history | 15/01/2027 | deletion after archiving the database |
| Public API v1 | component | 2% of calls | server logs | 30/06/2027 | shutdown announced to clients six months ahead |

The state of use is measured rather than declared: analytics per feature ([criterion 1.2](../../strategie/1-2_cibles-utilisatrices/#complement-mise-en-oeuvre)), billing and resource utilisation rates ([“FinOps / GreenOps”](#complement-finops-greenops)), actual calls between services ([“Dependency mapping”](#complement-cartographie-des-dependances)).

**2. Set a default rule**, so that review dates do not depend on a manual review. For example: any non-production environment with no deployment for 90 days is proposed for deletion. Attach the date to the resource itself, with a label (`expires-on: 2027-01-15`) read by a scheduled task, or in a ticket with a due date. For review environments, GitLab does this with `auto_stop_in` ([criterion 3.7](../../architecture/3-7_environnements-developpement-test/#complement-mutualisation-environnements-a-la-demande)).

**3. Write the end-of-life plan before it is needed**: what becomes of the code, the non-personal data and the hardware. The [“End of life of code, data and hardware”](#complement-fin-de-vie-du-code-des-donnees-et-du-materiel) tab describes the steps.

**4. Go through the inventory at each review** under [criterion 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre): each review date reached leads to a written decision (keep, reduce or stop).

**5. Document** in the ecodesign declaration the summary inventory, the review dates and the actions planned for the resources freed up, as the testing methods require.

{{% /tab %}}

{{% tab tabName="End of life of code, data and hardware" id="Fin de vie du code, des données et du matériel" %}}

Occupation(s) concerned: Software architect, IT Manager

At the end of life of a proprietary service, the text of the criterion recommends **publishing the source code in open source**, as do [criterion 1.8](../../strategie/1-8_efforts-open-source/) and DINUM's [guide to free licences](https://code.gouv.fr/fr/doc/licences-libres-dinum/) (in French). Publishing the code **before** the service shuts down is the only measure that gives a community a real chance of taking it over (see the [“Case studies”](../../strategie/1-8_efforts-open-source/#plus-loin-retours-dexperience) of criterion 1.8).

For non-personal data, releasing it as **open data** follows the same logic as the judicious collection of [criterion 1.6](../../strategie/1-6_collecte-donnees/): data that is no longer of use to the service may still have value for others, provided this second life is planned before the data is simply deleted.

For the **hardware** freed up (reuse, refurbishment, recycling), the [Tools > End of life](../../../outils/par-phase-projet/fin-de-vie/) page lists the channels, including the [Ordi3.0](https://www.ordi3-0.fr/) network and free mobile operating systems.

For the shutdown itself, the leaflet [“{{< lang fr >}}Je code : les bonnes pratiques en écoconception de service numérique à destination des développeurs de logiciels{{< /lang >}}”](https://hal.science/hal-03009741) (EcoInfo and the DevLOG network, version 6, February 2026, CC BY-SA 4.0, in French) offers a checklist so that no “zombie” software or data is left behind. Here is an adaptation:
1. **Tell the users**, and check that the shutdown does not push them towards a more energy-intensive solution.
2. **Archive what needs archiving**: the code in [Software Heritage](https://www.softwareheritage.org/), and in cold storage the data that has value or is subject to a legal obligation.
3. **Delete the data** after archiving: databases and files.
4. **Uninstall the software** from every environment: development, staging, production, and workstations where applicable.
5. **Stop the technical services** that were used only by it (web server, database…), as well as virtual machines and containers that are not shared, and delete their images. This may make it possible to switch off some physical servers.
6. **Delete the backups** planned for disaster recovery.
7. **Remove the service from monitoring**, along with its logs.
8. **Check shared dependencies** (libraries, JavaScript or CSS files): if no service uses them any more, delete them too.
9. **Clean up support tools** (help desk queues, version tracking) and **the documentation**, noting the end of life there.
10. **Update the application map** (see [“Dependency mapping”](#complement-cartographie-des-dependances)).

{{% /tab %}}

{{% tab tabName="FinOps / GreenOps" %}}

Occupation(s) concerned: IT Manager, Software architect

For monitoring the environments themselves, the continuous monitoring tools on the [Tools > Run](../../../outils/par-phase-projet/run/) page (Kepler, Cloud Carbon Footprint, the cloud providers' own dashboards) help identify environments with a low utilisation rate, which are candidates for decommissioning — a **GreenOps** approach, centred on continuous monitoring of the carbon footprint rather than on cost.

A **FinOps** approach also helps spot these dormant resources at the source: on AWS, [Trusted Advisor](https://aws.amazon.com/trustedadvisor/) and [Compute Optimizer](https://aws.amazon.com/compute-optimizer/) identify underused or oversized resources (e.g. an EC2 instance whose load has stayed low for several weeks) and can trigger a notification — a practical way of bringing up candidates for decommissioning without waiting for a manual review. However, Trusted Advisor's underuse checks require a paid support plan (Business or higher). [Azure Advisor](https://learn.microsoft.com/en-us/azure/advisor/advisor-overview) and Google Cloud's [Recommender](https://cloud.google.com/recommender/docs/overview) play the same role at Microsoft and Google, and the [FinOps Foundation](https://www.finops.org/) documents the practice independently of providers.

FinOps (cost signal) and GreenOps (carbon signal) often converge on the same resources: an oversized instance is expensive **and** consumes more than it should — two independent reasons to make it a candidate for decommissioning.

{{% /tab %}}

{{% tab tabName="Dependency mapping" id="Cartographie des dépendances" %}}

Occupation(s) concerned: Software architect, IT Manager

To identify a service that is a candidate for end of life — and above all to decommission it without breaking another service that still depends on it — the key question is **who calls what**. Three approaches, from the simplest to the most reliable:
- **Excel or Draw.io**: enough for a one-off inventory or a small organisation, but these are **static** documents maintained by hand — they are out of date as soon as the first dependency goes undocumented or the first change goes unrecorded, which is risky at the very moment when you rely on them to decommission.
- **CMDB** (Configuration Management Database): a more robust solution for mapping dependencies between services over time. [GLPI](https://www.glpi-project.org/) or [iTop](https://www.itophub.io/) (both open source) make it possible to declare components and their relationships — provided that the inventory is kept up to date, as this is still a declarative approach.
- **Automatic mapping from real data**: rather than documenting dependencies in advance, a distributed tracing tool such as [OpenTelemetry](https://opentelemetry.io/) combined with [Grafana Tempo](https://grafana.com/oss/tempo/) (or Jaeger) observes the calls **actually made** between services in production. This approach also detects undocumented dependencies — often the real cause of a decommissioning that breaks a forgotten third-party service.

A [service catalog](https://backstage.io/) such as Backstage (CNCF, open source) keeps a declarative register of services and their owners; plugins can enrich it with tracing data.

This dependency signal can be combined with [“FinOps / GreenOps”](#complement-finops-greenops) monitoring: a resource that is both underused **and** without any identified incoming caller brings together two independent clues, which makes it a safer candidate for decommissioning.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: IT Manager, Software architect

Criterion 2.7 echoes [recommendation 3 of the Hosting family](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Adapt the use of technical equipment to needs”, also mentioned on the [Tools > Run](../../../outils/par-phase-projet/run/) page: are servers and routers switched off when they are not in use? Are provisioning and deprovisioning dynamic, according to the load? Does the size of the physical fleet still match the volume of virtual machines actually used?

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: IT Manager, Software architect

Since its 5th edition (2025), the [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have included an official mapping to the RGESN criteria. The factsheet [**RWEB 0115 — “Have an end of life strategy for the website”**](https://rweb.greenit.fr/en/fiches/RWEB_0115-have-an-end-of-life-strategy-for-the-website) is explicitly linked to criterion **2.7** (and to [5.8](../../contenus/5-8_archivage-suppression/)).

It starts from the same observation as the RGESN factsheet — most of the time, the end of life of a digital service is not planned for — but details a more operational checklist of the resources to cover in the decommissioning plan: servers, storage, middleware, configurations, **source code**, documentation, and above all the items of development life that are often forgotten — messaging channels, continuous integration jobs, test environments.

It also illustrates the approach with a real example (the end of life of an exhibition website: databases, application servers, URL redirections, documentation, multimedia files) and recommends assigning an **action owner and a date** to each item in the plan, to turn the strategy into tasks that are actually followed up.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: IT Manager, Software architect

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover both sides of the criterion:
- [**“Avoid maintaining unnecessary virtualized environments or containers”**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-maintaining-unnecessary-virtualized-environments-or-containers) asks teams to disable or remove “unused or redundant virtual and physical environments”, including containers and virtual machines, without reducing the security, isolation or compliance guarantees required;
- [**“Plan for a digital product or service's care and end-of-life”**](https://www.w3.org/TR/web-sustainability-guidelines/#plan-for-a-digital-product-or-service-s-care-and-end-of-life) asks them to document the closure of a project and to inform users of what will happen to their data, with written end-of-life guidelines (“data disposal, archiving, file deletion”).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**, with a justification reduced to one sentence: “No strategy identified to date.”

[SNE — France's national registration system for social housing applications](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/) (in French), also mentioned under [criterion 1.1](../../strategie/1-1_evaluation-utilite/), documents a decommissioning: as part of an RGESN trial supported by the INR, a **module whose use had been diverted** from its original purpose was decommissioned rather than maintained by default. This is a one-off decision: the case study does not describe a strategy with review dates, which the testing methods require.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion “Validated”. Their declaration lists the environments: no staging or test environment, only local development environments and private GitHub repositories. The decommissioning plan is deliberately simple, in proportion to the size of the service: “all it takes is to make the project open source on GitHub, and to stop the only production server we have.” However, it contains neither review dates nor the state of use of the features, which the testing methods require to validate the criterion.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: IT Manager, Software architect

- [criterion 1.1](../../strategie/1-1_evaluation-utilite/) (utility assessment): the decision to decommission starts from a utility that can no longer be demonstrated;
- [criterion 5.8](../../contenus/5-8_archivage-suppression/) (archiving and deleting content): the content to archive or delete when the service ends;
- [criterion 7.2](../../backend/7-2_durees-conservation/) (retention periods): the data to archive or delete when the service ends;
- [criterion 3.7](../../architecture/3-7_environnements-developpement-test/) (development and test environments): the environments to switch off along with the service.

{{% /tab %}}
{{< /tabs >}}
