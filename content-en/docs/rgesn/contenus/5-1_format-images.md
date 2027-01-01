---
weight: 100
title: "5.1 - File format suited to each image"
description: "RGESN criterion 5.1: choose the right format for each image (SVG, WebP, AVIF, JPEG XL), provide a fallback format for incompatible browsers and check the threshold of 75% of images in an efficient format."
icon: "image"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a file format adapted to the content and the viewing context of each image?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Content |
| **Criterion** | 5.1 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not use raster graphics (or bitmap images) |
| **Occupations concerned** | Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.1/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reducing the volumes of transmitted data associated with raster images (or bitmap images) to optimise internet traffic and minimise the associated consumption of resources. The goal is to optimise the size of files uploaded by users employing high-performance image formats.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Choose the format adapted to the type of image and the display context:

- Vector format (SVG example): use this format whenever possible (illustrations, icons, logos, graphs, etc.);
- Raster format, lossless compression (this is the PNG compression mode): for illustrations with colour swatches (replace the inefficient PNG with WebP or JPEG XL images, in lossless compression mode);
- Raster format, lossy compression (this is the JPEG compression mode): for photos or illustrations with thousands of colours (replace the inefficient JPEG with WebP, AVIF or JPEG XL images in lossy compression mode).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Periodically check that raster images are no longer in JPEG, PNG, or GIF formats. Use WebP, AVIF, JPEG XL, or a higher performance image format for raster images. The criterion is validated if more than 75% of the raster images used for the digital service are in an efficient format (WebP, AVIF, JPEG XL or a higher performance image format).

A digital service that offers each image in two formats (e.g. JPEG XL with a fallback to JPEG/PNG for non-compatible browsers) also validates the criterion if one of the formats is WebP, AVIF, JPEG XL or a higher performance image format.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer

**1. Choose the format according to the type of image**, following the [“Implementation”](#rgesn-mise-en-oeuvre) section of the RGESN:

| Type of image | Preferred format | Fallback |
|---|---|---|
| Icon, logo, diagram, chart | Optimised SVG (or CSS, glyph) | — |
| Illustration with flat colours, screenshot | Lossless WebP | PNG |
| Photo | Lossy AVIF or WebP | JPEG |

**2. Convert once, on publication** (and not at each display, see the [GR491](#sources-inr-gr491) tab), for example on the command line:

```bash
# Photo: lossy AVIF and WebP
avifenc -q 60 photo.jpg photo.avif
cwebp -q 75 photo.jpg -o photo.webp

# Illustration with flat colours: lossless WebP
cwebp -lossless diagram.png -o diagram.webp

# SVG: removal of unnecessary metadata
npx svgo logo.svg
```

Without a command line, [Squoosh](https://squoosh.app/), an open source web application from Google Chrome Labs, does the same conversion in the browser: AVIF, WebP and JPEG XL, as well as MozJPEG and OxiPNG for the fallback formats. According to the [project's README](https://github.com/GoogleChromeLabs/squoosh), images are processed locally, without being sent to a server; the site does however use Google Analytics. Using it to adjust quality, image by image, comes under [criterion 5.2](../5-2_compression-images/#complement-mise-en-oeuvre).

For a static site, the generator can take care of it at build time. With Hugo, for example, a single line produces a resized WebP version, cached between two builds:

```go-html-template
{{ $photo := resources.Get "images/photo.jpg" }}
{{ $webp := $photo.Resize "800x webp q75" }}
<img src="{{ $webp.RelPermalink }}" width="{{ $webp.Width }}" height="{{ $webp.Height }}" alt="…">
```

**3. Offer several formats with `<picture>`.** The browser takes the first format it can display and only downloads that one:

```html
<picture>
  <source srcset="photo.avif" type="image/avif">
  <source srcset="photo.webp" type="image/webp">
  <img src="photo.jpg" alt="…" width="800" height="533" loading="lazy">
</picture>
```

**4. Check the 75% threshold**, page by page. First scroll to the bottom of the page: an image that is lazy-loaded is only counted once it has loaded. In the console of the developer tools, this script counts the raster images actually displayed and the share served in an efficient format:

```js
const raster = [...document.images]
  .map((img) => img.currentSrc)
  .filter((src) => src && !src.startsWith('data:') && !/\.svg(\?|$)/i.test(src));
const efficient = raster.filter((src) => /\.(webp|avif|jxl)(\?|$)/i.test(src));
console.log(`${efficient.length} / ${raster.length} raster images in an efficient format`,
  `(${Math.round((100 * efficient.length) / raster.length)}%)`);
```

The `currentSrc` property gives the file actually chosen by the browser in a `<picture>`. The script relies on the file extension. Yet an image service like the one in Next.js (`/_next/image?url=photo.jpg…`), or a CDN that chooses the format based on the `Accept` header, may serve WebP under a .jpg address. The **Type** column of the **Network** tab, with the **Img** filter, gives the format actually received; it also lists CSS background images, which the script does not count.

**5. Document in the declaration** the formats chosen for each type of image, the fallback and the share measured. For example: “Photos in AVIF with a JPEG fallback, illustrations in lossless WebP, icons in SVG. On the 5 most visited pages, 46 out of 50 raster images (92%) are served in AVIF or WebP (measured on 13 December 2026).”

{{% /tab %}}

{{% tab tabName="Browser compatibility" id="Compatibilité des navigateurs" %}}

Occupation(s) concerned: Developer, Software architect

The three formats mentioned by the RGESN are not all supported in the same way. According to [Can I use](https://caniuse.com/) data consulted on 13 December 2026, as a share of browsers used worldwide:

| Format | Full support | Comment |
|---|---:|---|
| [WebP](https://caniuse.com/webp) | 97.22% | Can be used on its own in most cases |
| [AVIF](https://caniuse.com/avif) | 96.58% | Provide a fallback (WebP or JPEG) for older browsers |
| [JPEG XL](https://caniuse.com/jpegxl) | 62.53% (+ 15.2% partial) | Recently added to Chrome and Firefox; not yet supported by Edge or Samsung Internet. Fallback essential |

The RGESN mentions JPEG XL on a par with WebP and AVIF, but in December 2026, a service that used only JPEG XL would show missing images to a significant share of its users. This is the case for which the testing methods explicitly provide for validation “in two formats”.

This fallback ties in with [criterion 2.4](../../specifications/2-4_anciennes-versions-os/) (older OS and browser versions): a recent format without a fallback excludes precisely the users of the oldest devices. With the `<picture>` element, the browser only downloads **one** of the formats offered. Providing a fallback therefore costs recent browsers nothing in terms of transfer, only a little storage on the server side.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer

Criterion 5.1 has a direct match in [recommendation 2 of the Content family](https://gr491.isit-europe.org/en/?famille=contents&num_reco=2) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Reduce the footprint of static content”. Its criterion [“Have the images been compressed upstream in a format suitable for viewing?”](https://gr491.isit-europe.org/en/crit.php?id=2-contents-the-transmission-of-compressed-data-is-essential-8898dc) is classed as **essential**, with **High** priority. Its first test overlaps with the RGESN's two-format rule: “Does each image use a standard web format and offer an alternative for certain optimised formats that may not be available in all environments?”

Its details add a qualification that the RGESN does not address: “compression algorithms consume technical processing and intermediate storage resources. When compression is carried out at each request, the benefit of compression may disappear or even increase the impact.” Converting an image to AVIF or WebP must therefore be done **once**, on publication or at build time, and not at each display.

In the Frontend family, the criterion [“Have the different image formats available been evaluated to select only the most effective?”](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-digital-services-use-images-for-illustration-or-f902bc), also with **High** priority, suggests an indicator that is easy to track: “What is the total volume of the service's images?”

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have two factsheets explicitly labelled “RGESN 5.1”, both rated **4/5** for environmental impact and **4/5** for priority.

[**RWEB 0038 — “Avoid using raster images for the interface”**](https://rweb.greenit.fr/en/fiches/RWEB_0038-avoid-using-raster-images-for-the-interface) starts from the first line of the RGESN's “Implementation” section, the vector format, and takes it further: even before SVG, it recommends replacing interface images with CSS styles or glyphs, so that users have no additional resource to download. Its example quantifies the difference for an image of 198 × 198 pixels:

| Format | Weight |
|---|---:|
| Uncompressed raster | 118 KB |
| JPEG (90% compression) | 6.5 KB |
| PNG | 3.8 KB |
| Minified SVG | 0.7 KB |

Validation rule: at most **5** raster images per URL tested, for the interface.

[**RWEB 0049 — “Optimize images”**](https://rweb.greenit.fr/en/fiches/RWEB_0049-optimize-images) deals with raster images. It gives an order of magnitude between formats: on average, a .webp image is 30% lighter than a .jpg or .png image but 20% heavier than an .avif image. It also shows how to offer two formats with the `<picture>` element, leaving the choice to the browser.

A third factsheet, [**RWEB 0100 — “Optimize vector images”**](https://rweb.greenit.fr/en/fiches/RWEB_0100-optimize-vector-images), not linked to the RGESN, points out that SVG is not light by nature. Files exported from drawing software often contain metadata that is unnecessary for display, which tools such as SVGO remove.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 5.1 in its section [**7.1 Images**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). It recalls what is at stake: according to the HTTP Archive data it quotes, images accounted in 2022 for “on average 44% of the size of a webpage”.

The guide adds two useful qualifications to the choice of format:
- **SVG is not always the lightest**: “If an .svg file is very complex, it can end up being heavier than a .png file, so testing is important in order to make the most appropriate choice.”
- **WebP or AVIF?** The guide quantifies the impact of a poorly supported format: “In April 2025, at least 1.12% of the French population did not have a browser version supporting the AVIF format”, i.e. “more than 570,000 people”, compared with “only 0.35%” for WebP. Hence its recommendation: use WebP “if you do not have the technical skills to provide a backup for AVIF”.

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French) draws the same rule from it: “if you choose the AVIF or JPEG XL format, the digital service will have to encode its images in a second format to support web browsers that do not yet support these formats (fallback in JPEG / PNG or WebP)”.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer

The guideline [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026), also mentioned under [criterion 5.2](../5-2_compression-images/#sources-w3c-web-sustainability-guidelines), covers 5.1 in its **Optimized media** success criterion: “Use widely supported, efficient formats that enable native presentation or playback where possible.” Its code example is a `<picture>` element that offers AVIF, then WebP, with a JPEG as a last resort: the pattern in step 3 of the [“Implementation”](#complement-mise-en-oeuvre) tab.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks this criterion **“Validated”**: “Most images are in svg and webp format. Some are in PNG but they are very light, between 1 and 4 KB.” The justification combines the two levers of the criterion: vector (SVG) when possible, an efficient raster format (WebP) otherwise. The few remaining PNGs do not call the validation into question, since the threshold applies to the **proportion** of images (more than 75%) and not to their weight.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks it **“Not applicable”**: “The only images used are the logos and banners loaded once (SPA-type web product), whose transferred data weight is less than 40 KB.” However, the RGESN only allows non-applicability if the service “does not use raster graphics”. If these logos and banners are raster images, the criterion applies strictly speaking. Their low weight justifies not making them a priority, not declaring the criterion not applicable.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validated”**: “By default, images are offered in WebP or SVG format.” Yet its home page serves 11 images in JPEG, even when the browser states that it accepts AVIF and WebP (recorded on 13 December 2026): below the 75% threshold, the criterion is not validated. Its header image is available in several widths, with nothing between 1,720 and 2,500 pixels. A 1,920-pixel screen therefore loads the 4.7 MB original, compared with 628 KB for the 1,720-pixel variant: this is the scope of [criterion 5.2](../5-2_compression-images/).

Two sites also mentioned under [criterion 4.15](../../ux-ui/4-15_controle-usages/) apply the two-format rule (observed on 13 December 2026). [Niji](https://www.niji.fr/en/) serves its photos in a `<picture>` in AVIF, then WebP, then JPEG as a last resort. The [Low-tech Lab](https://lowtechlab.org/en/news-blog) serves the photos in its articles in WebP, with a JPEG fallback; one of the three articles consulted, however, only has the WebP version.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer

- [criterion 4.7](../../ux-ui/4-7_choix-sobre-format/) (choice of the leanest format): it comes before 5.1 and asks whether text would be enough instead of the image;
- [criterion 4.6](../../ux-ui/4-6_contenu-porteur-information/) (informative video, audio and animated content): for an animated image, it first asks whether the animation conveys information;
- [criterion 5.2](../5-2_compression-images/) (suitable compression level): 5.1 chooses the format, 5.2 adjusts the quality and size. A photo in AVIF that is 4,000 pixels wide remains heavier than a JPEG resized to its display size: the [Designers Éthiques](../5-2_compression-images/#sources-designers-ethiques) example goes from 1.4 MB to 72 KB;
- [criterion 2.4](../../specifications/2-4_anciennes-versions-os/) (older OS and browser versions): the two-format rule follows from it (see the [“Browser compatibility”](#complement-compatibilite-des-navigateurs) tab).

{{% /tab %}}
{{< /tabs >}}
