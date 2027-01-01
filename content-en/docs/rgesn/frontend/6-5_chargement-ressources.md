---
weight: 500
title: "6.5 - Loading only useful resources"
description: "RGESN criterion 6.5: defer the loading of off-screen images, iframes and videos without delaying the main image, load a feature's JavaScript when it is used, limit styles to the components used and spot resources downloaded without ever being displayed."
icon: "downloading"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service avoid triggering uploads of unused resources and content for each feature?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Frontend |
| **Criterion** | 6.5 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | High |
| **Applicability** | N/A if the digital service does not use a graphical user interface (GUI) |
| **Occupations concerned** | Developer, UX/UI designer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.5/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce or limit data downloads and optimise devices’ power consumption.

It is often easier for the development team to load all the components, packaged in a compressed file regardless of the feature. As a result, the user loads components that may not necessarily be used. Using only what is actually necessary for the service’s operation saves IT resources.

*Editor's note: the Arcep translation of this criterion speaks of “uploads” of unused resources; the French original refers to their loading (“chargement”) by the user's device.*

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Only load resources and components when they are actually used.

Provide progressive loading mechanisms for graphics and media that require downloading – e.g.: streaming for video, loading only the images or assets displayed on the screen ("lazy loading") when the user reaches them by scrolling down the page ([MDN Progressive Loading Documentation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading)).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verify the content of the loaded resources and their actual use, ensuring that they correspond to the features currently employed by the user: to validate this criterion, the user must not have unnecessarily loaded resources.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. Take stock.** For each type of page (home page, list, item, map…), open the **Network** tab, cache disabled, without scrolling or clicking: each resource must correspond to a visible element or a feature of the page.

**2. Images and iframes: `loading="lazy"` below the first screen, never above.**

```html
<!-- Main image, visible on opening: normal loading, high priority -->
<img src="banner.webp" width="1200" height="600" fetchpriority="high" alt="…">

<!-- Further down the page: lazy loading -->
<img src="photo.webp" width="600" height="400" loading="lazy" alt="…">
<iframe src="https://example.com/form/" width="600" height="800" loading="lazy" title="…"></iframe>
```

**3. JavaScript: load the code of a feature when it is used**, with `import()`:

```js
// Search module: only downloaded on the first click
document.querySelector('#open-search').addEventListener('click', async () => {
  const { openSearch } = await import('./search.js');
  openSearch();
});

// Map module: downloaded when its container approaches the screen
const container = document.querySelector('#map');
new IntersectionObserver(async (entries, observer) => {
  if (!entries[0].isIntersecting) return;
  observer.disconnect();
  const { init } = await import('./map.js');
  init(container);
}, { rootMargin: '600px' }).observe(container);
```

Build tools turn each `import()` into a separate file, unless the library is also imported statically elsewhere. With Symfony, a Stimulus controller is loaded on demand thanks to the `/* stimulusFetch: 'lazy' */` comment, placed before `export default class` ([StimulusBundle documentation](https://symfony.com/bundles/StimulusBundle#lazy-stimulus-controllers)).

**4. CSS: only load the components used.** The [DSFR](https://github.com/GouvernementFR/dsfr#readme) can be loaded by component, and each file exists in a `.main` version, without the styles for Internet Explorer 11: compressed, `dsfr.main.min.css` 1.15.4 weighs 77.3 KB instead of 94.1 KB, the core alone 24.9 KB. With another CSS framework, [PurgeCSS](https://purgecss.com/) removes unused selectors; with Hugo, the [`build.buildStats`](https://gohugo.io/configuration/build/#build-stats) option gives it the classes of all the pages.

**5. Check each preload.** Each `preload`, `prefetch` or `preconnect` must be useful to all visitors to the page. The Chrome console flags an unused `preload`, the **Performance** panel an “Unused preconnect”.

**6. Measure unused code.** In Chrome and Edge, open the [Coverage](https://developer.chrome.com/docs/devtools/coverage) panel with `Ctrl+Shift+P`, “Show Coverage”, click its reload button, then use the page. It measures what was not used during the recording, not what is useless: on the four sites analysed, 61 to 91% of the code is not used by the home page. The lever is the large blocks that are useless to **all** visitors, such as a library that is only used on another page. [webpack-bundle-analyzer](https://github.com/webpack/webpack-bundle-analyzer) or [rollup-plugin-visualizer](https://github.com/btd/rollup-plugin-visualizer) show the libraries that a file contains.

**7. Spot images downloaded without being displayed**, with this script to be pasted into the console after scrolling through the page (the site's icon also appears in it; this is normal):

```js
const displayed = new Set();
const add = (url) => { try { displayed.add(new URL(url, document.baseURI).href.split('#')[0]); } catch {} };
for (const el of document.querySelectorAll('*')) {
  if (!el.getClientRects().length || getComputedStyle(el).visibility === 'hidden') continue;
  if (el.currentSrc) add(el.currentSrc);
  if (el.tagName === 'use') add(el.getAttribute('href') || el.getAttribute('xlink:href'));
  for (const pseudo of [null, '::before', '::after']) {
    const cs = getComputedStyle(el, pseudo);
    for (const value of [cs.backgroundImage, cs.maskImage, cs.webkitMaskImage]) {
      for (const m of String(value).matchAll(/url\("?([^")]+)"?\)/g)) add(m[1]);
    }
  }
}
const rows = performance.getEntriesByType('resource')
  .filter((r) => /\.(avif|webp|png|jpe?g|gif|svg)(\?|#|$)/i.test(r.name) && !displayed.has(r.name.split('#')[0]))
  .map((r) => ({file: r.name.split('/').pop(), KB: r.transferSize ? Math.round(r.transferSize / 100) / 10 : '?'}));
console.table(rows);
console.log(`${rows.length} image(s) downloaded without a visible element`);
```

**8. Document** in the ecodesign declaration. For example: “Images below the first screen are lazy-loaded, never the main image. Map library only loaded on pages that display a map. Check at each release: no resource downloaded without a corresponding visible element or feature.”

{{% /tab %}}

{{% tab tabName="Lazy loading" id="Le chargement différé" %}}

Occupation(s) concerned: Developer, UX/UI designer

**The browser loads in advance.** An image with `loading="lazy"` is downloaded when it approaches the screen. Tested on 30 October 2026, Chromium 155 loads everything within this distance below the screen, as provided for in its [source code](https://chromium.googlesource.com/chromium/src/+/main/third_party/blink/renderer/core/frame/settings.json5):

| Connection estimated by Chromium | Images | Iframes |
|---|---:|---:|
| 4G and faster | 1,250 px | 2,500 px |
| 3G | 2,500 px | 3,500 px |
| 2G | 6,000 px | 6,000 px |

Firefox 158 sticks to about 600 pixels. On a page of two or three screens, the attribute therefore changes almost nothing in Chromium.

**Never on the main image.** It would only be requested after the style sheets: tested in Chromium 155, 0.65 s after the page instead of 7 ms. According to the [Web Almanac 2025](https://almanac.httparchive.org/en/2025/performance#lcp-lazy-loading), 16 to 17% of pages make this mistake.

**Videos and third-party services.** `preload="none"` for a video (see [criterion 4.1](../../ux-ui/4-1_lecture-automatique/)), a facade for the player or map of a third-party service (see criteria [2.10](../../specifications/2-10_services-tiers/) and [4.4](../../ux-ui/4-4_activation-service-tiers/)).

**To be checked in the Network tab.** Lighthouse has not checked lazy loading since its [version 13](https://developer.chrome.com/blog/moving-lighthouse-to-insights): compare the weight of the page on opening and after scrolling all the way down.

{{% /tab %}}

{{% tab tabName="Downloaded without being displayed" id="Téléchargé sans être affiché" %}}

Occupation(s) concerned: Developer, UX/UI designer

A variant of a logo for dark mode or the content of a closed window may be downloaded without ever being displayed. Tested on 30 October 2026, with the same result in Chromium 155 and Firefox 158:

| Hidden element | Downloaded? |
|---|---|
| `<img>` with `display: none` or `visibility: hidden` | Yes |
| `<img loading="lazy">` with `display: none` | **No** |
| CSS background image of an element with `display: none` | No |
| CSS background image in a media query that does not apply | No |
| `<picture>` with several `<source media="…">` | Only the source selected |
| External SVG called by `<use href="…">`, even in a closed `<dialog>` | **Yes** |

Hence three rules:
- a variant that can be detected by a media query (dark mode, screen width): `<picture>` and `media`;
- an image hidden by `display: none`: `loading="lazy"`;
- a window that is rarely opened: insert its content on opening.

Example: the DSFR's “Display settings” window, when closed, calls its three pictograms with `<use href>`. Every visitor downloads them: 11.5 KB on the RGESN site, 22.2 KB on SPOTE.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer

In the Frontend family of the [GR491](https://gr491.isit-europe.org/en/) (INR):
- [recommendation 9](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) asks: [“Does the lazy load bring a gain (weight of the page, CPU resource)?”](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-when-loading-the-service-on-the-user-5657e6) It considers that it acts “without really reducing the volume loaded”. Yet it does reduce it for every visitor who does not scroll through the whole page: 528 KB at Musée d'arts de Nantes;
- [recommendation 3](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) contains two criteria with **High** priority: [“Do the libraries used allow you to take only the components that are actually useful?”](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-very-often-components-from-public-libraries--4f3e4c) and [“Are unused dependencies identified and removed?”](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-dependency-trees-provide-the-mapping-of-components-2dac91), to be checked with “CHROME : console / coverage”.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, UX/UI designer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link six factsheets to criterion 6.5:
- [**RWEB 0051 — “Use lazy loading”**](https://rweb.greenit.fr/en/fiches/RWEB_0051-use-lazy-loading) (rated **5/5** for environmental impact and **5/5** for priority): `loading="lazy"` on images and iframes below the fold;
- [**RWEB 0046 — “Only load data/code when necessary”**](https://rweb.greenit.fr/en/fiches/RWEB_0046-only-load-datacode-when-necessary): no `preload`, `prefetch` or `preconnect` for a resource that is only used under certain conditions;
- [**RWEB 0015 — “Only use required parts of Javascript libraries and CSS frameworks”**](https://rweb.greenit.fr/en/fiches/RWEB_0015-only-use-required-parts-of-javascript-libraries-and-css-frameworks) (rated **4/5** for environmental impact and **5/5** for priority). The “17 KB” saved by the “slim” version of jQuery are uncompressed: the difference is only 6 KB with gzip;
- [**RWEB 0035 — “Limit the number of CSS”**](https://rweb.greenit.fr/en/fiches/RWEB_0035-limit-the-number-of-css) (rated **4/5** for environmental impact and **5/5** for priority): one style sheet per media query, to which the browser gives a lower priority. It still downloads it: in Chromium 155 and Firefox 158, a `media="print"` style sheet is downloaded at each load;
- [**RWEB 0069 — “Choose your theme carefully and limit the number of extensions in a CMS”**](https://rweb.greenit.fr/en/fiches/RWEB_0069-choose-your-theme-carefully-and-limit-the-number-of-extensions-in-a-cms) and [**RWEB 0022 — “Prefer custom solutions to CMS”**](https://rweb.greenit.fr/en/fiches/RWEB_0022-prefer-custom-solutions-to-cms), because each extension adds its own data in the database and its own CSS and JavaScript files. With WordPress, the [RWP](https://rwp.greenit.fr/) guidelines (in French) advise removing unused extensions ([RWP 3.05](https://rwp.greenit.fr/fr/fiches/RWP_3.05-limiter-le-nombre-d_extensions)) and, from the installation, what serves no purpose, such as the emoji script added to every page ([RWP 1.02](https://rwp.greenit.fr/fr/fiches/RWP_1.02-nettoyer-des-l-installation), whose code for gradients uses a function deprecated since WordPress 6.3).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques covers this under three headings:
- [**7.1 Images**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images): “Delaying the loading of images” with `loading="lazy"`, but never those visible on opening, which it delays;
- [**7.2 Video and audio**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio): an HTML5 player that “will only load the video once the user presses Play”. This is only true with `preload="none"`: otherwise, Chromium reads the beginning and end of the file before any click;
- [**7.5 Plugins and widgets**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party): “Do all users need to load the map?” The question also applies to its code, as DiaLog shows.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, UX/UI designer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026):
- [**“Modularize bandwidth-heavy components”**](https://www.w3.org/TR/web-sustainability-guidelines/#modularize-bandwidth-heavy-components): modules “that load only when needed”, without excessive splitting, which “can increase overhead, reduce caching efficiency”;
- [**“Minify and remove unused code”**](https://www.w3.org/TR/web-sustainability-guidelines/#minify-and-remove-unused-code): “Identify and remove unused or dead code”;
- [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) and [**“Address unsustainable practices in your supply chain as if they were your own”**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own): a facade for heavy media and third-party content.

Beware of the example in [**“Defer the loading of non-critical resources”**](https://www.w3.org/TR/web-sustainability-guidelines/#defer-the-loading-of-non-critical-resources): its `<link rel="prefetch">` makes every visitor download a page, whether they open it or not. The `conservative` level of Speculation Rules, used by [WordPress 6.8](https://make.wordpress.org/core/2025/03/06/speculative-loading-in-6-8/), only preloads at the start of the click.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

Four home pages were recorded on 30 October 2026 in Chromium 155, without cache or cookie consent, on a 1,366 × 768 pixel screen, then after scrolling all the way down. Unused code is measured in the same way as the Coverage panel does.

| Site | Weight on loading | Added by scrolling | JavaScript: transferred, not executed | CSS: transferred, not used |
|---|---:|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) | 1,042 KB | 132 KB | 536 KB, 66% | 71 KB, 79% |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | 1,475 KB | 528 KB | 228 KB, 67% | 89 KB, 86% |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | 1,038 KB | 0 | 194 KB, 76% | 150 KB, 91% |
| [RGESN site](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | 595 KB | 0 | 65 KB, 61% | 138 KB, 91% |

These proportions are common (see step 6 of the [“Implementation”](#complement-mise-en-oeuvre) tab); the findings below are about what is of no use to any visitor.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks the criterion **“Validated”**. Yet its home page, which has no map, downloads MapLibre GL JS, the map library (276 KB compressed): in the [source code](https://github.com/MTES-MCT/dialog), four Stimulus controllers import it without the `stimulusFetch: 'lazy'` comment. Deferring them would bring the home page below the 900 KB budget that DiaLog has set itself (see [criterion 6.1](../6-1_poids-requetes-ecran/)).

**Musée d'arts de Nantes** (Nantes Métropole) marks the criterion **“Validation in progress”** in its [ecodesign declaration](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/). Its lazy loading is effective: 528 KB of images are only downloaded on scrolling. But the main image (628 KB) has `loading="lazy"` alongside `fetchpriority="high"`: it is only requested at 0.28 s, after the style sheet.

**SPOTE** does not use lazy loading: four images (350 KB, a third of the page), located more than 2,000 pixels from the top, are downloaded on opening. The site also loads two versions of the DSFR JavaScript, 1.12.1 and 1.14.2.

**The RGESN site** downloads its white logo for dark mode (10.9 KB), hidden in light mode, and the pictograms of the “Display settings” window. Its `utility.min.css` style sheet (41 KB), which contains the classes of the DSFR's 1,038 icons, is only 0.2% used. The DSFR's `.main` versions would save it 38 KB compressed.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, UX/UI designer

- [criterion 6.1](../6-1_poids-requetes-ecran/) (maximum weight and request limit per screen): 6.5 completes the levers of this budget; the cache ([6.2](../6-2_cache-navigateur/)), compression ([6.3](../6-3_compression-ressources/)) and resizing ([6.4](../6-4_dimensions-images/)) lighten a resource, 6.5 removes it;
- [criterion 4.1](../../ux-ui/4-1_lecture-automatique/) (disabling autoplay): `preload="none"` for videos and sounds;
- [criterion 4.2](../../ux-ui/4-2_defilement-infini/) (no infinite scroll): pagination rather than infinite scroll;
- criteria [2.10](../../specifications/2-10_services-tiers/) (environmental impacts of third-party services) and [4.4](../../ux-ui/4-4_activation-service-tiers/) (user's decision on enabling a third-party service): the facade for third-party services;
- criteria [2.9](../../specifications/2-9_composants-interface/) (ready-to-use interface components) and [3.1](../../architecture/3-1_architecture-composants/) (ecodesigned architecture, resources and components): choose modular libraries before development.

{{% /tab %}}
{{< /tabs >}}
