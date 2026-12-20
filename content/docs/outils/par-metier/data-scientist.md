---
weight: 550
title: "Data Scientist : outils"
linkTitle: "Data Scientist"
description: "Tableau récapitulatif des outils pour décider s'il faut entraîner un modèle d'IA, mesurer l'énergie de l'entraînement et de l'inférence, et la réduire."
icon: "model_training"
date: "2026-11-01T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

Les ressources ci-dessous servent à décider s'il faut entraîner un modèle, à mesurer ce que coûtent l'entraînement et l'inférence, puis à réduire ce coût (voir la famille [Algorithmie](../../../rgesn/algorithmie/) du RGESN). Elles complètent les outils de mesure applicative de la page [Dev Back](../dev-back/) et les outils d'infrastructure de la page [Architecte](../architecte/).

Les critères RGESN qui concernent ce métier, avec ce qu'il y a à faire pour chacun, sont sur la page [Data Scientist : critères RGESN](../../../getting-started/par-metier/data-scientist/).

Les **outils prioritaires** sont à mettre en place en premier : gratuits, utiles à la plupart des projets et liés à un critère « Prioritaire » du RGESN ou à plusieurs critères à la fois. Les **outils complémentaires** répondent à un besoin plus ciblé (un type de modèle, une étape du projet), ou offrent une alternative à un outil prioritaire.

## Outils prioritaires

{{< outils prioritaires >}}

## Outils complémentaires

{{< outils complementaires >}}

---

Deux logiques se complètent. **Avant d'entraîner**, les alternatives sans apprentissage, le Hub de Hugging Face et compar:IA aident à vérifier qu'un modèle existant, ou aucun modèle, suffit, l'AI Energy Score aide à choisir le plus sobre, et Green Algorithms estime ce que coûtera le calcul. **Pendant et après**, CodeCarbon et EcoLogits mesurent ce que coûtent l'entraînement et l'inférence, et scikit-learn, LoRA et la quantification réduisent ce coût. Les référentiels qui encadrent ces choix, comme le RIA du Collectif GreenIT et l'AFNOR SPEC 2314 sur l'IA frugale, sont présentés dans la page [Autres référentiels](../../../autres-referentiels/) (onglet « IA »).
