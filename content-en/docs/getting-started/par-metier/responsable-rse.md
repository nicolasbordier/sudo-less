---
weight: 800
title: "CSR manager: RGESN criteria"
linkTitle: "CSR manager"
description: "The role of a CSR/digital sustainability manager in a digital ecodesign approach, and the practical steps to take."
icon: "volunteer_activism"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The CSR manager (“CSR/digital sustainability manager” in the RGESN) has a cross-cutting view of the approach, straddling strategic scoping and technical monitoring. This is the role the RGESN mentions most often after the developer: it is concerned by 33 of the 78 criteria, because it links the other roles together.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.1](../../../rgesn/strategie/1-1_evaluation-utilite/) — Utility assessment | Top priority | Challenge the utility of the service in view of its environmental impacts. |
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/) — Ecodesign supervisor | Recommended | Take on or support this supervisor role, relying on the DINUM's skills framework (Other frameworks page, [“Communication / Awareness”](../../../autres-referentiels/#onglets-0-communication-sensibilisation) tab). |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) — Ecodesign review | Top priority | Organise regular reviews and follow them up over time. |
| [1.5](../../../rgesn/strategie/1-5_objectifs-environnementaux/) — Environmental goals | Top priority | Set and monitor impact reduction goals aligned with a recognised climate trajectory (SBTi/ITU-T). |

## 2. Specifications

| Criterion | Priority | What to do |
|---|---|---|
| [2.1](../../../rgesn/specifications/2-1_profils-materiels/) — Hardware profiles | Top priority | Base the target hardware profile on real usage data (such as the French Digital Barometer) rather than on an arbitrary choice. |
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/) — Older device models | Top priority | Make sure that the service is tested on an old device, and that its characteristics appear in the declaration. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/) — Low-speed or offline connection | Recommended | Make sure that the service is tested at low speed, and that the minimum speed appears in the declaration. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/) — Older OS and browser versions | Top priority | Make sure that the minimum OS and browser versions are tested and declared. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/) — Design and code review | Recommended | Make sure that design and code reviews include reducing impacts. |
| [2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) — Suppliers and environmental impacts | Top priority | Include environmental criteria in the purchasing policy (guide to responsible digital purchasing, ISO 20400). |
| [2.10](../../../rgesn/specifications/2-10_services-tiers/) — Third-party services | Top priority | List in the declaration the third-party services and their progress on criteria 1.4 and 1.5. |

## 3. Architecture

| Criterion | Priority | What to do |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/) — Ecodesigned architecture, resources and components | Top priority | Check that the choice of architecture and components is compared with other options and documented. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/) — Elastic architecture and resource adaptation | Recommended | Check that resources adapt to the load, and that nothing runs unnecessarily. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/) — Evolution of protocols | Moderate | Support recent protocols (HTTPS with TLS 1.3, HTTP/2 or HTTP/3, IPv6) and be able to change them without a redesign. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/) — Corrective updates for equipment | Top priority | Have the period of corrective updates included in the service's commitments. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) — Incremental updates | Moderate | Distribute incremental updates rather than replacing all the code with each version. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/) — Optimising development, preproduction and test environments | Moderate | Monitor the consumption of non-production environments, which is often forgotten. |

## 4. UX/UI

| Criterion | Priority | What to do |
|---|---|---|
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) — Information on features with a high environmental impact | Recommended | Identify high-impact features, and make sure that users are informed about them. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/) — Control of usage and lean mode | Recommended | Give users a way to monitor and reduce their usage, for example a lean mode. |

## 8. Hosting

| Criterion | Priority | What to do |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/) — Hosting provider committed to reducing its footprint | Top priority | Ask the hosting provider for its environmental indicators and its participation in the European Code of Conduct for data centres. |
| [8.2](../../../rgesn/hebergement/8-2_gestion-equipements/) — Sustainable management of the hosting provider's equipment | Top priority | Ask the hosting provider for its equipment management policy, and mention it in the declaration. |
| [8.3](../../../rgesn/hebergement/8-3_pue/) — Hosting PUE | Top priority | Check the real-world PUE of the hosting site: less than 1.5. |
| [8.4](../../../rgesn/hebergement/8-4_wue/) — Hosting WUE | Recommended | Check the WUE of the hosting site and its calculation method. |
| [8.5](../../../rgesn/hebergement/8-5_electricite-renouvelable/) — Electricity from renewable sources | Recommended | Ask for proof of the renewable electricity (purchase agreements, guarantees of origin). |
| [8.6](../../../rgesn/hebergement/8-6_localisation/) — Hosting location | Recommended | Host the service in a country whose electricity emits less than 100 g CO2e/kWh, consistent with the location of its users. |
| [8.7](../../../rgesn/hebergement/8-7_chaleur-fatale/) — Management of the heat produced by servers | Recommended | Prefer a hosting provider that recovers the heat from its servers, or whose real-world PUE is less than 1.3. |
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/) — Hot and cold data hosted separately | Moderate | Above 10 TB, separate current data from archives and backups, on cold storage. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/) — Asynchronous computing and transfers at the right time | Recommended | Shift asynchronous computing and transfers to the hours when electricity is least carbon-intensive and networks are least busy. |

## 9. Algorithms

| Criterion | Priority | What to do |
|---|---|---|
| [9.1](../../../rgesn/algorithmie/9-1_necessite-entrainement/) — Need for a training phase | Top priority | Challenge the need to train an AI model. |
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/) — The leanest learning method | Top priority | Choose the least complex learning method that is sufficient for the actual use. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/) — Limiting the amount of training | Top priority | Limit the amount of training, starting if possible from a pre-trained model. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/) — Training data limited to what is necessary | Top priority | Limit training data to what is strictly necessary. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/) — Model compression | Recommended | Compress models: quantisation, pruning, distillation. |

---

See the page [CSR manager: tools](../../../outils/par-metier/responsable-rse/) and the Green IT maturity framework (Other frameworks page, [“Organisation and purchasing”](../../../autres-referentiels/#onglets-0-organisation-et-achats) tab) to assess the approach across a whole organisation.
