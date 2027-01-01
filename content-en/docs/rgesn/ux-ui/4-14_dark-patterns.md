---
weight: 1400
title: "4.14 - No manipulative techniques (dark patterns)"
description: "RGESN criterion 4.14: why dark patterns have an environmental cost, how to identify them (labyrinthine paths, pre-ticked boxes, false urgency) and correct them, in connection with article 25 of the DSA."
icon: "psychology_alt"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service avoid the use of dark patterns in its user interface?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.14 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service has no HMI |
| **Occupations concerned** | UX/UI designer, Developer, Marketing manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.14/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Prevent the use of dark patterns or manipulative processes in the user interface to ensure that users have control over their digital uses. Dark patterns are design elements that are intentionally designed to deceive or manipulate users to influence user behaviour. Since the entry into force of the Digital Services Act (DSA, [Regulation 2022/2065](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022R2065)) in 2022, online platform providers’ design or operation of online interfaces that are misleading or intended to manipulate the recipient of their service has been prohibited. In line with these legal obligations, the goal of this criterion is to avoid the use of dark patterns in the user interface that are likely to lead to additional online usage, responsible for incremental environmental costs.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Prevent the implementation of dark patterns in the design of the user interface. If the service is already in use, review its digital service UI to identify and eliminate the use of dark patterns. Here are some examples of dark pattern practices to avoid:

- setting up "labyrinthine" browsing pathways that complicate users’ ability to take certain actions (unsubscribing, unregistering) or makes it difficult to access information on legal notices, or the service’s environmental footprint for instance;
- disguised advertising or exit pop-up ads without user selection or choice;
- setting a pre-selected option for the user, often in the form of a pre-checked box, in an effort to entice them to accept something they may not have chosen deliberately;
- show a countdown timer for a special offer, but every time the countdown reaches zero, it starts again, creating a false sense of urgency.

The [Designers Ethiques Association's guide](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/1-introduction) can also help identify and correct any misleading elements of the user interface.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Do not include dark patterns in the service’s design and perform a regular assessment of the user interface to detect the presence of manipulative processes. This assessment should take into account the work of the European Commission (including the Guidelines issued pursuant to Article 25 of Regulation 2022/2065). The criterion is validated if the UI does not contain dark patterns.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. An audit grid** for the “regular assessment” required by the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle), based on the RGESN's four examples:

| Practice mentioned by the RGESN | How to identify it | Correction |
|---|---|---|
| “Labyrinthine” paths (unsubscribing, legal notices, environmental footprint) | Count the screens and clicks needed to unregister, and compare them with those for registration | A direct link in the personal account area and in each email; no more steps than for registration |
| Disguised advertising, exit pop-ups | Go through the service and pretend to leave the page; check that all sponsored content is labelled | Remove exit pop-ups; clearly label advertising |
| Pre-ticked box | Look for boxes ticked by default in the code of the forms (see below) | Nothing pre-ticked for consent or a paid option |
| False urgency (countdown that starts again) | Reload the page or open it in private browsing: does the countdown restart from zero? | A real deadline, calculated on the server side, or no countdown |

**2. Find pre-ticked boxes in the code**, for example in the HTML templates:

```bash
grep -rn 'type="checkbox"' templates/ | grep 'checked'
```

Each result must be examined. A pre-ticked box that reflects a preference already saved by the user is legitimate. A pre-ticked box for consent that the user has never given is not:

```html
<!-- To be avoided: preselected consent -->
<label>
  <input type="checkbox" name="partner-offers" checked>
  Receive offers from our partners
</label>

<!-- To be preferred: users make the choice themselves, knowing the frequency -->
<label>
  <input type="checkbox" name="partner-offers">
  Receive offers from our partners (one email per month at most)
</label>
```

**3. Present choices on an equal footing**, to comply with the first example in [article 25 of the DSA](#sources-cadre-reglementaire-dsa) (“giving more prominence to certain choices”):

```html
<p>Would you like to receive our monthly newsletter?</p>
<button type="button" class="button-secondary">No thanks</button>
<button type="button" class="button-secondary">Yes, subscribe</button>
```

Both buttons have the same style and neutral labels. Avoid a prominent “Yes” button next to a small grey link, and guilt-inducing labels such as “No, I prefer to miss out on good deals”.

**4. Document in the declaration** the grid used, the date of the assessment and its frequency. For example: “Assessment of 13 December 2026 with a grid of the four practices mentioned by the RGESN and the Designers Éthiques captology matrix: no pre-ticked box, unregistering in 2 clicks, as for registration. Next assessment at each redesign, and at least once a year.”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: UX/UI designer, Developer

Criterion 4.14 has a direct match in [recommendation 10 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=10) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Value: design an ethical Digital Service, in line with your values”. Its criterion [“Does the service avoid Dark Patterns?”](https://gr491.isit-europe.org/en/crit.php?id=10-uxui-some-services-are-designed-to-create-some-3d95d3) is classed as **essential**, with **High** priority. Its tests name specific practices, several of which are missing from the RGESN's examples:
- “Can Forced Continuity (perpetuation of subscriptions) be banned from the services offered?”
- “Is the ‘Friend spam’ principle excluded?”
- “Is the continuous autoplay of videos disabled by default (Binge watching)?”

The details of the criterion make the link with ecodesign: “Some services are designed to create a certain form of dependence on them. Users must not be subjected and exposed to certain mechanisms of digital overconsumption.”

In the same recommendation, the criterion [“How well is the user's attention controlled by the service?”](https://gr491.isit-europe.org/en/crit.php?id=10-uxui-the--users-attention-is-an-asset-08e7f2) suggests a preventive method: “During ideation sessions, was the worst-case scenario for users considered?”. The idea is to ask, from the design stage, how a feature could be turned against the user.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Marketing manager

The RGESN itself refers to the Designers Éthiques guide [**“Designing without dark patterns”**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/1-introduction), published under a CC-BY licence. It defines dark patterns as “elements designed to push the user to do things that they would not necessarily have done initially”.

Its introduction devotes a section to the **ecological issue**: “Reducing digital impact will inevitably involve a form of digital sobriety, where the use of advertising and data collection will necessarily be questioned.” It illustrates this with a train booking journey limited to the essentials, in which users see no “advertising for hotels, cars, or additional options for unrequested insurance”.

Several sections overlap directly with the RGESN's examples:
- [**6.9 Forms**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/6-concevoir/6-9-formulaires): “It's essential to avoid pre-selecting options”. The guide qualifies this with a special case, the tax return. Options are preselected in it to “complete information known in advance”, and users can change them all. Pre-filling what is already known is therefore not manipulative. Pre-ticking consent is.
- [**6.10 Subscription**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/6-concevoir/6-10-abonnement): “do not push users to subscribe; make it easy to leave the subscription; give advance notice of future debits”. This is the answer to the “labyrinthine” unsubscribing path mentioned by the RGESN.

For the regular assessment required by the testing methods, the guide suggests, in its part [**7. Assess and improve**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/7-evaluer-et-ameliorer), using the Designers Éthiques [**captology matrix**](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (in French; see also the [Tools > UX Designer](../../../outils/par-metier/ux-designer/) page). This grid of questions gives “the overall score of the service and the areas for improvement”.

{{% /tab %}}

{{% tab tabName="Regulatory framework: DSA" id="Cadre réglementaire : DSA" %}}

Occupation(s) concerned: Marketing manager, UX/UI designer

The RGESN is based on [article 25 of the Digital Services Act](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022R2065) (Regulation 2022/2065), “Online interface design and organisation”, whose first paragraph states: “Providers of online platforms shall not design, organise or operate their online interfaces in a way that deceives or manipulates the recipients of their service or in a way that otherwise materially distorts or impairs the ability of the recipients of their service to make free and informed decisions.”

Its third paragraph provides that the Commission “may issue guidelines” on three practices in particular:
- “giving more prominence to certain choices when asking the recipient of the service for a decision”;
- “repeatedly requesting that the recipient of the service make a choice where that choice has already been made, especially by presenting pop-ups that interfere with the user experience”;
- “making the procedure for terminating a service more difficult than subscribing to it”.

Two limitations of article 25 explain the value of the RGESN criterion:
- **Its scope**: it only targets “providers of online platforms”. An institutional website, an online public service or a business application is not subject to it. The RGESN extends the same requirement to any digital service.
- **Its exclusions**: its second paragraph excludes practices already covered by the Unfair Commercial Practices Directive (2005/29/EC) and by the GDPR. These texts still apply, but through another route.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: UX/UI designer, Marketing manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) have a dedicated guideline, [**“Avoid being manipulative or deceptive”**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-being-manipulative-or-deceptive). Its first success criterion, “Deceptive design patterns”, asks to: “Avoid deceptive design patterns that pressure or mislead users. This includes practices such as bait and switch, hidden fees, or fake scarcity.”

The guideline extends the subject to three areas that the RGESN does not include in this criterion:
- **Advertisements**: “Clearly label advertisements and sponsored content. Deliver advertising in a lightweight and minimally disruptive way”. This ties in with the RGESN's example of “disguised advertising”, with an additional requirement for lightness.
- **Analytics and tracking**: “Remove unnecessary analytics and tracking, and respect user consent over tracking analytics.”
- **Search Engine Optimization**: do not create low-quality or duplicate content “only to influence search rankings”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Validated”**: “No dark pattern-type manipulative technique detected.” The justification gives the result, but neither the method nor the grid used. Yet the testing methods require a “regular” assessment that takes into account the work of the European Commission. Specifying the audit grid (the one in the [“Implementation”](#complement-mise-en-oeuvre) tab, or the Designers Éthiques captology matrix) would make the assessment reproducible at the next review.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-03-06%20-%20D%C3%A9claration%20%C3%A9coconception%20DiaLog%20-%20D%C3%A9tail.pdf) (beta.gouv.fr) also marks this criterion **“Validated”** in the detailed table of its audit (assessment of 17 February 2025), without commenting on it in its public declaration. [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) validates it as briefly as FACE: “No manipulative techniques on the site.”

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate it (assessment of 28 May 2024), while themselves pointing out something to watch: “At certain times of the year, we may be more insistent in conveying information that is important to the association, such as donation campaigns.” An appeal for donations is not a dark pattern in itself. It becomes one if it reappears after being refused, one of the three practices named in [article 25 of the DSA](#sources-cadre-reglementaire-dsa): “repeatedly requesting that the recipient of the service make a choice where that choice has already been made”.

On a larger scale, on 30 January 2023 the European Commission and national consumer protection authorities published the results of a [screening of 399 online shops](https://ec.europa.eu/commission/presscorner/detail/en/ip_23_418): **148** contained at least one “dark pattern”. The screening targeted three practices: **42** sites used fake countdown timers, **54** directed consumers towards certain choices through visual design or wording, and **70** hid important information or made it less visible. Fake countdown timers are precisely the RGESN's fourth example: the practice is widespread enough to justify an explicit check, even in a service that has nothing to do with an online shop.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: UX/UI designer, Developer

Criterion 4.14 is the most general of the RGESN criteria on attention-grabbing. Several other criteria deal with particular forms of it:
- [criterion 4.1](../4-1_lecture-automatique/) (autoplay), which the GR491 explicitly classes among dark patterns (“Binge watching”);
- [criterion 4.2](../4-2_defilement-infini/) (infinite scroll);
- [criterion 4.3](../4-3_parcours-navigation/) (clickstream). There, an optimised path is the goal, whereas the “labyrinthine” path in 4.14 is its deliberate misuse;
- [criterion 4.4](../4-4_activation-service-tiers/) (enabling third-party services), whose principle of prior consent is the exact opposite of the pre-ticked box;
- [criterion 4.13](../4-13_notifications/) (notifications): a notification designed to make users come back, through false urgency for example, comes under both criteria at once.

A service that complies with these particular criteria may still contain dark patterns, such as a pre-ticked box or a fake countdown. This is what justifies a general criterion.

{{% /tab %}}
{{< /tabs >}}
