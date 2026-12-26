---
weight: 600
title: "Ops: herramientas"
linkTitle: "Ops"
description: "Tabla recapitulativa de las herramientas para vigilar de forma continua el consumo de una infraestructura y ajustar su dimensionamiento a la necesidad real."
icon: "monitoring"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

A diferencia de las herramientas de elección de la infraestructura de la página [Arquitecto](../architecte/), los recursos siguientes se utilizan sobre todo una vez que el servicio está en producción: **vigilancia continua** del consumo, ajuste del dimensionamiento y configuración de los servidores, la misma lógica de revisión periódica que la del [criterio 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/).

Los criterios del RGESN que corresponden a este perfil, con lo que hay que hacer para cada uno, están en la página [Ops: criterios del RGESN](../../../getting-started/par-metier/ops/).

Las **herramientas prioritarias** son las primeras que conviene poner en marcha: gratuitas, útiles para la mayoría de los proyectos y vinculadas a un criterio «Prioritario» del RGESN o a varios criterios a la vez. Las **herramientas complementarias** responden a una necesidad más específica (un tipo de contenido, un ecosistema o un proveedor concreto), son de pago u ofrecen una alternativa a una herramienta prioritaria.

## Herramientas prioritarias {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Herramientas complementarias {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Estas mediciones solo tienen interés si dan lugar a una acción: la [recomendación n.º 3 de la familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Adaptar el uso de los equipos técnicos a las necesidades», ofrece la lista de comprobación correspondiente: memoria y núcleos de CPU asignados según el uso real, núcleos no utilizados desactivados, aprovisionamiento/desaprovisionamiento dinámico según la carga. Los mecanismos de escalado automático (HPA/VPA de Kubernetes, autoscaling groups en la nube) son la implementación técnica más habitual de esta recomendación, siempre que sus umbrales se dimensionen a partir de las métricas de Kepler o Scaphandre y no con márgenes de seguridad arbitrarios. Las recomendaciones de redimensionamiento y el apagado programado de los entornos fuera de producción son las dos acciones más rápidas de poner en marcha.
