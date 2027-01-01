---
weight: 700
title: "5.7 - File format suited to each document"
description: "RGESN criterion 5.7: choose the format suited to the use (HTML, PDF, vector), compress documents at the source without losing their accessibility and document the compression strategy."
icon: "description"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a file format adapted to each document’s content and context of use?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Content |
| **Criterion** | 5.7 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service is not based on the use of files |
| **Occupations concerned** | Developer, IT Manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.7/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce the size of files uploaded by users.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Adjust document compression settings to generate smaller file sizes.

Consider the specific needs of the content and context of use to determine the most appropriate file format. Example: use a vector image if it is more appropriate than a raster image (or bitmap images), which is made up of pixels.

In particular, use a file format that is optimised for online viewing, when the document is intended to be viewed online.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Assess the document’s size based on its content. The criterion is validated if the documents used for the digital service’s operation are compressed to reduce their size and adapt to the viewing and use context and to the content. The document compression strategy must be documented and auditable by a third party, for instance by being detailed in the digital service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer

**1. Choose the format according to the use**, before compressing:

| Use of the document | Preferred format | Why |
|---|---|---|
| Read online (guide, news, report) | HTML page, PDF as an option | Responsive, accessible, indexed, updated without a new file |
| Printed, filled in or signed (form, contract) | Tagged and linearised PDF | Fixed layout, accessible if tagged |
| Data (table of figures) | CSV or ODS | Reusable, much lighter than a table in a PDF |
| Diagram, logo, simple illustration | Vector (SVG, word processor shapes) | A few hundred bytes, sharp at any size |

**2. Adjust compression on export**, in the tool that produces the document. With LibreOffice, on the command line (tested with LibreOffice 26.2):

```bash
soffice --headless --convert-to 'pdf:writer_pdf_Export:{
  "UseTaggedPDF":{"type":"boolean","value":"true"},
  "ReduceImageResolution":{"type":"boolean","value":"true"},
  "MaxImageResolution":{"type":"long","value":"150"},
  "Quality":{"type":"long","value":"75"}}' report.odt
```

- **`UseTaggedPDF`** produces a tagged, and therefore accessible, PDF. It is already the default value in LibreOffice 26.2.
- **`MaxImageResolution`** reduces images to 150 ppi, instead of 300 by default. 150 ppi are enough for the screen and for everyday printing; 300 ppi are only justified for high-quality printing.
- **`Quality`** sets the JPEG compression of photos (90 by default).

On a test document containing a full-page image, these settings take the PDF from 136 KB to 63 KB, while keeping it tagged. In the interface, the same options are found in **File > Export As > Export as PDF**. In Word, image resolution is set in **File > Options > Advanced**, under “Image Size and Quality”; according to [Microsoft](https://support.microsoft.com/fr-fr/office/r%C3%A9duire-la-taille-de-fichier-de-vos-images-dans-microsoft-office-8db7211c-d958-457c-babd-194109eb9535), the default image resolution in Microsoft 365 is 220 ppi.

**3. Optimise and linearise without loss** with [qpdf](https://qpdf.readthedocs.io/), free software:

```bash
qpdf --linearize --object-streams=generate --recompress-flate report.pdf report-web.pdf
```

`--linearize` organises the file for online display; `--object-streams=generate` and `--recompress-flate` compress its internal structure better. The images, text and tags do not change (−16% on the RGESN PDF).

**4. Check** with `pdfinfo` and `pdfimages`, from the free Poppler suite:

```bash
pdfinfo report-web.pdf | grep -E 'Tagged|Optimized|File size'
pdfimages -list report-web.pdf
```

`Tagged: yes` confirms that the tags have been kept, `Optimized: yes` that the file is linearised. The `x-ppi` column of `pdfimages` points out images with excessive resolution; if the same image appears on several lines with the same object number, it is only stored once.

**5. Offer a link rather than an embedded document** (factsheet [RWEB 0033](#sources-rweb-greenit), [W3C](#sources-w3c-web-sustainability-guidelines)): no `<iframe>` or `<embed>` that downloads the PDF each time the page is displayed. The link states the format and weight (see [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/)), and the browser opens the PDF in its own viewer if the user clicks.

**6. Document in the declaration** the strategy, as the testing methods require (“documented and auditable by a third party”). For example: “Content intended to be read online is published in HTML. PDFs are exported from LibreOffice, tagged, with images limited to 150 ppi and a JPEG quality of 75, then linearised with qpdf. Figures are offered in CSV.”

{{% /tab %}}

{{% tab tabName="Compression and accessibility" id="Compression et accessibilité" %}}

Occupation(s) concerned: Developer, IT Manager

To compare the tools, the RGESN PDF itself ([version of May 2024](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf) in French, 131 pages, produced with Word 2019) was processed on 20 October 2026 with Ghostscript 10.06 and qpdf 12.4:

| Processing | Weight | Gain | Tagged (accessible) | Linearised (fast display) |
|---|---:|---:|---|---|
| Original | 4.18 MB | — | Yes | No |
| Ghostscript, `/printer` setting | 3.85 MB | 8% | **No** | Yes |
| Ghostscript, `/ebook` setting | 3.82 MB | 9% | **No** | Yes |
| Ghostscript, `/screen` setting | 1.84 MB | 56% | **No** | Yes |
| qpdf, lossless | 3.49 MB | 16% | Yes | Yes |

Three observations:
- **Ghostscript removes the tags.** All three settings produce an untagged PDF: the structure that allows a screen reader to read the headings, lists and tables in order disappears. For a French public service, which is subject to the RGAA accessibility standard, this is a regression.
- **Strong compression degrades images.** The `/screen` setting halves the weight by reducing images to 72 ppi: they become blurred and noisy as soon as you zoom in. The `/ebook` and `/printer` settings gain little, because the images in this document, at 200 ppi, are already close to their target.
- **qpdf optimises without loss.** It reorganises the file, compresses its internal structure better and linearises it, without touching the images or the tags.

The lesson: image compression is set **at the source**, when exporting from the word processor, which produces a tagged PDF. A tool that rewrites the whole PDF should only be used on a document whose accessibility has been checked afterwards.

**Linearised** refers to a PDF organised for online display (“Fast Web View”): the first page can be displayed before the download is finished. This is the meaning of the RGESN's “file format that is optimised for online viewing”, when the document remains a PDF.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer

The [GR491](https://gr491.isit-europe.org/en/) (INR) devotes an **essential** criterion to the subject in [recommendation 5 of the Content family](https://gr491.isit-europe.org/en/?famille=contents&num_reco=5), with **High** priority: [“Are the documents to download compressed, optimized and accessible?”](https://gr491.isit-europe.org/en/crit.php?id=5-contents-the-documents-available-to-the-user-in-f4269e) Its tests: “Are all your documents compressed?” and “Are the sizes and formats of the files known to the user before the download?” Its evaluation rule gives a simple indicator: “Compressed documents / Available documents”.

The word **accessible** matters. Poorly chosen compression can remove the tags that make a PDF readable by a screen reader (see the [“Compression and accessibility”](#complement-compression-et-accessibilite) tab).

The advice [“In the case of a long PDF document, is it possible to download it chapter by chapter?”](https://gr491.isit-europe.org/en/crit.php?id=5-contents-large-documents-are-rarely-read-completely-by-5e881c) starts from an observation: “Large documents are rarely read in full by users, or at least not all at once.” Its tests ask the right questions before producing a file:
- “Above what volume do you offer segmented downloading?”
- “Is a file to download essential and the best solution for the user, compared with an online version?”
- “Is a preview function, or a view in the browser, available?”

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have two factsheets explicitly labelled “RGESN 5.7”.

[**RWEB 0109 — on optimising PDFs**](https://rweb.greenit.fr/fr/fiches/RWEB_0109-optimiser-les-pdf) (in French) asks to check, before publishing online, the sampling and compression rate of the images, the embedded fonts and the resolution. For an annual report, it recommends highly compressed images with a maximum resolution of 72 dpi, including only the main fonts, and splitting the report into chapters. The value of 72 dpi applies to a document read on screen. For a document intended to be printed, it is too low: this is where the RGESN asks to adapt to the “context of use” (see the [“Compression and accessibility”](#complement-compression-et-accessibilite) tab).

[**RWEB 0033 — “Do not display documents within pages”**](https://rweb.greenit.fr/en/fiches/RWEB_0033-do-not-display-documents-within-pages) starts from a simple observation: each time the page is viewed, the file is downloaded in order to be displayed. It recommends a download link, so that only the users concerned download it. Its validation rule: **no** document displayed within content.

The factsheet [**RWEB 0108 — on compressing documents**](https://rweb.greenit.fr/fr/fiches/RWEB_0108-compresser-les-documents) (in French), also mentioned under [criterion 5.4](../5-4_compression-videos/), suggests compressing documents as ZIP files, unless compression brings no obvious gain. It is linked to criteria [5.2](../5-2_compression-images/), 5.4 and [5.6](../5-6_compression-audio/), not to 5.7. On the RGESN PDF itself, a ZIP archive saves 32%; but users then have to decompress it before reading the document, which the browser no longer displays directly. It is still preferable to optimise the PDF itself.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 5.7 in its section [**7.9 Documents**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger), also mentioned under [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/) for displaying the weight: “Compressing documents and choosing the format best-suited for their purpose would fulfill the recommendations of Criterion 5.7”.

On compression, the guide asks to avoid offering “‘high-quality’ documents to download” and points out that “in PowerPoint and in Keynote, there are options to compress and reduce the size of images and of the file as a whole”. It also mentions the online service iLovePDF for compressing PDFs. As noted under criterion 4.11, sending a document to an online service raises a data protection issue; the local tools in the [“Implementation”](#complement-mise-en-oeuvre) tab avoid it.

On format, the guide takes up the analysis by [Praticable](https://praticable.fr/publications/le-probleme-des-etudes) (in French) of PDF as a “cardboard format”: a PDF is “Not responsive which can make them uncomfortable to read on mobile”, “Not very accessible”, “Not indexed”, and is “Difficult to update”. Hence two pieces of advice:
- **Provide a summary** on the page, to avoid an unnecessary download;
- **Offer several versions** of the same document. The guide gives the example of a GreenIT.fr report available as a full PDF, an HTML page, a summary and an infographic.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer

The guideline [**“Reduce the impact of downloadable and physical documents”**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-impact-of-downloadable-and-physical-documents) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026), also mentioned under [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/) for displaying the weight, also covers most of criterion 5.7:
- **Optimized documents**: “Optimize and compress downloadable documents, provide them in accessible formats that suit different user needs, and choose open, widely supported formats (such as HTML) over proprietary file formats.”
- **Optimized delivery**: “When a document is reused, generate and store it once on the server so it can be reused efficiently”.
- **Labels and choice**: “Avoid embedding documents directly in pages; instead provide download or browser-view links.”

The first point combines, like the GR491, compression and **accessibility**, and mentions HTML as the reference format: this is the RGESN's “file format that is optimised for online viewing”. The second is about documents generated on demand (certificates, exports): produce them once and keep them, rather than regenerating them for each download. The third corresponds to step 5 of the [“Implementation”](#complement-mise-en-oeuvre) tab.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

**The framework itself.** The RGESN PDF (May 2024, 4.18 MB) illustrates the [“Implementation”](#rgesn-mise-en-oeuvre) section of its own criterion 5.7. According to `pdfimages`, its 11 full-page images at 200 ppi alone weigh 2.19 MB, i.e. **more than half the file**. The chapter pages, a gradient triangle and a short text, are saved as JPEG photos of 1,654 × 2,338 pixels (146 KB for the “Content” page). The same triangle, drawn in SVG, fits into **420 bytes**, with the text remaining text. This is exactly the RGESN's example: “use a vector image if it is more appropriate than a raster image”.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks the criterion **“Validated”**: “Document compression strategy: the Word file that the user can export is light (below 100 KB)”. The declaration gives the result, not the strategy itself (format, settings, tools), which the testing methods require to be “auditable by a third party”. The PDF of the declaration, compressed with iLovePDF according to its metadata, weighs 185 KB for 13 pages, but is not tagged.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks it **“Not validated”**: “The product generates light PDF reports. But no strategy has been defined yet.” Light files are not enough: the testing methods ask for a documented strategy.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark it **“Not applicable”** (assessment of 28 May 2024), although they validate [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/#plus-loin-retours-dexperience) by displaying the weight of their downloadable files. The criterion would only be “N/A” if the service offered no files.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer

- [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (file weight and formats): 4.11 asks for the weight and format to be **announced**, 5.7 for them to be **reduced**. 4.11 also covers the compression of PDFs **uploaded** by users, with the measured case of Territoires en Transitions;
- [criterion 4.7](../../ux-ui/4-7_choix-sobre-format/) (choice of the leanest format): before choosing the format of a file, ask whether a file is necessary;
- criteria [5.1](../5-1_format-images/) and [5.2](../5-2_compression-images/) (image format and compression): the images in a document follow the same rules as those on a page, vector when possible and a resolution suited to the display;
- [criterion 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (high-impact features): a document export generated on demand is one of them;
- [criterion 5.8](../5-8_archivage-suppression/) (archiving and deleting obsolete content): the lightest document is still the one that was removed when it was no longer useful.

{{% /tab %}}
{{< /tabs >}}
