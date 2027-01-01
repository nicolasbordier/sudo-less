---
weight: 100
title: "1.1 - Utility assessment"
description: "RGESN criterion 1.1: how to assess the utility of a digital service, taking its environmental impacts into account."
icon: "lightbulb"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---
## Has the digital service been assessed favourably in terms of utility, taking its impact on the environment into account?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.1 |
| **Phase** | Exploration |
| **Priority** | Top priority |
| **Difficulty** | High |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Project leader, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.1/ |
{{< /table >}}

--- 

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Take the digital service’s utility into account from the design stage, and seek to satisfy at least one of the **sustainable design goals** (SDG), one of the **planetary boundary issues** and/or the targets of any other similar policy framework.

*Editor's note: SDG stands for the UN's sustainable development goals.*

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

To assess the service’s utility, refer to other standards and policies and **determine up front if the project is useful**, and particularly:

- [The UN’S 17 sustainable development goals](https://sdgs.un.org/goals) (SDG);
- [The 9 planetary boundaries](https://www.stockholmresilience.org/research/planetary-boundaries.html);
- [The European framework to facilitate sustainable investment](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32020R0852);
- [The CSRD Directive](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022L2464) – Corporate Sustainability Reporting Directive;
- ISO standards, particularly [ISO 26 000](https://www.iso.org/standard/82580.html) (non-certifiable);
- [Global Reporting Initiative](https://www.globalreporting.org/standards/).

If the service’s utility is not part of these policy frameworks, **establishing why the service is useful** contributes to the **general interest** or **supports a public policy**. This analysis must factor in the **benefit analysis of the digital solution compared to an alternative solution** and the **rebound effects**, if applicable.

Verify one or several of the following, for instance: its relevance, its utility, its value creation, its validity, contribution to the public interest, how it satisfies essential needs, contribution to the creation of digital commons, etc.

**Display in the Ecodesign declaration of conformity the SDG** that the service seeks to achieve.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Detail how the service was assessed, e.g. which sustainable development goals are attached to the service, how planetary boundary issues are addressed, which other policy frameworks are used (specify), and how they are relevant in the digital service’s **Ecodesign declaration of conformity**.

A digital service validates this criterion if it is the subject of a study whose purpose is to assesses and substantiate the environmental and social impacts.

The report will contain at least one answer to the following questions (source: [Designers Ethiques](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/2-define-the-must-haves-and-eliminate-the-non-essential)):

- Is a digital technology required to provide this service?
- Is there any non-digital solutions that could satisfy this need?
- What are the real needs that justify the creation of this service?
- Does the service’s value added justify the use of resources needed to create it?
- Is more value being created than destroyed?
- For each feature: Is this capability really necessary? Can it be done differently?
- What would happen if it did not exist?

This study must also include a qualitative analysis of the potential direct and indirect environmental impacts tied to the service, which will mean producing an issue tree according to the [ADEME Level 1 Project footprint method](https://base-empreinte.ademe.fr/empreinte-projet).

*Editor's note: in the French text, the report must answer each of these questions, as a minimum. The issue tree is what the French text calls a consequence tree: see the [“Empreinte Projet (ADEME)”](#sources-empreinte-projet-ademe) tab for details of the tool.*

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

**1. Describe the baseline scenario**: how the need is met today, without the service (counter, post, existing tool). All the answers that follow are compared with it.

**2. Answer the questions from the testing methods in a workshop**, backing each answer with a source:

| Questions | Source of the answer |
|---|---|
| Is digital technology required? Is there a non-digital solution? | the “Refuse” step of the [“5Rs and 3Us (INR)”](#sources-5r-et-3u-inr) |
| What are the real needs? | the interviews from [criterion 1.2](../1-2_cibles-utilisatrices/#complement-mise-en-oeuvre) |
| Does the value justify the resources? Is more value being created than destroyed? | the consequence tree from step 4 |
| Is each feature necessary? What would happen without it? | the features-needs matrix from criterion 1.2, then [Impact Poker](#complement-outils) in each sprint |

**3. Name the SDG targets**, not just the goals: the 17 goals break down into 169 targets, which are easier to substantiate, such as target 12.5, “substantially reduce waste generation”.

**4. Build the consequence tree** with the [“Empreinte Projet (ADEME)”](#sources-empreinte-projet-ademe) tool, starting from the baseline scenario. The [Tarot Cards of Tech](#complement-outils) help identify rebound effects.

**5. Decide and document**: publish the answers, the SDG targets, the tree and the decision taken (go ahead, reduce the scope or drop the project) in the ecodesign declaration. Revisit the study at each ecodesign review ([criterion 1.4](../1-4_revue-ecoconception/)).

{{% /tab %}}

{{% tab tabName="Tools" id="Outils" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

Two free tools provide an initial estimate of the impacts:

- [monACVnumérique.fr](https://globalecoconcept.com/outil/): a simplified LCA of a service in 10 questions, for a first order of magnitude of the impacts;
- [NumEcoEval](https://spote.developpement-durable.gouv.fr/offre/numecoeval-outil-de-mesure-de-l-empreinte-environnementale-du-numerique) (MiNumEco): the footprint of an entire information system, better suited to an IS than to a single service.

Two workshop methods:

- [Impact Poker](https://www.suricats-consulting.com/impact-poker-agile-engage/) (Suricats Consulting, CC BY-SA) adapts planning poker: each team member rates the impact of a user story, then the team discusses it. Utility is thus questioned **as the work progresses**, feature by feature;
- [Tarot Cards of Tech](https://tarotcardsoftech.artefactgroup.com/) (Artefact) reveals, at the scoping stage, the unintended consequences of a product, so that rebound effects can be anticipated.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="9" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Project leader

To decide whether a service should be digitised, Designers Éthiques offers a **decision tree** ([Figma version](https://www.figma.com/design/f0Rw3DFIYBmXN1DaPDg0In/Arbre-de-d%C3%A9cision?node-id=2-6) or [PDF version, 364 KB](https://designersethiques.org/designersethiques.org/media/pages/thematiques/ecoconception/quand-faut-il-numeriser/88d898ec0e-1684838988/arbre-decisionnel_compressed.pdf), both in French). It recommends considering an ecodesigned service if all of these conditions are met, and not developing it otherwise:

- the service addresses one of the 17 sustainable development goals or one of the 9 planetary boundaries;
- it meets genuine user needs;
- no non-digital solution meets them better or just as well;
- no existing solution already meets the need;
- it creates more value than it destroys.

If the need is limited in time or only concerns a small audience, the tree also suggests planning for the service to be reused, for example as open source.

Read in full: [“When to go digital?”](https://designersethiques.org/en/topics/eco-design/when-to-go-digital) and [“Defining the essential and eliminating the superfluous”](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/2-define-the-must-haves-and-eliminate-the-non-essential). To anticipate rebound effects, their [“Systemic design”](https://designersethiques.org/en/topics/systemic-design) page suggests thinking of the service together with its environment, in order to spot its negative externalities.

{{% /tab %}}

{{% tab tabName="ADEME guide" id="Guide ADEME" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

ADEME offers a [guide of questions for developing digital services (in French, 2021, 23 pages, free download on registration)](https://librairie.ademe.fr/industrie-et-production-durable/4739-guide-de-questionnement-pour-le-developpement-de-services-numeriques-9791029717932.html), designed with Ouishare for project teams. At each stage, it helps teams question the purpose and utility of using digital technology, and objectively assess its social and environmental effects. It is particularly well suited to opening the debate early in a project, even before technical scoping.

{{% /tab %}}

{{% tab tabName="Empreinte Projet (ADEME)" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

To build the consequence tree required by the testing methods, ADEME provides:

- the [Empreinte Projet™ web tool (level 1, free, no registration)](https://base-empreinte.ademe.fr/empreinte-projet), which compares, step by step, a “with project” scenario with a “without project” baseline scenario;
- the [“Empreinte projet” methodological guide (PDF, 2021)](https://librairie.ademe.fr/industrie-et-production-durable/5040-empreinte-projet-evaluer-l-empreinte-environnementale-d-un-projet.html), which details the 5 levels of the method, up to full life cycle assessment.

Level 1, which is qualitative, is the only one required: it is enough to identify the **risks of rebound effects**, detailed in the [“Indirect and rebound effects”](#sources-effets-indirects-et-rebond) tab.

{{% /tab %}}

{{% tab tabName="Indirect and rebound effects" id="Effets indirects et rebond" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

The consequence tree should also bring out three indirect effects that Gauthier Roussilhe distinguishes from rebound effects ([article on the indirect environmental effects of digitalisation](https://gauthierroussilhe.com/en/articles/comprendre-et-estimer-les-effets-indirects-de-la-numerisation), 2022): **efficiency** (the service optimises an existing process), **substitution** (it replaces a heavier product or service) and **induction** (it leads to other consumption, as a printer does with paper and ink).

To identify rebound effects, the [“{{< lang fr >}}Au-delà des chiffres{{< /lang >}}” report by GreenIT.fr (PDF, in French, 2021)](https://www.greenit.fr/wp-content/uploads/2021/12/EU-Study-Final-Au-dela-des-chiffres-FR_compressed.pdf) distinguishes three levels:

- **direct**: the service, now cheaper in money or time, is used more; the growth in mobile traffic thus cancelled out the efficiency gains of 3G over 2G;
- **indirect**: the time or money saved goes into another, more polluting form of consumption;
- **systemic**: efficiency gains transform production and consumption across the whole economy, as the arrival of the Internet did.

The report recommends examining users' habits and the goals of each stakeholder. For Jacques Combaz, a research engineer at the CNRS, “in most cases, the rebound effect is not a surprise, it is intentional”.

The avoided-emissions figures published by GeSI (SMARTer 2030) or the GSMA (The Enablement Effect) should be treated with caution: according to Gauthier Roussilhe, their assumptions are rarely sourced. No scientific publication offers an overall estimate of the emissions avoided thanks to digital technology.

{{% /tab %}}

{{% tab tabName="AFNOR SPEC 2201" %}}

Occupation(s) concerned: Project leader

The [AFNOR SPEC 2201 guide on the ecodesign of digital services](https://www.boutique.afnor.org/fr-fr/norme/afnor-spec-2201/ecoconception-des-services-numeriques/fa203506/323315) (April 2022, free to consult) brings together 32 practical factsheets. The international standard ISO/IEC TS 20125-1 is derived from it (see the [“International standards”](#plus-loin-normes-internationales) tab).

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Project leader

The **Institut du Numérique Responsable (INR, Institute for Sustainable IT)**, author of the [GR491](https://gr491.isit-europe.org/en/), co-led the 2022 work from which the RGESN emerged, with DINUM, the Ministry for the Ecological Transition and ADEME ([presentation of the RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/)). Its [“Strategy” family](https://gr491.isit-europe.org/en/?famille=strategy) goes further than this criterion:

- **Pool rather than create**: was a redesign based on pooling considered before developing a new service? ([recommendation 6](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=6));
- **Rework rather than rebuild** an existing development, if the project is already well advanced ([recommendation 4](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=4));
- **Share the sustainable IT objectives** with all stakeholders ([recommendation 1](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=1)).

The GR491 also covers social and economic aspects, beyond the purely environmental dimension of the RGESN.

{{% /tab %}}

{{% tab tabName="5Rs and 3Us (INR)" id="5R et 3U (INR)" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

The INR proposes a decision hierarchy in [5 steps, known as the “5Rs”](https://en.wiki.isit-europe.org/nr/5R), to be followed in order before any investment in a new software solution or new equipment:

1. **Refuse**: establish whether the investment is really necessary, the very question asked by criterion 1.1;
2. **Reduce** investments, especially for occasional use;
3. **Repair** or upgrade what already exists rather than replacing it;
4. **Reuse**: borrowing, renting or refurbished equipment before buying anything new;
5. **Recycle** as a last resort, through a WEEE collection scheme.

Once utility has been confirmed, the next steps guide hardware choices: see criteria [1.10](../1-10_api-materiel/) and [2.1](../../specifications/2-1_profils-materiels/), and the [End of life](../../../outils/par-phase-projet/fin-de-vie/) page.

To question each feature, the INR also proposes the **3U rule** ([Useful, Usable, Used](https://en.wiki.isit-europe.org/nr/Useful_Usable_Used)):

- **Useful**: does the service meet a real need?
- **Usable**: is it easy to pick up, without specific training?
- **Used**: is its actual use tracked over time?

A feature that does not meet these three criteria is a candidate for simplification.

{{% /tab %}}

{{% tab tabName="beta.gouv.fr" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

The French government's [beta.gouv.fr](https://beta.gouv.fr/approche/) programme funds its “State startups” in cycles of no more than 6 months. At the end of each cycle, an [investment committee](https://doc.incubateur.net/communaute/gerer-son-produit/gestion-au-quotidien/budget/preparer-un-comite-dinvestissement) compares the **impact indicators** measured with the goals that were set.

If the service does not prove its utility, the committee can stop its funding: as early as the investigation phase, since, according to the [programme's 2025 review](https://www.beta.gouv.fr/content/docs/betagouv_bilan_2025.pdf), “one investigation in three stops”, or later, as was the case for [Talents numériques](https://beta.gouv.fr/startups/talents.numeriques.html). The utility of a service cannot be assumed: it has to be proven, and reassessed over time.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) ask the same question in [**“Evaluate if a digital product or service is necessary”**](https://www.w3.org/TR/web-sustainability-guidelines/#evaluate-if-a-digital-product-or-service-is-necessary). They call for the relevant SDGs to be identified and their targets published, as in step 3 of the [“Implementation”](#complement-mise-en-oeuvre) tab, and then for the need to be judged from three angles: “desirability, feasibility, and viability”. They add the removal of barriers to accessing the service: accessibility, technical constraints, geography, equity.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="3" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

Examples of **rebound effects** or of services that were not questioned:

- Airbnb offers competitively priced accommodation, but worsens the housing crisis in major cities (source: [Designers Éthiques](https://designersethiques.org/en/topics/eco-design/when-to-go-digital));
- several studies (Thomas 2019, Cast Software, Standish Group) estimate that between **50 and 80% of software features** are rarely or never used (source: [Inria MOOC on the environmental impacts of digital technology](https://learninglab.gitlabpages.inria.fr/mooc-impacts-num/mooc-impacts-num-ressources/Partie3/FichesConcept/FC3.4.2-bonnespratiques-MoocImpactNum.html), in French).

Services that **questioned their utility**:

- [Alt Impact](https://altimpact.fr/ecoconception-du-site/) (ADEME): criterion “Validated”, with utility set out from the specifications onwards, as a complement to ADEME's campaigns on sustainable digital technology;
- [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/): criterion “Validated”, with a comparison against the non-digital alternative, visiting in person, and features kept to the strict minimum;
- [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception): a detailed link to the SDGs and the removal of little-used features;
- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr): criterion “Validated”, linked to four SDGs (road safety, infrastructure, cities, air quality), with workshops on the service's externalities;
- the [SNE](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/) (social housing applications) created a search module so that it can eventually decommission a module that had been diverted from its intended use;
- the [Digital4Better website](https://digital4better.com/actualites/retour-d-experience-l-ecoconception-d-un-site-web-appliquee...a-nous-saison-1-episode-1/) (2020): fewer features mean a smaller carbon footprint, less work and shorter lead times.

Services with **high social utility**: [short food supply chains (2020)](https://www.greenit.fr/2020/01/14/une-appli-eco-concue-pour-favoriser-les-circuits-courts/), [Chalkboard Education (2019)](https://www.24joursdeweb.fr/2019/une-application-qui-sauve-des-vies-et-change-la-notre/), [M-Pedigree (2011)](https://www.greenit.fr/2011/03/02/m-pedigree-sauver-une-vie-par-sms/), [eCall (2011)](https://www.greenit.fr/2011/05/31/ecall-moins-de-tues-sur-les-routes-grace-a-un-sms/), all four articles in French.

Lists of ecodesigned sites: [Designers Éthiques](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/examples-of-eco-designed-websites), [RGESN case studies (MiNumEco)](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/), [Lowww](https://www.lowww.directory/) and [Lowwwcarbon](https://lowwwcarbon.com/) (with no guarantee as to the level of ecodesign).

{{% /tab %}}

{{% tab tabName="International standards" id="Normes internationales" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

The technical specification [ISO/IEC TS 20125-1](https://www.iso.org/standard/86105.html), “Information technology — Digital services ecodesign — Part 1: Ecopractices for life cycle stages” (February 2026), is the first international standard dedicated to the ecodesign of digital services. Its first stage, “Requirements gathering, definition and prioritisation”, sets the same founding requirement as RGESN criterion 1.1: question the relevance of the need before designing the solution.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

- [criterion 1.2](../1-2_cibles-utilisatrices/) (target users): utility is measured against the needs of identified targets;
- [criterion 1.5](../1-5_objectifs-environnementaux/) (environmental goals): the assessment provides the starting point for the goals to be set;
- [criterion 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (high-impact features): the same question, asked at the level of a feature;
- [criterion 2.7](../../specifications/2-7_maintenance-decommissionnement/) (maintenance and decommissioning): a service whose utility is no longer demonstrated should be decommissioned;
- [criterion 9.1](../../algorithmie/9-1_necessite-entrainement/) (need for training): the same question, for machine learning.

{{% /tab %}}
{{< /tabs >}}

