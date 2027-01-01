---
weight: 1200
title: "4.12 - Information on features with a high environmental impact"
description: "RGESN criterion 4.12: how to identify the most expensive features of a service (high-quality video, export, large download) and inform users before they use them, with sourced equivalences."
icon: "eco"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service flag features with significant environmental impacts to users?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.12 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service has no HMI |
| **Occupations concerned** | UX/UI designer, Developer, Software architect, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.12/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Make users aware of the environmental impacts of the most costly actions. Inform users in advance of the feature’s environmental impacts, when the latter is more costly than the rest of the service.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Inform users ahead of time for each feature of the service that is considered to have significant environmental impacts. For instance, for each downloadable file, "high quality" video, or resource-intensive media viewed, or for a long process, such as a data export, information about the size of the file or the time required for the operation is displayed to the user beforehand. If possible, offer a substitute feature with a lower impact (e.g. audio-only mode instead of watching a "high quality" video, see criterion 5.5). In the event that it is possible to add information concerning equivalences in terms of environmental impacts, be sure to specify the source and methodology, and to favour a multi-criteria approach (not only in terms of CO2 equivalent). The impact assessment described in criterion 1.5 can be used to identify features with significant environmental footprint.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Monitor implementation by verifying that features with a significant environmental impact are identified and reported to the user. This examination must be documented and can be audited by a third party: if possible, it should be reported in the Ecodesign declaration of conformity.

The criterion is validated if the service does not include features with a significant environmental impact or if environmental impact information is correctly displayed for the specific features identified as having significant consequences in terms of bandwidth, energy, or computing resource consumption. Adding an equivalence with environmental indicators in the information displayed to users is not required to validate the criterion.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. Identify the features concerned.** The [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require this examination to be “documented and [able to] be audited by a third party”. A simple table is enough, published if possible in the ecodesign declaration. For example, for a fictional service:

| Feature | Order of magnitude | Flagged? | Alternative offered |
|---|---|---|---|
| Viewing a page | ~1 MB | No (reference) | — |
| Conference video in 1080p | around 1 GB per hour | Yes | 480p version, audio only, transcript |
| Full data export | variable, up to 100 MB | Yes | Export filtered by period |

The features to flag are those that differ markedly from the normal use of the service. The [impact assessment in criterion 1.5](../../strategie/1-5_objectifs-environnementaux/) or a simple reading of the **Network** tab in the developer tools can be used to identify them.

**2. Inform before the action and offer an alternative.** For a video:

```html
<figure>
  <video controls preload="none" poster="conference.jpg">
    <source src="conference-480p.mp4" type="video/mp4">
  </video>
  <figcaption>
    Opening conference (1 h 12) – 480p video, about 350 MB.
    <a href="conference.mp3">Audio only (MP3, about 70 MB)</a> ·
    <a href="conference-transcript.html">Read the transcript</a>
  </figcaption>
</figure>
```

- **`preload="none"`**: nothing is downloaded before the user starts playback, so the information displayed does come before the transfer.
- **Estimated weight**: for a video or an audio file, weight ≈ bitrate × duration. A video encoded at about 650 kbit/s weighs about 350 MB for 1 h 12; an MP3 at 128 kbit/s, about 70 MB.
- **Alternatives**: the “audio-only” mode mentioned by the RGESN, and the transcript, which is also an accessibility requirement and whose difference in weight with video is recalled under [criterion 4.7](../4-7_choix-sobre-format/).

For an export:

```html
<button type="button" aria-describedby="export-info">
  Export all data (CSV)
</button>
<p id="export-info">
  File of about 85 MB, estimated preparation time of 2 minutes.
  For a lighter file, first filter the period to be exported.
</p>
```

The weight stated can be calculated from the number of rows to export or, as [Designers Éthiques](#sources-designers-ethiques) suggest, from the average of previous exports. The `aria-describedby` attribute makes screen readers read the information before the button is activated.

**3. Document in the declaration** the table from step 1 and the information displayed for each feature. For example: “Two features are flagged: the conference video (weight stated, audio and text versions offered) and the full export (estimated weight, filtered export offered). Examination repeated for each new feature.”

{{% /tab %}}

{{% tab tabName="Equivalences: sources and methodology" id="Équivalences : sources et méthodologie" %}}

Occupation(s) concerned: CSR/digital sustainability manager, UX/UI designer

Displaying an environmental equivalence (“this viewing is equivalent to X km by car”) is **optional** for validating the criterion. If you do so, the RGESN sets two requirements: specify **the source and methodology**, and favour a **multi-criteria approach**, not only the CO2 equivalent.

**Why the source and methodology matter.** Video streaming provides a well-known example. In 2019, a figure taken from a Shift Project report was widely quoted in the media: 1.6 kg of CO2 for half an hour of Netflix. In [an analysis published in December 2020](https://www.iea.org/commentaries/the-carbon-footprint-of-streaming-video-fact-checking-the-headlines), the International Energy Agency (IEA) estimates an hour of streaming at about **36 g of CO2** in 2019, i.e. an initial figure **about 90 times too high**. The IEA also notes that in June 2020 the Shift Project itself had corrected an error in the conversion between bits and bytes, which divided its estimate by eight. A figure without a source or methodology makes it impossible to spot this kind of discrepancy.

**A French public source.** On [Impact CO2](https://impactco2.fr/outils/usagenumerique) (in French), ADEME, the French agency for ecological transition, offers a calculator for the impact of digital uses (streaming, videoconferencing, emails) that quotes its source, ADEME's [Base Empreinte](https://base-empreinte.ademe.fr/) (in French). It therefore meets the first requirement. It does not meet the second: it only displays one indicator, emissions in CO2e.

**A multi-criteria approach.** [Criterion 1.5](../../strategie/1-5_objectifs-environnementaux/) lists the indicators to be considered first: primary energy consumption, greenhouse gas emissions, blue water consumption and the depletion of abiotic resources (metals and minerals). For digital technology, most of the impact often comes from the manufacture of devices. Displaying only the CO2 of the use phase can therefore give a very partial picture.

In practice, the **weight** of a file and the **duration** of a process are still the most reliable information to display. They can be measured directly, users can check them, and they do not depend on any emission factor. An equivalence is only of interest if it is based on a public methodology that is quoted.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: UX/UI designer, CSR/digital sustainability manager

Criterion 4.12 ties in with [recommendation 2 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=2) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Raise awareness among internal and external stakeholders about Responsible Digital”. Two of its criteria, classed as “Advice”, are about informing users:
- [“Have you set up an environmental footprint monitoring reporting system, resulting from the service's utilization and explotation by every user?”](https://gr491.isit-europe.org/en/crit.php?id=2-uxui-user-engagement-will-encourage-yielding-to-the-0eee66). One of its tests repeats the RGESN's example almost word for word: “Is the weight of files to download systematically stated in order to raise awareness of the impact of the feature?”
- [“In order to encourage users to be protagonist in reducing their impacts, do they have access to references that introduce Sustainable IT practices?”](https://gr491.isit-europe.org/en/crit.php?id=2-uxui-users-posture-remains-one-of-the-points-1d7f84). Its tests ask whether “alternative sustainable digital solutions make it possible to prioritise users' choices”, the equivalent of the RGESN's “substitute feature”.

The details of this second criterion explain why informing users matters: “users' practices can either multiply the positive effects, or reduce them considerably”.

The GR491 also suggests more ambitious systems than the RGESN: an “ecological counter”, a “counter of electricity consumption [...] per session”. They should be handled with care. A permanent counter is itself a feature, which consumes resources. And electricity consumption attributed to a session is necessarily based on an estimate, whose source and methodology will have to be specified (see the [“Equivalences”](#complement-equivalences-sources-et-methodologie) tab). The RGESN deliberately limits itself to features that are **significantly more costly** than the rest of the service.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Developer

The Designers Éthiques resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French), also mentioned under criteria [4.9](../4-9_requetes-saisie-utilisateur/) to [4.11](../4-11_poids-formats-fichiers/), gives three concrete examples of features concerned under its **Interactions** heading: “Tell users when a feature has significant environmental impacts (e.g. watching a high-definition video, exporting a large volume of data, searching a large database…). If equivalences in environmental impacts are mentioned, for example, quote the sources and the calculation methodology.”

The third example, searching a large database, is not mentioned by the RGESN. It is a reminder that a costly feature does not necessarily transfer a lot of data: its cost may lie on the server side, in the processing, with nothing visible in the weight of the page.

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services), in its section [**7.9 Documents**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger), **explicitly** mentions criterion 4.12 with regard to exports: “if the computing power required to export is significant, or the resulting file very heavy, it is essential to point out to the user beforehand that using this function will have a high environmental impact”. For a generated document whose weight is not known in advance, it suggests “an approximation of the size” (the average of previous exports, for instance).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, UX/UI designer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover the most common case, that of media, in the guideline [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), also mentioned under criteria [4.6](../4-6_contenu-porteur-information/) and [4.7](../4-7_choix-sobre-format/). Its “User-controlled media” success criterion asks to:
- “Inform users about media length, format, and expected data use.”
- “Provide the option to disable data-intensive media or offer lower-bandwidth alternatives.”

These two sentences correspond to the two parts of the RGESN's [“Implementation”](#rgesn-mise-en-oeuvre) section: inform before use (duration, format, volume of data), then offer a leaner alternative. The W3C refers to the volume of data (“expected data use”) rather than environmental impact. This is the simplest information to calculate and check, and it is also the one the RGESN mentions first (“information about the size of the file”).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks this criterion **“Validated”** through the first route provided for by the testing methods, the absence of any feature concerned: “The service does not contain any feature with a significant environmental impact compared with others: no video or other resource-intensive media, and no heavy downloads.” The justification names the categories examined (video, media, downloads) and reasons by comparison, which makes it verifiable by a third party.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) also marks it **“Validated”**: “No feature with a significant environmental impact was detected, apart from the batches that [are] run without any link to the use of the product.” The examination identified a costly item, batch processing, but set it aside because no user triggers it. This is consistent with 4.12, which is about information **before the use** of a feature; mentioning it makes the examination more transparent.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark it **“Not applicable”**: “As we have no features with significant environmental impacts, this criterion is not applicable” (assessment of 28 May 2024). Yet the criterion is only “N/A” for a service without an interface: when there is no feature concerned, the testing methods provide for it to be marked **“Validated”**, as DiaLog does.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validation in progress”**: “This information is not yet included.” The declaration does not say which features are concerned; its embedded YouTube videos are a candidate.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, UX/UI designer

- [criterion 4.11](../4-11_poids-formats-fichiers/) (expected file size and formats): 4.11 asks for the size of all files larger than 10 MB, 4.12 for information before any costly **feature**, even without a file (video, long process). For a large file, a single piece of information, the size, meets both;
- [criterion 1.5](../../strategie/1-5_objectifs-environnementaux/) (environmental goals), whose impact assessment “can be used to identify features with significant environmental footprint”;
- [criterion 5.5](../../contenus/5-5_ecoute-seule/) (“audio-only” mode for videos), the typical example of a “substitute feature”;
- [criterion 4.15](../4-15_controle-usages/) (control of usage): information on the service as a whole and a lean mode that applies everywhere, rather than case by case.

{{% /tab %}}
{{< /tabs >}}
