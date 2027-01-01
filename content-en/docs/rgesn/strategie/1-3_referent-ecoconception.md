---
weight: 300
title: "1.3 - Ecodesign supervisor"
description: "RGESN criterion 1.3: why and how to appoint one or more digital ecodesign supervisors within a project or an organisation."
icon: "badge"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Does the digital service have at least one identified ecodesign supervisor?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.3 |
| **Phase** | All phases |
| **Priority** | Recommended |
| **Difficulty** | Low |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Project leader, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The ecodesign of sustainable digital services covers a very large scope that is hard to tackle fully during each stage of the project.

It is vital that the team members working on the project be able to rely at all times one or several **resource people** to **assist** them in the best practices to deploy.

The function of the ecodesign supervisor is important for **guaranteeing consistency between the implementation of ecodesign measures, their monitoring and their sustainability**.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

The internal or external supervisor(s) ensure the **project team’s acculturation** to digital service ecodesign, to **encourage its assimilation** into all projects.

The ecodesign supervisor will maintain internal **technical documentation**, so that the **ecodesign techniques are written down** and **shared** with the team in charge of the digital service, to ensure their future sustainability.

They will also be responsible for implementing a **periodic review**, taking stock of the service’s ecodesign strategy, and for **updating the Ecodesign declaration of conformity**.

They **verify that the teams** involved in designing the digital service are **aware of** (and possibly **trained** in) ecodesign.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The name of the supervisor(s) and any **certification or qualifications obtained**.

The supervisor(s) could, in particular, be tasked with monitoring the implementation of the general policy framework for the ecodesign of digital services.

The criterion is validated if a (titular/named or generic) **supervisor** is **stipulated in the service’s Ecodesign declaration of conformity** and all other public and easily accessible document.

*Editor's note: in the French text, a contact, named or generic, is enough, either in the declaration or in another public document.*

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

**1. Write down the supervisor's mandate.** Without a mandate, the role remains symbolic, as the [“Case studies”](#plus-loin-retours-dexperience) from French ministries show. A one-page engagement letter is enough:

- the scope: which services, which teams;
- the time allocated, in days or as a share of working time;
- the decision-making power, which the [GR491](#sources-inr-gr491) questions: can the supervisor, for example, delay a release that exceeds the budget set under [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/)?
- the reporting line and a deputy, so that the role survives a departure.

**2. Publish a generic contact.** The testing methods accept a named or a generic contact. A role-based address, for example `ecodesign@example.com`, remains valid when the person changes jobs; their name appears in the internal documentation.

**3. Keep a register of qualifications**, which the testing methods ask you to check. The criterion does not specify any certification: for each supervisor, note the training taken, its date and the certificate obtained, and place their level in [DINUM's skills framework](#sources-referentiel-de-competences).

**4. Get involved in every phase**, since the criterion concerns them all:

| Phase | Role of the supervisor | Criteria |
|---|---|---|
| Exploration | question utility and needs before any development | [1.1](../1-1_evaluation-utilite/), [1.2](../1-2_cibles-utilisatrices/) |
| Design | take part in design reviews | [2.6](../../specifications/2-6_revue-conception-code/) |
| Implementation | have the budget of each page checked in continuous integration | [6.1](../../frontend/6-1_poids-requetes-ecran/) |
| Run | organise the regular review and update the declaration | [1.4](../1-4_revue-ecoconception/) |

**5. Write down decisions**, so that ecodesign techniques are “written down and shared”, as the [“Implementation”](#rgesn-mise-en-oeuvre) section of the criterion requires. One lightweight format is the architecture decision record (ADR), proposed by [Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions): a short Markdown file per decision, versioned with the code. For example, for a fictional service:

```markdown
# 7. No background video on the home page

Date: 2026-12-12. Status: accepted.

## Context
The mock-up includes a 12 MB looping video in the background of the home page.

## Decision
Replace it with a still WebP image (RGESN criteria 4.1 and 4.6).

## Consequences
The home page meets the weight budget of criterion 6.1.
```

**6. Document** in the ecodesign declaration: the contact, the supervisor's scope, the training taken and the date of the last review.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

The Designers Éthiques guide [“How to get started with an eco-design approach as a designer”](https://designersethiques.org/en/topics/eco-design/how-to-get-started-with-an-eco-design-approach-as-a-designer) is aimed at designers, but its three steps can guide a supervisor from another occupation (dev, ops, architect…):

- [1. Upskilling](https://designersethiques.org/en/topics/eco-design/how-to-get-started-with-an-eco-design-approach-as-a-designer/1-upskilling);
- [2. Implementing](https://designersethiques.org/en/topics/eco-design/how-to-get-started-with-an-eco-design-approach-as-a-designer/2-implementing), mainly for a designer or a front-end developer, but it can inspire a back-end developer, an architect or an ops engineer;
- [3. Raising awareness and onboarding supporters](https://designersethiques.org/en/topics/eco-design/how-to-get-started-with-an-eco-design-approach-as-a-designer/3-raising-awareness-and-onboarding-supporters).

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

RGESN criterion 1.3 echoes [recommendation 2](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=2) of the [GR491](https://gr491.isit-europe.org/en/) (INR), on planning, preparing and validating the availability of human resources in sustainable IT.

This recommendation goes further than simply appointing a supervisor and asks, among other things:

- **Identification**: are the sustainable IT supervisors listed, and is the list communicated to the people involved in the project?
- **Awareness**: are internal and external stakeholders aware of sustainable IT, or even trained or certified in it?
- **Technical skills**: do we have the people with the most relevant skills for each element of the project?
- **Decision-making power**: do stakeholders have the latitude to make decisions that affect the sustainable IT impact?
- **Continuous improvement**: is there a strategy to raise the awareness of colleagues, partners and clients, with progressive steps?

{{% /tab %}}

{{% tab tabName="MiNumEco / DINUM" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

At the level of the French State, the [interministerial mission for eco-responsible digital technology (MiNumEco)](https://ecoresponsable.numerique.gouv.fr/a-propos/), co-led by DINUM and the Ministry for the Ecological Transition, runs a **network of eco-responsible digital supervisors**, with one supervisor per ministry. This network monitors the ministries' roadmaps and reports the environmental footprint indicators of public digital services.

This network approach (local supervisor + interministerial coordination) can be directly transposed to an organisation or a large programme with several product teams.

To find out more, MiNumEco has published a series of videos in which ministry supervisors talk about their role in practice: [“{{< lang fr >}}Référents{{< /lang >}}” series](https://ecoresponsable.numerique.gouv.fr/ressources/videos/serie/referents/), in French (presentation of the network, challenges of sustainable digital technology, actions carried out in the ministries, role of DINUM).

{{% /tab %}}

{{% tab tabName="Skills framework" id="Référentiel de compétences" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

To support a supervisor taking up the role (or to assess the skills already present in the team), DINUM has published a [skills framework for eco-responsible digital technology (in French, beta, December 2024)](https://ecoresponsable.numerique.gouv.fr/actualites/referentiel-competences-beta/), as a downloadable Excel file.

It covers **9 areas** (everyday use, green IT, application ecodesign, data/AI, hardware, hosting, networks/telecoms, environmental impact measurement, procurement) assessed on **5 levels**, from “not necessary” to “expert able to define a strategy”. It targets all digital occupations in the French public sector (DGAFP classification) and can serve as a basis for an ecodesign supervisor's job description or for an upskilling plan.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) devote two guidelines to this role:

- [**“Assign a sustainability advocate”**](https://www.w3.org/TR/web-sustainability-guidelines/#assign-a-sustainability-advocate): appoint someone in charge of digital sustainability, with digital expertise, and give them “the resources, budget, tools, and time” they need to meet their goals, with a working group if necessary. This is the mandate described in step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab;
- [**“Inform, raise awareness, and train for sustainability”**](https://www.w3.org/TR/web-sustainability-guidelines/#inform-raise-awareness-and-train-for-sustainability): train everyone connected with the project, decision-makers included, when they arrive and then regularly, in the climate issues raised by digital technology and in the organisation's internal rules.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The network of eco-responsible digital supervisors in French ministries, run by MiNumEco since 2021, illustrates both the value and the limits of the supervisor's role in a large organisation (source: [Acteurs Publics](https://acteurspublics.fr/articles/numerique-ecoresponsable-la-voie-reste-a-baliser-dans-les-ministeres/), in French):

- Each ministry appoints one or more supervisors, but implementation remains **uneven** from one ministry to another — for lack of harmonised indicators, “everyone did what they could”.
- The **Ministry of Culture** obtained the “{{< lang fr >}}Numérique Responsable{{< /lang >}}” (sustainable IT) label (July 2024) and reports a concrete effect of the supervisor's role: a policy for controlling projects, which questions every project leader, reduced requests for digital projects from around forty in 2021 to about fifteen a year at most.
- The **Ministry of the Interior** has focused its supervisors' work on reusing and repairing hardware.
- The supervisor's role sometimes comes up against **conflicting priorities**: at the Ministry of Justice and the Ministry for Europe and Foreign Affairs, security constraints force the withdrawal of equipment that still works, at odds with sufficiency goals.

This case study shows that an isolated supervisor has little leverage without **quantified goals, a clear mandate and coordination between teams**. Criterion 1.3 only requires a contact in the ecodesign declaration: the mandate in step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab fills this gap.

At the level of a local authority rather than a ministry, the [ecodesign declaration of the Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) illustrates a simple and direct application of the criterion: a named supervisor is explicitly identified as the ecodesign contact for the whole of Nantes Métropole, rather than project by project — the criterion is marked “Validated”.

The [ecodesign declaration of Alt Impact](https://altimpact.fr/ecoconception-du-site/) (a site run by ADEME, developed by the agency Whodunit) names a supervisor on the contractor's side rather than the client's: Whodunit's technical director and quality manager. Placing the supervisor with the service provider rather than with the client is an interesting variant of the criterion, relevant when the necessary technical expertise lies mainly with the agency.

The [ecodesign declaration of Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) illustrates a case where the supervisor is not just an administrative contact but a recognised contributor to the ecosystem: its supervisor, the organisation's developer, contributed to the new edition of the [RWEB guidelines, “{{< lang fr >}}Écoconception web : les 115 bonnes pratiques{{< /lang >}}”](https://rweb.greenit.fr/en) (Collectif GreenIT) and to the [general framework for frugal AI](https://www.boutique.afnor.org/fr-fr/norme/afnor-spec-2314/referentiel-general-pour-lia-frugale-mesurer-et-reduire-limpact-environneme/fa208976/421140) (AFNOR Spec 2314, with the French General Commission for Sustainable Development) — two frameworks already cited elsewhere on this site.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

- [criterion 1.4](../1-4_revue-ecoconception/) (ecodesign review): the supervisor organises the reviews and keeps a record of them;
- [criterion 1.5](../1-5_objectifs-environnementaux/) (environmental goals): the supervisor tracks whether the goals are met;
- [criterion 2.6](../../specifications/2-6_revue-conception-code/) (design and code review): the supervisor makes sure that ecodesign is included in these reviews.

{{% /tab %}}
{{< /tabs >}}

