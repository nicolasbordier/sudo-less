---
weight: 400
title: "5.4 - Efficient and suitable video compression"
description: "RGESN criterion 5.4: encode videos in 720p and above with an efficient codec (AV1, VP9 or HEVC) and H.264 as a fallback, with a capped variable bitrate, check their hardware decoding and adapt the audio encoding."
icon: "video_settings"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use videos with an efficient compression method that is adapted to the content and the viewing context?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Content |
| **Criterion** | 5.4 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not use video |
| **Occupations concerned** | Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Most internet traffic is tied to watching videos (video accounted for nearly 66% of internet traffic in 2023 according to Sandvine's The Global Internet Phenomena Report). Relaying data traffic relies on infrastructures as well as the use of equipment and devices whose environmental footprint needs to be minimised. The use of an efficient video codec (currently: AV1, VP9 and HEVC) can significantly reduce the bandwidth used. In addition, the way a device decodes the video codec has a direct impact on its power consumption. If the codec is not hardware-accelerated by the graphics processing unit (GPU), video playback will be possible, but only via the microprocessor (CPU). In which case the device will consume more energy, which will reduce the autonomy of a battery-based device and possibly its lifespan.

The goal is therefore to optimise the size of the streams downloaded by users and the resources mobilised through the use of a codec and efficient encoding.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Videos are offered with at least one high-performance codec (currently: AV1, VP9 and HEVC) taking into account the codec’s compression efficiency and its hardware acceleration in 720p and higher resolutions. H.264 can be offered as an add-on to the high-performance codec.

To save bandwidth on scenes that are easy to encode, variable bitrate encoding should be preferred. In some cases, this encryption method may be associated with a cap on the maximum bitrate to ensure that more complex content remains playable with a low-speed internet connection.

In addition, the video’s encoding quality should be adapted to the user's needs. For example, using the lowest quality level without visually degrading the video in the context of use.

The audio streams’ encoding quality should be adapted to the user's needs: optimising speed (bitrate), (compression) ratio and sample rate within the format; adapted choice of channels numbers: stereo for music or mono for dialogue (see criterion 5.6. dedicated to audio).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the service meets the following conditions:

- Videos are encoded with a variable bitrate, regardless of the video codec used. In some cases, this encryption method may be associated with a cap on the maximum bitrate to ensure that more complex content remains playable with a low-speed internet connection.
- Videos available on the digital service have a resolution of less than 720p or are provided with an efficient video codec, AV1, VP9 or HEVC date (for videos encoded in 720p or higher). The H.264 codec can be used as a backup in case of incompatibility, as long as a higher performance codec is offered to compatible devices.
- The codec(s) used are hardware-accelerated by the majority of the playback devices.
- Document the video and audio codec(s) used for each video definition, the type of video encoding: fixed, variable, variable bitrate with maximum bitrate/presence of HDR and the type of audio encoding: bitrate, number of channels in the digital service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer

**1. Encode once, before publishing online.** Taking the 720p video from [criterion 5.3](../5-3_definition-videos/), with FFmpeg:

```bash
# Main version: AV1 + Opus (WebM), capped variable bitrate
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" \
       -c:v libsvtav1 -preset 6 -crf 35 -maxrate 1500k -bufsize 3000k \
       -c:a libopus -b:a 24k -ac 1 video-720p.webm

# Fallback: H.264 + AAC (MP4), same approach
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" \
       -c:v libx264 -preset slow -crf 23 -maxrate 1500k -bufsize 3000k \
       -c:a aac -b:a 64k -ac 1 -movflags +faststart video-720p.mp4
```

- **`-crf`** sets a target quality rather than a bitrate: this is the variable bitrate requested by the RGESN. The higher the value, the lighter the file (35 is SVT-AV1's default value, 23 is x264's).
- **`-maxrate` and `-bufsize`** cap the bitrate at 1.5 Mbit/s on average over 2 seconds. This cap is chosen according to the slowest connection targeted (see [criterion 2.3](../../specifications/2-3_connexion-bas-debit/)).
- **Audio**: `-ac 1` switches the track to mono for a speech video. According to the [Xiph.Org wiki](https://wiki.xiph.org/Opus_Recommended_Settings), Opus needs only 24 kbit/s in mono for speech, and 64 to 96 kbit/s in stereo for music.

**2. Adjust the quality according to how the video looks**, as for images under [criterion 5.2](../5-2_compression-images/): encode a difficult excerpt (fast movements, text on screen, gradients) at several quality levels.

```bash
for crf in 35 40 45; do
  ffmpeg -ss 00:01:00 -t 20 -i source.mp4 -vf "scale=-2:'min(720,ih)'" -an \
         -c:v libsvtav1 -preset 6 -crf $crf excerpt-crf$crf.webm
done
```

Watch the excerpts **at their actual display size** and choose the highest value without any visible defect, once per **type of video** (filmed conference, screen recording, animation…).

**3. Offer both versions in the `<video>` element.** Thanks to the `codecs` parameter, the browser takes the first source it can play, without downloading the others:

```html
<video controls preload="none" width="1280" height="720" poster="conference.webp">
  <source src="video-720p.webm" type='video/webm; codecs="av01.0.05M.08, opus"'>
  <source src="video-720p.mp4" type='video/mp4; codecs="avc1.64001F, mp4a.40.2"'>
</video>
```

AV1 should only come first if most of the installed base decodes it in hardware; otherwise, a VP9 version takes its place. `preload="none"` avoids any download before the click (see [criterion 4.1](../../ux-ui/4-1_lecture-automatique/)).

**4. Check the encoding.** `ffprobe`, supplied with FFmpeg, gives the codecs, the definition and the number of channels to be reported in the declaration:

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,channels,sample_rate \
        -of default=nw=1 video-720p.webm
```

The bitrate second by second shows whether the encoding really is variable and whether the cap holds:

```bash
ffprobe -v error -select_streams v:0 -show_entries packet=pts_time,size -of csv=p=0 video-720p.webm \
  | awk -F, '{ s = int($1); b[s] += $2 * 8 } END { for (i in b) printf "%d s: %d kbit/s\n", i, b[i] / 1000 }' \
  | sort -n
```

Tested on a 10-second sequence, 5 seconds of flat colour then 5 seconds of noise, the most difficult content to compress (720p, SVT-AV1 3.1.2):

| | Without a cap | With a cap at 1.5 Mbit/s |
|---|---:|---:|
| Bitrate on the flat colour | a few kbit/s | a few kbit/s |
| Bitrate on the noise, second by second | 13.8 to 19.6 Mbit/s | 1.1 to 2.8 Mbit/s |
| File weight | 10.8 MB | 1.3 MB |

The cap contains the complex scene, at the expense of its quality. It is not a strict limit: SVT-AV1 allows it to be exceeded by 50% ([`mbr-overshoot-pct`](https://gitlab.com/AOMediaCodec/SVT-AV1/-/blob/master/Docs/Parameters.md)), and the VP9 encoder `libvpx-vp9` complies with it even less.

**5. Check hardware decoding** on devices representative of the installed base. In Chrome or Edge, open the **Media** panel of the developer tools (“More tools” menu): during playback, **Hardware decoder** is `true` if the video is decoded by the graphics processor. In **Decoder name**, `Dav1dVideoDecoder` (AV1) or `VpxVideoDecoder` (VP9) indicate software decoding.

**6. Document in the declaration** the codecs and the type of encoding for each definition, as the testing methods require. For example:

| Definition | Video codec | Video encoding | Audio codec | Audio encoding |
|---|---|---|---|---|
| 720p | AV1 (WebM), H.264 fallback (MP4) | Variable bitrate capped at 1.5 Mbit/s, without HDR | Opus, AAC fallback | 24 kbit/s mono (fallback: 64 kbit/s mono) |

{{% /tab %}}

{{% tab tabName="Codecs and hardware decoding" id="Codecs et décodage matériel" %}}

Occupation(s) concerned: Developer, Software architect

The RGESN mentions three efficient codecs (AV1, VP9 and HEVC) and accepts H.264 as a fallback. According to [Can I use](https://caniuse.com/) (consulted on 13 December 2026), as a share of browsers used worldwide, and the [MDN documentation on video codecs](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs):

| Codec | Support | Hardware decoding | Role |
|---|---:|---|---|
| [AV1](https://caniuse.com/av1) | 81.04% (+ 15.2% partial) | Recent devices. Safari only plays AV1 with a hardware decoder: Mac M3 and later, iPhone 15 Pro, iPhone 16 and later (MDN) | Main codec, if the installed base decodes it in hardware |
| VP9 ([WebM](https://caniuse.com/webm)) | 96.65% (WebM container) | Fairly common (MDN) | The most widely playable efficient codec |
| [HEVC](https://caniuse.com/hevc) | 17.91% (+ 76.89% partial) | In Chrome, Edge and Firefox, support often limited to devices with a hardware decoder | Patented codec, subject to licensing (MDN) |
| [H.264](https://caniuse.com/mpeg4) | 97.54% | Very widespread (MDN) | Fallback only, from 720p |

**Playable does not mean decoded in hardware.** Chrome and Firefox play AV1 on all devices thanks to a software decoder (dav1d), and therefore through the processor when the device has no hardware decoder. The “majority of the playback devices” condition depends on the audience: AV1 may meet it for an internal tool used on recent computers; for a service for the general public, also used on older devices (see [criterion 2.1](../../specifications/2-1_profils-materiels/)), VP9 is the safest choice.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer

The [GR491](https://gr491.isit-europe.org/en/) (INR) has no criterion on video codecs. Its advice on audio, [“Are the CODECS of the sounds compressed to the maximum?”](https://gr491.isit-europe.org/en/crit.php?id=3-contents-lower-sound-quality-and-sampling-reduce-the-415cb5) ([recommendation 3 of the Content family](https://gr491.isit-europe.org/en/?famille=contents&num_reco=3)), nevertheless sets out the trade-off at the heart of 5.4: compression reduces the data exchanged, but requires “more CPU resources to decode”.

The RGESN settles it with hardware acceleration: a codec that is very efficient but decoded by the processor shifts the impact from the network to the device.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have only one factsheet labelled “RGESN 5.4”: [**RWEB 0108 — on compressing documents**](https://rweb.greenit.fr/fr/fiches/RWEB_0108-compresser-les-documents) (in French), which recommends compressing downloadable files, including videos. For a video, this lever has almost no effect: ZIP compression only saves 2.2% on the AV1 video from the [“Implementation”](#complement-mise-en-oeuvre) tab. Everything is decided at the encoding stage.

More useful, [**RWEB 0098 — “Optimize and generate media before importing them in a CMS”**](https://rweb.greenit.fr/en/fiches/RWEB_0098-optimize-and-generate-media-before-importing-them-in-a-cms), rated **4/5** for environmental impact and **5/5** for priority, recommends encoding media before importing them, with FFmpeg for example, rather than with CMS plugins that consume CPU, memory, network and storage.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 5.4 in its section [**7.2 Video and audio**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio). Its example: HandBrake “was able to bring down the size of a 1mn35 video in 720p by 38%” (from an HD original, according to the French version of the guide). This gain mainly comes from the switch to 720p, i.e. from the **definition**, which comes under [criterion 5.3](../5-3_definition-videos/). 5.4 is about another lever, at the same definition: the **codec** and its **settings**. The two add up.

The guide refers to compression “with no perceptible drop in quality”. Yet all the codecs mentioned by the RGESN use **lossy** compression: adjusting them means choosing a loss that cannot be seen.

{{% /tab %}}

{{% tab tabName="The Shift Project" %}}

Occupation(s) concerned: Developer

The guide [**“{{< lang fr >}}Comment réduire en 5 minutes le poids d'une vidéo tout en gardant une bonne qualité{{< /lang >}}”**](https://theshiftproject.org/app/uploads/2025/05/Guide-Reduire-le-poids-de-vos-videos-en-5-minutes_V6.pdf) (on reducing the weight of a video in 5 minutes while keeping good quality, in French), by Gauthier Roussilhe and The Shift Project (2019), details a setting for the free software [HandBrake](https://handbrake.fr/):

| Setting in the guide | Value | With regard to criterion 5.4 |
|---|---|---|
| Video encoder | “H264 (x264)” | From 720p, H.264 is only accepted as a fallback for a more efficient codec |
| Quality | “Constant Quality”, value 22 (19 to 23 in 720p, 20 to 24 in 1080p) | Variable bitrate: compliant |
| Dimensions | 1280 × 720 | Definition, which comes under [criterion 5.3](../5-3_definition-videos/) |
| Audio | Stereo, original bitrate kept | To be adapted: the RGESN asks for mono for dialogue |

The method remains valid with another encoder: HandBrake has offered AV1 (SVT-AV1) since [version 1.6.0](https://github.com/HandBrake/HandBrake/blob/master/NEWS.markdown), but the value 22 only applies to x264. The guide ends with an observation that goes beyond compression: reducing the weight of the videos “made me question whether they needed to be there at all. I decided to delete three of them”.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Software architect

The guideline [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) overlaps with 5.4:
- “Use widely supported, efficient formats that enable native presentation or playback where possible.”
- “Use hardware-accelerated playback when available and compatible with security requirements.”

A player that decodes the video itself, in JavaScript or WebAssembly, does without the device's hardware decoder.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks criteria [5.3](../5-3_definition-videos/), 5.4 and [5.5](../5-5_ecoute-seule/) **“Not applicable”**: “No video”. This is the case provided for by the RGESN for 5.4, but not for [5.3](../5-3_definition-videos/#plus-loin-retours-dexperience).

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validated”**, like criteria [5.3](../5-3_definition-videos/#plus-loin-retours-dexperience) and [5.6](../5-6_compression-audio/), relying on the platforms: “Video optimisation is handled directly by YouTube.” Yet the testing methods require the codecs, the type of encoding and the audio bitrate of each definition to be documented: the declaration gives none of them.

In a [post on its tech blog](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80) from December 2025, picked up by [Streaming Media Blog](https://www.streamingmediablog.com/2025/12/netflix-av1.html), Netflix states that AV1 accounts for about **30%** of viewing, behind H.264. AV1 sessions use **one third less bandwidth**, with **45%** fewer buffering interruptions. **88%** of televisions and set-top boxes certified between 2021 and 2025 support AV1. Netflix keeps H.264 for other devices: this is the pattern in 5.4, an efficient codec with a fallback.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer

- [criterion 5.3](../5-3_definition-videos/) (video definition): 5.3 is about the **definition**, 5.4 about the **codec**. Below 720p, the testing methods for 5.4 accept H.264 alone, provided that the encoding uses a variable bitrate;
- [criterion 5.6](../5-6_compression-audio/) (audio compression): the choice between mono and stereo;
- [criterion 5.5](../5-5_ecoute-seule/) (audio-only mode): the soundtrack is then all that is transferred;
- [criterion 2.10](../../specifications/2-10_services-tiers/) (third-party services): an embedded YouTube video must also validate 5.4. Right-clicking on the player, then “Stats for nerds”, displays the codecs received;
- [criterion 2.3](../../specifications/2-3_connexion-bas-debit/) (low-speed connection): the reference bandwidth for choosing the cap.

{{% /tab %}}
{{< /tabs >}}
