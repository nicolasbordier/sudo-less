---
weight: 300
title: "5.3 - Video definition suited to the content and the device"
description: "RGESN criterion 5.3: cap the default definition of videos according to the device (480p to 1440p), offer an “energy sobriety” mode that is remembered and document these choices in the ecodesign declaration."
icon: "hd"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a definition adapted to the content and viewing context for each video?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Content |
| **Criterion** | 5.3 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Low |
| **Applicability** | N/A for multicasting/broadcasting videos |
| **Occupations concerned** | Developer, Software architect, Project leader |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

It may sometimes occur that video content is in high definition when the viewing context does not require it, increasing the device’s power consumption and the amount of data transferred. It is therefore important to adjust the default video resolution precisely to the device used, and to give users the autonomy to limit the environmental impacts of their use, by allowing them to reduce or increase the video’s definition.

The goal is to limit the IT resources used and energy consumed by watching videos.

The criterion is applicable to unicast videos: the term unicast defines a point-to-point network connection, i.e. from one host to (only one) other host. This is the distribution method used systematically on the internet.

The criterion is not applicable to multicasting/broadcasting as this would lead to a proliferation of counterproductive streams. Multicasts/broadcasts only concern certain TV broadcasting modes (e.g. DTT, certain streams transmitted via the set-top box) and refers to a form of broadcasting from a single transmitter to a group of receivers.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

The implementation differs depending on whether or not the digital service is able to offer multiple video definitions for the same content.

A digital service that is able to offer multiple video definitions for the same content:

- The default definition should not exceed the definitions of the "standard quality" mode defined below.
- An "energy sobriety" mode (which can also be called "data saving") should be easily accessible on the interface. Enabling it lowers the definition, so as not to exceed the definitions of the "energy sobriety" mode provided below. The digital service must be able to remember this choice and apply it for future video playbacks.
- Optionally, a "high quality" mode can be offered, used only at the user's request (informing the user if necessary that use of this "high quality" mode may have an impact on the amount of data transmitted and the energy consumption).

A unicast digital service that cannot handle multiple video definitions for the same content.

The digital service uses the lowest possible definition without altering its comprehension or the user experience: a video resolution of 720p can be increased to 1080p for content that is difficult to read (e.g.: videos with text in a small font).

Maximum definition according to device and mode:

| Device | “Energy sobriety” mode | “Standard quality” mode | “High quality” mode |
|---|---:|---:|---:|
| Smartphone | 480p maximum | 720p maximum | No restriction |
| Tablet | 720p maximum | 1080p maximum | No restriction |
| PC | 720p maximum | 1080p maximum | No restriction |
| TV | 1080p maximum | 1440p maximum | No restriction |
| Unknown display type | 720p maximum | 1080p maximum | No restriction |

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Test, including periodically, the playback of videos on different devices and check that these videos in "standard quality" and "energy sobriety" mode have a format adapted to these devices.

Monitor ease of access to the "energy sobriety" (aka "data saving") mode as described in the "implementation" section.

To validate this criterion, in the Ecodesign declaration of conformity document the proposed definitions according to the types of devices, how "energy sobriety" mode performs, its location and its ability to memorise the user's choice.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Software architect

**1. Encode a single definition per video**, the most common case. The RGESN then asks for 720p, or 1080p if the video contains text in small print. With ffmpeg:

```bash
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" -c:v libx264 -crf 23 -preset slow \
       -c:a aac -b:a 128k -movflags +faststart video-720p.mp4
```

`scale=-2:'min(720,ih)'` brings the height down to 720 pixels at most, while keeping the proportions. A smaller source keeps its definition: with `scale=-2:720`, a 480p video would be enlarged to 720p, heavier without being any sharper. For a vertical video, the definition is read on the width: use `scale='min(720,iw)':-2`. The choice of codec comes under criterion [5.4](../5-4_compression-videos/).

**2. Or offer several definitions, with adaptive streaming** (HLS or DASH). The player chooses the definition according to the bandwidth: on a good connection, a smartphone may receive 1080p. The definition must therefore be **capped** according to the device and the mode chosen. With [hls.js](https://github.com/video-dev/hls.js):

```js
const CAPS = {
  lean:     { smartphone: 480, other: 720 },
  standard: { smartphone: 720, other: 1080 },
};
const mode = localStorage.getItem('video-mode') ?? 'standard';
const device = matchMedia('(max-width: 600px)').matches ? 'smartphone' : 'other';
const maxHeight = CAPS[mode][device];

const hls = new Hls({ capLevelToPlayerSize: true });
hls.loadSource('/videos/conference/index.m3u8');
hls.attachMedia(document.querySelector('#video'));
hls.on(Hls.Events.MANIFEST_PARSED, () => {
  for (let index = hls.levels.length - 1; index > 0; index--) {
    if (hls.levels[index].height > maxHeight) hls.removeLevel(index);
  }
});
```

- **`hls.removeLevel()`** removes, as soon as the manifest is read, the definitions that exceed the cap, always keeping the lightest one.
- **Do not cap with `hls.autoLevelCapping`**: with `capLevelToPlayerSize: true`, hls.js recalculates it each time the player is resized. Tested with hls.js 1.7.3, the lean mode then loaded 720p on a smartphone.
- **`capLevelToPlayerSize: true`** also limits the definition to the actual size of the player: a thumbnail does not load a full-screen definition.
- **`localStorage`** remembers the mode chosen, as the RGESN requires. A “Data saving” button near the player switches this value (see the example under [criterion 4.15](../../ux-ui/4-15_controle-usages/)).

**3. Check the files**, “including periodically”, as the testing methods require. `ffprobe`, supplied with FFmpeg, gives the definition, frame rate and duration:

```bash
ffprobe -v error -select_streams v:0 \
        -show_entries stream=width,height,avg_frame_rate:format=duration \
        -of default=nw=1 video-720p.mp4
```

For a whole media library, this loop lists the videos above 720p, reading the definition on the smallest side:

```bash
for f in videos/*.mp4; do
  ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$f" \
    | awk -F, -v f="$f" '{ d = ($1 < $2) ? $1 : $2; if (d > 720) print f ": " d "p" }'
done
```

Each case above the limit must be justified, for example by text in small print. Without a terminal, [MediaInfo](https://mediaarea.net/en/MediaInfo) displays the same information.

**4. Check playback.** With adaptive streaming, only playback shows the definition actually loaded. In smartphone emulation and then at PC size, start the video in each mode, wait about ten seconds, then read the definition in the console:

```js
const v = document.querySelector('video');
`${v.videoWidth}×${v.videoHeight}`
```

**5. Document in the declaration** the definitions for each device and mode, the location of the “Data saving” button, how the choice is remembered and the definitions recorded, as the testing methods require.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Project leader

The [GR491](https://gr491.isit-europe.org/en/) (INR) points out, in the criterion [“Is the duration of videos (validated as necessary) optimized?”](https://gr491.isit-europe.org/en/crit.php?id=3-contents-the-impact-of-video-streams-is-linked-524018) (**High** priority), that “the impact of video streams is linked to the length of the video, the quality of the images and sound, and the number of broadcasts”. Definition is only one lever: a shorter edit also reduces the volume transferred.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, Project leader

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have a factsheet explicitly labelled “RGESN 5.3”: [**RWEB 0107 — on adapting videos to viewing contexts**](https://rweb.greenit.fr/fr/fiches/RWEB_0107-adapter-les-videos-aux-contextes-de-visualisation) (in French). It recommends providing several formats (size, frame rate, audio compression, etc.) depending on the context in which the videos are played, ideally optimised during post-production. Its example, a 15-second user help video shot in 1,680 × 1,050:

| Version | Weight |
|---|---:|
| Not optimised | 49 MB |
| Optimised for 1,024 × 720 (MPEG-4 / H.264 / AAC) | 3 MB |
| Optimised for 480 × 320 (MPEG-4 / H.264 / AAC) | 1.2 MB |

Its validation rule: **no** video in 1080p or above on a smartphone, consistent with the RGESN's 720p cap. Failing that, the factsheet suggests YouTube or Vimeo; the default definition and the memorisation of the lean mode then depend on the platform (see the [“Related criteria”](#plus-loin-critere-associe) tab).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Project leader

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 5.3 in its section [**7.2 Video and audio**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio). It adds a selection criterion, the **type of content**: “For a conference, an interview or a MOOC (Massive Open Online Course), 480p is adequate”; for a tutorial, the guide prefers 720p.

The two approaches complement each other: the RGESN sets **caps per device**, the guide helps to go **below** these caps depending on what the video shows. It also encourages people to question the video itself: “Can it be made shorter?”, or “audio-only for music or conferences”.

Its resource [“The RGESN and what designers should try to do”](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French) suggests a “lean choice at 420p”: the RGESN says **480p**, so this is probably a typo.

{{% /tab %}}

{{% tab tabName="Arcom recommendation" id="Recommandation de l'Arcom" %}}

Occupation(s) concerned: Project leader, Developer

The [recommendation by Arcom, the French audiovisual regulator, of 26 July 2023](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (in French), detailed under [criterion 4.15](../../ux-ui/4-15_controle-usages/), asks video services for:
- an “energy sobriety” feature that is “easily accessible”, for example “in one or two ‘clicks’”, and that applies “automatically all the settings that are most respectful of the environment”;
- the promotion of “the default offering […] of an energy-efficient image quality”.

Arcom does not set a maximum definition: the RGESN complements it with its caps per device.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Project leader

The guideline [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) asks to “Ensure users can control playback and resolution” and “Provide the option to disable data-intensive media or offer lower-bandwidth alternatives”. The RGESN goes further: numerical caps, a lean mode that is **remembered** and a **default** definition that is already capped.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) and [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) mark this criterion **“Not applicable”**, as they have no video. Yet the RGESN only allows non-applicability for multicasting or broadcasting: without video, the criterion is met automatically. Doing without video is still the leanest way of dealing with the subject, if it is a choice: [criterion 4.7](../../ux-ui/4-7_choix-sobre-format/) asks for the lightest format capable of conveying the information.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validated”**: “Video optimisation is handled directly by YouTube.” Yet the testing methods require the definitions per device, the location of the lean mode and the memorisation of the choice to be documented, about which the declaration says nothing. An embedded YouTube player chooses its definition itself: the service has no control over it (see the [“Related criteria”](#plus-loin-critere-associe) tab).

[Netflix's help centre](https://help.netflix.com/en/node/87) (consulted on 20 October 2026) shows the size of the gaps, per hour of viewing:

| Setting | Data used per hour |
|---|---:|
| Low (“basic video quality”) | up to 0.3 GB |
| Medium (“standard video quality”) | up to 0.7 GB |
| High, high definition | up to 3 GB |
| High, ultra high definition (4K) | up to 7 GB |

Netflix **remembers** the setting for each profile, but the default option, “Auto”, aims for “the highest possible quality” depending on the connection. This is the opposite of the RGESN, which caps the default definition whatever the connection.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Project leader, Developer

- [criterion 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (high-impact features): inform users before the “high quality” mode;
- [criterion 4.15](../../ux-ui/4-15_controle-usages/) (lean mode): the “energy sobriety” mode is its application to video;
- [criterion 4.1](../../ux-ui/4-1_lecture-automatique/) (autoplay): no playback without user action;
- [criterion 4.4](../../ux-ui/4-4_activation-service-tiers/) (enabling a third-party service): the **project owner** decides beforehand whether to host its videos or embed them from a platform. In the second case, the default definition and the lean mode depend on the platform, and the service can no longer guarantee the criterion;
- criteria [5.4](../5-4_compression-videos/) (video compression) and [5.5](../5-5_ecoute-seule/) (“audio-only” mode): they complete this one.

{{% /tab %}}
{{< /tabs >}}
