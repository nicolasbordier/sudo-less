---
weight: 800
title: "4.8 - Limiting downloaded fonts"
description: "RGESN criterion 4.8: why and how to limit the number and weight of downloaded fonts, by favouring natively available fonts."
icon: "font_download"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service limit the number of downloaded fonts?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.8 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not use text |
| **Occupations concerned** | Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.8/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Downloading fonts can burden a digital service and the IT resources needed to run it. Minimising the number of fonts downloaded makes the digital service load faster, potentially decreases data transfers to third parties, and reduces the service's environmental footprint.

The goal is therefore to limit the number of fonts used and to prefer, when possible, natively available fonts, to avoid having to download a specific font separately. Reduce the size of uploaded fonts.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Set the goal of using a maximum of two different fonts and a maximum of four variants in total per page or "display unit" if pagination is not used (or if a threshold per file size is more appropriate, aim for a maximum size of 400kb for uploaded fonts). Check the fonts’ compression and the use of necessary glyphs. In the context of a website, also pay attention to the I/O mode: blocking, non-blocking, etc.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Assess the number and file size of fonts used. The criterion is validated if the fonts downloaded for the service meet at least one of these conditions:

- the number of fonts downloaded is limited to two (with a maximum of four variants in total) per page or "display unit" (if pagination is not used for the service);
- the downloaded fonts’ file size does not exceed 400 KB per page or "display unit".

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Software architect

**1. Record the fonts downloaded** on each page template: **Network** tab of the developer tools, cache disabled, **Font** filter. Count the families, the variants (weight, italics) and the total file size, and compare them with the thresholds in the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle): two fonts, four variants, or 400 KB. For example, for a fictional service:

| Page | Fonts | Variants | Weight | Compliant? |
|---|---:|---:|---:|---|
| Home | 2 | 6 | 310 KB | no: 6 variants |
| Article | 2 | 4 | 220 KB | yes |
| After correction | 1 | 3 | 95 KB | yes |

An icon font and the fonts of an embedded player (video, map) also count.

**2. Use the system's fonts** when the visual identity allows it, as recommended by [RWEB](#sources-rweb-greenit) and [Gauthier Roussilhe](#sources-gauthier-roussilhe): no download. The `system-ui` keyword, available in all common browsers since 2021, refers to the system's interface font:

```css
body { font-family: system-ui, sans-serif; }
```

**3. Otherwise, reduce the font to what is necessary**: the WOFF2 format, a variable font if several weights are used, and a subset limited to the characters of the content's language. With [pyftsubset](https://fonttools.readthedocs.io/en/latest/subset/) (`pip install fonttools brotli`), for French:

```bash
pyftsubset full-font.ttf \
  --unicodes="U+0020-007E,U+00A0-00FF,U+0152-0153,U+2013-2014,U+2019,U+201C-201D,U+2026,U+202F,U+20AC" \
  --flavor=woff2 --output-file="myfont-fr.woff2"
```

These ranges cover ASCII, accented letters and French quotation marks (`U+00A0-00FF`), “œ” and “Œ”, en and em dashes, the typographic apostrophe, English quotation marks, the ellipsis, the narrow no-break space and the euro sign. [glyphhanger](https://github.com/zachleat/glyphhanger) can also analyse the service's pages to find the characters actually displayed.

**4. Declare the font** with a `unicode-range` identical to the subset, and non-blocking loading, as the RGESN's [“Implementation”](#rgesn-mise-en-oeuvre) section requires:

```css
@font-face {
  font-family: "MyFont";
  src: url("myfont-fr.woff2") format("woff2");
  font-display: swap;
  unicode-range: U+0020-007E, U+00A0-00FF, U+0152-0153, U+2013-2014,
                 U+2019, U+201C-201D, U+2026, U+202F, U+20AC;
}
```

`font-display: swap` displays the text with the fallback font during the download. The `unicode-range` must match the ranges of the subset: a character outside these ranges, missing from the file, is displayed in the fallback font.

**5. Document in the declaration** the fonts, variants and weights recorded. For example: “One font (MyFont) in 3 variants, 95 KB on the heaviest page. The rest of the interface uses the system font.”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Software architect

Criterion 4.8 ties in with the same [recommendation 8 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=8) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Media engineering”, also mentioned under [criterion 4.6](../4-6_contenu-porteur-information/), through one of its criteria: “Are the number of fonts and the font variants called (weight, characters used in the project) limited?”

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, Software architect

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have a direct match: the factsheet [**RWEB 0032 — “Prefer standard fonts”**](https://rweb.greenit.fr/en/fiches/RWEB_0032-prefer-standard-fonts) recommends preferring fonts already present on the user's device (listed on [systemfontstack.com](https://www.systemfontstack.com/)) to avoid any download. If a custom font is still necessary, the factsheet recommends self-hosting it, favouring variable fonts, and offers a concrete example of conditional loading through a CSS media query:

```css
@media (prefers-reduced-data: no-preference) {
  @font-face {
    font-family: "Montserrat";
    src: url("montserrat.woff2") format("woff2");
  }
}
```

**Correction**: no browser supports `prefers-reduced-data` (see [criterion 4.15](../4-15_controle-usages/#sources-w3c-web-sustainability-guidelines)). An unknown media query is evaluated as false: with this code, the font is never downloaded, whatever the user's preference. Validation rule chosen by RWEB: the number of fonts downloaded must be less than or equal to two — exactly the threshold of the RGESN criterion.

For WordPress, the [RWP](https://rwp.greenit.fr/) version (in French) deals with the case of Google Fonts loaded from Google's servers. The factsheet [**RWP 3.14 — on preferring self-hosted fonts to CDN fonts**](https://rwp.greenit.fr/fr/fiches/RWP_3.14-preferer-l-utilisation-de-polices-auto-hebergees-aux-polices-cdn) advises hosting them on the site, with the OMGF extension, and only keeping the variants used: as the browser cache is partitioned by site, the CDN no longer brings any benefit. Since WordPress 6.5, the editor's font library has done this without an extension: an installed Google Font is downloaded to the server ([announcement](https://make.wordpress.org/core/2024/03/14/new-feature-font-library/)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 4.8 in its section [**7.4 Fonts**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-4-fonts), with two of the RGESN's thresholds: “Limiting the number of downloaded fonts to two and within a maximum of 400 kB would fulfill the recommendations of Criterion 4.8”. It does not mention the maximum of four variants.

The guide recommends using only 1 or 2 fonts (for example one for headings, one for body text), and gives a figure that shows what is at stake: **in 2022, the average weight of a web font was 138 KB**, more than twice that of 2010. It recommends the **WOFF2** format (the most compressed available) and sans-serif fonts for accessibility, while pointing out that the most common system fonts (Arial, Georgia, Times New Roman) have been preinstalled since Windows 7 (2009) and Mac OS X 10.7 (2011).

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Occupation(s) concerned: Developer

In its factsheet on fonts, the [ecodesign guide written by Gauthier Roussilhe and their team for ADEME](https://gauthierroussilhe.com/book/ademe/FONT.html) (in French), the French agency for ecological transition (support for the State start-up “Territoires en Transitions”, 2020-2022), recommends a trio that is sufficient in most cases: “a regular + italic + bold trio, combined with a limited range of font sizes and colours, is more than enough”.

The guide promotes the **System Font Stack** strategy (giving priority to the fonts already installed by the operating system) as the default value for `font-family`, recommends the **WOFF2** format, and recalls the principle of glyph subsetting: “The lower the number of glyphs, the lighter the font file”. It quotes a case study by Shopify: in 2017, simply preloading (`preload`) fonts improved page loading speed by **50%**.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) have a dedicated guideline, [**“Use optimized web typography”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-optimized-web-typography), also mentioned under [criterion 2.9](../../specifications/2-9_composants-interface/): “Limit the number and complexity of downloaded fonts. When using variable fonts, restrict supported axes and ranges to only those required by the project to reduce file size.”

It also details character subsetting, which the RGESN only mentions (“the use of necessary glyphs”): “Remove unused font styles, weights, and character sets. Subset fonts based on explicitly supported languages, scripts, and Unicode ranges required by the project.”

When the characters are not known in advance (content entered by users, Chinese, Japanese or Korean and their thousands of glyphs), the W3C mentions **Incremental Font Transfer** ([IFT](https://www.w3.org/TR/IFT/)). The browser downloads an initial font, then patches that add the glyphs needed for the text displayed. The specification is a Candidate Recommendation Draft (version of 13 October 2026), without an implementation report at that date: it is a technology to keep an eye on, not yet to deploy.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Validated”**: “The analysis shows that only two fonts are downloaded, and they only concern icons: Fontawesome, Prime Icons (Angular).” An icon font delivered as a web font downloads the whole icon set to display only a few of them; SVG icons, imported one by one, only load those that are used.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks it **“Validated”** with the three measurements in the testing methods: “1 font (Marianne)”, “3” variants, and a maximum weight of “125 KB”.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Not validated”**. Without counting YouTube, the site loads 2 fonts, one in 1 variant and the other in 4, for less than 100 KB; the declaration attributes the failure to the fonts of the embedded YouTube videos. Yet the 5 variants already exceed the maximum of 4; only the alternative threshold of 400 KB is met.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate it: “We only use standard fonts, we have no custom ones” (assessment of 28 May 2024). Yet on 13 December 2026, their home page preloads 8 WOFF2 files: Luciole and Segoe, in 4 variants each, for 140 KB. The weight remains below 400 KB, but 8 variants exceed the maximum of 4, and the justification no longer matches the site.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Software architect

- [criterion 2.9](../../specifications/2-9_composants-interface/) (interface components): the fonts that come with a design system;
- [criterion 6.7](../../frontend/6-7_domaine-unique/) (single domain): fonts hosted on the service's domain;
- [criterion 6.3](../../frontend/6-3_compression-ressources/) (compression of resources): the WOFF2 format is already compressed;
- [criterion 6.5](../../frontend/6-5_chargement-ressources/) (loading only useful resources): only load the variants and characters used.

{{% /tab %}}
{{< /tabs >}}
