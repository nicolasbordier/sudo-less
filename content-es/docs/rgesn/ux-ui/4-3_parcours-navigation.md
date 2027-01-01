---
weight: 300
title: "4.3 - Optimización del recorrido de navegación"
description: "Criterio 4.3 del RGESN: por qué y cómo optimizar el recorrido de navegación de cada funcionalidad principal, apoyándose en estadísticas de uso respetuosas con la privacidad."
icon: "route"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Optimiza el servicio digital el recorrido de navegación para cada funcionalidad principal?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.3 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no se basa en un recorrido de navegación |
| **Perfiles implicados** | Desarrollador, Diseñador UX/UI, Responsable de calidad |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Minimizar el tiempo que el usuario pasa en el servicio digital y controlar los impactos ambientales de las funcionalidades principales del servicio, mejorando al mismo tiempo la experiencia de usuario.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Durante la fase de diseño, eliminar las funcionalidades no esenciales y optimizar el recorrido o los recorridos de navegación para cada unidad funcional principal del servicio digital. Observar después las estadísticas de visitas y de uso, junto con los medios de observación de la UX (experiencia de usuario), para mejorar esta optimización del recorrido. Se tratará de velar por la utilidad y el uso de cada funcionalidad por parte del usuario. Por ejemplo, una unidad funcional principal del servicio puede ser «reservar un billete», «buscar un término», «encontrar una dirección», «contactar con el soporte», «chatear», etc.

Se trata en primer lugar de un análisis cualitativo, que puede completarse con un análisis cuantitativo:

- Definir bien las unidades funcionales principales del servicio (en el sentido del análisis del ciclo de vida).
- Aprovechar todos los recursos y todas las herramientas disponibles en UX para comprender lo mejor posible los usos de los usuarios, en particular sus recorridos de navegación en cada unidad funcional principal.
- Establecer un sistema de análisis no intrusivo y respetuoso con la privacidad para identificar los recorridos tipo en el servicio digital. Analizar de vez en cuando estas estadísticas para poder mejorar la experiencia de usuario y los impactos ambientales de estos «caminos críticos».
- Medir también los indicadores técnicos de los recorridos identificados: número de peticiones, peso de los recursos descargados.

A partir del análisis de estos elementos, diseñar y mantener un recorrido de navegación optimizado y unas funcionalidades que los usuarios utilicen de verdad.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar la implantación de herramientas de UX de diseño, optimización y control continuo: clasificación de tarjetas, sondeos, entrevistas, encuestas a usuarios, tests U, etc.

Controlar la implantación de marcadores destinados a recoger información para alimentar estadísticas de uso y a seguir los recorridos de navegación de los usuarios: apoyándose, por ejemplo, en herramientas de analítica web que proporcionen información sobre las páginas visitadas, el tiempo pasado en cada página, las acciones realizadas, etc.

Es importante definir indicadores técnicos para los recorridos identificados y comprobar la optimización del recorrido de navegación y de las funcionalidades respecto a las necesidades y los usos de los usuarios.

El criterio se valida si (condiciones acumulativas):

- Los recorridos de navegación están optimizados y centrados en las funcionalidades esenciales según las herramientas de UX y las estadísticas de uso realizadas;
- Se han implantado o se están implantando indicadores técnicos para los recorridos identificados, con el fin de garantizar la optimización del recorrido de navegación a lo largo del tiempo, a la luz de los comentarios recogidos.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

**1. Definir las unidades funcionales principales y su punto de llegada**: «reservar un billete» termina en la confirmación de la reserva; «contactar con el soporte», en el envío del mensaje. Este punto de llegada sirve de objetivo en la herramienta de analítica y de final del recorrido en las mediciones técnicas.

**2. Medir cada recorrido de principio a fin**, desde su entrada habitual (página de inicio, resultado de un motor de búsqueda). En la pestaña **Red** de las herramientas de desarrollo, marcar **Conservar registro** para acumular las peticiones de todas las páginas e **Inhabilitar caché** para simular una primera visita, y anotar después el número de páginas, de acciones (clics, datos introducidos), de peticiones y el peso transferido. Por ejemplo, para un servicio ficticio:

| Recorrido «pedir cita» | Páginas | Acciones | Peticiones | Peso transferido |
|---|---:|---:|---:|---:|
| Antes | 7 | 14 | 182 | 4,1 MB |
| Después | 4 | 8 | 96 | 1,9 MB |

**3. Observar los recorridos reales.** Declarar el punto de llegada como objetivo en la herramienta de analítica ([«Herramientas de analítica respetuosas con la privacidad»](#complement-outils-danalyse-respectueux-de-la-vie-privee)): la tasa de conversión y el número de páginas vistas antes del objetivo muestran dónde se pierden los usuarios. El informe **Transiciones** de Matomo indica, para una página, de dónde vienen los visitantes y adónde van después. Completar con pruebas con usuarios: según el [Nielsen Norman Group](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/), bastan cinco participantes para revelar la mayoría de los problemas de un recorrido.

**4. Acortar**: retirar las etapas y las funcionalidades que no se utilizan, agrupar las pantallas, rellenar de antemano lo que ya se conoce, llevar directamente a las tareas frecuentes desde la página de inicio. Después, repetir la medición de la etapa 2.

**5. Fijar un presupuesto por recorrido** en la integración continua, para que no vuelva a alargarse (véase [«Detección técnica de un recorrido que se alarga»](#complement-detection-technique-dun-allongement-de-parcours)).

**6. Documentar en la declaración** las unidades funcionales, las herramientas de UX utilizadas, los indicadores técnicos de cada recorrido antes y después de la optimización, y la frecuencia con que se revisan.

{{% /tab %}}

{{% tab tabName="Herramientas de analítica respetuosas con la privacidad" id="Outils d'analyse respectueux de la vie privée" %}}

Perfiles implicados: Desarrollador, Responsable de calidad

Para la parte del «sistema de análisis no intrusivo y respetuoso con la privacidad» que pide explícitamente la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio, se suelen citar dos alternativas a Google Analytics:

- [**Matomo**](https://matomo.org/): solución de código abierto, que se puede alojar en un servidor propio y ofrece un control completo de los datos recopilados. Puede configurarse para respetar las [condiciones de exención de consentimiento de la CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience), la autoridad francesa de protección de datos (en francés): finalidad limitada a la medición de audiencia, estadísticas anónimas, ningún cruce con otros tratamientos ni seguimiento de un sitio a otro. La exención depende de esta configuración, no de la propia herramienta. En otros países, consultar las reglas de la autoridad de protección de datos competente.
- [**Plausible Analytics**](https://plausible.io/): no instala ninguna cookie ni genera ningún identificador persistente. Un visitante se reconoce durante un día mediante un hash de su dirección IP, de su user-agent, del dominio del sitio y de una sal que se renueva y se suprime cada 24 horas; la dirección IP y el user-agent nunca se almacenan. Los datos se alojan y se tratan en la Unión Europea.

Estas dos herramientas proporcionan las estadísticas de recorrido que pide el criterio (páginas visitadas, tiempo de permanencia, acciones realizadas) sin cookies de terceros ni huella persistente.

{{% /tab %}}

{{% tab tabName="Detección técnica de un recorrido que se alarga" id="Détection technique d'un allongement de parcours" %}}

Perfiles implicados: Desarrollador, Responsable de calidad

Como complemento de las [herramientas de analítica web](#complement-outils-danalyse-respectueux-de-la-vie-privee), el criterio pide también medir «indicadores técnicos de los recorridos identificados» y seguirlos a lo largo del tiempo. Tres herramientas permiten responder en concreto a este aspecto, en distintas etapas del ciclo de vida:

- [**Lighthouse CI**](https://github.com/GoogleChrome/lighthouse-ci) (Google, código abierto) se integra en el pipeline de integración continua y hace fallar la construcción si el LCP, el TBT o el peso de los recursos superan un presupuesto definido. Mide páginas aisladas: para un recorrido de varias páginas, los [«{{< lang en >}}user flows{{< /lang >}}»](https://github.com/GoogleChrome/lighthouse/blob/main/docs/user-flows.md) de Lighthouse encadenan las etapas de un recorrido automatizado, en un script de Node que el pipeline puede ejecutar. Así, un alargamiento se detecta **antes** de la puesta en producción.
- [**WebPageTest**](https://www.webpagetest.org/) reproduce un recorrido automatizado desde varias ubicaciones. La programación de pruebas periódicas y las alertas corresponden a las ofertas de pago de Catchpoint, su editor.
- [**PostHog**](https://posthog.com/) (código abierto, se puede alojar en un servidor propio) analiza los caminos reales de los usuarios («Paths»). En cambio, su grabación de sesiones captura el comportamiento de cada visitante y exige su consentimiento: no responde a la exigencia de un sistema «no intrusivo y respetuoso con la privacidad».

Las dos primeras prueban un recorrido antes de la puesta en producción; la tercera observa los recorridos reales.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

El criterio 4.3 coincide con la [recomendación n.º 7 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=7) del [GR491](https://gr491.isit-europe.org/en/) (INR), «"{{< lang en >}}Barebone Iteration{{< /lang >}}": iterar la solución hasta el minimalismo "aceptable" para sus usuarios», cuatro de cuyas preguntas se aplican directamente al recorrido:

- «¿Se ha elaborado antes un prototipo de la solución, incluidos el recorrido del usuario y las interacciones?»
- «¿Se han estudiado los comportamientos y comentarios de los usuarios para responder mejor a sus necesidades?»
- «¿Es el camino de acceso al servicio el más rápido y sencillo posible?»
- «¿Se ha establecido un proceso de mejora continua?»

Se encuentra en ellas el enfoque iterativo (prototipado, observación de los usos, mejora continua) de la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) cubre este criterio con la ficha [**RWEB 0005: «Optimizar el recorrido del usuario»**](https://rweb.greenit.fr/es/fiches/RWEB_0005-optimizar-el-recorrido-del-usuario), con una nota de **5/5** tanto en impacto ambiental como en grado de prioridad. La ficha indica que el tiempo que el usuario pasa en su dispositivo es la segunda fuente de impacto ambiental de un servicio web.

Su método: centrarse en los recorridos más frecuentes, reducir el número de etapas, eliminar los elementos superfluos, identificar los puntos de fricción y mostrar mensajes de error claros. Principio de validación: el número de puntos de fricción identificados debe reducirse a cero.

Cita cuatro ejemplos: facilitar los pedidos repetidos a partir del historial, permitir una compra sin la creación obligatoria de una cuenta, autorizar la introducción directa de datos en lugar de la importación de un archivo, y destacar los filtros y campos más utilizados.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente el criterio 4.3** en su sección [**4. Simplificar el recorrido y agilizar la experiencia**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/4-simplify-the-customer-experience): «Optimizar el recorrido de navegación para cada funcionalidad principal permite validar el criterio 4.3» del RGESN.

La guía resume el proceso en cuatro preguntas:

- ¿Cuál es la unidad funcional?
- ¿Cuántas etapas son necesarias?
- ¿Es accesible el recorrido?
- ¿Cómo mejorar la tasa de conversión acortando al mismo tiempo el camino?

La guía cita un ejemplo: el sitio del Gobierno británico ([GOV.UK](https://www.gov.uk/)) permite encontrar una información fiscal en solo **4 páginas**, cada una con una nota A o B en [EcoIndex](https://www.ecoindex.fr/).

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

En una [entrevista concedida a Designers Éthiques](https://livre-ethique-numerique.designersethiques.org/content/interviews/interview-gauthier_roussilhe.html) (en francés) en 2019, [Gauthier Roussilhe](https://gauthierroussilhe.com/en) cuenta: «Cuando participo en talleres con UX Designers, me gusta pedirles que diseñen un sitio web para 3 vatios hora por cada 1000 visitas. No saben hacerlo.» Limitar un recorrido con un presupuesto energético supone disponer de referencias numéricas que no forman parte de la formación de los diseñadores. Es el espíritu del criterio 4.3, que pide seguir «indicadores técnicos» (peticiones, peso) además de los indicadores de UX.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren este criterio con dos recomendaciones complementarias:

- [**«{{< lang en >}}Design efficient and streamlined user journeys{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#design-efficient-and-streamlined-user-journeys): «{{< lang en >}}Design user journeys that are clear and efficient. Use established design patterns that people already understand.{{< /lang >}}» La misma ficha recomienda proporcionar un mapa del sitio legible para las personas en los servicios complejos y una navegación clara que permita encontrar rápidamente el contenido buscado.
- [**«{{< lang en >}}Audit and test for bugs or issues requiring resolution{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#audit-and-test-for-bugs-or-issues-requiring-resolution), criterio de éxito «{{< lang en >}}Performance testing{{< /lang >}}»: «{{< lang en >}}Identify and resolve bottlenecks or issues in the underlying code or infrastructure which could impact sustainability and performance to encourage a smooth, frictionless user journey. Account for both simulated and real-world metrics. Monitor performance across every release cycle using appropriate tooling or through research and auditing.{{< /lang >}}» Este seguimiento en cada publicación corresponde al seguimiento a lo largo del tiempo que piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**: «Hasta la fecha no se ha identificado ningún análisis de UX del producto en producción.» El criterio no se comprueba con una inspección del servicio: pide un proceso seguido a lo largo del tiempo (estudios de UX, estadísticas, indicadores técnicos), y eso es lo que falta.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) lo marca como **«Validado»**. El recorrido principal, crear y publicar una ordenanza de circulación, se apoya en una visualización progresiva: por ejemplo, los campos de excepción «solo son visibles cuando se hace clic en "Definir una excepción"». Los indicadores técnicos se miden con GreenIT-Analysis. En cambio, Matomo se acaba de instalar: el seguimiento estadístico a lo largo del tiempo, que piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle), todavía no ha empezado.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) también lo valida: la venta de entradas y los horarios están «destacados en la parte superior de cada página», y la optimización de los recorridos se «comprueba mediante mediciones». Estas mediciones no se publican, lo que impide que un tercero las compruebe.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo validan con «pocas funcionalidades principales», cuyo «funcionamiento se indica con claridad» (evaluación del 28 de mayo de 2024), sin mediciones ni estadísticas.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

- el [criterio 1.2](../../strategie/1-2_cibles-utilisatrices/) (público objetivo): los recorridos esenciales se deducen de las necesidades del público objetivo;
- el [criterio 4.2](../4-2_defilement-infini/) (desplazamiento infinito): una paginación o un botón «ver más» en lugar de una lista sin fin;
- el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): cada pantalla del recorrido tiene su presupuesto;
- el [criterio 4.14](../4-14_dark-patterns/) (procedimientos manipuladores): un recorrido alargado a propósito es uno de ellos.

{{% /tab %}}
{{< /tabs >}}
