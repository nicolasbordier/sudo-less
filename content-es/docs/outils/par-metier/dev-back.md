---
weight: 200
title: "Desarrollador backend: herramientas"
linkTitle: "Desarrollador backend"
description: "Tabla recapitulativa de las herramientas gratuitas y de pago para medir y gestionar el ecodiseño de una aplicación en el backend, las API y la infraestructura."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Esta página recapitula las herramientas ya presentadas en las fichas del RGESN, propias del desarrollo backend, las API y los procesamientos por lotes: medición del consumo por proceso, medición en CI/CD, estimación de la huella del hardware, peso de las dependencias y aligeramiento de lo que envía el servidor (véase en particular el [criterio 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Los criterios del RGESN que corresponden a este perfil, con lo que hay que hacer para cada uno, están en la página [Desarrollador backend: criterios del RGESN](../../../getting-started/par-metier/dev-back/).

Las **herramientas prioritarias** son las primeras que conviene poner en marcha: gratuitas, útiles para la mayoría de los proyectos y vinculadas a un criterio «Prioritario» del RGESN o a varios criterios a la vez. Las **herramientas complementarias** responden a una necesidad más específica (un tipo de contenido, un ecosistema o un proveedor concreto), son de pago u ofrecen una alternativa a una herramienta prioritaria.

## Herramientas prioritarias {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Herramientas complementarias {id="outils-complémentaires"}

{{< outils complementaires >}}

---

**Scaphandre** y **PowerAPI** responden a la misma necesidad (medir el consumo por proceso) con enfoques diferentes: Scaphandre se apoya en los contadores RAPL del procesador, mientras que PowerAPI da prioridad a un enfoque por modelo, más portable pero menos ligado directamente al hardware real. **GreenFrame** se distingue porque mide un escenario de aplicación completo (API + dependencias) y no un proceso aislado, algo pertinente en la CI, antes de la puesta en producción. **Boaviztapi** y **Cloud Carbon Footprint** intervienen a un nivel diferente: la elección y el dimensionamiento de la infraestructura, y no el propio código de la aplicación; véase también el detalle de estas herramientas en el [criterio 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/). Las herramientas de compresión, de imágenes y de documentos no miden nada: reducen directamente el volumen de lo que envía el servidor.
