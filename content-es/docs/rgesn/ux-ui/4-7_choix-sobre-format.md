---
weight: 700
title: "4.7 - Elección del formato más sobrio"
description: "Criterio 4.7 del RGESN: por qué y cómo elegir el formato más sobrio entre texto, imagen, audio o vídeo según las necesidades de los usuarios."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Opta el servicio digital por las opciones más sobrias entre el texto, la imagen, el audio o el vídeo, según las necesidades de los usuarios?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.7 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Baja |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Desarrollador, Diseñador, Responsable de calidad |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.7/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir el tamaño de los recursos utilizados, sabiendo que un vídeo, incluso codificado con el procedimiento más eficaz, suele pesar mucho más que un texto con imágenes.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Cuestionar y documentar la necesidad de mostrar un elemento multimedia (vídeo, animación o grabación de audio). En su caso, elegir la solución más sobria posible que responda a la necesidad del usuario. A título indicativo, de forma general: un texto pesa menos que una imagen, una imagen pesa menos que un audio y un audio pesa menos que un vídeo.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Evaluar la pertinencia de la decisión de mostrar un vídeo, una animación o una grabación de audio.

El criterio se valida si el servicio no utiliza contenido de vídeo, de audio ni animado, o si se ha decidido recurrir al vídeo, al audio o a la animación optando por la solución más sobria disponible, en relación con las necesidades y las funcionalidades esenciales del servicio. Las decisiones tomadas deben justificarse en un documento público (por ejemplo, en la declaración de ecodiseño). La justificación tendrá en cuenta las necesidades del público objetivo (véase el criterio 1.2) y el impacto ambiental del contenido audiovisual elegido.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Diseñador, Desarrollador, Responsable de calidad

Este criterio interviene una vez que el elemento multimedia se considera útil en el [criterio 4.6](../4-6_contenu-porteur-information/#complement-mise-en-oeuvre).

**1. Partir del formato más ligero y pasar al siguiente solo si se pierde información.** Para cada contenido, probar por orden el texto, la imagen, el audio y después el vídeo, y detenerse en el primer formato que transmita la información al público objetivo del [criterio 1.2](../../strategie/1-2_cibles-utilisatrices/). Algunas referencias:

| Información que transmitir | Formato que suele bastar | Qué justifica un formato más pesado |
|---|---|---|
| Un procedimiento en un programa | texto y capturas de pantalla anotadas | un gesto continuo: arrastrar, dibujar |
| Un gesto físico (montaje, reparación) | fotos de las etapas | el propio movimiento: velocidad, fuerza, encadenamiento |
| Una conferencia, una entrevista | transcripción y, después, solo audio | lo que se ve lleva el mensaje: demostración, lengua de signos |
| Datos numéricos | tabla HTML o gráfico SVG | — |

**2. Comparar los pesos con el contenido real.** Por ejemplo, para un tutorial de dos minutos en seis etapas, con los ajustes recomendados en los criterios [5.4](../../contenus/5-4_compression-videos/) y [5.6](../../contenus/5-6_compression-audio/):

| Formato | Peso | Cálculo |
|---|---|---|
| Vídeo 720p, tasa de bits limitada a 1,5 Mbit/s, sonido Opus a 24 kbit/s ([criterio 5.4](../../contenus/5-4_compression-videos/#complement-mise-en-oeuvre)) | hasta 23 MB | 1524 kbit/s × 120 s ÷ 8 |
| Solo audio, Opus mono a 24 kbit/s ([criterio 5.6](../../contenus/5-6_compression-audio/#complement-mise-en-oeuvre)) | 0,36 MB | 24 kbit/s × 120 s ÷ 8 |
| Seis capturas de pantalla de 1280 × 720 en WebP | de 0,23 a 0,32 MB | de 39 a 54 KB por captura, medidos |
| Texto de 300 palabras | unos 2 KB | unos 6 bytes por palabra |

Las capturas se midieron el 12 de diciembre de 2026 en tres páginas públicas (service-public.gouv.fr, DiaLog y la página del criterio 4.7 en el sitio del RGESN): de 100 a 216 KB en PNG, de 39 a 54 KB en WebP. En la página con más texto, el WebP sin pérdida (39 KB) era más ligero que el WebP con pérdida de calidad 75 (45 KB): para una captura de interfaz, probar ambos.

El texto y las capturas pesan juntos de 70 a 100 veces menos que el vídeo con su tasa de bits máxima. El límite da un máximo: medir también el archivo codificado, que puede ser claramente más ligero en una grabación de pantalla. El audio solo pesa más o menos lo mismo que las capturas, pero no muestra nada: no es adecuado para este contenido. Los órdenes de magnitud de la ficha [RWEB 0030](#sources-rweb-greenit) van en el mismo sentido.

**3. Mostrar primero el formato ligero y el formato pesado bajo demanda.** Cuando el vídeo siga siendo útil para una parte de los usuarios, poner el texto y las imágenes en la página, y el vídeo con `preload="none"` y su peso anunciado (código en el [criterio 4.12](../4-12_impacts-fonctionnalites/#complement-mise-en-oeuvre)). La transcripción es obligatoria de todos modos por accesibilidad: el [criterio RGAA 4.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#4.1) (norma francesa de accesibilidad) pide, si es necesario, una transcripción textual o una audiodescripción para cada contenido multimedia temporal pregrabado. Para una animación corta, un vídeo sin sonido es mucho más ligero que un GIF (ficha [RWEB 0099](https://rweb.greenit.fr/es/fiches/RWEB_0099-limitar-el-uso-de-gifs-animados), citada en el [criterio 4.1](../4-1_lecture-automatique/#sources-rweb-greenit)).

**4. Documentar en la declaración** las decisiones de formato, o en otro documento público, como piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle), teniendo en cuenta las necesidades del público objetivo y el peso. El `Responsable de Calidad` puede incluir esta tabla en la carta editorial, con una línea que rellenar antes de cada publicación. Por ejemplo, para un servicio ficticio:

| Elemento | Necesidad del público objetivo | Alternativas examinadas | Formato elegido |
|---|---|---|---|
| Tutorial «Sustituir la batería» | gesto para soltar la pestaña, citado como difícil en las entrevistas | fotos de las etapas: gesto mal entendido en las pruebas | vídeo 720p de 40 s sin sonido, 7,5 MB como máximo, con fotos y texto en la página |
| Pódcast mensual | escucha en desplazamiento | solo transcripción | audio Opus mono a 24 kbit/s, con su transcripción |

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Diseñador, Desarrollador

El criterio 4.7 coincide con la [recomendación n.º 3 de la familia Contenidos](https://gr491.isit-europe.org/en/crit.php?id=3-contents-the-information-provided-by-video-can-often-877421) del [GR491](https://gr491.isit-europe.org/en/) (INR): «¿Puede sustituirse la información que aporta el vídeo por una alternativa (infografía…)?». Solo trata del paso del vídeo a una alternativa estática, mientras que el RGESN compara texto, imagen, audio y vídeo.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Diseñador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene una correspondencia directa y etiquetada explícitamente «RGESN 4.7»: la ficha [**RWEB 0030: «Dar una alternativa textual a los contenidos multimedia»**](https://rweb.greenit.fr/es/fiches/RWEB_0030-dar-una-alternativa-textual-a-los-contenidos-multimedia), con una nota de **5/5** en la escala de impacto ambiental. Cuantifica la diferencia entre los formatos que menciona el RGESN: un vídeo de 30 minutos pesa de media **500 MB**; un pódcast equivalente, **30 MB**; y el texto correspondiente, **menos de 1 MB**, es decir, una relación de peso superior a 500 entre el vídeo y el texto para transmitir una información de naturaleza comparable. La ficha añade un doble beneficio: accesibilidad (las personas sordas acceden al contenido, y también las personas con discapacidad visual si la transcripción describe lo que solo es visible) y posicionamiento (los motores de búsqueda indexan mejor el texto que el audio o el vídeo). Principio de validación: el número de archivos multimedia sin transcripción textual debe ser inferior o igual al 10 %.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador, Desarrollador

Designers Éthiques ha publicado un recurso específico, [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), distinto de su guía de ecodiseño: una selección de los criterios del RGESN que afectan a los diseñadores, clasificados por fase de proyecto. El pasaje dedicado al criterio 4.7 retoma el RGESN y añade un caso que este no cita, la animación en lugar del vídeo: «Dar preferencia al texto o la imagen en lugar de la animación, el vídeo o el sonido cuando sea posible. Elegir la solución más sobria posible para la necesidad del usuario (texto en lugar de imagen, animación en lugar de vídeo, por ejemplo).»

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Diseñador, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) no tienen una ficha dedicada a la elección entre texto, imagen, audio y vídeo. La ficha [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), que también cita el [criterio 4.6](../4-6_contenu-porteur-information/), cubre dos aspectos:

- «{{< lang en >}}Only include media when it supports user experience or improves understanding and keep the number of media items to a minimum.{{< /lang >}}»
- «{{< lang en >}}Provide the option to disable data-intensive media or offer lower-bandwidth alternatives.{{< /lang >}}»

La segunda frase corresponde a la etapa 3 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre): ofrecer primero el formato ligero, y el formato pesado bajo demanda.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«Validado»**: «Los contenidos que aporta el servicio digital son esencialmente textuales, y a través de archivos adjuntos ofimáticos de tamaño moderado a medio.» La justificación describe el formato elegido, pero no las necesidades del público objetivo que lo justifican.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo validan describiendo varias decisiones (evaluación del 20 de febrero de 2025): el texto es prioritario; las infografías se desarrollan en HTML y CSS o, en su defecto, en SVG; un componente sustituye las capturas de pantalla de ChatGPT, «para tener un contenido más ligero que una imagen». La propia declaración señala un límite: las imágenes de portada son «demasiado grandes para el uso actual».

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) lo valida por un «uso elegido y limitado de algunas imágenes en la página de inicio», sin precisar a qué necesidades del público objetivo responden estas imágenes.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador

- el [criterio 4.6](../4-6_contenu-porteur-information/) (contenido que aporta información): el 4.6 pregunta si un elemento multimedia es útil y el 4.7, qué formato más ligero aporta la misma información;
- el [criterio 4.12](../4-12_impacts-fonctionnalites/) (funcionalidades de gran impacto): anunciar el peso del formato pesado que se ofrece bajo demanda;
- el [criterio 4.1](../4-1_lecture-automatique/) (reproducción automática): una animación corta en vídeo en lugar de en GIF;
- el [criterio 5.1](../../contenus/5-1_format-images/) (formato de las imágenes): una vez elegida la imagen, su formato de archivo.

{{% /tab %}}
{{< /tabs >}}
