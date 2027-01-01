---
weight: 900
title: "2.9 - Componentes de interfaz listos para usar"
description: "Criterio 2.9 del RGESN: por qué y cómo comparar los impactos ambientales de los componentes de interfaz y de los sistemas de diseño listos para usar."
icon: "widgets"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## ¿Ha tenido en cuenta el servicio digital los impactos ambientales de los componentes de interfaz listos para usar que utiliza?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.9/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.9 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital no se basa en componentes de interfaz listos para usar |
| **Perfiles implicados** | Diseñador, Desarrollador, Responsable de TI |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.9/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Conocer los impactos ambientales de los componentes de interfaz (botones, formularios…) y de los sistemas de diseño que se superponen a las interfaces del sistema operativo, utilizados en el servicio digital.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Comparar los impactos ambientales de los componentes de interfaz listos para usar utilizados en el servicio digital, para poder utilizar las soluciones más sobrias. Por ejemplo, medir y comparar su peso en términos de uso de recursos (tamaño de los archivos, cantidad de datos transferidos).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar si los componentes de interfaz utilizados están diseñados de forma que se reduzcan sus impactos ambientales.

Para ello, tener en cuenta o realizar, en su caso, mediciones comparativas entre los distintos componentes similares y elegir los que presenten el mejor comportamiento ambiental. Pueden considerarse los siguientes elementos: el uso de métodos de compresión eficaces, la optimización de los recursos, la minimización de las transferencias de datos, el uso de técnicas de diseño ligero, etc.

El criterio se valida si se estima que la mayoría de los componentes de interfaz utilizados por el servicio tienen un buen comportamiento ecológico, teniendo en cuenta en particular los criterios mencionados cuando sean aplicables a la funcionalidad de que se trate. Las decisiones tomadas y la minimización de la huella ambiental de los componentes deberían documentarse también en la declaración de ecodiseño.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador

**1. Medir la parte de cada componente que se utiliza realmente.** El panel **Coverage** de las herramientas de desarrollo de Chrome indica, para cada archivo CSS y JavaScript, la parte que sirve a la página. Mediciones del 12 de diciembre de 2026, al cargar tres páginas públicas construidas con el sistema de diseño del Estado francés (DSFR), a 1366 × 768 px. Los archivos de code.gouv.fr y de service-public.gouv.fr son los de la versión 1.14 del DSFR:

| Página | Archivo | Peso bruto | Parte utilizada en la carga |
|---|---|---|---|
| code.gouv.fr | `dsfr.min.css` | 715 KB | 14,9 % |
| code.gouv.fr | `utility.min.css` (iconos y clases utilitarias) | 345 KB | 0,3 % |
| service-public.gouv.fr | `dsfr.min.css` | 715 KB | 15,7 % |
| service-public.gouv.fr | `utility.min.css` (iconos y clases utilitarias) | 345 KB | 0,3 % |
| DiaLog | hoja de estilos principal | 457 KB | 21,4 % |

La medición solo cuenta las reglas aplicadas en la carga, sin pasar el ratón, sin menús abiertos ni otros anchos de pantalla: subestima el uso real, pero el orden de magnitud es claro.

**2. Comparar con las alternativas**, como pide el medio de prueba. Peso de los archivos completos distribuidos por jsDelivr, transferidos en gzip, medidos el mismo día:

| Sistema de diseño | CSS | JavaScript |
|---|---|---|
| [Pico CSS](https://picocss.com/) 2.1.1 | 11,7 KB | ninguno |
| [Bootstrap](https://getbootstrap.com/) 5.3.8 | 30,7 KB | 23,8 KB |
| [Bulma](https://bulma.io/) 1.0.4 | 65,0 KB | ninguno |
| [DSFR](https://www.systeme-de-design.gouv.fr/) 1.15.4 | 93,7 KB | 29,9 KB |

Estos sistemas no prestan los mismos servicios: el DSFR, obligatorio para los sitios del Estado francés (véanse los [«Casos prácticos»](#plus-loin-retours-dexperience)), integra la accesibilidad y la identidad del Estado. La comparación sirve entonces para elegir qué se importa, más que para cambiar de sistema.

**3. Importar solo lo que se usa.** El DSFR publica sus iconos por categoría: en su versión 1.15.4, `icons-system.min.css` pesa 42 KB en bruto, frente a los 356 KB de `icons.min.css`, que los reúne todos. Bootstrap permite importar sus módulos Sass uno a uno en lugar de su hoja completa. Tras la construcción, una herramienta como [PurgeCSS](https://purgecss.com/) retira las reglas que no utiliza ninguna página. Antes de añadir un componente, comprobar lo que ya ofrece el navegador ([criterio 4.5](../../ux-ui/4-5_composants-natifs/)): `<dialog>`, `<details>`, `<input type="date">`.

**4. Fijar un límite por archivo en integración continua**, con una herramienta como [size-limit](https://github.com/ai/size-limit), que hace fallar la construcción cuando un archivo supera el peso fijado, además del presupuesto por pantalla del [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/).

**5. Documentar** en la declaración de ecodiseño los componentes utilizados, su peso medido, las alternativas comparadas y lo que se ha retirado o aligerado.

{{% /tab %}}

{{% tab tabName="Herramientas de medición" id="Outils de mesure" %}}

Perfiles implicados: Desarrollador, Diseñador

Para comparar objetivamente el peso de los componentes de interfaz antes de integrarlos, en lugar de descubrirlo con el servicio ya en producción:

- [Bundlephobia](https://bundlephobia.com/) da, para cualquier paquete npm, su tamaño minificado y en gzip, su tiempo de descarga estimado, sus subdependencias y su compatibilidad con el tree-shaking, lo que resulta útil para comparar dos bibliotecas de componentes antes de elegir (p. ej., una biblioteca completa de selección de fechas frente a una alternativa más ligera).
- [Import Cost](https://marketplace.visualstudio.com/items?itemName=wix.vscode-import-cost) (extensión de VS Code, basada en el mismo principio que Bundlephobia) muestra directamente en el editor, línea por línea, el peso real de cada import, teniendo en cuenta el tree-shaking, es decir, del componente que se importa realmente y no de toda la biblioteca.

Estas dos herramientas solo miden los paquetes npm. Para Python, [python-package-size](https://pypi.org/project/python-package-size/) da el peso en disco de un paquete con sus dependencias (última versión publicada en noviembre de 2023); para Java y Android, el [Dependency Analysis Gradle Plugin](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) detecta las dependencias no utilizadas o mal declaradas. Estas herramientas responden a la pregunta que plantea la pestaña [«INR - GR491»](#sources-inr-gr491): un sistema de diseño completo importado para un solo componente indica una dependencia no optimizada.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Diseñador

El criterio 2.9 coincide con la [recomendación n.º 3 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Utilizar los entornos y las herramientas que permiten limitar los impactos», que plantea preguntas directamente trasladables a los sistemas de diseño y las bibliotecas de componentes: «¿Permiten las bibliotecas utilizadas tomar solo los componentes realmente útiles?», «¿Se identifican y se retiran las dependencias no utilizadas?», «¿Podría implementarse la funcionalidad esperada con las capacidades nativas del navegador?».

Esta última pregunta es la del [criterio 4.5](../../ux-ui/4-5_composants-natifs/) (componentes nativos).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Diseñador, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) dedican una recomendación a los sistemas de diseño, [**«{{< lang en >}}Use a design system for interface consistency{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-a-design-system-for-interface-consistency): utilizar un sistema de diseño para los proyectos importantes o con muchos colaboradores, apoyándose en componentes reutilizables basados en los estándares de la web, cargando solo los componentes realmente necesarios en cada página o funcionalidad y manteniendo el sistema mediante una gobernanza clara (propiedad, versionado, documentación actualizada).

Una segunda recomendación, [**«{{< lang en >}}Use optimized web typography{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-optimized-web-typography), completa el criterio en un punto preciso y a menudo olvidado de los sistemas de diseño: limitar el número y la complejidad de las fuentes cargadas, y restringir los ejes de las fuentes variables a las necesidades reales del proyecto para reducir el tamaño del archivo.

{{% /tab %}}

{{% tab tabName="RWP (GreenIT)" %}}

Perfiles implicados: Diseñador, Desarrollador

En WordPress, el componente listo para usar más pesado suele ser el **constructor de páginas**. El [RWP](https://rwp.greenit.fr/) (en francés), adaptación a WordPress del catálogo RWEB por el Collectif GreenIT, le dedica dos fichas:

- [**RWP 3.12: «Utilizar el constructor de páginas Gutenberg»**](https://rwp.greenit.fr/fr/fiches/RWP_3.12-utiliser-le-constructeur-de-pages-gutenberg): un constructor añadido, como Elementor o Divi, va a «aumentar de forma muy considerable el peso de las páginas al sobrecargar el CSS». El editor nativo, Gutenberg, ya ofrece los bloques habituales (títulos, imágenes, columnas, botones);
- [**RWP 3.08: «Elegir el tema»**](https://rwp.greenit.fr/fr/fiches/RWP_3.08-choisir-son-theme): un tema compatible con Gutenberg, que «no ofrezca más de lo que se necesita», sin constructor ni extensiones superfluas.

Para aplicar el medio de prueba, medir una página tipo construida con el constructor y después con Gutenberg: es la comparación que pide el criterio.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**: «El servicio digital recurre a componentes listos para usar basados en Bootstrap 4. No se ha encontrado ninguna información sobre la minimización del impacto ambiental de esta tecnología.»

Bootstrap, ampliamente adoptado, se utiliza aquí por defecto, sin comparación con alternativas más ligeras o con los componentes nativos del navegador. El criterio no pide abandonar Bootstrap, sino demostrar que esta elección se ha examinado.

Por el contrario, el [DSFR (sistema de diseño del Estado francés)](https://www.systeme-de-design.gouv.fr/), obligatorio para los sitios del Estado desde julio de 2023, ilustra el planteamiento desde el lado del proveedor del sistema de diseño, y no desde el del servicio que lo consume. En una [entrevista concedida a la misión interministerial Numérique écoresponsable](https://ecoresponsable.numerique.gouv.fr/actualites/parolesdexperts-episode7-DSFR/) (en francés), Maxime Beaugrand (responsable del DSFR) explica: «vamos a trabajar con el equipo encargado del RGESN para poder aplicarlo al sistema de diseño componente por componente y criterio por criterio.» Cita un trabajo previsto para una futura versión 2 (entrevista publicada el 7 de enero de 2025, cuando la versión actual es la 1.15): la integración de una **tipografía variable**, para que los usuarios del DSFR ya no tengan que cargar 3 o 4 archivos de fuente distintos, sino un único archivo que gestione todos los niveles de grosor y tamaño, una optimización que recomienda también el W3C (pestaña [«{{< lang en >}}W3C - Web Sustainability Guidelines{{< /lang >}}»](#sources-w3c-web-sustainability-guidelines)).

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (sitio de la ADEME, auditoría de Conserto) ha desarrollado su propio tema, con componentes «de código abierto y bien optimizados», pero la auditoría señala que un componente de terceros, la calculadora impactco2.fr, aumenta claramente el peso de una página (véanse los [«Casos prácticos»](../2-10_services-tiers/#plus-loin-retours-dexperience) del criterio 2.10).

El episodio 12 del programa de entrevistas [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (en francés) relata un componente puesto en cuestión: el área de negocio pedía, en la página de inicio de un sitio público, un mapa de Francia interactivo listo para usar de **3 MB**, que cargaban todos los visitantes de la página más frecuentada del sitio. El equipo mantuvo el mapa, porque la necesidad era real, pero ahora solo lo carga a petición del usuario: solo los visitantes que lo utilizan descargan los 3 MB.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Diseñador, Desarrollador

- el [criterio 4.5](../../ux-ui/4-5_composants-natifs/) (componentes nativos): antes de un componente listo para usar, comprobar lo que ya ofrece el navegador;
- el [criterio 3.1](../../architecture/3-1_architecture-composants/) (componentes ecodiseñados): la misma evaluación, para los componentes de arquitectura;
- el [criterio 6.5](../../frontend/6-5_chargement-ressources/) (carga de los recursos útiles únicamente): cargar solo los componentes de la biblioteca que se usan;
- el [criterio 4.8](../../ux-ui/4-8_polices-caracteres/) (fuentes tipográficas): las fuentes que aporta un sistema de diseño.

{{% /tab %}}
{{< /tabs >}}
