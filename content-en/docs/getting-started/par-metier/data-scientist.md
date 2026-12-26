---
weight: 550
title: "Data Scientist: RGESN criteria"
linkTitle: "Data Scientist"
description: "The role of a data scientist in a digital ecodesign approach, and the practical steps to take."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The data scientist decides whether a model needs to be trained, on which data, with which method and how often, and then which model responds to users. Training was long seen as the stage that consumes the most; with generative AI, the share of inference is growing, because every user request calls on it, as [criterion 9.7](../../../rgesn/algorithmie/9-7_strategie-inference/) points out. The RGESN's Algorithms family asks for these choices to be justified, with supporting measurements.

The criteria are grouped by RGESN family. Start with the **top-priority** criteria: these carry the most weight in the framework's [progress score](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Strategy

| Criterion | Priority | What to do |
|---|---|---|
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/) — Data collection | Recommended | Only collect strictly necessary data, including for training a model. |

## 5. Content

| Criterion | Priority | What to do |
|---|---|---|
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/) — Archiving and deleting obsolete content | Recommended | Archive or delete datasets and models that have become obsolete. |

## 8. Hosting

| Criterion | Priority | What to do |
|---|---|---|
| [8.6](../../../rgesn/hebergement/8-6_localisation/) — Hosting location | Recommended | Train and run inference in a country with low-carbon electricity. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/) — Asynchronous computing and transfers at the right time | Recommended | Schedule training that can wait for the hours when electricity is least carbon-intensive. |

## 9. Algorithms

| Criterion | Priority | What to do |
|---|---|---|
| [9.1](../../../rgesn/algorithmie/9-1_necessite-entrainement/) — Need for a training phase | Top priority | Check that a rule, a conventional search or an existing model is not enough, before training. |
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/) — The leanest learning method | Top priority | Establish a simple baseline (regression, Naive Bayes, decision tree) and only increase complexity if accuracy requires it, as shown by measurements. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/) — Limiting the amount of training | Top priority | Start from a pre-trained model, measure the energy of each training run, and stop it when quality no longer improves. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/) — Training data limited to what is necessary | Top priority | Plot the learning curve on the available data before any new collection. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/) — Model retraining frequency | Top priority | Set trigger conditions for retraining (drop in quality, data drift) rather than a schedule. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/) — Model compression | Recommended | Try post-training quantisation, 8 then 4 bits, measuring quality at each step. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/) — Lean inference strategy | Top priority | Choose the smallest sufficient model, cap the length of responses and estimate the energy of each response. |

---

See the page [Data Scientist: tools](../../../outils/par-metier/data-scientist/) for practical tools to measure and check each of these points.
