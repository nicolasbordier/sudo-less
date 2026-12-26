---
weight: 300
title: "Mobile developer: RGESN criteria"
linkTitle: "Mobile developer"
description: "The role of a mobile developer in a digital ecodesign approach, and the practical steps to take."
icon: "smartphone"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The mobile developer is directly responsible for the useful life of the smartphones and tablets targeted by the service: compatibility with old OS versions, battery management, and an offline mode so that the application remains usable on a poor connection.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/) — Standard and interoperable technologies | Top priority | Consider a PWA (lighter and backward compatible) before choosing a native application. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/) — Open APIs for hardware | Recommended | Document and open up the APIs of the hardware controlled, so that it can be reused after the end of life of the service. |

## 2. Specifications

| Criterion | Priority | What to do |
|---|---|---|
| [2.1](../../../rgesn/specifications/2-1_profils-materiels/) — Hardware profiles | Top priority | Define with the team the profiles of smartphones and tablets supported, as old as possible, and develop for them. |
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/) — Older device models | Top priority | Test the critical features of a native application on an actual device released 7 years ago or more, with the latest OS version it receives. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/) — Low-speed or offline connection | Recommended | Provide an offline mode (local storage, synchronisation queue) for the features that allow it. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/) — Older OS and browser versions | Top priority | Maintain compatibility with mobile OS versions that are 5 years old. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/) — Design and code review | Recommended | Add environmental impact to the code review criteria: application size, requests, battery. |

## 3. Architecture

| Criterion | Priority | What to do |
|---|---|---|
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/) — Corrective updates for equipment | Top priority | Publish security patches throughout the announced lifespan of the devices supported. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/) — Separating patch and feature updates | Moderate | Deliver patches separately from new features, so as not to impose a heavier version. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) — Incremental updates | Moderate | Distribute incremental updates rather than the whole application. |

## 4. UX/UI

| Criterion | Priority | What to do |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/) — Disabling autoplay | Top priority | Disable autoplay for videos, sounds and animations. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/) — No infinite scroll | Top priority | Replace infinite scroll with pagination or a “see more” button. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/) — Native functional components | Moderate | Use the system's native components rather than added interface libraries. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/) — Limiting notifications | Top priority | Limit push notifications to what is necessary, and let users disable them. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/) — Control of usage and lean mode | Recommended | Give users a way to monitor and reduce their usage, for example a lean mode. |

## 5. Content

| Criterion | Priority | What to do |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/) — File format suited to each image | Recommended | Choose the format of each image: vector for icons, AVIF or WebP for photos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/) — Compression level suited to each image | Recommended | Set the compression of each image according to its content and display context. |

## 6. Frontend

| Criterion | Priority | What to do |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/) — Maximum weight and request limit per screen | Recommended | Set a weight and request budget per screen, and measure it with each version. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/) — User-side caching | Recommended | Cache responses and images in the application. |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/) — Image dimensions suited to the display | Recommended | Download images with the dimensions of the device's screen. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/) — Loading only useful resources | Recommended | Only load the data and resources of the screen displayed. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/) — Use of sensors limited to the needs of the service | Moderate | Only use the GPS, camera or accelerometer when and as often as necessary. |

---

See the page [Mobile developer: tools](../../../outils/par-metier/dev-mobile/) for practical tools to measure and check each of these points.
