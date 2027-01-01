---
weight: 600
title: "5.6 - Suitable audio compression"
description: "RGESN criterion 5.6: encode audio content with an efficient codec (Opus, AAC), in mono for speech, stay below 1 MB per minute and document the codecs and bitrates used."
icon: "audiotrack"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service offer audio content whose compression mode is adapted to the content and listening context?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Content |
| **Criterion** | 5.6 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not use audio content |
| **Occupations concerned** | Developer, IT Manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.6/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce the size of audio content uploaded by users and therefore the required IT resources.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

To reduce the size of audio content, consider the following:

- use efficient audio codecs (currently: Opus, AAC, HE-AAC, HE-AAC v2, HD-AAC, Dolby E-AC-3 or Dolby AC-4), avoiding the largest formats. All web browsers support an audio-only stream (without accompanying video) with the Opus codec, in a WebM container, and with the AAC codec, in an MP4 container;
- optimisation of bitrate, compression ratio, and sample rate within the format;
- suitable choice: stereo for music or mono for dialogue;
- avoid a megabytes to duration in minutes ratio greater than 1.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the service meets the following conditions:

- the audio content available on the digital service is offered with an efficient audio codec, currently Opus, AAC, HE-AAC, HE-AAC v2, HD-AAC, Dolby E-AC-3 or Dolby AC-4 (an inefficient codec may be offered as a fallback, provided that a more efficient one is available to compatible devices);
- document the audio codec(s) used, the type of audio encoding: bitrate, number of channels in the digital service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer

**1. Encode once, before publishing online** (factsheet [RWEB 0104](#sources-rweb-greenit)), from the original uncompressed file. Depending on the content:

```bash
# Speech (podcast, conference, interview): Opus mono, 24 kbit/s
ffmpeg -i interview.wav -c:a libopus -b:a 24k -ac 1 interview.webm

# Fallback and RSS feed: AAC mono, 48 kbit/s at 24 kHz
ffmpeg -i interview.wav -c:a aac -b:a 48k -ac 1 -ar 24000 -movflags +faststart interview.m4a

# Music: Opus stereo, 96 kbit/s
ffmpeg -i concert.wav -c:a libopus -b:a 96k concert.webm
```

- **Bitrate**: 24 kbit/s in mono for an audiobook or a podcast, 64 to 96 kbit/s in stereo for music are the values given by the [Xiph.Org wiki](https://wiki.xiph.org/Opus_Recommended_Settings), which suggests adjusting them by ear.
- **Channels**: `-ac 1` switches to mono, as the RGESN asks for dialogue. An interview recorded in stereo generally contains no useful spatial information.
- **Sample rate**: with Opus, there is nothing to set. The encoder itself chooses the frequency band reproduced according to the bitrate, and reproduces the whole audible band from 16 kbit/s in mono for voice, according to the same wiki. With AAC, 48 kbit/s at 24 kHz remains within Apple Podcasts' range for mono (see the [“Formats and compatibility”](#complement-formats-et-compatibilite) tab).
- **Quality**: listen to the result again with headphones, on a demanding passage (high-pitched voice, theme music, laughter). If defects appear, go up one notch, as for images under [criterion 5.2](../5-2_compression-images/).

**2. Offer both formats in the `<audio>` element.** The browser takes the first one it can play and only downloads that one:

```html
<audio controls preload="none">
  <source src="interview.webm" type='audio/webm; codecs="opus"'>
  <source src="interview.m4a" type='audio/mp4; codecs="mp4a.40.2"'>
</audio>
<p><a href="interview.m4a" download>Download the interview (AAC, 22 MB)</a></p>
```

`preload="none"` avoids any download before playback (factsheet [RWEB 0106](https://rweb.greenit.fr/fr/fiches/RWEB_0106-eviter-la-lecture-et-le-chargement-automatique-des-videos-et-des-sons) in French, [criterion 4.1](../../ux-ui/4-1_lecture-automatique/)). The download link states the weight of the file, as [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/) requires above 10 MB.

**3. Check the threshold of 1 MB per minute** on all the audio files published, with `ffprobe` (supplied with FFmpeg):

```bash
for f in *.webm *.m4a *.mp3; do
  [ -e "$f" ] || continue
  ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f" \
    | awk -F, -v f="$f" '{ r = $2 / 1e6 / ($1 / 60); printf "%s: %.2f MB/min%s\n", f, r, (r > 1 ? "  <- above 1 MB/min" : "") }'
done
```

Tested on 20 October 2026 on a 60-second test source (noise and sine wave), the command displays 0.17 MB/min for Opus mono at 24 kbit/s, 0.37 MB/min for AAC mono at 48 kbit/s and 1.44 MB/min, above the threshold, for an MP3 at 192 kbit/s.

**4. Document in the declaration** the codec, bitrate and channels of each type of content, as the testing methods require. For example:

| Type of content | Codec | Fallback | Bitrate | Channels |
|---|---|---|---:|---|
| Podcasts and interviews | Opus (WebM) | AAC (MP4), also used in the RSS feed | 24 kbit/s (fallback: 48 kbit/s) | Mono |
| Music | Opus (WebM) | AAC (MP4) | 96 kbit/s (fallback: 128 kbit/s) | Stereo |

{{% /tab %}}

{{% tab tabName="The threshold of 1 MB per minute" id="Le seuil de 1 Mo par minute" %}}

Occupation(s) concerned: Developer

The threshold in the [“Implementation”](#rgesn-mise-en-oeuvre) section can be converted into a bitrate: 1 MB per minute (1,000,000 bytes) corresponds to about **133 kbit/s**. The weight of an audio file depends almost entirely on its bitrate and duration. For one minute, at the nominal bitrate:

| Encoding | Bitrate | Weight per minute | One hour |
|---|---:|---:|---:|
| WAV, CD quality (uncompressed) | 1,411 kbit/s | 10.6 MB | 635 MB |
| MP3 or AAC stereo | 192 kbit/s | 1.44 MB | 86 MB |
| AAC stereo | 160 kbit/s | 1.20 MB | 72 MB |
| MP3 or AAC stereo | 128 kbit/s | 0.96 MB | 58 MB |
| Opus stereo (music) | 96 kbit/s | 0.72 MB | 43 MB |
| AAC mono (speech) | 48 kbit/s | 0.36 MB | 22 MB |
| Opus mono (speech) | 24 kbit/s | 0.18 MB | 11 MB |

Three lessons:
- **The threshold is generous.** An MP3 at 128 kbit/s, a common setting, falls just below it. The threshold excludes files that are uncompressed or encoded at a high bitrate, not average settings.
- **For speech, you can aim much lower.** A one-hour interview weighs 58 MB in stereo MP3 at 128 kbit/s and 11 MB in mono Opus at 24 kbit/s, i.e. five times less.
- **The threshold is not a condition of the testing methods.** The RGESN places it in the [“Implementation”](#rgesn-mise-en-oeuvre) section: only the codec and the documentation determine validation. It remains a good monitoring indicator, as in the factsheet [RWEB 0105](#sources-rweb-greenit).

[The Shift Project's guide](../5-4_compression-videos/#sources-the-shift-project) (in French) considers the gain “minimal” below 160 kbit/s for the soundtrack of a video, and advises keeping the original bitrate. For audio-only content, such a setting exceeds the threshold: 1.2 MB per minute at 160 kbit/s.

{{% /tab %}}

{{% tab tabName="Formats and compatibility" id="Formats et compatibilité" %}}

Occupation(s) concerned: Developer, IT Manager

According to [Can I use](https://caniuse.com/) (consulted on 13 December 2026), as a share of browsers used worldwide:

| Codec | Support | Comment | According to the RGESN |
|---|---:|---|---|
| [Opus](https://caniuse.com/opus) | 93.29% (+ 4.07% partial) | Safari on macOS: only from macOS 15.4 | Efficient |
| [AAC](https://caniuse.com/aac) | 95.11% (+ 2.43% partial) | Firefox: only in an MP4 container, if the system provides the decoder | Efficient |
| [MP3](https://caniuse.com/mp3) | 97.54% | Playable everywhere | Fallback only |

The RGESN's statement (“All web browsers support” Opus in WebM and AAC in MP4) is therefore true with a few exceptions, which offset each other: offering **both** covers almost all browsers.

Two other criteria come into the choice:
- **Licences.** According to [MDN](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Audio_codecs), AAC is a “patent-encumbered” format, whereas the patents on MP3 have expired. Opus is free.
- **Podcasts.** In practice, an RSS feed only offers one file per episode (a single `enclosure` tag), with no possible fallback. Yet, according to its [audio requirements](https://podcasters.apple.com/support/893-audio-requirements), Apple Podcasts only accepts “MP3 or AAC formats” in RSS feeds, and “strongly” recommends AAC. For mono, Apple indicates 40 to 80 kbit/s at 22.05 or 24 kHz, without distinguishing speech from music. A podcast distributed by RSS will therefore be in **AAC**, with Opus as the main version on the site if desired.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer

The [GR491](https://gr491.isit-europe.org/en/) (INR) devotes two pieces of advice to sound. The first, [“Is the definition of the sound suitable?”](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-the-sounds-broadcast-by-the-service-are-c9e848), in [recommendation 9 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9), suggests a simple test: “Is the expected sound quality specified?” It lists the levers: “their duration, the number of repetitions, the quality of the sound and finally the type of encoding (Codec) used”.

The second, [“Are the CODECS of the sounds compressed to the maximum?”](https://gr491.isit-europe.org/en/crit.php?id=3-contents-lower-sound-quality-and-sampling-reduce-the-415cb5), also mentioned under [criterion 5.4](../5-4_compression-videos/), asks to check that the reduced quality remains “comprehensible”.

Both pieces of advice warn against the cost of decoding: some highly compressed codecs would require “a lot of processing resources, which greatly reduces the overall benefit”. For video, this is a real issue (see [criterion 5.4](../5-4_compression-videos/#complement-codecs-et-decodage-materiel)). For audio, it matters little: according to [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities/decodingInfo), the browsers' Media Capabilities API considers all supported audio codecs to be power-efficient (“All supported audio codecs report `powerEfficient` as true”).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have two factsheets labelled “RGESN 5.6”. The more direct one is [**RWEB 0105 — “Adapt sounds to the listening context”**](https://rweb.greenit.fr/en/fiches/RWEB_0105-adapt-sounds-to-the-listening-context). This is where the RGESN's threshold comes from: its validation rule counts the audio tracks whose ratio of weight in megabytes to duration in minutes is greater than 1, with a target of **zero**.

The factsheet and the RGESN differ on codecs. The factsheet recommends MP3, which the RGESN only accepts as a fallback. Its validation rule counts proprietary (non-free) audio codecs as defects, including AAC, which the RGESN considers efficient. **Opus**, with a fallback in **MP3** at 128 kbit/s at most, satisfies both, except for podcast RSS feeds, where AAC remains necessary (see the [“Formats and compatibility”](#complement-formats-et-compatibilite) tab).

The factsheet [**RWEB 0104 — “Encode sounds outside the CMS”**](https://rweb.greenit.fr/en/fiches/RWEB_0104-encode-sounds-outside-the-cms), rated **4/5** for environmental impact and **5/5** for priority, adds an organisational principle: convert and optimise sounds before putting them online, because a web server is not optimised for (re-)encoding audio files.

The second factsheet labelled 5.6, [**RWEB 0108 — on compressing documents**](https://rweb.greenit.fr/fr/fiches/RWEB_0108-compresser-les-documents) (in French), is about files to be downloaded (see [criterion 5.4](../5-4_compression-videos/#sources-rweb-greenit)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 5.6 in its section [**7.2 Video and audio**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio), also mentioned under criteria [5.3](../5-3_definition-videos/) to [5.5](../5-5_ecoute-seule/): “Offering audio that has been compressed efficiently and in a way suitable for its use and context would fulfill the recommendations of Criterion 5.6”.

The guide advises: “a lot of audio can be compressed into mp3 with softwares like Adobe Audition, the free encoder Lame, or free websites, all without any perceptible drop in quality for the user”. For the RGESN, MP3 is only a fallback format: Opus or AAC give a lighter file for the same quality.

It adds that “in the field of music or cinema, it will likely be preferable not to compress any of the files”. This advice applies to production and archiving, where a file will be reworked: MDN then recommends avoiding lossy compression, which gets worse each time a file is re-encoded. For **distribution**, even of music, the RGESN on the contrary asks for an efficient codec, in stereo and at a suitable bitrate.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover 5.6 in two guidelines. [**“Optimize media to reduce resource use”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), also mentioned under [criterion 5.4](../5-4_compression-videos/#sources-w3c-web-sustainability-guidelines), asks for the use of “widely supported, efficient” formats. [**“Reduce data transfer with compression”**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) adds, in its **Media compression** success criterion: “Compress media files such as images, video, and audio before uploading anywhere to reduce storage and transfer requirements.” This is step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab: encode before publishing online.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks criterion 5.6 **“Not applicable”**: “No audio”.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) also mark it **“Not applicable”** (assessment of 28 May 2024), without justification. Yet their declaration states, under [criterion 5.5](../5-5_ecoute-seule/#plus-loin-retours-dexperience), that their interviews exist “in podcast format”: if the service offers these episodes, the criterion applies.

Three public audio files, from two services, analysed with `ffprobe` on 20 October 2026:

| File | Codec | Channels | Bitrate | Weight per minute |
|---|---|---|---:|---:|
| Column from the France Inter podcast [“{{< lang fr >}}Signé Anne Rosencher{{< /lang >}}”](https://radiofrance-podcast.net/podcast09/podcast_34fde451-ca3d-463e-b8b3-fe132776cd78.xml) (3 min 01, episode of 3 July 2026) | AAC | Stereo | 192 kbit/s | 1.46 MB |
| Audio version of a 56-min interview on [Framatube](https://framatube.org/) (PeerTube), file for podcasts | AAC | Stereo | 109 kbit/s | 0.83 MB |
| Same interview, audio version from the HLS player | AAC | Stereo | 129 kbit/s | 0.98 MB |

All these files use an efficient codec according to the RGESN: the codec condition of the testing methods is met. But they are speech, encoded in stereo at a bitrate designed for music:
- **Radio France** exceeds the threshold of 1 MB per minute. Yet the RSS feed announces 2,896,000 bytes for this episode, which would correspond to 128 kbit/s; the file served weighs 4,405,209. In AAC mono at 48 kbit/s, within Apple's range for mono, the column would weigh four times less.
- **PeerTube** keeps the audio bitrate of the file sent (up to 384 kbit/s) and forces stereo when it re-encodes the sound, as a comment in its [source code](https://github.com/Chocobozzz/PeerTube/blob/develop/packages/ffmpeg/src/ffmpeg-default-transcoding-profile.ts) says (“Force stereo as it causes some issues with HLS playback in Chrome”). The audio must therefore be adjusted **before** sending, as the factsheet [RWEB 0104](#sources-rweb-greenit) recommends. In Opus mono at 24 kbit/s, this 56-minute interview would weigh about 10 MB, compared with 47 and 55 MB.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer

- [criterion 5.4](../5-4_compression-videos/) (video compression) refers to 5.6 for the soundtrack of videos: same codecs, same choice between mono and stereo;
- [criterion 5.5](../5-5_ecoute-seule/) (“audio-only” mode): only the soundtrack is transferred, and its bitrate determines the gain;
- [criterion 4.7](../../ux-ui/4-7_choix-sobre-format/) (choice of the leanest format): for a conference or an interview, audio alone can replace video;
- [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (file weight and formats): a one-hour episode in MP3 at 128 kbit/s exceeds 10 MB, so its weight must be displayed before downloading;
- [criterion 4.1](../../ux-ui/4-1_lecture-automatique/) (autoplay): a sound that does not start by itself is not downloaded for nothing.

{{% /tab %}}
{{< /tabs >}}
