---
weight: 400
title: "UX Designer: RGESN criteria"
linkTitle: "UX Designer"
description: "The role of a UX designer in a digital ecodesign approach, and the practical steps to take."
icon: "palette"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

A large share of the environmental impacts of a digital service is decided before a single line of code is written: when the UX designer questions the need, frames the functional scope and makes the first interface choices. This is the stage where simplifying costs the least.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.1](../../../rgesn/strategie/1-1_evaluation-utilite/) — Utility assessment | Top priority | Question the real utility of the service and of each feature before designing a solution. |
| [1.2](../../../rgesn/strategie/1-2_cibles-utilisatrices/) — Target users | Top priority | Define the target users, their real needs and the equipment they actually use. |

## 2. Specifications

| Criterion | Priority | What to do |
|---|---|---|
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/) — Display devices | Top priority | Design mobile first, with a responsive interface rather than a version for each device. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/) — Off-the-shelf interface components | Moderate | Choose or create a lightweight design system, and only use the components needed. |

## 4. UX/UI

| Criterion | Priority | What to do |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/) — Disabling autoplay | Top priority | Disable autoplay for videos, sounds and animations. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/) — No infinite scroll | Top priority | Replace infinite scroll with pagination or a “see more” button. |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/) — Optimised clickstream | Recommended | Shorten the journey for each main feature, based on user tests. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/) — User's choice to enable a third-party service | Recommended | Only load a third-party service (video, map, social media…) after an action by the user. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/) — Informative video, audio and animated content | Recommended | Only keep videos, sounds and animations that convey information. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/) — Choice of the leanest format | Moderate | Choose the leanest format that meets the need: text rather than an image, an image rather than a video. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/) — Information about the expected input format | Moderate | State the expected input format, and check the form in the browser before sending it. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/) — Information on expected file size and formats | Moderate | State the size and file formats accepted before the transfer, and check them in the browser. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) — Information on features with a high environmental impact | Recommended | Tell users, before use, about features with a high environmental impact. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/) — Limiting notifications | Top priority | Limit notifications to what is necessary, and let users disable them. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/) — No manipulative techniques (dark patterns) | Recommended | Remove manipulative techniques that encourage people to consume more: chained playback, reminders, fake countdowns. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/) — Control of usage and lean mode | Recommended | Give users a way to monitor and reduce their usage, for example a lean mode. |

## 6. Frontend

| Criterion | Priority | What to do |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/) — Maximum weight and request limit per screen | Recommended | Set a weight and request budget per screen from the mock-up stage. |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/) — Image dimensions suited to the display | Recommended | Plan the display dimensions of images, so that they are produced at the right size. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/) — Loading only useful resources | Recommended | Design screens that only display what is useful, and the rest on demand. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/) — Use of sensors limited to the needs of the service | Moderate | Only ask for access to sensors when the feature needs them. |

---

See the page [UX Designer: tools](../../../outils/par-metier/ux-designer/) for practical tools to support these decisions from the design phase.
