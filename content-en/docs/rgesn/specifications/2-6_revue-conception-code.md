---
weight: 600
title: "2.6 - Design and code review"
description: "RGESN criterion 2.6: why and how to build the reduction of environmental impacts, feature by feature, into a design review and then a code review."
icon: "rate_review"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Has the digital service planned for a design review and a code review whose goals include reducing each feature’s environmental impacts?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.6 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Software architect, Developer, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.6/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

To achieve as sustainable a solution possible while meeting this need, one must **harness the collective intelligence of the entire team**. To this end, it is not enough to simply validate the design through a code review, a best practice that is now quite widespread. Rather it is necessary, and this will be positive for both the team and the project, to think about design and architecture choices **ahead of any development**, one of whose goals will be **minimising environmental impacts**.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

By involving the entire team, and all the occupations, a **design review** is conducted **prior to development** to choose the solution that meets the need in question, while minimising environmental impacts. Then, if code has been produced to implement the solution, a **code review** is conducted **post development**.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

What is the development process in place?

The criterion is **validated** if:

- A **design review** taking into account the service’s environmental footprint was conducted: from the design stage, the project team should be able to define an **issues tree** for the digital service by depicting the digital service’s **direct and indirect impacts by feature**, so that the whole team might validate the features with full awareness of the potential environmental impacts (cf. ADEME's Project Footprint methodology).
- For code-based services, a **code review** aimed at minimising the service’s environmental cost was produced after the service was designed.

Where applicable, these reviews shall be **mentioned in the Ecodesign declaration of conformity**.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Software architect, Developer

**1. Hold the design review before each feature is developed**, for example during backlog refinement, with every discipline involved: product, design, development, operations. The testing methods require a consequence tree for each feature (the “issues tree” in the official translation), whose form is given by ADEME's Empreinte Projet method ([“Empreinte Projet (ADEME)”](#sources-empreinte-projet-ademe) tab). For a single feature, a few branches are enough: direct effects (data, computing, devices), indirect effects and risks of rebound effects.

**2. Put each feature through the same questions**, each of which refers to a criterion:

| Question | Criteria |
|---|---|
| Which observed need does it serve? | [1.2](../../strategie/1-2_cibles-utilisatrices/#complement-mise-en-oeuvre) |
| What data does it collect, and how long does it keep it? | [1.6](../../strategie/1-6_collecte-donnees/), [7.2](../../backend/7-2_durees-conservation/) |
| How much does the screen weigh, in how many requests? | [6.1](../../frontend/6-1_poids-requetes-ecran/) |
| Which media, in which format? | [4.6](../../ux-ui/4-6_contenu-porteur-information/), [4.7](../../ux-ui/4-7_choix-sobre-format/) |
| Which library or third-party service does it add? | [2.9](../2-9_composants-interface/), [2.10](../2-10_services-tiers/) |
| What server processing, how often? | [7.3](../../backend/7-3_traitement-arriere-plan/) |

**3. Keep a record of the decision**, for example in an architecture decision record, the format suggested under [criterion 1.3](../../strategie/1-3_referent-ecoconception/#complement-mise-en-oeuvre).

**4. Support the code review with a merge request template.** On GitHub, a `.github/pull_request_template.md` file pre-fills every pull request:

```markdown
## Ecodesign
- [ ] New dependency: weight measured, native alternative considered (criteria 2.9, 4.5)
- [ ] Images in the right format and at the right dimensions (5.1, 6.4)
- [ ] No request inside a loop, no avoidable polling
- [ ] Responses cached whenever possible (6.2, 7.1)
- [ ] Retention period defined for data and logs (7.2)
```

Automated checks, such as the budget from criterion 6.1 and linters, run before the review, which focuses on what tools cannot see (see [“Tools”](#complement-outils)).

**5. Refer to the reviews in the ecodesign declaration**, as the testing methods require: where the consequence trees and decisions are kept, and which checklist is used for the code review.

{{% /tab %}}

{{% tab tabName="Tools" id="Outils" %}}

Occupation(s) concerned: Software architect, Developer

This two-stage review uses different tools at each stage:
- **Design review**: [EcoSimulateur](https://www.figma.com/community/plugin/1430170108116488365/ecosimulateur) (a Figma plugin) gives immediate feedback on the impact of a mock-up while choices can still be changed. To look for another solution before settling on a choice that would be costly to undo, the [40 TRIZ inventive principles](https://innover-malin.com/triz-pour-les-nuls-partie-2-40-principes-d-innovation/) (in French: segment, simplify, do the opposite…) can serve as a workshop grid. See the [Tools > UX Designer](../../../outils/par-metier/ux-designer/) page.
- **Code review**: [GreenIT-Analysis](https://github.com/cnumr/GreenIT-Analysis), [EcoSonar](https://github.com/green-code-initiative/EcoSonar) and per-process measurement tools (Scaphandre, GreenFrame) give an objective view of the environmental cost of the code produced — see the full details on the [Tools > Frontend developer](../../../outils/par-metier/dev-front/) and [Tools > Backend developer](../../../outils/par-metier/dev-back/) pages.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Empreinte Projet (ADEME)" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

The testing methods refer to this method for building the **consequence tree** of each feature. ADEME's Empreinte Projet web tool and its methodological guide are presented in the [“Empreinte Projet (ADEME)”](../../strategie/1-1_evaluation-utilite/#sources-empreinte-projet-ademe) tab of criterion 1.1. Only the scope changes: 1.1 questions the utility of the service as a whole, ahead of the project; 2.6 applies the same tree to **each feature**, during the design review.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Software architect, Developer

Criterion 2.6 echoes [recommendation 1 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=1) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Validate the scope and functional coverage of the project”, which takes the question beyond the consequence tree alone: is each function considered in light of its real importance? Do secondary functions have a lower impact than the main ones? When an existing service is adapted, is life cycle assessment data reused rather than recalculated each time? Is it the feature that guides technical choices, rather than the appeal of a fashionable technology?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) place this review as early as ideation, in [**“Integrate sustainability into every stage of the ideation process”**](https://www.w3.org/TR/web-sustainability-guidelines/#integrate-sustainability-into-every-stage-of-the-ideation-process). The “Wireframes and prototypes” success criterion asks teams to test ideas early, with quick mock-ups and prototypes, to “avoid unnecessary development work and resource use”. “Environmental ideation” asks them to take planetary boundaries into account from this stage, for example with “climate-specific user stories”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**, with a one-sentence justification: “No design review identified to date.” The declaration says nothing about code review. To count towards this criterion, a code review must, like the design review, address the environmental footprint of the service.

The [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks this criterion “Validation in progress”: “a design review was indeed carried out, in the form of a review of the site's visual mock-ups”. The declaration does not mention a code review. Nor does it say whether the review took the environmental footprint into account, with the consequence tree required by the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion **“Not validated”**: “by default, we ecodesign every feature, but we do not have a dedicated external human review for each addition.” Yet the criterion does not require an external review, but a design review carried out with the whole team, then a code review. Ecodesign habits applied along the way are not enough; a formal review, even an internal one, would validate the criterion.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect, Developer

- [criterion 1.4](../../strategie/1-4_revue-ecoconception/) (ecodesign review): the overall review, at regular intervals;
- [criterion 3.1](../../architecture/3-1_architecture-composants/) (ecodesigned components): the choice of building blocks is discussed in the design review;
- [criterion 2.9](../2-9_composants-interface/) (interface components): their impact is examined before they are integrated;
- [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) (weight and requests per screen): a threshold that can be checked automatically with every change.

{{% /tab %}}
{{< /tabs >}}
