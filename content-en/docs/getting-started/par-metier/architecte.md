---
weight: 500
title: "Architect: RGESN criteria"
linkTitle: "Architect"
description: "The role of a software architect in a digital ecodesign approach, and the practical steps to take."
icon: "account_tree"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The architect lays the technical foundations (choice of components, sizing, open interfaces) that shape all the development team's later choices. Correcting them afterwards costs far more than getting them right from the start.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/) — Standard and interoperable technologies | Top priority | Choose standard and interoperable technologies rather than proprietary or closed solutions. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/) — Open APIs for hardware | Recommended | Design documented and open APIs for any hardware controlled by the service. |

## 2. Specifications

| Criterion | Priority | What to do |
|---|---|---|
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/) — Design and code review | Recommended | Include reducing the impacts of each feature among the objectives of design reviews. |
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/) — Maintenance and decommissioning | Top priority | Plan the maintenance and decommissioning of the service from the design stage: inventory, periodic review, removal of what is no longer used. |
| [2.10](../../../rgesn/specifications/2-10_services-tiers/) — Third-party services | Top priority | Assess the impact of third-party services (video, map, audience measurement…) before integrating them, and check their approach (criteria 1.4 and 1.5). |

## 3. Architecture

| Criterion | Priority | What to do |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/) — Ecodesigned architecture, resources and components | Top priority | Choose frameworks and components by comparing their footprint, and document this choice in the declaration. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/) — Elastic architecture and resource adaptation | Recommended | Automatically adapt resources to the actual load: scaling, shutdown when not in use. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/) — Evolution of protocols | Moderate | Support recent protocols (HTTPS with TLS 1.3, HTTP/2 or HTTP/3, IPv6) and be able to change them without a redesign. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/) — Corrective updates for equipment | Top priority | Guarantee corrective updates throughout the planned lifespan of the equipment and software linked to the service. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/) — Separating patch and feature updates | Moderate | Deliver patches separately from new features, so that users can secure their device without weighing it down. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) — Incremental updates | Moderate | Distribute incremental updates rather than replacing all the code with each version. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/) — Optimising development, preproduction and test environments | Moderate | Size development, preproduction and test environments according to need, and switch them off when they are not in use. |

## 4. UX/UI

| Criterion | Priority | What to do |
|---|---|---|
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/) — Native functional components | Moderate | Prefer the native components of the browser, system or language to added libraries. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/) — Limiting downloaded fonts | Moderate | Limit downloaded fonts to two families and four variants at most, or stick to system fonts. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) — Limiting server requests during user input | Moderate | Design input so as to limit requests to the server: restricted autocomplete, checks in the browser when possible. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/) — Information on expected file size and formats | Moderate | Plan for the size and format of files to be checked in the browser, before the transfer, in addition to the limit on the server side. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) — Information on features with a high environmental impact | Recommended | Identify high-impact features (export, high-quality video, long process) and plan to inform users before use. |

## 5. Content

| Criterion | Priority | What to do |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/) — File format suited to each image | Recommended | Set up a publishing pipeline that converts each image into the right format (SVG, AVIF or WebP). |
| [5.2](../../../rgesn/contenus/5-2_compression-images/) — Compression level suited to each image | Recommended | Include in the publishing pipeline a compression of each image suited to its content. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/) — Video definition suited to the content and the device | Top priority | Provide several definitions for each video, a default one in standard quality and a lean mode. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/) — Efficient and suitable video compression | Top priority | Choose a variable bitrate video encoding pipeline with an efficient codec (AV1, VP9 or HEVC), with H.264 as a fallback. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/) — Archiving and deleting obsolete content | Recommended | Define a strategy for archiving and deleting obsolete content, automatically or manually. |

## 6. Frontend

| Criterion | Priority | What to do |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/) — User-side caching | Recommended | Design the caching strategy (browser, CDN) for all the resources that the service controls. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/) — Compression of transferred resources | Moderate | Include the compression of text resources (gzip, Brotli) and the minification of scripts in the delivery pipeline. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/) — Static resources on a single domain | Moderate | Serve static resources from the service's domain rather than from several third-party domains. |

## 7. Backend

| Criterion | Priority | What to do |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/) — Server cache for the most popular data | Recommended | Cache the most requested data on the server side. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/) — Data retention periods | Recommended | Set a retention period for each type of data, then delete or archive them. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/) — Resource-efficient consensus mechanism | Top priority | For a blockchain, choose a resource-efficient consensus mechanism rather than proof of work. |

## 8. Hosting

| Criterion | Priority | What to do |
|---|---|---|
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/) — Hot and cold data hosted separately | Moderate | Above 10 TB, separate current data from archives and backups, on cold storage. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/) — Data duplication according to need | Recommended | Only duplicate data according to a service level (SLA) suited to the need. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/) — Asynchronous computing and transfers at the right time | Recommended | Shift asynchronous computing and transfers to the hours when electricity is least carbon-intensive and networks are least busy. |

## 9. Algorithms

| Criterion | Priority | What to do |
|---|---|---|
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/) — The leanest learning method | Top priority | Choose the least complex learning method that is sufficient for the actual use. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/) — Limiting the amount of training | Top priority | Limit the amount of training, starting if possible from a pre-trained model. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/) — Training data limited to what is necessary | Top priority | Reuse existing data before any new collection, and size the storage of training data to what is strictly necessary. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/) — Model compression | Recommended | Compress models: quantisation, pruning, distillation. |

---

See the page [Architect: tools](../../../outils/par-metier/architecte/) for practical tools to measure and check each of these points.
