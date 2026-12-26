---
weight: 300
title: "Implementation: tools"
linkTitle: "Implementation"
description: "Summary table of tools specific to the implementation phase: measuring the impact of the code as it is written, before going into production."
icon: "code_blocks"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Once the [design](../conception/) choices have been settled, the **implementation** phase consists of writing the code and producing the content while continuously checking that they comply with the budgets and standards defined beforehand — see the [Frontend developer](../../par-metier/dev-front/), [Backend developer](../../par-metier/dev-back/), [Mobile developer](../../par-metier/dev-mobile/) and [Data Scientist](../../par-metier/data-scientist/) pages for full details by role.

The RGESN criteria to apply in this phase, with what to do for each one, are on the page [Implementation: RGESN criteria](../../../getting-started/par-phase-projet/implementation/).

The **priority tools** are the ones to put in place first: free, useful to most projects, and linked to a “Top priority” criterion of the RGESN or to several criteria at once. The **additional tools** meet a more specific need (a type of content, an ecosystem or a particular provider), are paid, or offer an alternative to a priority tool.

## Priority tools

{{< outils prioritaires >}}

## Additional tools

{{< outils complementaires >}}

---

What these tools have in common: they are used **while the code can still be changed at low cost**, unlike the tools of the [Run](../run/) phase, which only observe a system that has already been deployed. Integrating these checks into CI (Lighthouse CI, EcoSonar) rather than in one-off manual reviews makes it possible to detect a regression at the precise moment it is introduced. Media processing tools follow the same approach: an image or video is encoded once, before it is put online, rather than on each display. Similarly, an AI model is measured (CodeCarbon, EcoLogits) and made lighter (LoRA, quantisation) before it is deployed.
