---
weight: 300
title: "Mobile developer: tools"
linkTitle: "Mobile developer"
description: "Summary table of free and paid tools to measure and manage the ecodesign of a mobile application, on Android and iOS."
icon: "smartphone"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

This page summarises the tools already presented in the RGESN factsheets that are specific to mobile development: energy measurement on real devices, automation of user journeys, native monitoring in production, and native mechanisms that reduce the data exchanged (see in particular [criterion 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

The RGESN criteria that concern this role, with what to do for each one, are on the page [Mobile developer: RGESN criteria](../../../getting-started/par-metier/dev-mobile/).

The **priority tools** are the ones to put in place first: free, useful to most projects, and linked to a “Top priority” criterion of the RGESN or to several criteria at once. The **additional tools** meet a more specific need (a type of content, an ecosystem or a particular provider), are paid, or offer an alternative to a priority tool.

## Priority tools

{{< outils prioritaires >}}

## Additional tools

{{< outils complementaires >}}

---

These tools are combined rather than interchangeable: **Maestro** automates the user journey, **Flashlight** or **Proxyman** measure what happens during this journey (CPU/RAM/FPS or network), while **Android Vitals** and **MetricKit** take over once the application is published, continuously and without instrumentation. **GreenSpector** remains the only option that measures actual energy consumption on a bench of physical devices — the other free tools remain proxies for it (network, CPU, wake locks). Offline libraries and incremental update mechanisms do not measure anything: they directly reduce the data exchanged. See the full details of this approach in [criterion 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) and the choice of standard technologies in [criterion 1.9](../../../rgesn/strategie/1-9_technologies-standard/).
