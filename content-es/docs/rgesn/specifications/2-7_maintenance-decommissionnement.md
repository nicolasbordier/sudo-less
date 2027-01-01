---
weight: 700
title: "2.7 - Mantenimiento y retirada del servicio"
description: "Criterio 2.7 del RGESN: por qué y cómo prever una estrategia de mantenimiento y de retirada de los entornos técnicos que no se utilizan."
icon: "delete_sweep"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Ha previsto el servicio digital una estrategia de mantenimiento y de retirada del servicio?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.7 |
| **Fase** | Fin de vida |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable de TI, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.7/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Eliminar los **entornos técnicos todavía activos pero que ya no se utilizan**: producción, control de calidad (QA, Quality Assurance), pruebas, entorno de desarrollo, copias de seguridad, etc. Estos entornos pueden ocupar **recursos informáticos de forma innecesaria**.

Se trata también de prever el **posible fin de vida** de la totalidad o parte del servicio.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Definir y actualizar periódicamente una **estrategia de mantenimiento y retirada** de los entornos, con fechas de recordatorio.

De forma más general, en caso de falta de uso o de una bajada importante del uso, preguntarse por la **oportunidad de detener partes del servicio** (o todo el servicio) para reducir sus impactos, teniendo en cuenta los **equipos subyacentes que se deben reasignar** para prolongar su vida útil.

En caso de retirada, convendrá dar una **nueva vida al hardware y a los recursos liberados** (reutilización, reacondicionamiento, reciclaje...) y anticipar el futuro de los **datos no personales recopilados** para prever, por ejemplo, su supresión o su publicación en **open data**. En caso de fin de vida de un servicio digital propietario, se recomienda prever una **publicación como código abierto** del código fuente del servicio.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Enumerar las **funcionalidades, los componentes y los entornos activos**, precisando su estado de uso.

El criterio se **valida** si se define para el servicio una estrategia de mantenimiento y de retirada que incluya **fechas de recordatorio** para los elementos no utilizados y las **acciones previstas** para optimizar la segunda vida o el fin de vida de los recursos liberados en caso de retirada. Los resultados deben documentarse en la **declaración de ecodiseño**.

En caso de fin de vida de la totalidad o parte del servicio, deberá planificarse la gestión de los datos no personales y de los equipos utilizados para su servicio, de forma que se reduzcan los impactos ambientales asociados.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de TI, Arquitecto de software

**1. Elaborar el inventario** que pide el medio de prueba: funcionalidades, componentes y entornos activos, con su estado de uso. Por ejemplo, para un servicio ficticio:

| Elemento | Tipo | Estado de uso | Fuente | Fecha de recordatorio | Acción prevista |
|---|---|---|---|---|---|
| Exportación CSV | funcionalidad | 3 usos en 6 meses | analítica web | 31/03/2027 | retirada si el uso sigue siendo nulo |
| Preproducción de la v1 | entorno | ningún despliegue desde septiembre de 2026 | historial de la integración continua | 15/01/2027 | supresión tras archivar la base de datos |
| API pública v1 | componente | 2 % de las llamadas | registros del servidor | 30/06/2027 | cierre anunciado a los clientes seis meses antes |

El estado de uso se mide, no se declara: analítica web por funcionalidad ([criterio 1.2](../../strategie/1-2_cibles-utilisatrices/#complement-mise-en-oeuvre)), facturación y tasa de uso de los recursos ([«FinOps / GreenOps»](#complement-finops-greenops)), llamadas reales entre servicios ([«Mapa de dependencias»](#complement-cartographie-des-dependances)).

**2. Fijar una regla por defecto**, para que las fechas de recordatorio no dependan de una revisión manual. Por ejemplo: se propone suprimir cualquier entorno que no sea de producción y que lleve 90 días sin despliegues. Poner la fecha en el propio recurso, con una etiqueta (`expira-el: 2027-01-15`) que lee una tarea programada, o en un ticket con fecha de vencimiento. Para los entornos de revisión, GitLab lo hace con `auto_stop_in` ([criterio 3.7](../../architecture/3-7_environnements-developpement-test/#complement-mutualisation-environnements-a-la-demande)).

**3. Escribir el plan de fin de vida antes de necesitarlo**: qué ocurre con el código, los datos no personales y el hardware. La pestaña [«Fin de vida del código, los datos y el hardware»](#complement-fin-de-vie-du-code-des-donnees-et-du-materiel) da sus etapas.

**4. Revisar el inventario en cada revisión** del [criterio 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre): cada fecha de recordatorio alcanzada se salda con una decisión escrita (mantener, reducir o detener).

**5. Documentar** en la declaración de ecodiseño el inventario resumido, las fechas de recordatorio y las acciones previstas para los recursos liberados, como pide el medio de prueba.

{{% /tab %}}

{{% tab tabName="Fin de vida del código, los datos y el hardware" id="Fin de vie du code, des données et du matériel" %}}

Perfiles implicados: Arquitecto de software, Responsable de TI

El texto del criterio recomienda, en caso de fin de vida de un servicio propietario, una **publicación como código abierto** del código fuente, al igual que el [criterio 1.8](../../strategie/1-8_efforts-open-source/) y la [guía de licencias libres](https://code.gouv.fr/fr/doc/licences-libres-dinum/) (en francés) de la DINUM. Publicar el código **antes** del cierre del servicio es la única medida que da a una comunidad una posibilidad real de retomarlo (véanse los [«Casos prácticos»](../../strategie/1-8_efforts-open-source/#plus-loin-retours-dexperience) del criterio 1.8).

Para los datos no personales, la publicación en **open data** coincide con la lógica de recogida razonada del [criterio 1.6](../../strategie/1-6_collecte-donnees/): un dato que ya no sirve al servicio todavía puede tener valor para otros, siempre que se anticipe esta segunda vida antes de suprimirlo sin más.

Para el **hardware** liberado (reutilización, reacondicionamiento, reciclaje), la página [Herramientas > Fin de vida](../../../outils/par-phase-projet/fin-de-vie/) da los canales, entre ellos la red francesa [Ordi3.0](https://www.ordi3-0.fr/) y los sistemas operativos móviles libres.

Para el cierre en sí, el folleto [«{{< lang fr >}}Je code : les bonnes pratiques en écoconception de service numérique à destination des développeurs de logiciels{{< /lang >}}»](https://hal.science/hal-03009741) (en francés; EcoInfo y red DevLOG, versión 6, febrero de 2026, CC BY-SA 4.0) propone una lista de control para no dejar ni software ni datos «zombis». Esta es una adaptación:

1. **Avisar a los usuarios** y comprobar que el cierre no los empuja hacia una solución que consuma más energía.
2. **Archivar lo que deba archivarse**: el código en [Software Heritage](https://www.softwareheritage.org/), y en un almacenamiento en frío los datos que tengan un valor o una obligación legal.
3. **Suprimir los datos** tras archivarlos: bases de datos y archivos.
4. **Desinstalar el software** de todos los entornos: desarrollo, preproducción, producción y, en su caso, los puestos de trabajo.
5. **Detener los servicios técnicos** que solo se usaban para él (servidor web, base de datos…), así como las máquinas virtuales y los contenedores no compartidos, y suprimir sus imágenes. Esto puede permitir apagar una parte de los servidores físicos.
6. **Suprimir las copias de seguridad** previstas para el plan de recuperación ante desastres.
7. **Retirar el servicio de la supervisión**, con sus registros.
8. **Comprobar las dependencias compartidas** (bibliotecas, archivos JavaScript o CSS): si ningún otro servicio las utiliza, suprimirlas también.
9. **Limpiar las herramientas de soporte** (colas de asistencia, seguimiento de versiones) y **la documentación**, e indicar en ella el fin de vida.
10. **Actualizar el mapa de aplicaciones** (véase [«Mapa de dependencias»](#complement-cartographie-des-dependances)).

{{% /tab %}}

{{% tab tabName="FinOps / GreenOps" %}}

Perfiles implicados: Responsable de TI, Arquitecto de software

En cuanto al seguimiento de los propios entornos, las herramientas de supervisión continua de la página [Herramientas > Run](../../../outils/par-phase-projet/run/) (Kepler, Cloud Carbon Footprint, paneles nativos de los proveedores de nube) permiten identificar de forma concreta los entornos con baja tasa de uso, candidatos a la retirada: una lógica **GreenOps**, centrada en el seguimiento continuo de la huella de carbono y no en el coste.

Un enfoque **FinOps** ayuda también a detectar estos recursos inactivos, en origen: en AWS, [Trusted Advisor](https://aws.amazon.com/trustedadvisor/) y [Compute Optimizer](https://aws.amazon.com/compute-optimizer/) identifican los recursos infrautilizados o sobredimensionados (p. ej., una instancia EC2 cuya carga sigue siendo baja desde hace varias semanas) y pueden enviar una notificación, una forma concreta de señalar candidatos a la retirada sin esperar a una revisión manual. No obstante, los controles de infrautilización de Trusted Advisor requieren un plan de soporte de pago (Business o superior). [Azure Advisor](https://learn.microsoft.com/es-es/azure/advisor/advisor-overview) y el [Recommender](https://cloud.google.com/recommender/docs/overview) de Google Cloud desempeñan el mismo papel en Microsoft y Google, y la [FinOps Foundation](https://www.finops.org/) documenta la práctica con independencia de los proveedores.

FinOps (señal de coste) y GreenOps (señal de carbono) convergen a menudo en los mismos recursos: una instancia sobredimensionada es cara **y** consume más de lo necesario, dos razones independientes para convertirla en candidata a la retirada.

{{% /tab %}}

{{% tab tabName="Mapa de dependencias" id="Cartographie des dépendances" %}}

Perfiles implicados: Arquitecto de software, Responsable de TI

Para identificar un servicio candidato al fin de vida, y sobre todo para retirarlo sin romper otro servicio que todavía dependa de él, la cuestión clave es saber **quién llama a qué**. Tres enfoques, del más sencillo al más fiable:

- **Excel o Draw.io**: suficiente para un inventario puntual o una organización pequeña, pero son documentos **estáticos** que se mantienen a mano: quedan desfasados con la primera dependencia no documentada o el primer cambio no reflejado, lo que resulta arriesgado en el momento preciso en que uno se apoya en ellos para retirar un servicio.
- **CMDB** (Configuration Management Database): solución más robusta para trazar el mapa de las dependencias entre servicios a lo largo del tiempo. [GLPI](https://www.glpi-project.org/) o [iTop](https://www.itophub.io/) (ambos de código abierto) permiten declarar los componentes y sus relaciones, siempre que el inventario se mantenga actualizado, ya que sigue siendo un enfoque declarativo.
- **Mapa automático a partir de datos reales**: en lugar de documentar las dependencias a priori, una herramienta de trazado distribuido como [OpenTelemetry](https://opentelemetry.io/), junto con [Grafana Tempo](https://grafana.com/oss/tempo/) (o Jaeger), observa las llamadas **realmente efectuadas** entre servicios en producción. Este enfoque detecta también las dependencias no documentadas, a menudo la verdadera causa de una retirada que rompe un servicio de terceros olvidado.

Un [service catalog](https://backstage.io/) como Backstage (CNCF, código abierto) mantiene un registro declarativo de los servicios y de sus propietarios; algunos plugins pueden enriquecerlo con los datos de trazado.

Esta señal de dependencia se combina con el seguimiento [«FinOps / GreenOps»](#complement-finops-greenops): un recurso a la vez infrautilizado **y** sin ninguna llamada entrante identificada reúne dos indicios independientes, lo que lo convierte en un candidato más seguro a la retirada.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de TI, Arquitecto de software

El criterio 2.7 coincide con la [recomendación n.º 3 de la familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Adaptar el uso de los equipos técnicos a las necesidades», que también cita la página [Herramientas > Run](../../../outils/par-phase-projet/run/): ¿se apagan los servidores y routers cuando no se utilizan? ¿Son dinámicos el aprovisionamiento y el desaprovisionamiento en función de la carga? ¿Sigue siendo adecuado el tamaño del parque físico al volumen de máquinas virtuales realmente utilizadas?

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Responsable de TI, Arquitecto de software

Desde su 5.ª edición (2025), el [catálogo RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) publica una correspondencia oficial con los criterios del RGESN. La ficha [**RWEB 0115: «Establecer un plan de fin de vida del sitio»**](https://rweb.greenit.fr/es/fiches/RWEB_0115-establecer-un-plan-de-fin-de-vida-del-sitio) está vinculada explícitamente al criterio **2.7** (y al [5.8](../../contenus/5-8_archivage-suppression/)).

Parte de la misma constatación que la ficha RGESN («la mayoría de las veces, el fin de vida de un servicio digital no se anticipa»), pero detalla una lista más operativa de los recursos que debe cubrir el plan de retirada: servidores, almacenamiento, middlewares, configuraciones, **código fuente**, documentación y, sobre todo, los elementos a menudo olvidados de la vida del desarrollo: canales de mensajería, trabajos de integración continua, entornos de prueba.

Ilustra también el proceso con un ejemplo concreto (fin de vida de un sitio web de presentación de una exposición: bases de datos, servidores de aplicaciones, redirecciones de URL, documentación, archivos multimedia) y recomienda asignar un **responsable y una fecha** a cada elemento del plan, para convertir la estrategia en tareas con un seguimiento real.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de TI, Arquitecto de software

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren los dos aspectos del criterio:

- [**«{{< lang en >}}Avoid maintaining unnecessary virtualized environments or containers{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-maintaining-unnecessary-virtualized-environments-or-containers) pide desactivar o suprimir los entornos virtuales y físicos no utilizados o redundantes («{{< lang en >}}unused or redundant virtual and physical environments{{< /lang >}}»), incluidos los contenedores y las máquinas virtuales, sin reducir las garantías de seguridad, aislamiento o conformidad exigidas;
- [**«{{< lang en >}}Plan for a digital product or service's care and end-of-life{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#plan-for-a-digital-product-or-service-s-care-and-end-of-life) pide documentar el cierre de un proyecto e informar a los usuarios del destino de sus datos, con instrucciones de fin de vida por escrito («{{< lang en >}}data disposal, archiving, file deletion{{< /lang >}}»).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**, con una justificación reducida a una frase: «No se ha identificado ninguna estrategia hasta la fecha.»

[SNE, el sistema nacional francés de registro de solicitudes de vivienda social](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/), que también cita el [criterio 1.1](../../strategie/1-1_evaluation-utilite/), documenta una retirada: en el marco de una experimentación del RGESN acompañada por el INR, un **módulo cuyo uso se había desviado** de su finalidad inicial se retiró en lugar de mantenerse por defecto. Es una decisión puntual: el caso práctico no describe una estrategia con fechas de recordatorio, que es lo que pide el medio de prueba.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como «Validado». Su declaración enumera los entornos: ni preproducción ni pruebas, solo entornos de desarrollo locales y repositorios de GitHub privados. El plan de retirada es deliberadamente sencillo, proporcionado al tamaño del servicio: «basta con pasar el proyecto en GitHub a código abierto y detener el único servidor de producción que tenemos.» Sin embargo, no incluye ni fechas de recordatorio ni el estado de uso de las funcionalidades, que el medio de prueba exige para validar el criterio.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de TI, Arquitecto de software

- el [criterio 1.1](../../strategie/1-1_evaluation-utilite/) (evaluación de la utilidad): la decisión de retirar parte de una utilidad que ya no se demuestra;
- el [criterio 5.8](../../contenus/5-8_archivage-suppression/) (archivo y supresión de los contenidos): los contenidos que archivar o suprimir al final del servicio;
- el [criterio 7.2](../../backend/7-2_durees-conservation/) (periodos de conservación): los datos que archivar o suprimir al final del servicio;
- el [criterio 3.7](../../architecture/3-7_environnements-developpement-test/) (entornos de desarrollo y de prueba): los entornos que apagar con el servicio.

{{% /tab %}}
{{< /tabs >}}
