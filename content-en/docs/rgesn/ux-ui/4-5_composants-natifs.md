---
weight: 500
title: "4.5 - Native functional components"
description: "RGESN criterion 4.5: why and how to favour the native functional components of the operating system, browser or language, rather than components developed on top of them."
icon: "layers_clear"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use mainly functional components that are native to the operating system, browser or language used?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.5 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.5/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Functional components are, for instance, interface components (menu, button, form, etc.). Typically, a system’s native components require few resources to function, unlike components developed on top of it. As a result, it may be preferable to encourage the use of components native to a system rather than the use of components developed or overlayed on top of them.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Prioritise the use of the native functional components of the operating system, browser, or language used to meet the need.

Moreover, it is best to load resources and components only when they are actually being used.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the service favours the use of native functional components where possible. Furthermore, in the event of the use of non-native components, assess the need to have chosen to use such components (technical constraints, for instance). If applicable, document the reasons for using them in the Ecodesign declaration of conformity. Their use should be regularly monitored by verifying the content of the resources loaded and their actual use.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Software architect

**1. Take stock of non-native components**: the project's interface dependencies (`package.json`), then, page by page, the code actually executed. Chrome's **Coverage** panel (⋮ menu > More tools > Coverage) shows, for each JavaScript and CSS file, the share that is loaded but unused. This is the monitoring of “actual use” required by the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle).

**2. Replace whatever has a native equivalent.** The Baseline column shows whether the element works in all common browsers (“widely available”) or only in the most recent ones (“newly available”):

| Need | Common non-native component | Native equivalent | Baseline |
|---|---|---|---|
| Modal window | modal library | [`<dialog>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog) | widely available |
| Accordion | JS accordion component | [`<details>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details) / `<summary>` | widely available |
| Drop-down menu, tooltip | popup library | [`popover`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover) attribute | newly available (January 2025) |
| Progress bar | animated JS component | [`<progress>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/progress) | widely available |
| Date picker | JS datepicker | `<input type="date">` | widely available |
| Form validation | validation library | `required`, `pattern`, `min`, `max` | widely available |
| Input suggestions | autocomplete library | [`<datalist>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist) | limited: not in Firefox on Android |

For `<datalist>`, check that the suggestions are only an aid: a user of Firefox on Android must be able to type without them.

**3. Prefer Web Components to a framework** when a reusable component is needed and no native element is suitable. [Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components) (custom elements, Shadow DOM, `<template>`) are widely available, as is declarative Shadow DOM since August 2026, which allows a first render without JavaScript.

**4. Load the remaining components on demand**, as the RGESN's [“Implementation”](#rgesn-mise-en-oeuvre) section requires. For example, a rich text editor is only loaded on the first click:

```js
button.addEventListener('click', async () => {
  const { openEditor } = await import('./rich-editor.js');
  openEditor();
}, { once: true });
```

**5. Document in the declaration** each non-native component and the reason for it, as the testing methods require. For example, for a fictional service: “Rich text editor: no native equivalent for formatting; loaded when the editor opens. Address suggestions: as `<datalist>` is not supported by Firefox on Android, a 3 KB script replaces them. Coverage panel checked at each major version.”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Software architect

Criterion 4.5 ties in with [recommendation 3 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Use environments and tools that limit impacts”, also mentioned under [criterion 2.9](../../specifications/2-9_composants-interface/). Its question sums up the criterion: “Could the expected feature not be implemented with the native capabilities of the browser?”

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Occupation(s) concerned: Developer

The subject is treated in a more nuanced way than in the RGESN in the [ecodesign guide written by Gauthier Roussilhe and their team](https://gauthierroussilhe.com/book/ademe/JS.html) (in French) for [ADEME](https://www.ademe.fr/), the French agency for ecological transition, as part of the support given to the State start-up “Territoires en Transitions” (2020-2022). On the choice of a JavaScript library, the guide puts the clear-cut opposition between native and framework into perspective: “Manipulating the DOM is an expensive operation, whether in Vanilla JavaScript (without a framework) or with a framework” — vanilla JS generally remains more efficient, but the choice of a framework should not come down to this criterion of raw performance alone.

Its practical recommendation matches the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle): when a library is used, only import the modules needed, if it allows this.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Software architect

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover this criterion through two complementary guidelines:
- [**“Use the most efficient solution for your service”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-most-efficient-solution-for-your-service): “Favor native components and file systems over WYSIWYG editors, visual page builders, or heavy frameworks. Be mindful of the performance, maintenance, security, and environmental impact of third-party solutions.” The same guideline recommends delivering static rather than dynamic content when possible.
- [**“Use dependencies sparingly and maintain them”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-dependencies-sparingly-and-maintain-them): “Limit the use of external libraries and frameworks to what is necessary, as this reduces the amount of code that must be downloaded and parsed by the browser. […] Prioritize plain code where possible.”

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Validated”**: “No use of non-native components was detected for this web digital service.” The justification does not say how the detection was carried out, or how often it will be repeated, although the testing methods require regular monitoring.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks it **“Validated”**: the interface relies on the French State's design system (DSFR), and “the use of non-native components is justified when the DSFR does not provide the necessary component”. The principle is set, but the list of these components and the reasons for them, which the testing methods require to be documented, does not appear in the declaration.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate it by invoking “web standards” (assessment of 28 May 2024). The site is built with Next.js, a React framework: an inventory of its non-native components is missing. The justification adds the absence of “custom fonts”, which the site contradicts (see [criterion 4.8](../4-8_polices-caracteres/#plus-loin-retours-dexperience)).

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) validates it, as its components are “mostly those of the WordPress core”. Yet its home page loads the Swiper (carousels) and GSAP (animations) libraries (recorded on 13 December 2026), two non-native components for which the declaration does not give the reasons.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer

- [criterion 2.9](../../specifications/2-9_composants-interface/) (off-the-shelf interface components): 2.9 compares non-native components with one another, 4.5 first asks whether a native component is enough. A design system may be the leanest in its category and yet replace elements that native HTML covers;
- [criterion 6.5](../../frontend/6-5_chargement-ressources/) (loading only useful resources): load a non-native component only when it is used;
- [criterion 4.9](../4-9_requetes-saisie-utilisateur/) (requests during input): `<datalist>` offers suggestions without any server request.

{{% /tab %}}
{{< /tabs >}}
