---
weight: 700
title: "Project leader: RGESN criteria"
linkTitle: "Project leader"
description: "The role of a project leader in a digital ecodesign approach, and the practical steps to take."
icon: "assignment_ind"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The project leader makes the decisions that commit the rest of the approach: the very utility of the service, the environmental goals pursued, and the people dedicated to ecodesign. Without their early commitment, later technical efforts remain isolated and fragile.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.1](../../../rgesn/strategie/1-1_evaluation-utilite/) — Utility assessment | Top priority | Question the real utility of the service before starting to build it, and document this analysis. |
| [1.2](../../../rgesn/strategie/1-2_cibles-utilisatrices/) — Target users | Top priority | Define the target users and their real needs, consistent with the scope of the service. |
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/) — Ecodesign supervisor | Recommended | Appoint an ecodesign supervisor, with the time and authority needed to act. |
| [1.5](../../../rgesn/strategie/1-5_objectifs-environnementaux/) — Environmental goals | Top priority | Set quantified impact reduction goals and monitor their progress over time. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/) — Open source efforts | Recommended | Decide on a policy for opening up the code, including the legal aspects (licence). |

## 2. Specifications

| Criterion | Priority | What to do |
|---|---|---|
| [2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) — Suppliers and environmental impacts | Top priority | Include environmental requirements in purchasing and supplier contracts. |

## 3. Architecture

| Criterion | Priority | What to do |
|---|---|---|
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/) — Corrective updates for equipment | Top priority | Commit to a period of corrective updates, in line with the lifespan of the target devices. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/) — Separating patch and feature updates | Moderate | Require that patches can be installed without new features. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) — Incremental updates | Moderate | Distribute incremental updates rather than replacing all the code with each version. |

## 4. UX/UI

| Criterion | Priority | What to do |
|---|---|---|
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/) — No manipulative techniques (dark patterns) | Recommended | Exclude manipulative techniques from marketing and product objectives. |

## 5. Content

| Criterion | Priority | What to do |
|---|---|---|
| [5.3](../../../rgesn/contenus/5-3_definition-videos/) — Video definition suited to the content and the device | Top priority | Decide on the definition of videos according to their content, rather than the highest by default. |

## 6. Frontend

| Criterion | Priority | What to do |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/) — Maximum weight and request limit per screen | Recommended | Make the weight and request budget per screen a product requirement. |

## 7. Backend

| Criterion | Priority | What to do |
|---|---|---|
| [7.2](../../../rgesn/backend/7-2_durees-conservation/) — Data retention periods | Recommended | Decide on the retention periods for each type of data. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/) — Information about processing in progress | Moderate | Require that users be informed about a process in progress, with its estimated duration, so that they do not repeat their request. |

## 9. Algorithms

| Criterion | Priority | What to do |
|---|---|---|
| [9.1](../../../rgesn/algorithmie/9-1_necessite-entrainement/) — Need for a training phase | Top priority | Check that an AI model to be trained is really necessary before launching the project. |
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/) — The leanest learning method | Top priority | Decide in favour of the least complex learning method that is sufficient for the use. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/) — Limiting the amount of training | Top priority | Limit the amount of training, starting if possible from a pre-trained model. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/) — Model retraining frequency | Top priority | Set the retraining frequency according to the real needs of users. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/) — Lean inference strategy | Top priority | Choose an inference strategy proportionate to the use: the smallest model that is sufficient, response cache. |

---

See the page [Project leader: tools](../../../outils/par-metier/porteur-de-projet/) for the resources and guides that support these decisions.
