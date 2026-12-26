---
weight: 300
title: "Implementation: RGESN criteria"
linkTitle: "Implementation"
description: "The RGESN criteria to apply during the implementation phase of a digital project."
icon: "code_blocks"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The RGESN does not assign any criterion to the **implementation** phase, apart from criteria 1.3, 1.4 and 1.8, which apply to all phases: it places almost all the others in the design phase, where they are decided. Yet many are put into practice and checked as development progresses. This page brings them together, with what to do at this stage; the official phase of each criterion is still shown in its factsheet.

## 1. Strategy

| Criterion | Roles concerned | What to do |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/) — Ecodesign supervisor | Project leader, CSR/digital sustainability manager | Make sure that the ecodesign supervisor remains involved in implementation choices, not just in the initial scoping. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) — Ecodesign review | CSR/digital sustainability manager, IT Manager, Developer | Include reducing environmental impact as a code review criterion, on an ongoing basis. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/) — Open source efforts | Project leader, Development manager, Chief legal officer | Publish the code as development progresses rather than all at once at the end. |

## 2. Specifications

| Criterion | Roles concerned | What to do |
|---|---|---|
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/) — Older device models | IT Manager, CSR/digital sustainability manager, Developer | Test critical features on an old device before each major version. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/) — Low-speed or offline connection | IT Manager, CSR/digital sustainability manager, Developer | Test each version on 3G and at 512 kbit/s, with the browser's or emulator's speed throttling. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/) — Older OS and browser versions | IT Manager, CSR/digital sustainability manager, Developer | Enforce the target range of browsers and OSs in continuous integration (for example with Browserslist). |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/) — Design and code review | Software architect, Developer, CSR/digital sustainability manager | Make environmental impact a criterion of every code review. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/) — Off-the-shelf interface components | Designer, Developer, IT Manager | Only import the components used, and remove unused CSS and JavaScript. |

## 4. UX/UI

| Criterion | Roles concerned | What to do |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/) — Disabling autoplay | Developer, UX/UI designer, Quality control manager | Disable autoplay for videos, sounds and animations. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/) — No infinite scroll | Developer, Designer, UX/UI designer | Replace infinite scroll with pagination or a “see more” button. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/) — User's choice to enable a third-party service | Developer, Quality control manager, Data protection manager | Replace third-party embeds (video, map, social media) with a facade, loaded on click. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/) — Native functional components | Developer, Software architect | Prefer the native components of the browser, system or language to added libraries. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/) — Limiting downloaded fonts | Developer, Software architect | Limit the number of fonts downloaded, or use system fonts. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) — Limiting server requests during user input | Developer, Software architect | Delay autocomplete requests (delay, minimum number of characters) and cache their responses. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/) — Information about the expected input format | UX/UI designer, Developer | Validate forms in the browser (HTML attributes) before they are sent. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/) — Information on expected file size and formats | UX/UI designer, Developer, Software architect | Check the size and format of files in the browser before the transfer. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/) — Limiting notifications | UX/UI designer, Developer | Limit notifications to what is necessary, and let users disable them. |

## 5. Content

| Criterion | Roles concerned | What to do |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/) — File format suited to each image | Developer, Software architect | Convert each image into the right format, preferably automatically on publication. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/) — Compression level suited to each image | Developer, Software architect | Set the compression of each image, and automate it in the publishing pipeline. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/) — Video definition suited to the content and the device | Developer, Software architect, Project leader | Produce each video in the useful definitions, not beyond what the content requires. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/) — Efficient and suitable video compression | Developer, Software architect | Encode videos at a variable bitrate with an efficient codec (AV1, VP9 or HEVC), with H.264 as a fallback. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/) — Suitable audio compression | Developer, IT Manager | Compress audio content according to its nature: speech or music. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/) — File format suited to each document | Developer, IT Manager | Compress documents at source, without losing their accessibility. |

## 6. Frontend

| Criterion | Roles concerned | What to do |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/) — Maximum weight and request limit per screen | Developer, UX/UI designer, Product manager | Check the weight and request budget of each screen in continuous integration. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/) — User-side caching | Systems administrator, Developer, Software architect | Configure the caching of resources: Cache-Control headers, versioned file names. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/) — Compression of transferred resources | Developer, Systems administrator, Software architect | Check that text resources are served compressed (gzip, Brotli). |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/) — Image dimensions suited to the display | Developer, UX/UI designer | Serve images at their display dimensions, with the srcset and sizes attributes. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/) — Loading only useful resources | Developer, UX/UI designer | Load on demand the images, scripts and content that are off-screen or specific to an interaction. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/) — Use of sensors limited to the needs of the service | Developer, UX/UI designer | Only use sensors (geolocation, camera, accelerometer…) when and as often as the service needs them. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/) — Static resources on a single domain | Systems administrator, Developer, Software architect | Host fonts, scripts and styles on the service's domain rather than on third-party CDNs. |

## 7. Backend

| Criterion | Roles concerned | What to do |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/) — Server cache for the most popular data | Systems administrator, Developer, Software architect | Cache the most requested data on the server side. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/) — Information about processing in progress | Developer, Product manager | Display the status of long processes, so that users do not repeat their request. |

## 9. Algorithms

| Criterion | Roles concerned | What to do |
|---|---|---|
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/) — Limiting the amount of training | Project leader, Data Scientist, Software architect, CSR/digital sustainability manager | Limit the amount of training, starting if possible from a pre-trained model. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/) — Training data limited to what is necessary | Data Scientist, Software architect, CSR/digital sustainability manager, Data protection manager, Developer | Limit training data to what is strictly necessary. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/) — Model compression | Data Scientist, Software architect, CSR/digital sustainability manager | Compress models: quantisation, pruning, distillation. |

---

See the page [Implementation: tools](../../../outils/par-phase-projet/implementation/) for the practical tools already documented for this stage (continuous impact measurement, performance budgets in CI).
