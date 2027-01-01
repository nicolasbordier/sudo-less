---
weight: 1500
title: "4.15 - Control of usage and lean mode"
description: "RGESN criterion 4.15: inform users about the environmental footprint of their usage and offer them a lean display and browsing mode, documented and measured."
icon: "tune"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service provide users with a means to monitor their usage to be able to track and reduce their associated environmental impacts?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.15 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service has no HMI |
| **Occupations concerned** | UX/UI designer, Developer, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.15/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The goal is to limit the environmental impact by giving users the autonomy to limit their own environmental footprint.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

The digital service should inform users about the time spent using the service and the environmental impact associated with that use. This information, like any environmental claim, must use recognised norms and standards to quantify and calculate impacts (e.g., the "Product Category Rule", developed for digital services by ADEME). Users should also have the ability, by default or upon request, to choose "sustainable" display and browsing modes that reduce the resources used and the energy consumed.

With regard to video services and content, it is advisable to refer to [Recommendation Article 26 of the Act of 15 November 2021 on reducing the ICT’s environmental footprint (REEN Act)](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen), published by Arcom, in conjunction with Arcep and ADEME, regarding the information that television services, on-demand audiovisual media services and video-sharing platform services provide to users on the energy consumed and greenhouse gas equivalent emissions generated from the data traffic tied to the use of these services.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the digital service meets the following cumulative conditions:

- the service displays information for users on its UI regarding the environmental footprint created by using the service;
- the digital service offers a sustainable display and browsing mode, by default or whose activation is left to the user's discretion, to reduce the environmental footprint associated with their use of the digital service. The user will be able to access information detailing the parameters of this "energy sobriety" mode and the associated environmental gains.

Document the actions implemented in the Ecodesign declaration of conformity, in particular the environmental information provided to users and the configuration of the "energy sobriety" mode, including the associated environmental gains.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

The [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) set three cumulative conditions: information on the footprint of usage, a lean mode, and their documentation.

**1. Choose what the lean mode changes**, then measure the weight transferred by each main page in both modes (**Network** tab, cache disabled). For example, for a fictional service:

| Element | Standard mode | Lean mode |
|---|---|---|
| Videos | 720p | 360p |
| Illustrative images | displayed | displayed on click |
| Animations | active | disabled |
| Home page | 1.8 MB | 0.4 MB |

**2. Offer a “Lean mode” button**, accessible in one click as [Arcom](#sources-arcom-et-rcp-de-lademe) recommends. Its default value follows the browser's preferences when they exist:

```html
<button type="button" id="lean-mode" aria-pressed="false">Lean mode</button>
<a href="/lean-mode">What lean mode changes</a>

<video controls preload="none" poster="conference.jpg"
       data-src-lean="conference-360p.mp4"
       data-src-standard="conference-720p.mp4"></video>
```

```js
const button = document.querySelector('#lean-mode');
const browserPreference = navigator.connection?.saveData === true;

function apply(active) {
  document.documentElement.classList.toggle('lean', active);
  button.setAttribute('aria-pressed', String(active));
  for (const video of document.querySelectorAll('video[data-src-lean]')) {
    video.src = active ? video.dataset.srcLean : video.dataset.srcStandard;
  }
}

const choice = localStorage.getItem('lean-mode');
apply(choice === null ? browserPreference : choice === 'yes');

button.addEventListener('click', () => {
  const active = !document.documentElement.classList.contains('lean');
  localStorage.setItem('lean-mode', active ? 'yes' : 'no');
  apply(active);
});
```

```css
.lean *, .lean *::before, .lean *::after {
  animation: none !important;
  transition: none !important;
}
```

- **`aria-pressed`** announces the state of the switch to screen readers.
- **`localStorage`** keeps the choice in the browser, without an account, a cookie or a request.
- **`navigator.connection?.saveData`** enables lean mode by default if the browser sends a data-saving preference (see the [W3C](#sources-w3c-web-sustainability-guidelines) tab).
- **Videos**: with `preload="none"`, nothing is downloaded before playback, and lean mode chooses the 360p source.

Hiding an `<img>` tag with a CSS class does not prevent it from being downloaded (see [criterion 6.5](../../frontend/6-5_chargement-ressources/)). To display images on click, the lean version must be produced on the server side, or the images inserted by JavaScript on demand, as at the Low-tech Lab (see the [case studies](#plus-loin-retours-dexperience)).

**3. Provide information on the footprint of usage**, on the “What lean mode changes” page reached from the link next to the button: the weight of the main pages in both modes and, if it is converted into energy or CO2, the recognised method used (see the [“Arcom and ADEME's PCR”](#sources-arcom-et-rcp-de-lademe) tab).

**4. Document in the declaration** the information provided, the lean mode settings and the gains measured, as the testing methods require. For example: “Lean mode can be enabled in one click on each page, and is enabled by default if the browser requests data saving: videos in 360p, images and animations on click. Home page: 1.8 MB in standard mode, 0.4 MB in lean mode (measured on 13 December 2026).”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: UX/UI designer, Developer

Criterion 4.15 corresponds to [recommendation 6 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=6) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Enabling users to reduce their impacts”. Its [main criterion](https://gr491.isit-europe.org/en/crit.php?id=6-uxui-users-equipement-is-increasingly-more-efficient-and-c6f928) provides two details:
- “From the very first use, is a ‘degraded’, offline or less energy-intensive interface mode of the service pushed to the user through an installation and/or onboarding phase?” Lean mode can therefore be offered from the first visit, not hidden in the settings;
- “Does the user have simple and identified access to manage the quality of media?”

It adds a social argument: services that exploit recent devices widen “the digital divide”. A lean mode also benefits those who cannot afford them.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Developer

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French) by Designers Éthiques gives three examples of lean mode: “lower video resolution, displaying images on click, refreshing the inbox less often…”. The last one shows that a lean mode can also reduce exchanges with the server, without changing anything visible.

Section [**7.10 Default options**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-10-default-options) of their guide explains why the default value matters: these options are “the most widely used and therefore those with the highest impact”. On Unsplash, the quick download only offers the original size, whereas the “Small” size is “about 20 times lighter”, for nearly 100 million downloads per month. A lean mode enabled by default therefore has much more effect than a mode that users have to enable themselves; the RGESN accepts both.

{{% /tab %}}

{{% tab tabName="Arcom and ADEME's PCR" id="Arcom et RCP de l'ADEME" %}}

Occupation(s) concerned: CSR/digital sustainability manager, UX/UI designer

**The Arcom recommendation.** The RGESN refers to the [recommendation by Arcom, the French audiovisual regulator, of 26 July 2023](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (in French, REEN Act). Intended for video services, it describes a system that can be transposed:
- a **dedicated section** on environmental impact, “easily accessible”, announced when entering the service;
- an **“energy sobriety”** feature accessible “in one or two ‘clicks’”, which applies “automatically all the settings that are most respectful of the environment”;
- “the default offering […] of an energy-efficient image quality”.

It thus gives benchmarks that the RGESN does not quantify: **one or two clicks**, and **all** the lean settings at once.

**ADEME's PCR.** To display environmental information, the RGESN asks for a recognised method, such as the [Product Category Rules (PCR) for a digital service](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) (in French) by ADEME, the French agency for ecological transition (version 2, June 2026). The “Equivalences” tab of [criterion 4.12](../4-12_impacts-fonctionnalites/#complement-equivalences-sources-et-methodologie) shows why information without a recognised method can be misleading.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer

The guideline [**“Use media queries that support sustainability goals”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-media-queries-that-support-sustainability-goals) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) suggests respecting the preferences **already** expressed in the system or browser. Support for them is very uneven:
- **`prefers-reduced-motion`** is supported everywhere. An accessibility preference, it also removes animations that are computationally expensive;
- **`prefers-reduced-data`** is not supported by any browser, according to [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-data), and the **`Save-Data`** header is still [experimental](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data).

The service must therefore offer its own setting, whose default value can be set by these preferences.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks this criterion **“Not validated”** and gives its reasons: “For this service, it would not make sense to add confusion and features to estimate an impact that would be lower in any case. […] The interface is designed to be lean by default.” For a service that is already light, a lean mode adds code for a small gain. What is mainly missing is the environmental information in the interface and the documentation of the gains from this default leanness.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) also marks it **“Not validated”**: “The digital service does not offer any monitoring or means of control to reduce its environmental impacts.” [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validation in progress”**: “This feature is not yet offered.”

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark it **“Validated”** (assessment of 28 May 2024): an EcoIndex badge in the footer, an ecodesign page, and a browser extension that displays this badge on any site. The badge scores the page viewed and estimates its footprint: it may meet the first condition. But the testing methods set three, which are cumulative, and the site does not offer a lean mode.

**Two examples of lean mode**, analysed on 20 October 2026, illustrate the criterion's two options, without being declarations of conformity with the RGESN:
- [Niji](https://www.niji.fr/en/) offers an **“Éco+ mode”** that users enable with a switch at the bottom of each page, in one click as Arcom recommends. Photos are replaced with SVG illustrations and are not downloaded. The choice is remembered, and the switch is announced to screen readers (`role="switch"`). The mode is disabled by default: “We do not want to impose anything, but simply raise the question of usefulness” ([a page in French on the site's ecodesign](https://www.niji.fr/en/we/our-site-is-eco-designed));
- the [Low-tech Lab](https://lowtechlab.org/en/news-blog) **hides images by default** on its news page, with an explanatory message and a “Show images” switch. The `<img>` tags only contain a transparent image, the real address being in `data-src`: images are only downloaded on demand. However, the setting is not remembered.

Neither publishes any quantified gain specific to its lean mode, although the testing methods ask for it. Measuring the weight of the pages in both modes would be enough.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: CSR/digital sustainability manager, UX/UI designer

- [criterion 4.12](../4-12_impacts-fonctionnalites/) (high-impact features): 4.12 informs users **when** they use a costly feature, 4.15 provides **global** information and a **lasting** setting for the whole service;
- [criterion 1.5](../../strategie/1-5_objectifs-environnementaux/) (environmental goals): information on the footprint requires the footprint of the service to have been assessed;
- [criterion 4.1](../4-1_lecture-automatique/) (autoplay), [criterion 4.7](../4-7_choix-sobre-format/) (leanest format) and [criterion 4.8](../4-8_polices-caracteres/) (fonts): a lean mode can disable autoplay, favour light formats or do without downloaded fonts. A service that already applies these criteria **by default** has less to gain from it: this is DiaLog's argument.

{{% /tab %}}
{{< /tabs >}}
