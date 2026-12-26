---
weight: 600
title: "Ops: tools"
linkTitle: "Ops"
description: "Summary table of tools to continuously monitor the consumption of an infrastructure and adjust its sizing to actual needs."
icon: "monitoring"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Unlike the infrastructure selection tools on the [Architect](../architecte/) page, the resources below are mainly used once the service is in production: **continuous monitoring** of consumption, adjustment of sizing and server configuration — the same regular review approach as [criterion 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/).

The RGESN criteria that concern this role, with what to do for each one, are on the page [Ops: RGESN criteria](../../../getting-started/par-metier/ops/).

The **priority tools** are the ones to put in place first: free, useful to most projects, and linked to a “Top priority” criterion of the RGESN or to several criteria at once. The **additional tools** meet a more specific need (a type of content, an ecosystem or a particular provider), are paid, or offer an alternative to a priority tool.

## Priority tools

{{< outils prioritaires >}}

## Additional tools

{{< outils complementaires >}}

---

These measurements are only worthwhile if they lead to action: [recommendation 3 of the Hosting family](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) of the [GR491](https://gr491.isit-europe.org/en/) (INR), on adapting the use of technical equipment to needs, provides the corresponding checklist — memory and CPU cores allocated according to actual use, unused cores disabled, dynamic provisioning/deprovisioning according to the load. Autoscaling mechanisms (Kubernetes HPA/VPA, cloud autoscaling groups) are the most common technical implementation of this recommendation, provided that their thresholds are based on the metrics reported by Kepler or Scaphandre rather than on arbitrary safety margins. Rightsizing recommendations and the scheduled shutdown of non-production environments are the two quickest actions to put in place.
