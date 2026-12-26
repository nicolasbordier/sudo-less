---
weight: 200
title: "Backend developer: tools"
linkTitle: "Backend developer"
description: "Summary table of free and paid tools to measure and manage the ecodesign of an application on the backend, API and infrastructure side."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

This page summarises the tools already presented in the RGESN factsheets that are specific to backend development, APIs and batch processing: measurement of consumption by process, measurement in CI/CD, estimate of the hardware footprint, weight of dependencies and reduction of what the server sends (see in particular [criterion 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

The RGESN criteria that concern this role, with what to do for each one, are on the page [Backend developer: RGESN criteria](../../../getting-started/par-metier/dev-back/).

The **priority tools** are the ones to put in place first: free, useful to most projects, and linked to a “Top priority” criterion of the RGESN or to several criteria at once. The **additional tools** meet a more specific need (a type of content, an ecosystem or a particular provider), are paid, or offer an alternative to a priority tool.

## Priority tools

{{< outils prioritaires >}}

## Additional tools

{{< outils complementaires >}}

---

**Scaphandre** and **PowerAPI** meet the same need (measuring consumption by process) with different approaches: Scaphandre relies on the processor's RAPL counters, while PowerAPI favours a model-based approach, more portable but less directly linked to the actual hardware. **GreenFrame** stands out by measuring a complete application scenario (API + dependencies) rather than an isolated process — relevant in CI, before going into production. **Boaviztapi** and **Cloud Carbon Footprint** work at a different level: the choice and sizing of the infrastructure rather than the application code itself — see also the details of these tools in [criterion 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/). The compression, image and document tools do not measure anything: they directly reduce the volume of what the server sends.
