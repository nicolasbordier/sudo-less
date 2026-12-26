---
weight: 500
title: "Arquitecto: herramientas"
linkTitle: "Arquitecto"
description: "Tabla recapitulativa de las herramientas para dimensionar una infraestructura, elegir un proveedor de alojamiento y proteger un servicio teniendo en cuenta la huella ambiental."
icon: "account_tree"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

A diferencia de las herramientas de medición de aplicaciones de las páginas [Desarrollador backend](../dev-back/) y [Desarrollador móvil](../dev-mobile/), los recursos siguientes intervienen en las **decisiones de infraestructura, de componentes y de dimensionamiento**: tipo de instancia, proveedor de alojamiento, servicios de terceros, frameworks, protocolos, algoritmo de cifrado (véanse el [criterio 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/), la familia [Arquitectura](../../../rgesn/architecture/) y el detalle de infraestructura del [criterio 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Los criterios del RGESN que corresponden a este perfil, con lo que hay que hacer para cada uno, están en la página [Arquitecto: criterios del RGESN](../../../getting-started/par-metier/architecte/).

Las **herramientas prioritarias** son las primeras que conviene poner en marcha: gratuitas, útiles para la mayoría de los proyectos y vinculadas a un criterio «Prioritario» del RGESN o a varios criterios a la vez. Las **herramientas complementarias** responden a una necesidad más específica (un tipo de contenido, un ecosistema o un proveedor concreto), son de pago u ofrecen una alternativa a una herramienta prioritaria.

## Herramientas prioritarias {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Herramientas complementarias {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Para la infraestructura coexisten dos lógicas distintas: las herramientas **Boavizta** (Boaviztapi, Datavizta, Cloud Scanner) y **Cloud Carbon Footprint** permiten objetivar una decisión *antes* o *después* del despliegue, con independencia del proveedor, lo que resulta útil para comparar varias opciones. Los **paneles nativos** son más rápidos de consultar, pero encierran en el ecosistema de un solo proveedor. Por último, la **guía de la ANSSI** no mide nada: evita sobredimensionar un mecanismo de seguridad en detrimento de la sobriedad; véase la tabla comparativa completa de los algoritmos en el [criterio 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/). Las demás herramientas complementarias abarcan decisiones más puntuales: centro de datos (DCFootprint, DCWatch), frameworks (TechEmpower), protocolos (herramientas TLS e IPv6), versiones y actualizaciones (endoflife.date, SemVer, bsdiff), entornos fuera de producción (Review Apps, Terraform).
