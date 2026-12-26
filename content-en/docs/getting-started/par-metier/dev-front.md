---
weight: 100
title: "Frontend developer: RGESN criteria"
linkTitle: "Frontend developer"
description: "The role of a frontend developer in a digital ecodesign approach, and the practical steps to take."
icon: "code"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The frontend developer turns design choices into code. This is where most of the compatibility criteria are decided (old devices, old browser versions, poor connections), along with the actual weight sent to the user's device.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) — Ecodesign review | Top priority | Include reducing environmental impact as a code review criterion, in the same way as quality or security. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/) — Standard and interoperable technologies | Top priority | Prefer standard and interoperable web technologies to solutions that are proprietary or specific to a closed environment. |

## 2. Specifications

| Criterion | Priority | What to do |
|---|---|---|
| [2.1](../../../rgesn/specifications/2-1_profils-materiels/) — Hardware profiles | Top priority | Develop for the hardware profiles defined for the service, as old as possible, without requiring the resources of the latest generation. |
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/) — Older device models | Top priority | Test critical features on a device with a processor released 10 years ago or more. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/) — Low-speed or offline connection | Recommended | Reduce the weight transferred and the number of requests; test with the speed limited to 512 kbit/s and on 3G. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/) — Older OS and browser versions | Top priority | Declare an explicit compatibility range (Browserslist) and enforce it in CI. |
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/) — Display devices | Top priority | Implement a mobile-first responsive design rather than duplicating the interface for each device. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/) — Design and code review | Recommended | Add environmental impact to the code review criteria: added weight, requests, dependencies. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/) — Off-the-shelf interface components | Moderate | Only import the components used from the interface library, and remove unused CSS and JavaScript. |

## 4. UX/UI

| Criterion | Priority | What to do |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/) — Disabling autoplay | Top priority | Disable autoplay for videos, sounds and animations. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/) — No infinite scroll | Top priority | Replace infinite scroll with pagination or a “see more” button. |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/) — Optimised clickstream | Recommended | Implement short journeys for the main features, and remove the code of features that statistics show to be unused. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/) — User's choice to enable a third-party service | Recommended | Replace third-party embeds (video, map, social media) with a facade, loaded on click. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/) — Native functional components | Moderate | Prefer the native components of the browser, system or language to added libraries. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/) — Informative video, audio and animated content | Recommended | Do not include any purely decorative video, sound or animation. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/) — Choice of the leanest format | Moderate | Offer the lightest format that meets the need: text rather than an image, an image rather than a video. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/) — Limiting downloaded fonts | Moderate | Limit the number of fonts downloaded, or use system fonts. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) — Limiting server requests during user input | Moderate | Delay autocomplete requests (delay, minimum number of characters) and cache their responses. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/) — Information about the expected input format | Moderate | State the expected format and validate the form in the browser (HTML attributes) before it is sent. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/) — Information on expected file size and formats | Moderate | Display the size and formats accepted, and check the file in the browser before the transfer. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) — Information on features with a high environmental impact | Recommended | Tell users, before use, about features with a high environmental impact. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/) — Limiting notifications | Top priority | Limit notifications to what is necessary, and let users disable them. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/) — No manipulative techniques (dark patterns) | Recommended | Do not implement manipulative techniques (chained playback, fake countdowns, hidden unsubscribe option), and flag those that are requested. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/) — Control of usage and lean mode | Recommended | Give users a way to monitor and reduce their usage, for example a lean mode. |

## 5. Content

| Criterion | Priority | What to do |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/) — File format suited to each image | Recommended | Choose the right format for each image: SVG for vector illustrations, AVIF or WebP for photos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/) — Compression level suited to each image | Recommended | Set the compression of each image according to its content and display context. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/) — Video definition suited to the content and the device | Top priority | Offer each video in several definitions, and let the player choose according to the screen and connection. |
| [5.5](../../../rgesn/contenus/5-5_ecoute-seule/) — “Audio-only” mode for videos | Top priority | Offer an “audio-only” mode in the player that only downloads the soundtrack. |

## 6. Frontend

| Criterion | Priority | What to do |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/) — Maximum weight and request limit per screen | Recommended | Set a weight and request budget per screen, and check it in continuous integration. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/) — User-side caching | Recommended | Configure the caching of resources: Cache-Control headers, versioned file names. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/) — Compression of transferred resources | Moderate | Check that text resources are served compressed (gzip, Brotli). |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/) — Image dimensions suited to the display | Recommended | Serve images at their display dimensions, with the srcset and sizes attributes. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/) — Loading only useful resources | Recommended | Load on demand the images, scripts and content that are off-screen or specific to an interaction. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/) — Use of sensors limited to the needs of the service | Moderate | Only use sensors (geolocation, camera, accelerometer…) when and as often as the service needs them. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/) — Static resources on a single domain | Moderate | Host fonts, scripts and styles on the service's domain rather than on third-party CDNs. |

## 7. Backend

| Criterion | Priority | What to do |
|---|---|---|
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/) — Information about processing in progress | Moderate | Display the status of a process in progress, so that users do not repeat their request. |

---

See the page [Frontend developer: tools](../../../outils/par-metier/dev-front/) for practical tools to measure and check each of these points.
