---
weight: 300
title: "Implementación: herramientas"
linkTitle: "Implementación"
description: "Tabla recapitulativa de las herramientas propias de la fase de implementación: medir el impacto del código a medida que se escribe, antes de la puesta en producción."
icon: "code_blocks"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Una vez tomadas las decisiones de [diseño](../conception/), la fase de **implementación** consiste en escribir el código y producir los contenidos comprobando, sobre la marcha, que respetan los presupuestos y los estándares definidos previamente; véanse las páginas [Desarrollador frontend](../../par-metier/dev-front/), [Desarrollador backend](../../par-metier/dev-back/), [Desarrollador móvil](../../par-metier/dev-mobile/) y [Data Scientist](../../par-metier/data-scientist/) para el detalle completo por perfil.

Los criterios del RGESN que hay que aplicar en esta fase, con lo que hay que hacer para cada uno, están en la página [Implementación: criterios del RGESN](../../../getting-started/par-phase-projet/implementation/).

Las **herramientas prioritarias** son las primeras que conviene poner en marcha: gratuitas, útiles para la mayoría de los proyectos y vinculadas a un criterio «Prioritario» del RGESN o a varios criterios a la vez. Las **herramientas complementarias** responden a una necesidad más específica (un tipo de contenido, un ecosistema o un proveedor concreto), son de pago u ofrecen una alternativa a una herramienta prioritaria.

## Herramientas prioritarias {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Herramientas complementarias {id="outils-complémentaires"}

{{< outils complementaires >}}

---

El punto en común de estas herramientas: se utilizan **mientras el código aún se puede modificar con poco coste**, a diferencia de las herramientas de la fase [Explotación](../run/), que solo observan un sistema ya desplegado. Integrar estas comprobaciones en la CI (Lighthouse CI, EcoSonar) en lugar de en una revisión manual puntual permite detectar una regresión en el momento preciso en que se introduce. Las herramientas de tratamiento de contenidos multimedia siguen la misma lógica: una imagen o un vídeo se codifica una vez, antes de publicarlo, y no en cada visualización. Del mismo modo, un modelo de IA se mide (CodeCarbon, EcoLogits) y se aligera (LoRA, cuantización) antes de desplegarlo.
