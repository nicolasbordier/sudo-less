---
weight: 200
title: "5.2 - Compression level suited to each image"
description: "RGESN criterion 5.2: resize images, adjust their compression quality according to how they look rather than with a fixed value, offer several resolutions and document the quality policy."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service contain images whose level of compression is adapted to the content and the viewing context?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Content |
| **Criterion** | 5.2 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not use raster graphics (or bitmap images) |
| **Occupations concerned** | Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce the file size of images uploaded by users by increasing the level of compression (and thereby slightly degrading the quality) and/or by offering multiple resolutions.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

When generating a raster image, lossy compression (this is the JPEG compression mode), compression to a quality of 70 (JPEG), 72 (WebP) or 56 (AVIF) may be visually acceptable.

Table for the approximate conversion of the compression quality settings between JPEG, WebP and AVIF: (source: [industrialempathy.com](https://www.industrialempathy.com/posts/avif-webp-quality-settings/))

| JPEG | WebP (lossy compression) | AVIF (lossy compression) |
|---:|---:|---:|
| 50 (Low quality) | 55 | 48 |
| 60 | 64 | 51 |
| 70 | 72 | 56 |
| 80 (high quality) | 82 | 64 |

Lossless compression formats (PNG, WebP in lossless compression mode, JPEG XL in lossless compression mode) do not have quality settings, as compression does not degrade image quality. It is, however, possible to significantly reduce the size by reducing the image’s colour palette before compression.

Multiple resolutions can be appropriate, via the "srcset" and "sizes" attributes, to automatically adapt to the resolution of the device from which the site is accessed. It is nevertheless important to ensure that this does not prevent the site from being responsive.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Assess the quality and file size of raster images displayed on different types of devices.

For lossy compression mode, document the quality setting policy when generating or converting images in the Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer

**1. Resize first.** This is the most important lever (see the [Designers Éthiques](#sources-designers-ethiques) tab). No image should be wider than its largest display size, multiplied if necessary by the target screen density.

**2. Adjust the quality according to how the image looks, with [Squoosh](https://squoosh.app/).** Squoosh, also mentioned under [criterion 5.1](../5-1_format-images/), displays the original and the compressed image side by side, with a comparison slider and the resulting weight shown live. Rather than applying a fixed value, look for the lowest quality that remains visually acceptable for each image:
1. Open the image and **resize it** in Squoosh to its actual display size. Compression defects can only be judged at this size: enlarged, they always look worse.
2. Choose the format (AVIF or WebP) and start from the RGESN's reference value (56 in AVIF, 72 in WebP).
3. Lower the quality gradually while watching the most sensitive areas: **faces, text, sky gradients, sharp edges**. This is where defects appear first (flat patches forming, smudges around edges).
4. As soon as a defect becomes visible, go back up by one or two notches, and note the value and weight obtained.

For an illustration with flat colours or a screenshot with lossless compression, Squoosh's **“Reduce palette”** option applies the palette reduction recommended by the RGESN for lossless formats.

**3. Calibrate, then automate.** Adjusting each image by hand is best kept for important visuals (banner, home page). For the rest, calibrate once per **category of images**:
- choose 3 to 5 representative images from each category (photos of people, landscapes, screenshots with text, illustrations…);
- find their quality with Squoosh as above;
- use the value of the most demanding image for the category, then apply it automatically during conversion.

This gives a **quality policy** specific to the service, which directly meets the documentation requirement of the testing methods. For example, to be adapted:

| Category | Format | Quality chosen | Maximum size |
|---|---|---:|---:|
| Illustrative photos | AVIF (WebP fallback) | to be calibrated (RGESN reference: 56) | 1,200 px |
| Product photos (“contractual”) | AVIF (WebP fallback) | to be calibrated, higher | 1,600 px |
| Screenshots with text | Lossless WebP, reduced palette | — | 1,200 px |

**4. Produce several resolutions at build time**, and not on demand (see the [GR491](#sources-inr-gr491) tab). With Hugo, for example:

```go-html-template
{{ $photo := resources.Get "images/photo.jpg" }}
{{ $small := $photo.Resize "480x webp q72" }}
{{ $large := $photo.Resize "960x webp q72" }}
<img src="{{ $small.RelPermalink }}"
     srcset="{{ $small.RelPermalink }} 480w, {{ $large.RelPermalink }} 960w"
     sizes="(min-width: 60rem) 960px, 100vw"
     width="{{ $small.Width }}" height="{{ $small.Height }}" alt="…">
```

The quality (`q72` here) is the one resulting from the calibration. Thanks to `srcset` and `sizes`, the browser itself chooses the version suited to the display width and the screen density. The image remains fluid: responsive design is not affected.

**5. Check on different devices**, as the testing methods require. In the developer tools, the device emulation mode can simulate a mobile phone. Hovering over an image in the **Elements** tab lets you compare its displayed size (*rendered size*) with its actual size (*intrinsic size*): a large gap indicates an image that is too big for its display. A final check on a real smartphone is still useful for judging how it looks.

**6. Document in the declaration** the quality policy from step 3, as the testing methods require. For example: “Photos in AVIF quality 52 (WebP fallback 70), at most 1,200 pixels wide, available in 480 and 960 pixels; screenshots in lossless WebP. Rendering checked on mobile and desktop on 13 December 2026.”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer

Criterion 5.2 extends the [essential criterion of the GR491](https://gr491.isit-europe.org/en/crit.php?id=2-contents-the-transmission-of-compressed-data-is-essential-8898dc) also mentioned under [criterion 5.1](../5-1_format-images/), whose second test is precisely about compression: “Does each image use a degree of compression suited to how the image is rendered on the digital service?”

Two criteria in [recommendation 9 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) (“Implement technical solutions with the lowest impact”) provide useful details:
- [“Is the definition of the image reduced and adapted to its objective (illustration, contractual, ...)?”](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-illustrative-images-and-images-that-carry-more-01ef1a). This criterion distinguishes images according to their role: “Illustrative images and images that carry more contractual information, such as the image of a product, do not have the same needs in terms of quality.” A single quality value for the whole service does not take this difference into account.
- [“Are image resizing processed upstream and statically (server side)?”](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-services-use-multiple-sizes-of-the-same-91e489), with **High** priority: resizing “carried out on demand generates processing loads and intermediate files that introduce energy losses with each request”. The different sizes offered in a `srcset` must therefore be produced once, in advance.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have no image factsheet labelled “RGESN 5.2”, but the factsheet [**RWEB 0048 — “Avoid resizing images in the browser”**](https://rweb.greenit.fr/en/fiches/RWEB_0048-avoid-resizing-images-in-the-browser), rated **4/5** for environmental impact and **5/5** for priority, covers the second lever of the criterion: multiple resolutions. It starts from a simple principle: the display size of an image in the browser must be as close as possible to that of the image file downloaded.

Its example shows what is at stake: an image of 350 × 300 pixels in PNG weighs 41 KB; displayed as a thumbnail at 70 × 60 pixels, it still weighs 41 KB, when it should not exceed 3 KB. The factsheet recommends properly defining the `srcset` attribute or the sources so that each type of device uses a version of the image suited to the size and resolution of its screen.

Its validation rule gives a numerical threshold that the RGESN does not set: the kilobytes downloaded unnecessarily must remain **less than or equal to 5% of the total**.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 5.2 in its section [**7.1 Images**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). It breaks down the optimisation of a photo of 2800 × 3823 pixels, step by step:

| Step | Size | Weight |
|---|---|---:|
| Original photo | 2800 × 3823 px | 1.4 MB |
| After resizing | 640 × 874 px | 123 KB |
| After resizing and 70% quality | 640 × 874 px | 90 KB |
| After resizing, quality and compression | 640 × 874 px | 72 KB |

**Resizing** alone provides more than 90% of the gain. The guide points out that a photo that has not been resized is often “between 2,000 and 4,000 pixels in width”, only to be displayed “at about 700 to 800 pixels in width”.

The guide also warns against a common practice on ecodesigned sites, *dithering*: “not all will result in a drop” in weight, and this effect “can get in the way of easy comprehension and interpretation for people with visual impairments”.

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French) distorts the RGESN's value: “It is estimated that a JPEG can be compressed by 70%”. The RGESN refers to a quality setting of 70%, not to a file made 70% lighter.

{{% /tab %}}

{{% tab tabName="Where do the reference values come from?" id="D'où viennent les valeurs de référence ?" %}}

Occupation(s) concerned: Developer

The values in the table of the [“Implementation”](#rgesn-mise-en-oeuvre) section (70% in JPEG, 72% in WebP, 56% in AVIF) come from an [article by Malte Ubl published in February 2021](https://www.industrialempathy.com/posts/avif-webp-quality-settings/). Its method explains both their value and their limits:
- the author encoded JPEG, AVIF and WebP images at many quality levels, then measured how much they differed visually from the original with the **dssim** tool;
- for each JPEG quality, the author chose the AVIF and WebP quality that produces **the same visual difference**. The table therefore establishes an **equivalence** between formats, not an ideal quality;
- the data comes from **only 4 images** (a landscape, a person, flowers, architecture), encoded with the sharp library.

The author says so directly: “Results with different encoders may vary”, and the sample images “may not be representative for the images on your website and you may require different encoding settings”.

These values are a good **starting point**, particularly for converting a known JPEG quality to WebP or AVIF. They do not replace an adjustment based on the service's own images, especially as the GR491 points out that an illustration and a product photo do not have the same needs. This is the approach suggested in the [“Implementation”](#complement-mise-en-oeuvre) tab.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Software architect

The guideline [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026), also mentioned under criteria [4.6](../../ux-ui/4-6_contenu-porteur-information/), [4.7](../../ux-ui/4-7_choix-sobre-format/) and [4.12](../../ux-ui/4-12_impacts-fonctionnalites/), covers both sides of criterion 5.2:
- **Optimized media**: “Resize, optimize, and compress media for different screen sizes, devices, and user needs.”
- **Media management and use**: “Create a media management and usage policy. Include guidance on compression, rendering performance, file formats, data retention, storage, review, and deletion.”

The second success criterion echoes the RGESN's documentation requirement (“document the quality setting policy … in the Ecodesign declaration of conformity”), but with a broader scope. The W3C asks for a written policy for **all** media, which also covers retention and deletion. This last point ties in with [criterion 5.8](../5-8_archivage-suppression/) of the RGESN (archiving and deleting obsolete content).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks this criterion **“Validated”**, with two elements:
- “Multiple resolutions available: some images are removed in the mobile view as they would lose visibility.” For an image that would not be readable on a small screen, the best mobile resolution is sometimes no image at all.
- “Quality setting policy when saving images: N/A for user input, yes for static images.” The declaration distinguishes the service's own images, whose quality is controlled, from the images sent by users, which are not reprocessed. However, it states that a policy exists without giving its values. Publishing the table for this policy (format, quality, maximum size), as in the [“Implementation”](#complement-mise-en-oeuvre) tab, would make the declaration verifiable.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks it **“Not applicable”**, with the justification and reservation given under [criterion 5.1](../5-1_format-images/#plus-loin-retours-dexperience): non-applicability is only allowed if the service uses no raster images.

On the website of [Niji](https://www.niji.fr/en/), also mentioned under criteria [4.15](../../ux-ui/4-15_controle-usages/) and [5.1](../5-1_format-images/), each photo on the home page is offered in two widths (375 and 768 pixels) in each of the three formats (AVIF, WebP, JPEG), with a `sizes` attribute that lets the browser choose (observed on 20 October 2026).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer

- [criterion 5.1](../5-1_format-images/) (suitable file format): 5.1 chooses the **format**, 5.2 adjusts the **size** and the **quality**. The two add up: a good format with the wrong dimensions remains heavy, and so does good compression in an old format;
- [criterion 2.5](../../specifications/2-5_terminaux-affichage/) (display devices): multiple resolutions are its application to images;
- [criterion 6.4](../../frontend/6-4_dimensions-images/) (image dimensions): it details `srcset` and `sizes`, screen density and the resizing of images sent by contributors;
- [criterion 4.15](../../ux-ui/4-15_controle-usages/) (control of usage): stronger compression can be part of an energy-saving mode;
- [criterion 6.3](../../frontend/6-3_compression-ressources/) (compression of transferred resources): its [“Implementation”](../../frontend/6-3_compression-ressources/#rgesn-mise-en-oeuvre) tab asks for it not to be confused with 5.2. It covers the compression of text files during transfer (gzip, Brotli): a JPEG or WebP image gains nothing from it, whereas an SVG image, which is a text file, comes under it.

{{% /tab %}}
{{< /tabs >}}
