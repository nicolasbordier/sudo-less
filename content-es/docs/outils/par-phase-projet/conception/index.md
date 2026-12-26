---
weight: 200
title: "Diseño: herramientas"
linkTitle: "Diseño"
description: "Tabla recapitulativa de las herramientas propias de la fase de diseño: minimización de los datos, dimensionamiento del cifrado, elección de tecnologías estándar y apertura de las API del hardware."
icon: "draw"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

La fase de **diseño** es aquella en la que se toman las decisiones técnicas estructurales que ya no responden a la pregunta «continuar o parar» ([fase de exploración](../exploration/)), pero que siguen siendo reversibles antes de escribir el código: qué datos recoger ([criterio 1.6](../../../rgesn/strategie/1-6_collecte-donnees/)), qué nivel de cifrado ([criterio 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/)), qué tecnologías estándar ([criterio 1.9](../../../rgesn/strategie/1-9_technologies-standard/)) y qué API del hardware abrir ([criterio 1.10](../../../rgesn/strategie/1-10_api-materiel/)), pero también qué proveedores, componentes y servicios de terceros elegir ([criterios 2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) a [2.10](../../../rgesn/specifications/2-10_services-tiers/)), qué arquitectura (familia [Arquitectura](../../../rgesn/architecture/)), qué patrones de interfaz (familia [UX/UI](../../../rgesn/ux-ui/)), qué alojamiento (familia [Alojamiento](../../../rgesn/hebergement/)) y, en el caso de un servicio que recurre a la IA, si hay que entrenar un modelo (familia [Algoritmia](../../../rgesn/algorithmie/)). Véanse también las páginas [Arquitecto](../../par-metier/architecte/), [Desarrollador backend](../../par-metier/dev-back/) y [Data Scientist](../../par-metier/data-scientist/) para una vista por perfil.

Los criterios del RGESN que hay que aplicar en esta fase, con lo que hay que hacer para cada uno, están en la página [Diseño: criterios del RGESN](../../../getting-started/par-phase-projet/conception/).

Las **herramientas prioritarias** son las primeras que conviene poner en marcha: gratuitas, útiles para la mayoría de los proyectos y vinculadas a un criterio «Prioritario» del RGESN o a varios criterios a la vez. Las **herramientas complementarias** responden a una necesidad más específica (un tipo de contenido, un ecosistema o un proveedor concreto), son de pago u ofrecen una alternativa a una herramienta prioritaria.

## Herramientas prioritarias {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Herramientas complementarias {id="outils-complémentaires"}

{{< outils complementaires >}}

---

A diferencia de la fase de exploración, en la que las herramientas son sobre todo cuestionarios de reflexión, esta fase recurre a **marcos técnicos precisos** (ANSSI, GR491, Data Act) que implican decisiones costosas de revertir una vez iniciado el desarrollo: dimensionamiento criptográfico, esquema de datos, elección entre web y nativo. Por eso el criterio 1.9 recomienda evaluar estas decisiones «mucho antes del desarrollo», y no en el momento de la entrega. Lo mismo ocurre con los servicios de terceros, las dependencias y los proveedores: un componente integrado o un contrato firmado es mucho más difícil de sustituir que de elegir.
