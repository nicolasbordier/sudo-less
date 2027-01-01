---
weight: 1100
title: "4.11 - Information on expected file size and formats"
description: "RGESN criterion 4.11: why and how to display the size and format of files to download, and set proportionate limits on uploaded files, before any transfer."
icon: "upload_file"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## Does the digital service inform users pre-transfer of the expected file size and formats?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.11 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service is not based on client/server file transfers as part of a form |
| **Occupations concerned** | UX/UI designer, Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.11/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Limit the exchange of large files between clients and servers by informing the user of the expected requirements.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

- **Downloaded files**: Clearly indicate to the user, at least for files larger than 10 MB and before transfer, the expected file sizes and formats: file type, maximum image size, etc.
- **Uploaded files**: A form cannot be submitted if the indicated requirements of file size and format are not met. However, the imposed limit must take all uses into account, including those requiring the transfer of large files, as blocking the user's digital process would be counterproductive. It is also important to support new file formats (e.g., WebP and AVIF images in addition to JPEG and PNG images) to avoid forcing the user to go through a counterproductive conversion step. It should be noted that the limitations must be defined in a proportionate manner to avoid having a negative side effect on the service’s accessibility, taking target users into account.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if:

- **Downloaded files**: information about the service’s expected file sizes and formats is correctly displayed to the user before the transfer, at least for files larger than 10 MB. One way to test this may be to check the information displayed pre-file transfer with different file types and sizes.
- **Uploaded files**: caps on file size and formats are implemented and clearly displayed to the digital service’s users (except in specific situations where such limitations would hinder the use of the service). Monitor implementation by verifying that file size and format limits are specified and then properly applied when submitting the form.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. Take stock of the files exchanged**, in both directions. For example, for a fictional service:

| File | Direction | Size | Information displayed before the transfer |
|---|---|---|---|
| Annual report | download | 4.2 MB | “PDF – 4.2 MB” in the link |
| Data export | download | up to 85 MB | estimated size ([criterion 4.12](../4-12_impacts-fonctionnalites/)) |
| Proof of address | upload | 5 MB at most | accepted formats and maximum size under the field |

**2. Download: write the size and format in the link**, without an additional request (see the [DSFR](#sources-systeme-de-design-de-letat-dsfr) tab):

```html
<a href="/docs/annual-report-2025.pdf" download>
  Download the 2025 annual report
  <span>PDF – 4.2 MB</span>
</a>
```

**3. Upload: state the limits, then check the file as soon as it is chosen**, before anything is sent:

```html
<label for="proof">Proof of address</label>
<p id="proof-help">
  Accepted formats: PDF, JPEG, PNG, WebP or AVIF. Maximum size: 5 MB.
</p>
<input id="proof" name="proof" type="file" required
       accept=".pdf,.jpg,.jpeg,.png,.webp,.avif"
       aria-describedby="proof-help proof-error">
<p id="proof-error"></p>
```

```js
const MAX_SIZE = 5 * 1024 * 1024; // 5 MB
const EXTENSIONS = ['pdf', 'jpg', 'jpeg', 'png', 'webp', 'avif'];
const field = document.querySelector('#proof');
const error = document.querySelector('#proof-error');

field.addEventListener('change', () => {
  const file = field.files[0];
  let message = '';
  if (file) {
    const extension = file.name.split('.').pop().toLowerCase();
    if (!EXTENSIONS.includes(extension)) {
      message = 'This format is not accepted. Accepted formats: PDF, JPEG, PNG, WebP or AVIF.';
    } else if (file.size > MAX_SIZE) {
      const size = (file.size / 1024 / 1024).toFixed(1);
      message = `This file is ${size} MB. The maximum size is 5 MB.`;
    }
  }
  field.setCustomValidity(message);
  field.setAttribute('aria-invalid', String(message !== ''));
  error.textContent = message;
});
```

- The help text is visible before the file is chosen, as the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require (“clearly displayed to the digital service’s users”), and linked to the field by `aria-describedby`, as under [criterion 4.10](../4-10_format-saisie/).
- `accept` only filters the file picker: the user can choose “All files”. The JavaScript check is still necessary.
- `file.size` is known as soon as the file is selected: a file that is too large is flagged **before** being sent.
- `setCustomValidity()` makes the field invalid, so the browser blocks submission: “A form cannot be submitted if the indicated requirements of file size and format are not met”. With `novalidate`, as in factsheet [4.10](../4-10_format-saisie/#complement-mise-en-oeuvre), it no longer blocks anything: add the script from that factsheet, which checks each field on submission and displays this message.
- WebP and AVIF are in the list: this is the support for “new file formats” requested by the RGESN.

**4. Choose a proportionate limit, and also apply it on the server.** A photo taken with a smartphone often weighs several megabytes: a limit of 1 MB would force many users to reduce their photo, the “counterproductive” step that the RGESN asks to avoid. If the image is then displayed at a small size, it is better to reduce it automatically than to refuse it. The server applies the same limit, because the browser check can be bypassed, for example with Nginx:

```nginx
client_max_body_size 5m;
```

It also checks the **actual type** of the file, based on its content, rather than its extension.

**5. Document in the declaration** the files concerned and the information displayed. For example: “Downloadable documents state their format and size in the link. The proof of address upload states the accepted formats and the 5 MB limit, which is checked before sending.”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Software architect

Criterion 4.11 has a direct match in [recommendation 7 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) of the [GR491](https://gr491.isit-europe.org/en/) (INR), three criteria of which, in the “transfers” category, cover the upload side:
- [“Do you inform users of the size constraints and accepted file format?”](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-front-end-operations-may-require-file-transfers-between-f3484f), with **High** priority and these tests: “Are the volumes and formats of files limited and shown to users?” and “What is the maximum size allowed?”;
- [“Do uploads only allow the list of authorized file types?”](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-files-transferred-by-the-user-generate-f0aaa8);
- [“Are the images to be uploaded properly resized and converted to a thin client-side format before transfer?”](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-image-transfers-introduce-peculiarities-related-to-the-1a93df)

Showing the accepted types and volumes makes it possible to “avoid transfer loads, storage and processing that would be doomed to failure”. And the cost of an uploaded file does not stop at its transfer: it “generates processing, exchange flows, storage space, redundancy to secure the data, backups”.

The third criterion goes further than the RGESN: rather than refusing an image that is too heavy, **resize and convert it in the browser** before sending. The GR491 itself points out the limitation: this processing “requires processing resources and intermediate storage space, and creates new files”.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 4.11 in its section [**7.9 Documents**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger), and covers both directions:
- **Download**: “Before a user downloads any file, they should see its size and format.” For a generated document, whose size is not known before the export, the guide suggests “an approximation of the size” (the average of previous exports, for instance), a case that the RGESN does not cover.
- **Upload**: “clearly display the highest authorized size and accepted formats” and “make it impossible to submit a form if the files do not fit the size and format requirements”.

The guide also suggests, if WebP is not supported, “informing the user in advance that only jpeg and png are accepted”. The RGESN goes further: it asks for WebP and AVIF to be **supported**, to spare users a conversion.

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French), also mentioned under criteria [4.9](../4-9_requetes-saisie-utilisateur/) and [4.10](../4-10_format-saisie/), gives a concrete order of magnitude under its **Documents** heading: “Limit the size of uploaded files: for example to 300 KB for a photo put online.”

{{% /tab %}}

{{% tab tabName="French State design system (DSFR)" id="Système de design de l'État (DSFR)" %}}

Occupation(s) concerned: Developer, UX/UI designer

For French public services, the [French State design system](https://www.systeme-de-design.gouv.fr/) (DSFR, in French) makes displaying the size and format mandatory. Its [“download link” variant](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/component/link/_part/doc/design/index.md) (in French) asks to “Systematically specify the format and size of the file”, in addition to “Preceding the name of the document with the word ‘Download’” and “Stating the language of the document if it is different from the language of the current page”.

The DSFR therefore goes further than the RGESN: it sets no threshold, whereas the RGESN only requires it “at least for files larger than 10 MB”. Its code looks like this:

```html
<a download="true" href="image.jpg" class="fr-link fr-link--download">
  Download the lorem ipsum document
  <span class="fr-link__detail">JPG – 61.88 KB</span>
</a>
```

The DSFR can also fill in this detail automatically with the `data-fr-assess-file` attribute. **Point to watch**: according to [its source code](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/core/script/assess/assess-file.js), the script sends a `HEAD` request to each file every time the page is displayed, for information that does not change. It is better to write the size into the page when it is published. In addition, the DSFR's former “File download” component has been [deprecated](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/component/download/_part/doc/index.md) (in French) in favour of this variant of the Link component.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Occupation(s) concerned: Developer, Software architect

The [ecodesign guide written by Gauthier Roussilhe and their team for ADEME](https://gauthierroussilhe.com/book/ademe/DOCS.html) (in French), the French agency for ecological transition, also mentioned under [criterion 4.8](../4-8_polices-caracteres/), devotes a whole factsheet to **managing uploaded documents**, based on the case of “Territoires en Transitions”. Advisers upload “supporting documents” to it, 90% of which are PDFs. The factsheet starts from an observation: “In the long run, storing supporting documents may account for the largest share of the service's weight”.

It sets a rule: “All files put online (uploaded) must be compressed (without losing legibility)”. The team measured the effect on all the documents uploaded by a local authority in 4 years (66 documents):

| | Before compression | After compression | Gain |
|---|---:|---:|---:|
| PDF (44 documents) | 132,101 KB | 58,764 KB | 56% |
| All (66 documents) | 143,490 KB | 70,153 KB | 51% |

Only the PDFs were compressed: the other formats (XLSX, DOCX, PPTX, JPEG) remained identical, so the whole gain comes from the PDFs. If compression is left to the users, the factsheet recommends explaining the approach “in the service's upload area”. This is the very place where criterion 4.11 asks for the size and format limits to be displayed.

**Point to watch**: the tools mentioned by the factsheet (I Love PDF, AvePDF, SmallPDF) are online services. Sending administrative documents to them raises a data protection issue. Local compression (Ghostscript, `qpdf`) or compression on the server side avoids entrusting these documents to a third party.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, UX/UI designer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover the download side in the guideline [**“Reduce the impact of downloadable and physical documents”**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-impact-of-downloadable-and-physical-documents), “Labels and choice” success criterion:
- “Show users the document name, format, size, and a short summary before download.”
- “Let users choose the most suitable format and language.”

The W3C adds the **name** of the document and a **short summary**, which often lets users know whether they need the document before downloading it. It also recommends offering several formats, for example an HTML version alongside the PDF.

For uploads, the guideline [**“Reduce data transfer with compression”**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) asks to “Compress media files such as images, video, and audio before uploading anywhere”, along the same lines as the third criterion mentioned in the [GR491](#sources-inr-gr491) tab.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks this criterion **“Validated”** for the download side: “The user can download the Word file corresponding to the order. The maximum size and the format are stated.” The order is generated on demand, and its exact size is not known in advance: stating a **maximum** size covers the case of generated documents, for which Designers Éthiques suggest an approximate size.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) also marks it **“Validated”**, while acknowledging a limitation: “The digital service limits the formats for uploading attachments, on the client side. But the information is not given directly to the user on the form.” The size is limited to 3 MB, and users are warned if their file is too large. They therefore only discover the limits after choosing their file, whereas the testing methods ask for them to be “clearly displayed” before the transfer. One line of help text under the field would be enough to correct this.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate it: “We are in the habit of stating the size and format of all the files that could be downloaded by the user” (assessment of 28 May 2024). The justification only covers the download side, without a verifiable example.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validation in progress”**, with this sole justification: “To be tested on pages allowing the user to transfer or download files.” The assessment has therefore not yet been carried out.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, UX/UI designer

- [criterion 4.10](../4-10_format-saisie/) (expected input format): the same logic, applied to files. A refused text costs a few kilobytes, a file refused after sending several megabytes;
- [criterion 4.7](../4-7_choix-sobre-format/) (leanest format): 4.7 chooses the format, 4.11 states its size;
- [criterion 4.12](../4-12_impacts-fonctionnalites/) (high-impact features): the same information, for an export or a high-quality video;
- [criterion 5.7](../../contenus/5-7_format-documents/) (document format): the compression of the documents themselves, with the factsheet [RWEB 0109 — on optimising PDFs](https://rweb.greenit.fr/fr/fiches/RWEB_0109-optimiser-les-pdf) (in French).

{{% /tab %}}
{{< /tabs >}}
