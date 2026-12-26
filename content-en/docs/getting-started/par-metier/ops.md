---
weight: 600
title: "Ops: RGESN criteria"
linkTitle: "Ops"
description: "The role of an Ops engineer in a digital ecodesign approach, and the practical steps to take."
icon: "monitoring"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Ops monitors the service once it is in production. This is the only phase where actual consumption is observed rather than estimated, and where excessive or outdated sizing can be corrected without waiting for the next version.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) — Ecodesign review | Top priority | Set up a regular review rather than an isolated one-off audit, with indicators monitored over time. |

## 2. Specifications

| Criterion | Priority | What to do |
|---|---|---|
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/) — Maintenance and decommissioning | Top priority | Keep the inventory of components and environments up to date, and remove what is no longer used. |

## 3. Architecture

| Criterion | Priority | What to do |
|---|---|---|
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/) — Elastic architecture and resource adaptation | Recommended | Adjust resources to the actual load: automatic scaling, shutdown when not in use. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/) — Evolution of protocols | Moderate | Keep protocols up to date on the server side: TLS 1.3, HTTP/2 or HTTP/3, IPv6. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/) — Optimising development, preproduction and test environments | Moderate | Size development, preproduction and test environments according to need, and switch them off when they are not in use. |

## 6. Frontend

| Criterion | Priority | What to do |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/) — User-side caching | Recommended | Configure the cache headers of the server or CDN. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/) — Compression of transferred resources | Moderate | Enable gzip or Brotli compression on the server. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/) — Static resources on a single domain | Moderate | Serve static resources from the service's domain rather than from several third-party domains. |

## 7. Backend

| Criterion | Priority | What to do |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/) — Server cache for the most popular data | Recommended | Set up the server cache (reverse proxy, application cache) for the most requested data. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/) — Data retention periods | Recommended | Apply the retention periods, including to logs and backups. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/) — Resource-efficient consensus mechanism | Top priority | For a blockchain, run nodes on a resource-efficient consensus mechanism (proof of stake or authority), not on proof of work. |

## 8. Hosting

| Criterion | Priority | What to do |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/) — Hosting provider committed to reducing its footprint | Top priority | Choose a hosting provider that publishes its environmental indicators and commits to reducing them. |
| [8.2](../../../rgesn/hebergement/8-2_gestion-equipements/) — Sustainable management of the hosting provider's equipment | Top priority | Check that the hosting provider has a sustainable management policy for its equipment: lifespan, reuse, end of life. |
| [8.3](../../../rgesn/hebergement/8-3_pue/) — Hosting PUE | Top priority | Choose a hosting solution whose real-world PUE is less than 1.5. |
| [8.4](../../../rgesn/hebergement/8-4_wue/) — Hosting WUE | Recommended | Choose a hosting solution that monitors and reduces its water consumption (WUE, target of 0.4 L/kWh). |
| [8.5](../../../rgesn/hebergement/8-5_electricite-renouvelable/) — Electricity from renewable sources | Recommended | Check that the hosting provider's electricity is documented and mostly renewable, with supporting documents. |
| [8.6](../../../rgesn/hebergement/8-6_localisation/) — Hosting location | Recommended | Host the service in a country whose electricity emits less than 100 g CO2e/kWh, consistent with the location of its users. |
| [8.7](../../../rgesn/hebergement/8-7_chaleur-fatale/) — Management of the heat produced by servers | Recommended | Prefer a hosting provider that recovers the heat from its servers, or whose real-world PUE is less than 1.3. |
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/) — Hot and cold data hosted separately | Moderate | Above 10 TB, separate current data from archives and backups, on cold storage. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/) — Data duplication according to need | Recommended | Only duplicate data according to a service level (SLA) suited to the need. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/) — Asynchronous computing and transfers at the right time | Recommended | Shift asynchronous computing and transfers to the hours when electricity is least carbon-intensive and networks are least busy. |

---

See the page [Ops: tools](../../../outils/par-metier/ops/) for practical tools to measure and check each of these points.
