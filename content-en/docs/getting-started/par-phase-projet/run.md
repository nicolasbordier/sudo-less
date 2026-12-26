---
weight: 400
title: "Run: RGESN criteria"
linkTitle: "Run"
description: "The RGESN criteria to apply during the run phase of a digital project."
icon: "play_circle"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The RGESN does not assign any criterion to the **run** phase, apart from criteria 1.3, 1.4 and 1.8, which apply to all phases. Yet once the service is in production, several criteria decided at the design stage are checked over time: this is the only phase where actual uses and consumption are observed, rather than estimated.

## 1. Strategy

| Criterion | Roles concerned | What to do |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/) — Ecodesign supervisor | Project leader, CSR/digital sustainability manager | Keep an ecodesign supervisor throughout the life of the service, not just during the project. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) — Ecodesign review | CSR/digital sustainability manager, IT Manager, Developer | Observe the service's actual consumption in production and correct excessive or outdated sizing, rather than an isolated one-off audit. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/) — Open source efforts | Project leader, Development manager, Chief legal officer | Publish the changes to the open code, and contribute to the open source projects that the service uses. |

## 2. Specifications

| Criterion | Roles concerned | What to do |
|---|---|---|
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/) — Maintenance and decommissioning | IT Manager, Software architect | Regularly review the inventory of features and components, and remove what is no longer used. |

## 3. Architecture

| Criterion | Roles concerned | What to do |
|---|---|---|
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/) — Elastic architecture and resource adaptation | Systems architect, Developer, CSR/digital sustainability manager | Observe the actual load and adjust resources, including downwards. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/) — Corrective updates for equipment | Project leader, Software architect, CSR/digital sustainability manager | Publish security patches throughout the announced lifespan. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/) — Separating patch and feature updates | Software architect, Project leader, Quality control manager | Deliver patches separately from new features. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) — Incremental updates | Software architect, Project leader, Quality control manager, CSR/digital sustainability manager | Distribute updates incrementally. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/) — Optimising development, preproduction and test environments | Systems architect, Software architect, CSR/digital sustainability manager | Switch off non-production environments when they are not in use. |

## 4. UX/UI

| Criterion | Roles concerned | What to do |
|---|---|---|
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/) — Optimised clickstream | Developer, UX/UI designer, Quality control manager | Observe usage (user tests, privacy-friendly statistics) and shorten journeys. |

## 5. Content

| Criterion | Roles concerned | What to do |
|---|---|---|
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/) — Archiving and deleting obsolete content | Software architect, Data Scientist, IT security manager, Chief legal officer | Regularly archive or delete obsolete content. |

## 6. Frontend

| Criterion | Roles concerned | What to do |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/) — Maximum weight and request limit per screen | Developer, UX/UI designer, Product manager | Make sure that added content does not make the weight of screens drift. |

## 7. Backend

| Criterion | Roles concerned | What to do |
|---|---|---|
| [7.2](../../../rgesn/backend/7-2_durees-conservation/) — Data retention periods | Systems administrator, Developer, Product manager, Software architect | Apply the retention periods: automatic purges, including backups. |

## 8. Hosting

| Criterion | Roles concerned | What to do |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/) — Hosting provider committed to reducing its footprint | Web hosting manager, CSR/digital sustainability manager, Purchasing manager, Systems administrator | Reassess each year the indicators published by the hosting provider (PUE, WUE, electricity), which change from one financial year to the next. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/) — Data duplication according to need | Web hosting manager, Storage engineer, IT security manager, Systems architect/engineer | Check that the number of copies and backups remains suited to the service level. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/) — Asynchronous computing and transfers at the right time | Programming manager, Software architect, CSR/digital sustainability manager | Schedule asynchronous processing for the hours when electricity is least carbon-intensive. |

## 9. Algorithms

| Criterion | Roles concerned | What to do |
|---|---|---|
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/) — Model retraining frequency | Project leader, Data Scientist, Product marketing manager | Retrain models when the data or needs really change, not on a fixed date out of habit. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/) — Lean inference strategy | Project leader, Data Scientist, Developer | Monitor the consumption of inference, and cache frequent responses. |

---

See the page [Run: tools](../../../outils/par-phase-projet/run/) for the practical continuous monitoring tools already documented on this site (Kepler, Scaphandre, Cloud Carbon Footprint…).
