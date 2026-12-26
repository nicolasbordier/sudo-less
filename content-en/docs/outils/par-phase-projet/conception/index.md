---
weight: 200
title: "Design: tools"
linkTitle: "Design"
description: "Summary table of tools specific to the design phase: data minimisation, sizing of encryption, choice of standard technologies and open hardware APIs."
icon: "draw"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

The **design** phase is when the structuring technical choices are made: they are no longer a matter of “continue or stop” ([exploration phase](../exploration/)), but they remain reversible before the code is written: which data to collect ([criterion 1.6](../../../rgesn/strategie/1-6_collecte-donnees/)), which level of encryption ([criterion 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/)), which standard technologies ([criterion 1.9](../../../rgesn/strategie/1-9_technologies-standard/)) and which hardware APIs to open up ([criterion 1.10](../../../rgesn/strategie/1-10_api-materiel/)), but also which suppliers, components and third-party services to select ([criteria 2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) to [2.10](../../../rgesn/specifications/2-10_services-tiers/)), which architecture ([Architecture](../../../rgesn/architecture/) family), which interface patterns ([UX/UI](../../../rgesn/ux-ui/) family), which hosting ([Hosting](../../../rgesn/hebergement/) family) and, for a service that uses AI, whether a model needs to be trained ([Algorithms](../../../rgesn/algorithmie/) family). See also the [Architect](../../par-metier/architecte/), [Backend developer](../../par-metier/dev-back/) and [Data Scientist](../../par-metier/data-scientist/) pages for a view by role.

The RGESN criteria to apply in this phase, with what to do for each one, are on the page [Design: RGESN criteria](../../../getting-started/par-phase-projet/conception/).

The **priority tools** are the ones to put in place first: free, useful to most projects, and linked to a “Top priority” criterion of the RGESN or to several criteria at once. The **additional tools** meet a more specific need (a type of content, an ecosystem or a particular provider), are paid, or offer an alternative to a priority tool.

## Priority tools

{{< outils prioritaires >}}

## Additional tools

{{< outils complementaires >}}

---

Unlike the exploration phase, where the tools are mainly question grids, this phase calls on **precise technical frameworks** (ANSSI, GR491, Data Act) that commit you to choices that are costly to reverse once development has started — cryptographic sizing, data schema, web or native. This is why criterion 1.9 recommends assessing these choices well ahead of development, and not at the time of delivery. The same applies to third-party services, dependencies and suppliers: an integrated component or a signed contract is far harder to replace than it is to choose.
