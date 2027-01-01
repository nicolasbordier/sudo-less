---
weight: 400
title: "6.4 - Image dimensions suited to the display"
description: "RGESN criterion 6.4: classify images (vector, fixed-size, fluid), set srcset and sizes taking screen density into account, resize contributors' images on upload and check the result in several display contexts."
icon: "photo_size_select_large"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service display primarily images whose original dimensions correspond to the display context’s dimensions?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Frontend |
| **Criterion** | 6.4 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not include graphics and/or media |
| **Occupations concerned** | Developer, UX/UI designer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce or limit the amount of data downloaded by offering server-side resizing for images whose definition is too high. The aim is also to minimise the device’s power consumption.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Raster images (or bitmap images) on a digital service are either displayed in their original size or offered in multiple resolutions, to avoid loading an image with a significantly higher resolution than the display context used by the customer.

When raster images are added to the digital service, display dimensions are required or resizing is done on the server side, when the file is added by a contributor.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To be compliant, images on the digital service must fall into one of the following three categories:

- be vector images;
- be raster images, displayed in their original size (no resizing);
- in the case of fluid images (the image occupies a percentage of the width of the parent), several image variants exist with different resolutions, and the best one is on the screen, according to the display context.

If the digital service allows a contributor to add images, server-side resizing must be done for images that exceed a certain size (expressed in pixels or bytes) or image definition.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. Classify the images according to the three categories of the testing method.**

| RGESN category | Examples | What to provide |
|---|---|---|
| Vector image | Logo, icon, diagram | An optimised SVG (see [criterion 5.1](../../contenus/5-1_format-images/)) |
| Fixed-size raster image | Avatar, thumbnail | A file with the display dimensions, plus a 2x version |
| Fluid image | Full-width photo, illustration in a column | Several widths, with `srcset` and `sizes` |

**2. Fixed-size images: a 1x version and a 2x version.** A 3x version is not useful.

```html
<img src="avatar-48.webp" srcset="avatar-48.webp 1x, avatar-96.webp 2x"
     width="48" height="48" alt="…">
```

**3. Fluid images: widths about 1.5 times apart and a `sizes` value that matches the CSS.** Produce the widths once, at build time or on saving (see the Hugo example in [criterion 5.2](../../contenus/5-2_compression-images/)):

```html
<img src="photo-600.webp"
     srcset="photo-400.webp 400w, photo-600.webp 600w, photo-900.webp 900w, photo-1350.webp 1350w"
     sizes="(min-width: 62em) 600px, (min-resolution: 3dppx) 67vw, 100vw"
     width="600" height="400" alt="…">
```

The `(min-resolution: 3dppx) 67vw` condition caps density 3 screens at density 2, because 3 × 2/3 = 2. Tested in Chromium 155: a 390-pixel smartphone with density 3 downloads the 900-pixel version instead of the 1,350 one. `sizes="auto"` does not allow this cap.

**4. CSS background images.** `srcset` does not apply to them: provide one version per breakpoint, and [`image-set()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/image/image-set) for densities.

```css
.banner { background-image: url("map-800.webp"); }
@media (min-width: 40em) {
  .banner { background-image: image-set("map-1366.webp" 1x, "map-2732.webp" 2x); }
}
```

**5. Resize contributors' images on upload**, **replacing the original**: otherwise, it remains the largest version in the `srcset`, and the densest screens receive it.
- **WordPress** only reduces images larger than 2,560 pixels ([`big_image_size_threshold` filter](https://developer.wordpress.org/reference/hooks/big_image_size_threshold/)). The threshold can be lowered in the theme: `add_filter( 'big_image_size_threshold', fn() => 1920 );`
- **Drupal** offers “Maximum image dimensions” in the settings of each image field, empty by default.
- **Without a CMS**, ImageMagick on saving: `magick upload.jpg -auto-orient -resize '1920x1920>' -quality 82 image.jpg` (the `>` suffix only reduces larger images).

**6. Check in three display contexts** with the emulation in the developer tools: density 1 computer (1,366 × 768), density 2 computer (1,440 × 900) and density 3 smartphone (390 × 844). Scroll through the whole page, then paste this script into the console. It reloads each image to read the actual width of the file and compares it with its useful width:

```js
const dpr = window.devicePixelRatio;
const rows = await Promise.all([...document.images]
  .filter((img) => img.currentSrc && !/\.svg(\?|#|$)/i.test(img.currentSrc) && img.getClientRects().length > 0)
  .map(async (img) => {
    const file = new Image();
    file.src = img.currentSrc;
    await file.decode().catch(() => {});
    const useful = Math.round(img.getBoundingClientRect().width * dpr);
    return {image: img.currentSrc.split('/').pop(), file: file.naturalWidth, useful,
            ratio: Number((file.naturalWidth / useful).toFixed(2))};
  }));
console.table(rows.sort((a, b) => b.ratio - a.ratio));
console.log(`${rows.filter((r) => r.ratio <= 1.5).length} / ${rows.length} raster images at less than 1.5 times their useful size (density ${dpr})`);
```

CSS background images, which neither this script nor the “Improve image delivery” insight in [Lighthouse 13](https://developer.chrome.com/blog/moving-lighthouse-to-insights) checks, can be verified in the **Network** tab. [RespImageLint](https://ausi.github.io/respimagelint/) also flags `sizes` values that do not match the layout.

**7. Document** in the ecodesign declaration. For example: “Logos and pictograms in SVG. Photos in four widths with `srcset` and `sizes`, density capped at 2. Contributors' images reduced to 1,920 pixels on saving. Check at each release in three display contexts: no raster image at more than 1.5 times its useful width.”

{{% /tab %}}

{{% tab tabName="Screen density and srcset" id="Densité d'écran et srcset" %}}

Occupation(s) concerned: Developer, UX/UI designer

**The display context is counted in physical pixels.** A density 2 screen displays 2 × 2 physical pixels per CSS pixel (`window.devicePixelRatio`). The useful width of an image is therefore its display width multiplied by the density:

| Device | Screen width | Density | Useful width of a full-width image |
|---|---:|---:|---:|
| Common laptop | 1,366 px | 1 | 1,366 px |
| Computer with a high-density screen | 1,440 px | 2 | 2,880 px |
| Recent smartphone | 390 px | 3 | 1,170 px |

**Without `sizes`, the browser assumes a full-width image.** It chooses from the `srcset` before the layout, based on the `sizes` attribute, whose default value is `100vw`. Tested in Chromium 155, an image displayed at 300 pixels on a 1,366-pixel computer: with `sizes="100vw"`, it downloads the **1,600-pixel** version, more than five times too wide. With `sizes="auto"`, it takes the 400-pixel one.

**`sizes="auto"` reads the actual width**, but only with `loading="lazy"`, when the image is loaded after the layout. For browsers that do not support it ([MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img#sizes)), keep a list after `auto`: `sizes="auto, (min-width: 62em) 600px, 100vw"`. WordPress has added it by itself since [version 6.7](https://make.wordpress.org/core/2024/10/18/auto-sizes-for-lazy-loaded-images-in-wordpress-6-7/).

**Density 3, an extra cost that the eye does not see.** In 2019, Twitter capped its images at density 2: according to its [engineering blog](https://blog.x.com/engineering/en_us/topics/infrastructure/2019/capping-image-fidelity-on-ultra-high-resolution-devices), they then loaded “roughly 33% faster while using 1/3rd less data, and with no visible quality change”. Measured on 21 October 2026 on a 390 × 844 pixel smartphone, the home page of Musée d'arts de Nantes gives:

| Screen density | Weight of the 11 photos | Weight of the page |
|---|---:|---:|
| 3 | 1,460 KB | 1,928 KB |
| 2 | 899 KB | 1,368 KB |

The RGESN does not prohibit staying below the screen's definition: capping at density 2 is a lean choice, to be validated on real screens (see the [“Implementation”](#complement-mise-en-oeuvre) tab).

{{% /tab %}}

{{% tab tabName="The cost for the device" id="Le coût pour le terminal" %}}

Occupation(s) concerned: Developer

The RGESN “also” targets the device's power consumption. Before displaying an image, the browser has to **decode** it pixel by pixel, then reduce it. Tested on 21 October 2026 in Chromium 155 (`createImageBitmap`, median of 40 decodings, AMD Ryzen 7 7735HS processor):

| Image (WebP) | Original file | Decoding | At display size | Decoding |
|---|---:|---:|---:|---:|
| Banner of the RGESN site | 1,920 × 1,080 px | 12.5 ms | 792 × 446 px | 3.5 ms |
| DiaLog map background | 2,377 × 1,137 px | 20.2 ms | 1,366 × 653 px | 9.0 ms |

These times are short on a recent computer, but are repeated on every page, because the cache avoids the download, not the decoding. They are longer on older devices (see [criterion 2.2](../../specifications/2-2_anciens-terminaux/)).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer

[Recommendation 9 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) of the [GR491](https://gr491.isit-europe.org/en/) (INR) asks: [“Are alternative image formats made available through srcset?”](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-the-selection-of-the-different-sizes-of-3611a0) It adds a reservation: “This technique is not always the most effective from a sustainable IT point of view”, hence its test: “Have the gains been measured with the use of srcset?”

The reservation is well founded: `srcset` chooses the **sharpest** image for the screen, not the lightest. On a smartphone, the photos on the home page of Musée d'arts de Nantes weigh 1,460 KB at density 3, compared with 899 KB at density 2 (see the [“Screen density and srcset”](#complement-densite-decran-et-srcset) tab).

The criterion [“Are image resizing processed upstream and statically (server side)?”](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-services-use-multiple-sizes-of-the-same-91e489), with **High** priority, is detailed under [criterion 5.2](../../contenus/5-2_compression-images/).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, UX/UI designer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have no factsheet labelled “RGESN 6.4”. The closest, also mentioned by [criterion 5.2](../../contenus/5-2_compression-images/), is [**RWEB 0048 — “Avoid resizing images in the browser”**](https://rweb.greenit.fr/en/fiches/RWEB_0048-avoid-resizing-images-in-the-browser), rated **4/5** for environmental impact and **5/5** for priority: the display size of an image in the browser must be as close as possible to that of the image file downloaded. It provides:
- **a measurement**: compare the number of pixels in the image loaded with the number of pixels actually displayed, the display size being mainly set by the CSS;
- **a threshold**, which the RGESN does not give: the kilobytes downloaded unnecessarily must remain **less than or equal to 5% of the total**. DiaLog and the RGESN site exceed it on desktop;
- **an example to be corrected**: in `srcset="image_3ko.png 640w, image_41ko.png 1920w"`, the `w` descriptor must give the actual width of the file, here 70 and 350 pixels. And without a `sizes` attribute, the browser assumes that the image takes up the full width of the screen.

For vector images, [**RWEB 0038 — “Avoid using raster images for the interface”**](https://rweb.greenit.fr/en/fiches/RWEB_0038-avoid-using-raster-images-for-the-interface) (see [criterion 5.1](../../contenus/5-1_format-images/)): an SVG logo never has the wrong dimensions.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques mentions criterion 6.4 in its section [**7.1 Images**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). It asks designers to provide developers with several versions of each image “with different resolutions”, “at least one for mobile and one for desktop”. Two clarifications:
- **the mobile version depends on screen density.** A smartphone 375 pixels wide with density 3 displays 1,125 physical pixels: a 375-pixel mobile version would be blurry on it;
- **the code example does art direction.** `<picture>` with `media` conditions imposes a version according to the width of the screen, without taking its density into account. This is the technique for a different **crop**; for the same image in several sizes, `srcset` and `sizes` let the browser choose.

The guide also refers to [“The little clinic for responsive images”](https://nicolas-hoizey.com/talks/2018/10/06/la-petite-clinique-des-images-responsives/) (in French) by Nicolas Hoizey, which goes through common mistakes.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, UX/UI designer

The guideline [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) asks: “Resize, optimize, and compress media for different screen sizes, devices, and user needs.”

The words “user needs” go further than the RGESN: a person who enlarges the page to read it needs sharper images. Capping the resolution of images (see the [“Screen density and srcset”](#complement-densite-decran-et-srcset) tab) is therefore a choice to be made with full knowledge of the facts.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

Three home pages were recorded on 21 October 2026 in Chromium 155, fully scrolled, in the three contexts of step 6 of the [“Implementation”](#complement-mise-en-oeuvre) tab, including CSS background images. The avoidable weight is estimated by re-encoding images more than 1.5 times too wide at their useful size. SPOTE, under maintenance that day, could not be measured.

| Site | Raster images displayed | With `srcset` | More than 1.5 times too wide (density 1 / 2 / 3) | Avoidable weight (density 1) |
|---|---:|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) | 12 | 0 | 6 / 1 / 0 | ~120 KB (11%) |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | 9 to 11 | all | 1 / 0 / 0 | ~24 KB (1%) |
| [RGESN site](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | 2 | 0 | 2 / 1 / 2 | ~77 KB (14%) |

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks the criterion **“Not validated”**, because of its map background, which “should provide several variants to adapt to the size of the screen”. The analysis proves them right: this background image is 2,377 pixels wide for 1,366 displayed, and weighs 211 KB instead of about 110.

**Musée d'arts de Nantes** (Nantes Métropole) marks the criterion **“Validated”** in its [ecodesign declaration](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/). Each photo does exist in four to nine widths. But the largest version of each photo is the **original uploaded** by the contributor: the image at the top of the page is a maximum-quality JPEG of **4.7 MB**, compared with 628 KB for the 1,720-pixel version. On a density 2 computer, the browser chooses it, and the page goes from 2.1 to 6.2 MB. What is missing is the resizing on upload that the testing method asks for.

**The RGESN site** only displays two raster images, both too large: a 1,920-pixel banner displayed at 792 (109 KB, about 41 KB at the right size) and a 681-pixel logo displayed at 144 (11.5 KB, about 3 KB), which would be better as an SVG.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, UX/UI designer

- criteria [4.6](../../ux-ui/4-6_contenu-porteur-information/) (informative video, audio and animated content) and [4.7](../../ux-ui/4-7_choix-sobre-format/) (choice of the leanest format): first and foremost, they ask whether the image is useful;
- [criterion 6.1](../6-1_poids-requetes-ecran/) (maximum weight and request limit per screen): images are often the largest part of a page's weight, so 6.4 is a major lever of this budget, to be measured at several screen densities;
- [criterion 5.1](../../contenus/5-1_format-images/) (format): a vector image automatically falls into the first category;
- [criterion 5.2](../../contenus/5-2_compression-images/) (compression): 6.4 sets the number of pixels, 5.2 the weight of each pixel;
- [criterion 2.5](../../specifications/2-5_terminaux-affichage/) (display devices): it presents responsive images;
- [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (information on expected file size and formats): tell contributors about the dimensions expected and reduce the image before it is sent;
- [criterion 6.5](../6-5_chargement-ressources/) (loading only useful resources): lazy loading and images downloaded without being displayed.

{{% /tab %}}
{{< /tabs >}}
