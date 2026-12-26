---
weight: 550
title: "Data Scientist: tools"
linkTitle: "Data Scientist"
description: "Summary table of tools to decide whether an AI model needs to be trained, measure the energy used by training and inference, and reduce it."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

The resources below help to decide whether a model needs to be trained, to measure what training and inference cost, and then to reduce that cost (see the RGESN's [Algorithms](../../../rgesn/algorithmie/) family). They complement the application measurement tools on the [Backend developer](../dev-back/) page and the infrastructure tools on the [Architect](../architecte/) page.

The RGESN criteria that concern this role, with what to do for each one, are on the page [Data Scientist: RGESN criteria](../../../getting-started/par-metier/data-scientist/).

The **priority tools** are the ones to put in place first: free, useful to most projects, and linked to a “Top priority” criterion of the RGESN or to several criteria at once. The **additional tools** meet a more specific need (a type of content, an ecosystem or a particular provider), are paid, or offer an alternative to a priority tool.

## Priority tools

{{< outils prioritaires >}}

## Additional tools

{{< outils complementaires >}}

---

Two approaches complement each other. **Before training**, the alternatives without machine learning, the Hugging Face Hub and compar:IA help to check that an existing model, or no model at all, is sufficient, the AI Energy Score helps to choose the leanest one, and Green Algorithms estimates what the computation will cost. **During and after**, CodeCarbon and EcoLogits measure what training and inference cost, and scikit-learn, LoRA and quantisation reduce that cost. The frameworks that govern these choices, such as the Collectif GreenIT's RIA and AFNOR SPEC 2314 on frugal AI, are presented on the [Other frameworks](../../../autres-referentiels/) page (“AI” tab).
