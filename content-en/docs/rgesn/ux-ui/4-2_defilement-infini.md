---
weight: 200
title: "4.2 - No infinite scroll"
description: "RGESN criterion 4.2: why and how to avoid infinite scroll and walls of content, in favour of pagination or on-demand loading."
icon: "format_list_numbered"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Does the digital service only display content without infinite scroll?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.2 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not have any human-machine interaction (HMI) |
| **Occupations concerned** | Developer, Designer, UX/UI designer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

"Content walls" are part of some digital platforms’ attention-grabbing strategies that contribute to increasing digital services’ environmental footprint. The goal is therefore to reduce the design of digital services based on the creation of an infinite "wall of content", of an infinite scroll or sequence of content, which increases the time spent on the page and therefore the size of the page and the resources required.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Avoid "content walls" offering infinite scrolls, never-ending sequences of content, to reduce the size of the page used and optimise the user experience.

Set up easy-to-use browsing that is proportionate to the context of use, whose content is loaded at the user's request with, for instance, a "See more" button that allows users to continue browsing, or using pagination.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the digital service’s design is based on on-demand loading of content proportionate to the context of use (in particular the implementation of a "See more" button to continue browsing or pagination), or can be displayed in its entirety on a screen.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. Find the lists loaded on scroll.** Open the **Network** tab of the developer tools and scroll through each list in the service (articles, products, results, news feed) without clicking anything: any request that appears indicates infinite scroll. In the code, the keywords `IntersectionObserver` or `scroll` combined with a `fetch` call lead to the same result. For example, for a fictional service:

| List | Current mechanism | Choice |
|---|---|---|
| Blog articles | infinite scroll | pagination, 10 per page |
| News feed | infinite scroll | “See more” button |
| Search results | 10 results, then pages | no change |
| Category menu | 8 entries, fits on one screen | no change |

**2. Choose between pagination and “See more”.** **Pagination**, with one URL per page (`?page=2`), suits lists that are consulted in pieces: each page is a real link, accessible from the keyboard, that can be found in the history. The **“See more” button** is suitable when continuity of reading matters, as in a news feed. In both cases, it is a link or a button that triggers loading, not the scroll position.

**3. Build “See more” on top of pagination.** The link works without JavaScript; the script turns it into in-place loading:

```html
<ul id="articles"><!-- 10 articles --></ul>
<a id="see-more" href="/articles?page=2">See more articles</a>
```

```js
const link = document.querySelector('#see-more');
link.addEventListener('click', async (event) => {
  event.preventDefault();
  const html = await (await fetch(link.href)).text();
  const page = new DOMParser().parseFromString(html, 'text/html');
  const items = [...page.querySelectorAll('#articles > li')];
  document.querySelector('#articles').append(...items);
  items[0]?.querySelector('a')?.focus(); // for keyboard navigation
  const next = page.querySelector('#see-more');
  if (next) link.href = next.getAttribute('href'); else link.remove();
});
```

**4. Set the number of items per page**: 10 by default, with the option of displaying 25 or 50, as the factsheet [RWEB 0013](#sources-rweb-greenit) suggests.

**5. Document in the declaration** each list and its mechanism. For example: “The lists of articles and results are paginated (10 items per page). The news feed is loaded with a ‘See more’ button. No content is loaded on scroll.”

{{% /tab %}}
{{% tab tabName="Accessibility: beyond ecodesign" id="Accessibilité : au-delà de l'écoconception" %}}

Occupation(s) concerned: Developer, UX/UI designer

Infinite scroll also raises an accessibility problem. The content continuously added makes it impossible to reach the footer (`Ctrl+End` no longer works as expected). If only mouse scrolling triggers the next load, a user who navigates with the keyboard can no longer move forward, which may be a failure of [WCAG success criterion 2.1.1 “Keyboard”](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html). No WCAG criterion is about infinite scroll as such, and accessibility audits often overlook it.

Pagination and the “See more” button rely on links and buttons, which are natively accessible to the keyboard and to screen readers.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Designer, UX/UI designer, Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) cover this criterion with the factsheet [**RWEB 0013 — “Prefer pagination to infinite scrolling”**](https://rweb.greenit.fr/en/fiches/RWEB_0013-prefer-pagination-to-infinite-scrolling): rather than endlessly loading a list of products or articles as the user scrolls, set up classic pagination combined with an effective filter system — which improves performance, search engine optimisation (SEO) and web accessibility compliance all at once. The factsheet gives a concrete example: display 10 items by default, while letting users choose to display 25, 50 or 100 according to their needs. Validation rule chosen by RWEB: the number of lists without classic pagination must remain less than or equal to 10% of all the lists in the service.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Designer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 4.2 in its section [**7.8 Interactions**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-8-interactions): “Banning infinite scrolling would fulfill the recommendations of Criterion 4.2”. The guide details its psychological mechanism: “Scrolling is so easy and convenient that it is difficult to realize what we are doing and stop ourselves”. Infinite scroll removes the click to the next page, which provided a decision point. The recommended solution matches that of the RGESN: “replace infinite scrolling with an action, by introducing pagination, or a ‘see more’ button”.

The guide also mentions infinite scroll as an example of a *dark pattern*, in the same way as the automatic chaining of videos or “streaks” of consecutive days (Duolingo, Snapchat): a technique designed to prolong use rather than to meet a need.

Their [captology matrix](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (in French, working document, version 0.1) makes it a question: 30 points if the service uses infinite scroll, plus 30 for a chronological feed and 60 for a feed sorted by an algorithm, nothing more for search results. The total is converted into a score from A to G.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: UX/UI designer, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) overlap with this criterion in the guideline [**“Design to assist and not to distract”**](https://www.w3.org/TR/web-sustainability-guidelines/#design-to-assist-and-not-to-distract): “Avoid design patterns that engage users longer than necessary, such as infinite scroll or disabling standard browser controls and navigation features.” The same guideline recommends only showing the information that is useful for the task in hand.

{{% /tab %}}

{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Validated”**: “The audited content of this digital service is paginated and no infinite scroll was detected.” The justification says what was checked and the result, which is what the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion **“Validated”** (assessment of 28 May 2024): “No page has infinite scroll; where appropriate, we have a pagination system.” The words “where appropriate” leave open the case of lists that are not paginated: the testing methods only accept them if they fit on one screen.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) also validates it: “Pagination is offered for lists of content.” As with Les e-novateurs, the list of pages checked is not given.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, UX/UI designer

- [criterion 4.3](../4-3_parcours-navigation/) (clickstream): a short journey makes endless scrolling unnecessary;
- [criterion 6.5](../../frontend/6-5_chargement-ressources/) (loading only useful resources): on-demand loading, without infinite scroll;
- [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) (weight and requests per screen): a page that grows endlessly no longer has a budget;
- [criterion 4.14](../4-14_dark-patterns/) (manipulative techniques): infinite scroll is often used to grab attention.

{{% /tab %}}
{{< /tabs >}}
