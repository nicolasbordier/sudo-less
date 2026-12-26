---
weight: 300
title: "Desarrollador móvil: herramientas"
linkTitle: "Desarrollador móvil"
description: "Tabla recapitulativa de las herramientas gratuitas y de pago para medir y gestionar el ecodiseño de una aplicación móvil, Android e iOS."
icon: "smartphone"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Esta página recapitula las herramientas ya presentadas en las fichas del RGESN, propias del desarrollo móvil: medición de la energía en un dispositivo real, automatización de recorridos, seguimiento nativo en producción y mecanismos nativos que reducen los datos intercambiados (véase en particular el [criterio 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Los criterios del RGESN que corresponden a este perfil, con lo que hay que hacer para cada uno, están en la página [Desarrollador móvil: criterios del RGESN](../../../getting-started/par-metier/dev-mobile/).

Las **herramientas prioritarias** son las primeras que conviene poner en marcha: gratuitas, útiles para la mayoría de los proyectos y vinculadas a un criterio «Prioritario» del RGESN o a varios criterios a la vez. Las **herramientas complementarias** responden a una necesidad más específica (un tipo de contenido, un ecosistema o un proveedor concreto), son de pago u ofrecen una alternativa a una herramienta prioritaria.

## Herramientas prioritarias {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Herramientas complementarias {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Estas herramientas se combinan más que se sustituyen: **Maestro** automatiza el recorrido, **Flashlight** o **Proxyman** miden lo que ocurre durante ese recorrido (CPU/RAM/FPS o red), mientras que **Android Vitals** y **MetricKit** toman el relevo una vez publicada la aplicación, de forma continua y sin instrumentación. **GreenSpector** sigue siendo la única opción que mide un consumo energético real en un banco de dispositivos físicos; las demás herramientas gratuitas solo ofrecen indicadores indirectos (red, CPU, wake locks). Las bibliotecas sin conexión y los mecanismos de actualización incremental no miden nada: reducen directamente los datos intercambiados. Véase el detalle completo de esta lógica en el [criterio 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) y la elección de tecnologías estándar en el [criterio 1.9](../../../rgesn/strategie/1-9_technologies-standard/).
