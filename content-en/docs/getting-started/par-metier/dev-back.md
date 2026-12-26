---
weight: 200
title: "Backend developer: RGESN criteria"
linkTitle: "Backend developer"
description: "The role of a backend developer in a digital ecodesign approach, and the practical steps to take."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The backend developer makes the choices that determine the volume of data exchanged and stored, the sizing of server resources and the level of encryption applied: choices that are costly to reverse once the service is in production.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) — Ecodesign review | Top priority | Include reducing environmental impact as a code review criterion. |
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/) — Data collection | Recommended | Only collect the data strictly necessary for the service to work. |
| [1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/) — Encryption level | Moderate | Size encryption (key size, algorithms) to exactly the level of security required, neither under- nor oversized. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/) — Standard and interoperable technologies | Top priority | Prefer standard and interoperable technologies to proprietary or closed solutions. |

## 2. Specifications

| Criterion | Priority | What to do |
|---|---|---|
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/) — Low-speed or offline connection | Recommended | Limit the data exchanged (compression, pagination, cache) rather than leaving all the effort to the frontend. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/) — Design and code review | Recommended | Add environmental impact to the code review criteria: database queries, volume of data, external calls. |

## 3. Architecture

| Criterion | Priority | What to do |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/) — Ecodesigned architecture, resources and components | Top priority | Compare server frameworks and components on their consumption, and document the choice. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/) — Elastic architecture and resource adaptation | Recommended | Design services that adapt to the load: automatic scaling, standby when not in use. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/) — Evolution of protocols | Moderate | Support recent protocols (HTTPS with TLS 1.3, HTTP/2 or HTTP/3, IPv6) and be able to change them without a redesign. |

## 5. Content

| Criterion | Priority | What to do |
|---|---|---|
| [5.4](../../../rgesn/contenus/5-4_compression-videos/) — Efficient and suitable video compression | Top priority | Encode videos at a variable bitrate with an efficient codec (AV1, VP9 or HEVC), with H.264 as a fallback. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/) — Suitable audio compression | Moderate | Encode audio content with a suitable codec and bitrate: speech or music. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/) — File format suited to each document | Moderate | Generate documents in a suitable, compressed format, without losing their accessibility. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/) — Archiving and deleting obsolete content | Recommended | Automate the archiving and deletion of obsolete content. |

## 6. Frontend

| Criterion | Priority | What to do |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/) — User-side caching | Recommended | Send cache headers suited to each type of resource. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/) — Compression of transferred resources | Moderate | Enable compression of text responses (gzip, Brotli). |

## 7. Backend

| Criterion | Priority | What to do |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/) — Server cache for the most popular data | Recommended | Cache the most requested data on the server side. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/) — Data retention periods | Recommended | Implement retention periods: automatic deletion or archiving once the period has passed. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/) — Information about processing in progress | Moderate | Expose the status of long processes, so that the interface informs users instead of repeating the request. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/) — Resource-efficient consensus mechanism | Top priority | For a blockchain, choose a resource-efficient consensus mechanism rather than proof of work. |

## 8. Hosting

| Criterion | Priority | What to do |
|---|---|---|
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/) — Hot and cold data hosted separately | Moderate | Above 10 TB, separate current data from archives and backups, on cold storage. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/) — Asynchronous computing and transfers at the right time | Recommended | Schedule asynchronous processing for the hours when electricity is least carbon-intensive. |

## 9. Algorithms

| Criterion | Priority | What to do |
|---|---|---|
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/) — Training data limited to what is necessary | Top priority | Limit training data to what is strictly necessary. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/) — Lean inference strategy | Top priority | Optimise inference: the smallest model that is sufficient, response cache. |

---

See the page [Backend developer: tools](../../../outils/par-metier/dev-back/) for practical tools to measure and check each of these points.
