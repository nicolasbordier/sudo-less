---
weight: 100
title: "3.1 - Arquitectura, recursos y componentes ecodiseñados"
description: "Criterio 3.1 del RGESN: por qué y cómo comprobar que la arquitectura, los frameworks y los componentes utilizados están diseñados a su vez para reducir sus impactos ambientales."
icon: "extension"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Se basa el servicio digital en una arquitectura, unos recursos o unos componentes diseñados para reducir sus propios impactos ambientales?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Arquitectura |
| **Criterio** | 3.1 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio no se basa en componentes |
| **Perfiles implicados** | Arquitecto de sistemas, Desarrollador, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.1/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El servicio digital puede depender de una arquitectura o de componentes que no desarrolla el mismo equipo o que proporcionan los frameworks de producción. Se trata entonces de asegurarse de que estas dependencias también están diseñadas de forma que se reduzcan sus propios impactos ambientales.

Algunos componentes son especialmente intensivos en consumo energético y en recursos, y deberían evitarse (por ejemplo: minería, realidad virtual/aumentada que requiera la adquisición de un dispositivo específico, algunos algoritmos de aprendizaje…).

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Asegurarse de que la arquitectura, los recursos y los componentes utilizados en el servicio digital, en particular los frameworks para el frontend y el backend, están diseñados deliberadamente para minimizar sus impactos ambientales. ¿Respetan los criterios del marco? Más en concreto:

- **Evaluación de los frameworks**: examinar los frameworks utilizados para el desarrollo del frontend y del backend desde el punto de vista del ecodiseño. El análisis podrá tener en cuenta, en particular: el uso eficaz de los recursos materiales y energéticos, el uso de técnicas de compresión eficaces, la optimización de las peticiones cliente-servidor.
- **Evaluación de los componentes**: comprobar si los componentes, ya sean internos o externos, siguen principios de ecodiseño. El análisis podrá tener en cuenta, en particular: el uso eficaz de los recursos materiales y energéticos, el uso de técnicas de compresión eficaces, la optimización de las peticiones cliente-servidor.

Véanse también los criterios 2.9 y 2.10 para la consideración de los impactos de los componentes de interfaz y de los servicios de terceros.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobación de la aplicación mediante el análisis y la optimización de la huella ambiental, para evaluar el rendimiento energético de los componentes y de los frameworks. Asegurarse, en particular, de que el servicio no se apoya en componentes tecnológicos que consuman especialmente mucha energía y muchos recursos (aprendizaje automático, minería y metaverso en particular). Si se recurre a este tipo de tecnología, debe utilizarse por defecto la solución más sobria en consumo de recursos, y la elección debe documentarse en la declaración de ecodiseño del servicio digital.

La elección de la arquitectura y de los componentes debe documentarse en la declaración de ecodiseño en relación con el impacto ambiental (comprobando en particular que estos elementos validan los criterios 2.9 y 2.10 de este marco), e incluir una comparativa con las demás opciones posibles.

El criterio se valida si la elección de los frameworks y componentes de la arquitectura se ha hecho teniendo en cuenta su huella ambiental y el ecodiseño, y si se documenta en la declaración de ecodiseño del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

**1. Inventariar los componentes de la arquitectura**, con su versión: frameworks de frontend y backend, entorno de ejecución, base de datos, middleware, componentes de interfaz ([criterio 2.9](../../specifications/2-9_composants-interface/#complement-mise-en-oeuvre)) y servicios de terceros ([criterio 2.10](../../specifications/2-10_services-tiers/#complement-mise-en-oeuvre)). Señalar desde el principio los que menciona el medio de prueba: aprendizaje automático ([familia Algoritmia](../../algorithmie/)), minería y mecanismos de consenso ([criterio 7.4](../../backend/7-4_mecanisme-consensus/)), realidad virtual o aumentada. Su presencia impone la solución más sobria por defecto y una justificación escrita.

**2. Comparar al menos dos opciones para cada elección estructurante**, ya que el medio de prueba pide «una comparativa con las demás opciones posibles». Las clasificaciones genéricas (pestañas [«Estudio de energía por lenguaje»](#sources-etude-energie-par-langage) y [«Benchmarks de frameworks de API»](#complement-benchmarks-frameworks-api)) orientan la elección; una medición en un prototipo de la funcionalidad más frecuente la resuelve:

| Medición | Frontend | Backend |
|---|---|---|
| Recursos | peso transferido y peticiones de la primera pantalla ([criterio 6.1](../../frontend/6-1_poids-requetes-ecran/)) | procesador y memoria con una carga fija, con el escenario de k6 del [criterio 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) y `docker stats` |
| Cálculo | tiempo de ejecución de JavaScript (pestaña **Rendimiento** de las herramientas de desarrollo) | energía estimada por CodeCarbon para un procesamiento en Python (pestaña [«Herramientas de medición»](#complement-outils-de-mesure)) |
| Intercambios | compresión de los recursos ([criterio 6.3](../../frontend/6-3_compression-ressources/)) | formato y número de llamadas ([criterio 3.3](../3-3_evolution-protocoles/#complement-protocoles-dechange-de-donnees)) |

Añadir a la comparación la duración del mantenimiento de cada opción: una versión sin soporte a largo plazo obliga a migrar más a menudo ([criterio 3.5](../3-5_dissociation-mises-a-jour/#complement-support-a-long-terme-lts)).

**3. Ajustar la opción elegida antes de cambiarla**: construcción en modo producción, última versión estable del lenguaje y del framework (ficha RWEB 0029, pestaña [«RWEB (GreenIT)»](#sources-rweb-greenit)), caché de servidor ([criterio 7.1](../../backend/7-1_cache-serveur/)), páginas estáticas o generadas en el servidor cuando la interactividad no justifica una aplicación de página única.

**4. Documentar** en la declaración de ecodiseño: los componentes elegidos, la comparativa con las opciones descartadas y sus mediciones, el estado de los criterios 2.9 y 2.10, y la justificación de cualquier componente de alto consumo energético, como pide el medio de prueba.

{{% /tab %}}

{{% tab tabName="Herramientas de medición" id="Outils de mesure" %}}

Perfiles implicados: Desarrollador, Arquitecto de sistemas

Para medir el consumo de un componente o de un algoritmo en lugar de fiarse de una clasificación genérica:

- [CodeCarbon](https://github.com/mlco2/codecarbon), desarrollado en su origen por voluntarios del instituto Mila y de Data For Good, es un paquete de Python que se instala con `pip install codecarbon` y se utiliza con el decorador `@track_emissions` en la función que se quiere medir. En Linux, lee los contadores de energía del procesador (RAPL) cuando son accesibles, y si no la estima a partir de la carga. Convierte el resultado en CO2 equivalente según la intensidad de carbono de la electricidad local. Es adecuado para los «algoritmos de aprendizaje» que cita el objetivo del criterio.
- [Scaphandre](https://github.com/hubblo-org/scaphandre) mide el consumo de cada proceso, sea cual sea su lenguaje: sirve para comparar dos frameworks de backend con la misma carga (véanse las páginas [Herramientas > Dev Back](../../../outils/par-metier/dev-back/) y [Herramientas > Run](../../../outils/par-phase-projet/run/)).

{{% /tab %}}

{{% tab tabName="Benchmarks de frameworks de API" id="Benchmarks frameworks API" %}}

Perfiles implicados: Desarrollador, Arquitecto de sistemas

Una vez elegido el lenguaje, la diferencia entre dos frameworks del **mismo** ecosistema también puede ser significativa. [TechEmpower Framework Benchmarks](https://github.com/TechEmpower/FrameworkBenchmarks) sigue siendo la referencia más amplia para comparar entre sí los frameworks de API (plaintext, serialización JSON, consultas a base de datos): cubre, en particular, [Actix](https://actix.rs/), [Axum](https://github.com/tokio-rs/axum) y [Rocket](https://rocket.rs/) en Rust, Quarkus en Java, [FastAPI](https://fastapi.tiangolo.com/) en Python, así como varios frameworks de Go. Hay que señalar que el proyecto se **archivó en marzo de 2026**: los últimos resultados publicados siguen siendo utilizables para comparar el orden de magnitud entre frameworks de un mismo ecosistema, pero ya no se actualizan.

En Java en concreto, [Quarkus](https://quarkus.io/) compilado de forma nativa con [GraalVM](https://www.graalvm.org/) cambia la situación respecto a un despliegue JVM clásico: la documentación oficial de Quarkus da el ejemplo de una aplicación `getting-started` que arranca en **0,012 s** en modo nativo (frente a varios segundos en una JVM tradicional), ya que la JVM incorporada es más reducida y los metadatos de las clases se resuelven en la compilación y no en la ejecución. Quarkus nativo se comporta así más como un binario compilado, cercano a Go o Rust en arranque y en huella de memoria, que como una JVM tradicional.

Un mayor caudal de peticiones no equivale estrictamente a un menor consumo energético (también depende del perfil de carga y del hardware), pero procesar más peticiones con la misma CPU va estructuralmente en el mismo sentido que el [estudio de Pereira et al.](#sources-etude-energie-par-langage): menos tiempo de CPU por petición significa menos energía consumida para un mismo servicio prestado.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Arquitecto de sistemas

El criterio 3.1 coincide con la [recomendación n.º 2 de la familia Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Utilizar los componentes técnicos que mejoran los aspectos de tecnología digital responsable, seguridad y rendimiento», que desglosa la cuestión de la «evaluación de los frameworks» en criterios directamente aplicables: «¿Existe un framework/biblioteca más ligero que responda a la necesidad funcional?», «¿Hay una solución de código abierto disponible para la necesidad funcional?», «¿Se pueden reducir las dependencias con un componente alternativo?», «¿Se ha evaluado el árbol de dependencias de los componentes integrados?»

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Arquitecto de sistemas

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) es la fuente más rica en correspondencias sobre este criterio (13 fichas en total). Estas son tres especialmente representativas del criterio 3.1:

- [**RWEB 0029: «Usar la versión más reciente del lenguaje»**](https://rweb.greenit.fr/es/fiches/RWEB_0029-usar-la-version-mas-reciente-del-lenguaje): cada nueva versión de un lenguaje de servidor aporta mejoras de rendimiento y de gestión de la memoria; ejemplo dado: PHP 8.0 y su compilador JIT (Just in Time), que compila y guarda en caché algunas partes del código, lo que mejora a la vez el rendimiento y la gestión de la memoria.
- [**RWEB 0068: «Utilizar algunos forks de aplicaciones orientados al rendimiento»**](https://rweb.greenit.fr/fr/fiches/RWEB_0068-utiliser-certains-forks-applicatifs-orientes-performance) (en francés): un fork optimizado de un software de código abierto ofrece por lo general el mismo alcance funcional con un menor consumo de recursos; ejemplo dado: preferir [KeyDB](https://docs.keydb.dev/) (fork multihilo de Redis) al propio Redis. Sin embargo, KeyDB no ha publicado ninguna versión desde octubre de 2023; el fork de Redis con mantenimiento activo es hoy [Valkey](https://valkey.io/), bajo el amparo de la Linux Foundation.
- [**RWEB 0086: «Usar un servidor asíncrono»**](https://rweb.greenit.fr/es/fiches/RWEB_0086-usar-un-servidor-asincrono): los servidores asíncronos ([Nginx](https://nginx.org/), Node.js…) evitan crear un proceso o un hilo por petición. Cifra dada: Nginx sirve 2 veces más peticiones por segundo que [Apache](https://httpd.apache.org/).

{{% /tab %}}

{{% tab tabName="Estudio de energía por lenguaje" id="Étude énergie par langage" %}}

Perfiles implicados: Desarrollador, Arquitecto de sistemas

Para objetivar la elección de un lenguaje o de un framework de backend, el estudio de referencia [«{{< lang en >}}Ranking Programming Languages by Energy Efficiency{{< /lang >}}»](https://haslab.github.io/SAFER/scp21.pdf) (Pereira et al., Science of Computer Programming, Elsevier, 2021) mide el consumo energético de 27 lenguajes con benchmarks idénticos. Resultados normalizados respecto al lenguaje más eficiente (C = 1,00): Rust 1,03, Java 1,98, JavaScript 4,45, Python 75,88 y Perl 79,58, que cierra la clasificación.

Esta clasificación es objeto de debate. El estudio [«{{< lang en >}}It's Not Easy Being Green: On the Energy Efficiency of Programming Languages{{< /lang >}}»](https://arxiv.org/abs/2410.05460) (van Kempen, Kwon, Nguyen y Berger, Universidad de Massachusetts, presentado en la conferencia ASE 2025) muestra que, a igual uso del procesador, la energía consumida es proporcional al tiempo de ejecución, sea cual sea el lenguaje. Lo que cuenta es, por tanto, el tiempo de cálculo y el número de núcleos que ocupa el programa real, más que el nombre del lenguaje: es lo que mide la comparación con prototipo de la etapa 2 de la [«Puesta en práctica»](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tienen tres recomendaciones que coinciden directamente con el criterio 3.1:

- [**«{{< lang en >}}Use the latest stable language version{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-latest-stable-language-version): utilizar la última versión estable del lenguaje y del framework elegidos, como la ficha [RWEB 0029](#sources-rweb-greenit).
- [**«{{< lang en >}}Use dependencies sparingly and maintain them{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-dependencies-sparingly-and-maintain-them): revisar periódicamente las dependencias para retirar las bibliotecas no utilizadas, limitar las dependencias externas a lo estrictamente necesario y no sustituir bibliotecas de seguridad probadas por implementaciones propias en nombre de la sobriedad.
- [**«{{< lang en >}}Use the most efficient solution for your service{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-most-efficient-solution-for-your-service): dar preferencia al enfoque con mejor rendimiento para la necesidad real, sopesando el esfuerzo de desarrollo frente al rendimiento y al impacto ambiental; un código a medida bien controlado no siempre es la opción más sobria frente a una solución existente ya optimizada.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»** y nombra con precisión su stack técnico: «El desarrollo del backend y del frontend se apoya en Spring Boot (Java 8) y Angular 17. No hay ningún estudio disponible que demuestre un compromiso de estos frameworks con un proceso de ecodiseño.»

El criterio no juzga el lenguaje, sino que pide una elección comparada y documentada: es lo que le falta a FACE, como en los criterios [2.6](../../specifications/2-6_revue-conception-code/) y [2.7](../../specifications/2-7_maintenance-decommissionnement/) de la misma declaración. Las versiones citadas plantean otro problema. Angular 17 ya no tiene mantenimiento desde mayo de 2025, y Spring Boot solo funciona con Java 8 en su rama 2.x, cuyo mantenimiento de código abierto terminó en 2023. A esto se refieren la ficha [RWEB 0029](#sources-rweb-greenit) y la recomendación del W3C sobre la última versión estable, y la duración del soporte entra en la comparativa de la etapa 2 de la [«Puesta en práctica»](#complement-mise-en-oeuvre).

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) valida este criterio y justifica su elección: Symfony y el motor de plantillas Twig generan las páginas en el servidor, y las bibliotecas Hotwire (Turbo, Stimulus) solo añaden interactividad donde sirve, «reduciendo considerablemente la cantidad de JavaScript enviada, compilada y ejecutada en los dispositivos». Es la opción contraria a la aplicación de página única con Angular de FACE. Falta, sin embargo, lo que piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle): una comparativa medida con las opciones descartadas.

La consultora [Davidson](https://www.davidson.fr/blog/on-a-reussi-a-mesurer-une-pratique-deco-conception) (en francés) realizó este tipo de comparación: una misma aplicación, como monolito PHP/MySQL y después como microservicios en Rust, medida en 20 ejecuciones (energía, transferencia de red, almacenamiento). Rust consume claramente menos energía que PHP, pero los microservicios aumentan el tráfico de red, ya que los intercambios internos del monolito se convierten en llamadas entre servicios. Davidson plantea también la cuestión del **retorno de la inversión en carbono**: una reescritura que moviliza a un equipo durante un año para ganar unos pocos vatios debe funcionar mucho tiempo antes de amortizar su propio coste.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de sistemas, Responsable de RSE/sostenibilidad digital

- el [criterio 2.9](../../specifications/2-9_composants-interface/) (componentes de interfaz): los componentes de interfaz listos para usar, cuyo estado pide el medio de prueba;
- el [criterio 2.10](../../specifications/2-10_services-tiers/) (servicios de terceros): los servicios externos integrados, que también cita el medio de prueba;
- el [criterio 3.5](../3-5_dissociation-mises-a-jour/) (disociación de las actualizaciones): la duración del soporte de las versiones elegidas;
- el [criterio 7.4](../../backend/7-4_mecanisme-consensus/) (mecanismo de consenso): uno de los componentes de alto consumo energético que menciona el medio de prueba.

{{% /tab %}}
{{< /tabs >}}
