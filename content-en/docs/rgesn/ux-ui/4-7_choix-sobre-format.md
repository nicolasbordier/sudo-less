---
weight: 700
title: "4.7 - Choice of the leanest format"
description: "RGESN criterion 4.7: why and how to choose the leanest format between text, image, audio and video according to users' needs."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service opt for the most sustainable choices between text, images, audio and video, according to users’ needs?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.7 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Low |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Developer, Designer, Quality control manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.7/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce the size of the resources used, knowing that a video, even encoded with the most efficient process, usually weighs much more than a text containing images.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Challenge and document the need to display media (video, animation, or audio recording). If necessary, choose the most sustainable solution possible while meeting the user's needs. As an indication: text typically weighs less than an image, an image weighs less than an audio file and an audio file weighs less than a video file.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Assess the appropriateness of choosing to display a video, animation, or audio recording.

The criterion is validated if the service does not use video, audio or animated content or if the use of video, audio or animation has been decided by opting for the most sustainable solution available, with regard to the service’s needs and essential features. The choices made must be substantiated in a public document (e.g. in the Ecodesign declaration of conformity). The substantiation will take into account target users’ needs (refer to criterion 1.2.) and the environmental impact of the chosen audiovisual content.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Designer, Developer, Quality control manager

This criterion comes into play once the media has been judged useful under [criterion 4.6](../4-6_contenu-porteur-information/#complement-mise-en-oeuvre).

**1. Start from the lightest format, and only move on to the next one if information is lost.** For each piece of content, try text, image, audio then video in that order, and stop at the first format that conveys the information to the target users from [criterion 1.2](../../strategie/1-2_cibles-utilisatrices/). A few benchmarks:

| Information to convey | Format that is usually sufficient | What justifies a heavier format |
|---|---|---|
| A procedure in a piece of software | text and annotated screenshots | a continuous gesture: dragging, drawing |
| A physical gesture (assembly, repair) | photos of the steps | the movement itself: speed, force, sequence |
| A conference, an interview | transcript, then audio only | what can be seen conveys the message: demonstration, sign language |
| Figures | HTML table or SVG chart | — |

**2. Compare the weights on the real content.** For example, for a two-minute tutorial in six steps, with the settings recommended under criteria [5.4](../../contenus/5-4_compression-videos/) and [5.6](../../contenus/5-6_compression-audio/):

| Format | Weight | Calculation |
|---|---|---|
| 720p video, bitrate capped at 1.5 Mbit/s, Opus sound at 24 kbit/s ([criterion 5.4](../../contenus/5-4_compression-videos/#complement-mise-en-oeuvre)) | up to 23 MB | 1,524 kbit/s × 120 s ÷ 8 |
| Audio only, Opus mono at 24 kbit/s ([criterion 5.6](../../contenus/5-6_compression-audio/#complement-mise-en-oeuvre)) | 0.36 MB | 24 kbit/s × 120 s ÷ 8 |
| Six 1280 × 720 screenshots in WebP | 0.23 to 0.32 MB | 39 to 54 KB per screenshot, measured |
| 300 words of text | about 2 KB | about 6 bytes per word |

The screenshots were measured on 12 December 2026 on three public pages (service-public.gouv.fr, DiaLog and the page for criterion 4.7 on the RGESN website): from 100 to 216 KB in PNG, from 39 to 54 KB in WebP. On the page with the most text, lossless WebP (39 KB) was lighter than lossy WebP at quality 75 (45 KB): for an interface screenshot, try both.

Together, the text and screenshots weigh 70 to 100 times less than the video at its maximum bitrate. The cap gives a maximum: also measure the encoded file, which can be much lighter for a screen recording. Audio only weighs about the same as the screenshots but shows nothing: it is not suitable for this content. The orders of magnitude in the factsheet [RWEB 0030](#sources-rweb-greenit) point in the same direction.

**3. Display the light format first, and the heavy format on demand.** When video is still useful to some users, put the text and images on the page, and the video in `preload="none"` with its weight stated (code under [criterion 4.12](../4-12_impacts-fonctionnalites/#complement-mise-en-oeuvre)). The transcript is required for accessibility anyway: [RGAA criterion 4.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#4.1) (the French accessibility standard) requires, where necessary, a text transcript or audio description for each pre-recorded time-based media. For a short animation, a video without sound remains much lighter than a GIF (factsheet [RWEB 0099](https://rweb.greenit.fr/en/fiches/RWEB_0099-limit-the-use-of-animated-gif), mentioned under [criterion 4.1](../4-1_lecture-automatique/#sources-rweb-greenit)).

**4. Document in the declaration** the choices of format, or in another public document, as the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require, taking account of the target users' needs and the weight. The `Quality control manager` can include this table in the editorial guidelines, with a line to be filled in before each publication. For example, for a fictional service:

| Media | Target users' need | Alternatives examined | Format chosen |
|---|---|---|---|
| “Replacing the battery” tutorial | unclipping gesture, mentioned as difficult in interviews | photos of the steps: gesture poorly understood in tests | 40-s 720p video without sound, 7.5 MB at most, with photos and text on the page |
| Monthly podcast | listening on the move | transcript only | Opus mono audio at 24 kbit/s, with its transcript |

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Designer, Developer

Criterion 4.7 ties in with [recommendation 3 of the Content family](https://gr491.isit-europe.org/en/crit.php?id=3-contents-the-information-provided-by-video-can-often-877421) of the [GR491](https://gr491.isit-europe.org/en/) (INR): “Can the information carried by the video be replaced by an alternative (computer graphics ...)?”. It only deals with the move from video to a static alternative, whereas the RGESN compares text, image, audio and video.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, Designer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have a direct match, explicitly labelled “RGESN 4.7”: the factsheet [**RWEB 0030 — “Provide textual transcription to multimedia content”**](https://rweb.greenit.fr/en/fiches/RWEB_0030-provide-textual-transcription-to-multimedia-content), rated **5/5** on the environmental impact scale. It quantifies the gap between the formats mentioned by the RGESN: a 30-minute video weighs **500 MB** on average, an equivalent podcast **30 MB**, and the corresponding text **less than 1 MB** — a weight ratio of more than 500 between video and text to convey information of a comparable nature. The factsheet adds a double benefit: accessibility (deaf people can access the content, and so can visually impaired people if the transcript describes what can only be seen) and search engine optimisation (search engines index text better than audio or video). Validation rule: the number of multimedia files without a text transcript must remain less than or equal to 10%.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Designer, Developer

Designers Éthiques have published a dedicated resource, [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French), separate from their ecodesign guide: a selection of the RGESN criteria that concern designers, sorted by project phase. The passage on criterion 4.7 repeats the RGESN and adds a case it does not mention, animation rather than video: “Favour text or images over animation, video or sound when possible. Choose the leanest possible solution to the user's need (text rather than image, animation rather than video, for example).”

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Designer, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) have no guideline dedicated to the choice between text, image, audio and video. The guideline [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), also mentioned under [criterion 4.6](../4-6_contenu-porteur-information/), covers two aspects of it:
- “Only include media when it supports user experience or improves understanding and keep the number of media items to a minimum.”
- “Provide the option to disable data-intensive media or offer lower-bandwidth alternatives.”

The second sentence corresponds to step 3 of the [“Implementation”](#complement-mise-en-oeuvre) tab: offer the light format first, and the heavy format on demand.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Validated”**: “The content provided by the digital service is mainly text, along with office document attachments of moderate to medium size.” The justification describes the format chosen, but not the target users' needs that justify it.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate it by describing several choices (assessment of 20 February 2025): text takes priority; infographics are developed in HTML and CSS, or failing that in SVG; a component replaces screenshots of ChatGPT, “in order to have content that is lighter than an image”. The declaration itself points out a limitation: the cover images are “too large for the current use”.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) validates it through a “deliberate and limited use of certain images on the home page”, without specifying which needs of the target users these images meet.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Designer

- [criterion 4.6](../4-6_contenu-porteur-information/) (informative content): 4.6 asks whether media is useful, 4.7 which lightest format conveys the same information;
- [criterion 4.12](../4-12_impacts-fonctionnalites/) (high-impact features): state the weight of the heavy format offered on demand;
- [criterion 4.1](../4-1_lecture-automatique/) (autoplay): a short animation as a video rather than a GIF;
- [criterion 5.1](../../contenus/5-1_format-images/) (image format): once the image has been chosen, its file format.

{{% /tab %}}
{{< /tabs >}}
