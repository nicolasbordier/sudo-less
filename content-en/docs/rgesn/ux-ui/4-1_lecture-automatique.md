---
weight: 100
title: "4.1 - Disabling autoplay"
description: "RGESN criterion 4.1: why and how to disable the autoplay of animations, videos and sounds by default, to limit attention-grabbing and the resources used."
icon: "play_disabled"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Does the digital service only have animations, videos and sounds whose automatic playback is disabled?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.1 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Low |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Developer, UX/UI designer, Quality control manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.1/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The more time a user spends on a site or application, the higher the environmental footprint associated with that use, as network and system resources on the device will be mobilised for a longer period of time. While it is of course up to the user to decide how much time they wish to devote to a particular use, the concerned site or application’s development practices may have a direct impact on this duration, in particular through the use of attention-grabbing practices.

Auto playing content, especially videos, is part of the mechanisms put in place to keep the user captive. Triggering content and pre-loading it without the user's consent must be avoided with a view to promoting sustainability.

This criterion gives the user the power to limit the use of unnecessary resources.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Disable automatic loading and playback of video and/or audio content by default in the service settings. If this is not possible, allow the user to remove these features with a button or interface that is directly accessible and visible on the user interface.

As much as possible, do not use animated graphics that the user cannot control or only partially control (animated gifs in particular). In particular, auto-playing video and/or audio backgrounds should be avoided if they are purely aesthetic.

For animations deemed essential to the service's functionality, offer the user the ability to pause these elements. When the visual animation lasts more than four seconds or a sound lasts more than two seconds, systematically equip the multimedia object with the necessary means of control: start, stop, mute or volume. Allow them to be simply disabled as soon as the content exceeds four seconds and minimise its size (see criteria 5.3, 5.4. and 5.5).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The digital service must not include content autoplay by default or, if this is not possible, must provide the user with the ability to easily remove the automatic loading or playback of videos or audio content. Deletion options must be highlighted in the digital service (e.g. with a clearly visible “disable” button). It will also be necessary to limit the number of non-controllable visual animations to what is strictly necessary, and to set quantitative thresholds. Non-controllable animations deemed essential to the service’s features must be able to be paused by the user as soon as they exceed four seconds for visual animation and two seconds for audio.

The criterion is validated if the service does not rely on a default and uncontrolled autoplay feature, limits the use of uncontrollable visual animations, flashing or auto-scrolling, according to the abovementioned conditions.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. Take stock of media and animations**, page template by page template. In the console of the developer tools (`F12`), this script lists autoplaying media and running animations:

```js
console.table([...document.querySelectorAll('video, audio, iframe, img[src*=".gif"]')]
  .map(e => ({ tag: e.tagName,
               autoplay: e.tagName === 'IMG' || (e.autoplay ?? /autoplay=1/.test(e.src)),
               preload: e.preload, source: e.currentSrc || e.src })));
console.table(document.getAnimations().map(a => ({
  target: a.effect?.target?.tagName, duration_ms: a.effect?.getTiming().duration,
  iterations: a.effect?.getTiming().iterations })));
```

Record the result in a table, for example for a fictional service:

| Element | Autoplay | Duration | Action |
|---|---|---|---|
| Home page background video | yes, looped | infinite | remove ([criterion 4.6](../4-6_contenu-porteur-information/)) |
| Introductory video | no | 2 min | add `preload="none"` |
| Tutorial GIF | yes | 6 s | convert to video, with controls |
| Menu opening | on click | 0.3 s | none |

**2. Do not start or preload anything without user action**: remove `autoplay` and add `preload="none"`, as the factsheet [RWEB 0106](#sources-rweb-greenit) requires:

```html
<video controls preload="none" poster="introduction.jpg" src="introduction.webm"></video>
```

For a third-party player (YouTube, Vimeo), only insert it when a preview image is clicked, as [criterion 4.4](../4-4_activation-service-tiers/) requires.

**3. Replace animated GIFs with a video**, which is much lighter ([RWEB 0099](#sources-rweb-greenit)). The conversion is done with [ffmpeg](https://ffmpeg.org/); the options are detailed in [this conversion guide](https://sidneyliebrand.io/blog/converting-gif-to-web-safe-video-formats-using-ffmpeg):

```bash
ffmpeg -i tutorial.gif -c:v vp9 -b:v 0 -crf 40 tutorial.webm
ffmpeg -i tutorial.gif -movflags +faststart -pix_fmt yuv420p \
  -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" tutorial.mp4
```

The `scale` filter avoids an encoding error on odd dimensions, which are common in screenshots. As the GIF lasts more than 4 seconds, the video keeps its controls and only starts on click:

```html
<video controls preload="none" poster="tutorial.jpg">
  <source src="tutorial.webm" type="video/webm">
  <source src="tutorial.mp4" type="video/mp4">
</video>
```

**4. Respect the user's system preference** with the `prefers-reduced-motion` media query, mentioned by the [W3C](#sources-w3c-web-sustainability-guidelines):

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

**5. Add controls to anything that lasts** more than 4 seconds (animation) or 2 seconds (sound): pause, stop, volume. The RGAA, the French accessibility standard, already requires these controls beyond 5 seconds for movement ([criterion 13.8](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#13.8), based on [WCAG success criterion 2.2.2 “Pause, Stop, Hide”](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)) and 3 seconds for a sound ([criterion 4.10](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#4.10)): an existing accessibility control therefore covers much of the requirement. A video that leaves the screen can also be paused with the [Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API), native to the browser, as the [GR491](#sources-inr-gr491) suggests.

**6. Document in the declaration** the result of the inventory and the quantitative threshold required by the testing methods. For example: “No video or sound starts without user action. Target: no non-controllable animation longer than 4 seconds; two animations of less than one second (menu, loading).”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, UX/UI designer

Criterion 4.1 ties in with [recommendation 9 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Implement technical solutions with the lowest impact”, which sets out two criteria that can be applied directly: “Is it a user action that triggers ‘play’?” and “Are videos or animations outside the active area automatically paused / stopped?”. This second question goes beyond the text of the RGESN, which covers the initial triggering but not explicitly the case of a video that keeps running outside the user's field of vision (page scrolling, change of tab).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, UX/UI designer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) cover this criterion with two complementary factsheets:
- [**RWEB 0106 — on avoiding autoplay and automatic loading of video and sound**](https://rweb.greenit.fr/fr/fiches/RWEB_0106-eviter-la-lecture-et-le-chargement-automatique-des-videos-et-des-sons) (in French): translates the recommendation into two specific HTML attributes — remove the `autoplay` attribute from `<video>` and `<audio>` tags, and add `preload="none"` to prevent the browser from downloading the media file until the user has started playback. Validation rule: no `<video>` or `<audio>` element without one of these two attributes.
  ```html
  <video src="videofile.webm" preload="none"></video>
  <audio controls src="audiofile.mp3" preload="none"></audio>
  ```
- [**RWEB 0099 — “Limit the use of animated GIF”**](https://rweb.greenit.fr/en/fiches/RWEB_0099-limit-the-use-of-animated-gif): an animated GIF is much heavier than an equivalent video. The factsheet gives two measured examples: 90 KB in GIF compared with 36 to 38 KB in WebM or MP4, and 5.45 MB compared with 266 to 274 KB, i.e. a factor of more than 20. It recommends a video that behaves like a GIF, `<video autoplay loop muted playsinline>`. This video is still an autoplaying animation: beyond 4 seconds, it must be possible to pause it, and the RGESN asks to avoid those that are purely decorative. The conversion is detailed in the [“Implementation”](#complement-mise-en-oeuvre) tab.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 4.1 in two sections:
- [**7.2 Video and audio**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio): “Deactivating autoplay for videos and audio files would partly fulfill the recommendations of Criterion 4.1”. The guide illustrates the cost of autoplay with two measured cases: a page with a background video that transfers more than **17.8 MB** before any scrolling (Hennessy), and the home page of La Chaîne Météo at **13.7 MB**. It also points out that disabling autoplay benefits screen reader users, who are disturbed by a sound that starts without warning.
- [**7.3 Animations**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-3-animations): repeats the ban on non-controllable animated graphics (GIFs in particular) and requires means of control as soon as a visual animation exceeds **5 seconds** or a sound exceeds **3 seconds**. These thresholds are slightly more permissive than those of the RGESN (4 and 2 seconds): they follow WCAG success criteria [2.2.2 “Pause, Stop, Hide”](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) (5 seconds) and [1.4.2 “Audio Control”](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html) (3 seconds). The guide also links this subject to [criterion 4.6](../4-6_contenu-porteur-information/): an animation without useful information should be removed rather than given controls.

Their [captology matrix](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (in French, working document, version 0.1) also scores autoplay: 20 points if the service uses it, plus 10 without sound or 30 with sound, in a total converted into a score from A to G. It can be used to check the criterion on an existing service, along with other attention-grabbing techniques.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: UX/UI designer, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover this criterion through three complementary guidelines:
- [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use): “Disable autoplay for audio, video, and other media by default. Ensure users can control playback and resolution. Inform users about media length, format, and expected data use.”
- [**“Ensure animation is proportionate and easy to control”**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-animation-is-proportionate-and-easy-to-control): “Let users start, pause, stop, or control animated and moving content” and limit the number and frequency of animations to reduce distraction and rendering load.
- [**“Use media queries that support sustainability goals”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-media-queries-that-support-sustainability-goals): recommends using the `prefers-reduced-motion` CSS media query, which can automatically disable or tone down animations for users who have requested this preference in their operating system.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Validated”**: “The digital service does not offer content based on animations, videos or sounds.” Without media, the criterion is met automatically.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion **“Validated”** (assessment of 28 May 2024): “It is quite rare to find animations/videos/sounds on the site, but when there are any, autoplay is indeed disabled.” The justification covers autoplay, but not the quantitative threshold for non-controllable animations required by the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle).

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) also marks this criterion **“Validated”**: “From the design stage, it was decided not to include any autoplaying components.” Yet its home page loads the GSAP animation library and its ScrollTrigger extension, designed for scroll animations, as well as the Swiper carousel library (recorded on 13 December 2026). The testing methods require non-controllable animations to be limited and a quantitative threshold to be set: the declaration gives neither.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, UX/UI designer

- [criterion 4.6](../4-6_contenu-porteur-information/) (informative content): media that conveys no information does not need to be played;
- [criterion 6.5](../../frontend/6-5_chargement-ressources/) (loading only useful resources): do not preload media that nobody starts;
- [criterion 5.5](../../contenus/5-5_ecoute-seule/) (audio only): offer the sound without the image;
- [criterion 4.4](../4-4_activation-service-tiers/) (enabling a third-party service): a third-party video player is only loaded on demand.

{{% /tab %}}
{{< /tabs >}}
