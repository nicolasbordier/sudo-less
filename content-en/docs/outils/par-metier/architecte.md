---
weight: 500
title: "Architect: tools"
linkTitle: "Architect"
description: "Summary table of tools to size an infrastructure, choose a hosting provider and secure a service while taking its environmental footprint into account."
icon: "account_tree"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Unlike the application measurement tools on the [Backend developer](../dev-back/) and [Mobile developer](../dev-mobile/) pages, the resources below relate to **choices of infrastructure, components and sizing**: instance type, hosting provider, third-party services, frameworks, protocols, encryption algorithm (see [criterion 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/), the [Architecture](../../../rgesn/architecture/) family and the infrastructure details of [criterion 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

The RGESN criteria that concern this role, with what to do for each one, are on the page [Architect: RGESN criteria](../../../getting-started/par-metier/architecte/).

The **priority tools** are the ones to put in place first: free, useful to most projects, and linked to a “Top priority” criterion of the RGESN or to several criteria at once. The **additional tools** meet a more specific need (a type of content, an ecosystem or a particular provider), are paid, or offer an alternative to a priority tool.

## Priority tools

{{< outils prioritaires >}}

## Additional tools

{{< outils complementaires >}}

---

Two distinct approaches coexist for infrastructure: the **Boavizta** tools (Boaviztapi, Datavizta, Cloud Scanner) and **Cloud Carbon Footprint** make it possible to assess a choice objectively *before* or *after* deployment, whatever the provider — useful for comparing several options. The **native dashboards** are quicker to consult but lock you into the ecosystem of a single provider. Finally, the **ANSSI guide** does not measure anything: it prevents a security mechanism from being oversized at the expense of digital sufficiency — see the full comparison table of algorithms in [criterion 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/). The other additional tools cover more occasional choices: data centre (DCFootprint, DCWatch), frameworks (TechEmpower), protocols (TLS and IPv6 tools), versions and updates (endoflife.date, SemVer, bsdiff), non-production environments (Review Apps, Terraform).
