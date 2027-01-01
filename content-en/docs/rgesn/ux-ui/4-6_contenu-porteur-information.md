---
weight: 600
title: "4.6 - Informative video, audio and animated content"
description: "RGESN criterion 4.6: why and how to limit video, audio and animated content to uses that convey information, rather than purely decorative ones."
icon: "smart_display"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use only video, audio and animated content that contains information?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.6 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Low |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Developer, Designer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.6/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

A significant portion of internet traffic is tied to watching videos. Audio and animated content is also larger than text and image-based content.

Under an ecodesign approach, it is advisable to minimise the use of heavy media content with a purely aesthetic purpose and to favour alternative solutions when possible.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Verify the relevance of the use of videos, animations and audio content, i.e. that these media are provided as part of the service’s critical functions and/or carry information. Do not use video, animated or audio content that is purely decorative and does not deliver any information to the user.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Evaluate the relevance of the choice to display an animation or video or audio content.

The criterion is validated if the service does not contain video, audio or animation content for purely decorative purposes, i.e. that does not concern the service’s critical functions. Document the reason for using video, animated and audio content to demonstrate that it serves the service’s critical functions and/or provides the user with information in the service's Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Designer, Developer

**1. Take stock of media and animations**, page by page or by page template. This script, to be pasted into the console of the developer tools (`F12`), lists the videos, sounds, embedded players and GIFs, then the running animations, CSS or JavaScript (Web Animations):

```js
const media = document.querySelectorAll(
  'video, audio, iframe[src*="youtube"], iframe[src*="vimeo"], iframe[src*="dailymotion"], img[src*=".gif"]'
);
console.table([...media].map(e => ({
  tag: e.tagName.toLowerCase(),
  source: e.currentSrc || e.src || e.querySelector('source')?.src,
  autoplay: e.tagName === 'IMG' || (e.autoplay ?? /autoplay=1/.test(e.src)),
  loop: e.loop,
})));
console.table(document.getAnimations().map(a => ({
  element: a.effect?.target?.tagName.toLowerCase(),
  class: a.effect?.target?.getAttribute('class'),
  name: a.animationName ?? a.transitionProperty,
  duration_ms: a.effect?.getTiming().duration,
  iterations: a.effect?.getTiming().iterations,
})));
```

Tested on 13 December 2026 in Chromium 158. `document.getAnimations()` only sees running animations: scroll through the page and open the menus before running the script. An `Infinity` value in `iterations` indicates an animation that runs continuously; an empty source, media whose file is loaded later by a script. Animations drawn frame by frame by a library, such as Lottie, do not appear. The **Network** panel, sorted by size, completes the inventory: it gives the weight of each file, including that of Lottie animations (`.json` or `.lottie` files).

**2. Assess each element** with three questions: what information does it convey? What does the user lose without it? Does it serve a critical function of the service? If the user loses nothing, the element is decorative. A few common cases:

| Element | Information conveyed | Verdict |
|---|---|---|
| Looping background video on the home page | none, an atmosphere | decorative |
| Progress bar, loading indicator | the progress of an operation | informative, as the [Designers Éthiques guide](#sources-designers-ethiques) notes |
| Tutorial showing a gesture | the gesture itself | informative; format to be chosen under [criterion 4.7](../4-7_choix-sobre-format/) |
| Animation when a panel opens | where the panel comes from, where it goes back to | informative, if it remains short |
| Animated mascot, illustrative GIF | none | decorative |
| Sound when a button is clicked | none | decorative |

**3. Remove the decorative elements**, or replace them with a still image when the layout needs one. For informative elements, stick to what is necessary: playback on demand ([criterion 4.1](../4-1_lecture-automatique/)) and the lightest format (criterion 4.7).

**4. Document in the declaration** the reason for each piece of media kept, as the testing methods require. For example: “The videos on the Tutorials pages show assembly gestures that text describes poorly; they are started on demand. The service has no decorative animation; the loading indicator shows that a file is being sent.”

**5. Prevent decorative elements from coming back**: add the question “what information does this media convey?” to the design reviews of [criterion 2.6](../../specifications/2-6_revue-conception-code/) and to the instructions for the site's contributors.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Designer

Criterion 4.6 ties in with [recommendation 8 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=8) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Media engineering: reducing the digital service media as much as possible (images, animations, content, etc.)”. One of its criteria asks a similar question, centred on the value for the user rather than on the information conveyed, and without mentioning sound: “Are videos and animations only used when they bring value to the user?”

The same recommendation asks two questions close to [criterion 4.5](../4-5_composants-natifs/):
- “Can the feature be offered without calling external scripts or libraries (JS, AJAX, ...)?”
- “Can the native features and components of the system meet the need?”

The relevance of media (4.6) and the technical weight of its implementation (4.5) are therefore often dealt with together.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Designer, Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly mentions criterion 4.6** in its section [**7.3 Animations**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-3-animations): “Using animation only when they deliver information would partly fulfill the recommendations of Criterion 4.6”. The same should be done for videos and sounds.

The guide notes that animations, “often used as mere ‘decorative flourishes’”, bother some users and make the page heavier. Conversely, it mentions the **loading bar** as an example of an animation that improves the user experience: it conveys information, the progress of an operation.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Occupation(s) concerned: Developer, Designer

The [ecodesign guide written by Gauthier Roussilhe and their team for ADEME](https://gauthierroussilhe.com/book/ademe/VIDEOS.html) (in French), the French agency for ecological transition (support for the State start-up “Territoires en Transitions”, 2020-2022), asks the criterion's question in its factsheet on videos: “Does my video have real value for the user or is it rather used to capture data?”

The guide also links the question to attention-grabbing, and not only to technical weight:
- “Video is sometimes used as an attention-grabbing mechanism for commercial purposes”;
- “A video that attracts the user's attention is not necessarily a video that is useful to them”.

Its practical recommendation: “It is more important to have the right words than a filler video”. Well-written text can sometimes replace a video, rather than complete it or dress it up.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Designer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover this criterion through two complementary guidelines:
- [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use): “Only include media when it supports user experience or improves understanding and keep the number of media items to a minimum.”
- [**“Design to assist and not to distract”**](https://www.w3.org/TR/web-sustainability-guidelines/#design-to-assist-and-not-to-distract) (also mentioned under [criterion 4.2](../4-2_defilement-infini/)): “Use decorative design only when it improves the user experience, and make optional assets removable or turned off by default.”

Rather than banning decorative content, the two guidelines make it conditional on an improvement in the user experience. This justification must be documented, as the RGESN's [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Validated”**: “The digital service does not include any video, audio or animated content.” For a data consultation service (tables, charts), the criterion is met by the absence of media, without any trade-off to make.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks it **“Validated”** in similar terms: the service “does not include any video, audio or animated content for purely decorative purposes”.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate it by giving the reason for the videos kept (assessment of 28 May 2024): they are “interviews we have conducted ourselves or useful videos illustrating the article”. This is the reason that the testing methods require to be documented, given here by category rather than video by video.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) validates it: “No purely decorative media is shown, which should be written directly into the editorial guidelines.” Including the rule in the editorial guidelines corresponds to step 5 of the [“Implementation”](#complement-mise-en-oeuvre) tab. However, the justification says nothing about the scroll animations made possible by GSAP and its ScrollTrigger extension, loaded by the home page (recorded on 13 December 2026).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Designer

- [criterion 4.1](../4-1_lecture-automatique/) (autoplay): useful media is started on demand;
- [criterion 4.7](../4-7_choix-sobre-format/) (leanest format): the lightest format that conveys the same information;
- [criterion 5.1](../../contenus/5-1_format-images/) (image format): the file format of each image;
- [criterion 6.4](../../frontend/6-4_dimensions-images/) (image dimensions): images at the size at which they are displayed.

{{% /tab %}}
{{< /tabs >}}
