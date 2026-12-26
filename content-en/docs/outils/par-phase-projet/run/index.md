---
weight: 400
title: "Run: tools"
linkTitle: "Run"
description: "Summary table of tools specific to the run phase: continuously monitoring the consumption of a service already in production and adjusting its sizing."
icon: "play_circle"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Once the service has been deployed, the **run** phase consists of monitoring it continuously rather than measuring it occasionally — the regular review approach of [criterion 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/), which also asks for the ecodesign declaration to be kept up to date. See the [Ops](../../par-metier/ops/) and [CSR manager](../../par-metier/responsable-rse/) pages for full details.

The RGESN criteria to apply in this phase, with what to do for each one, are on the page [Run: RGESN criteria](../../../getting-started/par-phase-projet/run/).

The **priority tools** are the ones to put in place first: free, useful to most projects, and linked to a “Top priority” criterion of the RGESN or to several criteria at once. The **additional tools** meet a more specific need (a type of content, an ecosystem or a particular provider), are paid, or offer an alternative to a priority tool.

## Priority tools

{{< outils prioritaires >}}

## Additional tools

{{< outils complementaires >}}

---

These measurements are only worthwhile if they trigger a sizing action (autoscaling, shutdown of unused resources) rather than remaining an ignored dashboard — see the details of this approach on the [Ops](../../par-metier/ops/) page. It is also during this phase that a warning sign specific to the next phase can be detected: a service that no longer justifies being kept as it is begins its [end of life](../fin-de-vie/).
