---
weight: 200
title: "5.2 - Nivel de compresión adaptado a cada imagen"
description: "Criterio 5.2 del RGESN: redimensionar las imágenes, ajustar su calidad de compresión según el resultado visual y no con un valor fijo, ofrecer varias resoluciones y documentar la política de calidad."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Ofrece el servicio digital imágenes cuyo nivel de compresión está adaptado al contenido y al contexto de visualización?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Contenidos |
| **Criterio** | 5.2 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no utiliza imágenes matriciales (o mapas de bits) |
| **Perfiles implicados** | Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir el peso de las imágenes que descargan los usuarios aumentando el nivel de compresión (y, por tanto, degradando ligeramente la calidad) o/y ofreciendo resoluciones múltiples.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Al generar una imagen matricial, en modo de compresión con pérdida (es el modo de compresión del JPEG), la compresión con una calidad del 70 % (JPEG), 72 % (WebP) o 56 % (AVIF) puede ser visualmente aceptable.

Tabla para hacer una conversión aproximada de la calidad de compresión (en %) entre JPEG, WebP y AVIF: (fuente: [industrialempathy.com](https://www.industrialempathy.com/posts/avif-webp-quality-settings/))

| JPEG | WebP (compresión con pérdida) | AVIF (compresión con pérdida) |
|---:|---:|---:|
| 50 (calidad baja) | 55 (calidad baja) | 48 (calidad baja) |
| 60 | 64 | 51 |
| 70 | 72 | 56 |
| 80 (calidad alta) | 82 (calidad alta) | 64 (calidad alta) |

Los formatos de compresión sin pérdida de la calidad de la imagen (PNG, WebP en modo «compresión sin pérdida», JPEG XL en modo «compresión sin pérdida») no disponen de configuración de calidad, ya que la compresión no degrada la calidad de la imagen. No obstante, es posible reducir significativamente el tamaño reduciendo la paleta de colores de la imagen antes de la compresión.

Pueden ser pertinentes las resoluciones múltiples, mediante los atributos «srcset» y «sizes», para adaptarse automáticamente a la resolución del dispositivo desde el que se consulta el sitio. Hay que procurar, no obstante, que esto no impida al servicio adoptar un «{{< lang en >}}Responsive design{{< /lang >}}».

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Evaluar la calidad y el peso de las imágenes matriciales mostradas en distintos tipos de dispositivos.

Para el modo de compresión con pérdida, documentar en la declaración de ecodiseño la política de configuración de la calidad al generar o convertir las imágenes.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador

**1. Redimensionar primero.** Es la palanca más importante (véase la pestaña [Designers Éthiques](#sources-designers-ethiques)). Ninguna imagen debería ser más ancha que su mayor tamaño de visualización, multiplicado si es necesario por la densidad de pantalla prevista.

**2. Ajustar la calidad según el resultado visual, con [Squoosh](https://squoosh.app/).** Squoosh, que también cita el [criterio 5.1](../5-1_format-images/), muestra lado a lado el original y la imagen comprimida, con un cursor de comparación y el peso obtenido en directo. En lugar de aplicar un valor fijo, se busca para cada imagen la calidad más baja que siga siendo visualmente aceptable:

1. Abrir la imagen y **redimensionarla** en Squoosh a su tamaño de visualización real. Los defectos de compresión solo se pueden juzgar a ese tamaño: ampliados, siempre parecen más graves.
2. Elegir el formato (AVIF o WebP) y partir del valor de referencia del RGESN (56 en AVIF, 72 en WebP).
3. Bajar la calidad progresivamente observando las zonas más sensibles: **caras, texto, degradados del cielo, contornos nítidos**. Es ahí donde aparecen primero los defectos (manchas uniformes que se forman, halos alrededor de los contornos).
4. En cuanto se vea un defecto, subir uno o dos puntos y anotar el valor y el peso obtenidos.

Para una ilustración con colores planos o una captura de pantalla comprimida sin pérdida, la opción **«{{< lang en >}}Reduce palette{{< /lang >}}»** de Squoosh aplica la reducción de paleta que recomienda el RGESN para los formatos sin pérdida.

**3. Calibrar y después automatizar.** El ajuste manual de cada imagen se reserva a las imágenes importantes (banner, página de inicio). Para las demás, se calibra una vez por **categoría de imágenes**:

- elegir de 3 a 5 imágenes representativas de cada categoría (fotos de personas, paisajes, capturas de pantalla con texto, ilustraciones…);
- encontrar su calidad con Squoosh como se ha indicado;
- quedarse para la categoría con el valor de la imagen más exigente y aplicarlo después automáticamente en la conversión.

Se obtiene una **política de calidad** propia del servicio, que responde directamente a la exigencia documental del medio de prueba. Por ejemplo, para adaptar:

| Categoría | Formato | Calidad elegida | Tamaño máximo |
|---|---|---:|---:|
| Fotos de ilustración | AVIF (alternativa WebP) | por calibrar (referencia del RGESN: 56) | 1200 px |
| Fotos de producto («contractuales») | AVIF (alternativa WebP) | por calibrar, más alta | 1600 px |
| Capturas de pantalla con texto | WebP sin pérdida, paleta reducida | — | 1200 px |

**4. Producir varias resoluciones en la compilación**, y no bajo demanda (véase la pestaña [GR491](#sources-inr-gr491)). Con Hugo, por ejemplo:

```go-html-template
{{ $foto := resources.Get "images/foto.jpg" }}
{{ $pequena := $foto.Resize "480x webp q72" }}
{{ $grande := $foto.Resize "960x webp q72" }}
<img src="{{ $pequena.RelPermalink }}"
     srcset="{{ $pequena.RelPermalink }} 480w, {{ $grande.RelPermalink }} 960w"
     sizes="(min-width: 60rem) 960px, 100vw"
     width="{{ $pequena.Width }}" height="{{ $pequena.Height }}" alt="…">
```

La calidad (`q72` aquí) es la que resulta del calibrado. Gracias a `srcset` y `sizes`, el propio navegador elige la versión adaptada al ancho de visualización y a la densidad de la pantalla. La imagen sigue siendo fluida: no se pone en cuestión el responsive design.

**5. Controlar en distintos dispositivos**, como pide el medio de prueba. En las herramientas de desarrollo, el modo de emulación de dispositivos permite simular un móvil. Al pasar el cursor sobre una imagen en la pestaña **Elementos**, se compara su tamaño de visualización (*{{< lang en >}}rendered size{{< /lang >}}*) con su tamaño real (*{{< lang en >}}intrinsic size{{< /lang >}}*): una diferencia importante señala una imagen demasiado grande para su visualización. Un control final en un smartphone real sigue siendo útil para juzgar el resultado.

**6. Documentar en la declaración** la política de calidad de la etapa 3, como exige el medio de prueba. Por ejemplo: «Fotos en AVIF con calidad 52 (alternativa WebP 70), 1200 píxeles de ancho como máximo, disponibles en 480 y 960 píxeles; capturas de pantalla en WebP sin pérdida. Resultado controlado en móvil y en ordenador el 13 de diciembre de 2026.»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

El criterio 5.2 prolonga el [criterio imprescindible del GR491](https://gr491.isit-europe.org/en/crit.php?id=2-contents-the-transmission-of-compressed-data-is-essential-8898dc) que también cita el [criterio 5.1](../5-1_format-images/), cuya segunda prueba trata precisamente de la compresión: «¿Utiliza cada imagen un grado de compresión adaptado al resultado visual de la imagen en el servicio digital?»

Dos criterios de la [recomendación n.º 9 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) («Implementar las soluciones técnicas de menor impacto») aportan precisiones útiles:

- [«¿Está la definición de la imagen reducida y adaptada a su objetivo (ilustración, contractual...)?»](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-illustrative-images-and-images-that-carry-more-01ef1a). Este criterio distingue las imágenes según su función: «Las imágenes de ilustración y las imágenes que aportan una información más contractual, como la imagen de un producto, no tienen las mismas necesidades de precisión de calidad.» Un único valor de calidad para todo el servicio no tiene en cuenta esta diferencia.
- [«¿Se tratan los redimensionamientos de imágenes previamente y de forma estática (en el servidor)?»](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-services-use-multiple-sizes-of-the-same-91e489), con prioridad **High**: el redimensionamiento «realizado bajo demanda genera cargas de procesamiento, producciones de archivos intermedios que introducen pérdidas de energía en cada petición». Los distintos tamaños que se ofrecen en un `srcset` deben producirse, por tanto, una sola vez, de antemano.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) no tiene ninguna ficha de imágenes etiquetada «RGESN 5.2», pero la ficha [**RWEB 0048: «No cambiar el tamaño de las imágenes en el navegador»**](https://rweb.greenit.fr/es/fiches/RWEB_0048-no-cambiar-el-tamano-de-las-imagenes-en-el-navegador), con una nota de **4/5** en impacto ambiental y **5/5** en prioridad, cubre la segunda palanca del criterio: las resoluciones múltiples. Parte de un principio sencillo: «el tamaño de visualización de una imagen en el navegador debe ser lo más próximo posible al del archivo de imagen descargado».

Su ejemplo muestra lo que está en juego: una imagen de 350 × 300 píxeles en PNG pesa 41 KB; mostrada en miniatura a 70 × 60 píxeles, sigue pesando 41 KB, «cuando no debería superar los 3 KB». La ficha recomienda «definir bien los atributos srcset o sources para que cada tipo de aparato utilice una versión de imagen adaptada al tamaño y a la resolución de su pantalla».

Su principio de validación da un umbral numérico que el RGESN no fija: los kilobytes descargados innecesariamente deben ser **inferiores o iguales al 5 % del total**.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 5.2 en su sección [**7.1 Imágenes**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). Descompone la optimización de una foto de 2800 × 3823 píxeles, etapa por etapa:

| Etapa | Tamaño | Peso |
|---|---|---:|
| Foto original | 2800 × 3823 px | 1,4 MB |
| Tras el redimensionamiento | 640 × 874 px | 123 KB |
| Tras el redimensionamiento y con calidad del 70 % | 640 × 874 px | 90 KB |
| Tras el redimensionamiento, el ajuste de calidad y la compresión | 640 × 874 px | 72 KB |

El **redimensionamiento** aporta por sí solo más del 90 % de la ganancia. La guía recuerda que una foto sin redimensionar tiene a menudo «entre 2000 y 4000 píxeles de ancho», para mostrarse «a unos 700 u 800 píxeles de ancho».

La guía advierte también de una práctica habitual de los sitios ecodiseñados, el tramado (*dithering*): «la pérdida de peso no es sistemática», y este resultado visual «puede dificultar también la comprensión y la interpretación de las imágenes para ciertos públicos con discapacidad visual».

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) deforma el valor del RGESN: «Se estima que un JPEG puede comprimirse en un 70 %». El RGESN habla de un ajuste de calidad del 70 %, no de un archivo aligerado en un 70 %.

{{% /tab %}}

{{% tab tabName="¿De dónde salen los valores de referencia?" id="D'où viennent les valeurs de référence ?" %}}

Perfiles implicados: Desarrollador

Los valores de la tabla de la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) (70 % en JPEG, 72 % en WebP, 56 % en AVIF) proceden de un [artículo de Malte Ubl publicado en febrero de 2021](https://www.industrialempathy.com/posts/avif-webp-quality-settings/). Su método explica a la vez su interés y sus límites:

- el autor codificó imágenes JPEG, AVIF y WebP con muchos niveles de calidad y midió después su diferencia visual con el original mediante la herramienta **dssim**;
- para cada calidad JPEG, eligió la calidad AVIF y WebP que produce **la misma diferencia visual**. La tabla establece, por tanto, una **equivalencia** entre formatos, no una calidad ideal;
- los datos proceden de **4 imágenes solamente** (un paisaje, una persona, unas flores, una arquitectura), codificadas con la biblioteca sharp.

El propio autor lo dice: «{{< lang en >}}Results with different encoders may vary{{< /lang >}}», y sus imágenes de ejemplo «{{< lang en >}}may not be representative for the images on your website and you may require different encoding settings{{< /lang >}}».

Estos valores son un buen **punto de partida**, en particular para convertir una calidad JPEG conocida a WebP o AVIF. No sustituyen un ajuste con las imágenes del propio servicio, tanto más cuanto que el GR491 recuerda que una ilustración y una foto de producto no tienen las mismas necesidades. Es el enfoque que se propone en la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

La ficha [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026), que también citan los criterios [4.6](../../ux-ui/4-6_contenu-porteur-information/), [4.7](../../ux-ui/4-7_choix-sobre-format/) y [4.12](../../ux-ui/4-12_impacts-fonctionnalites/), cubre los dos aspectos del criterio 5.2:

- **{{< lang en >}}Optimized media{{< /lang >}}**: «{{< lang en >}}Resize, optimize, and compress media for different screen sizes, devices, and user needs.{{< /lang >}}»
- **{{< lang en >}}Media management and use{{< /lang >}}**: «{{< lang en >}}Create a media management and usage policy. Include guidance on compression, rendering performance, file formats, data retention, storage, review, and deletion.{{< /lang >}}»

El segundo criterio de éxito coincide con la exigencia documental del RGESN («documentar en la declaración de ecodiseño la política de configuración de la calidad»), pero con un alcance más amplio. El W3C pide una política escrita para **todos** los elementos multimedia, que cubra también el periodo de conservación y la supresión. Este último punto coincide con el [criterio 5.8](../5-8_archivage-suppression/) del RGESN (archivo y supresión de los contenidos obsoletos).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca este criterio como **«Validado»**, con dos elementos:

- «Presencia de resoluciones múltiples: algunas imágenes se retiran en la vista móvil porque perderían visibilidad.» Para una imagen que no sería legible en una pantalla pequeña, la mejor resolución en móvil es a veces la ausencia de imagen.
- «Política de configuración de la calidad al guardar las imágenes: N/A en las que aportan los usuarios, sí en las imágenes estáticas.» La declaración distingue las imágenes del servicio, cuya calidad está controlada, de las imágenes que envían los usuarios, que no se vuelven a procesar. En cambio, indica que existe una política sin dar sus valores. Publicar la tabla de esta política (formato, calidad, tamaño máximo), como en la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre), haría que la declaración fuera verificable.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) lo marca como **«No aplicable»**, con la justificación y la reserva del [criterio 5.1](../5-1_format-images/#plus-loin-retours-dexperience): la no aplicabilidad solo está prevista si el servicio no utiliza ninguna imagen matricial.

En el sitio de [Niji](https://www.niji.fr/en/), que también citan los criterios [4.15](../../ux-ui/4-15_controle-usages/) y [5.1](../5-1_format-images/), cada foto de la página de inicio se ofrece en dos anchos (375 y 768 píxeles) en cada uno de los tres formatos (AVIF, WebP, JPEG), con un atributo `sizes` que deja elegir al navegador (observación del 20 de octubre de 2026).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador

- el [criterio 5.1](../5-1_format-images/) (formato de las imágenes): el 5.1 elige el **formato** y el 5.2 ajusta el **tamaño** y la **calidad**. Los dos se suman: un buen formato mal dimensionado sigue siendo pesado, y una buena compresión en un formato antiguo también;
- el [criterio 2.5](../../specifications/2-5_terminaux-affichage/) (dispositivos de visualización): las resoluciones múltiples son su aplicación a las imágenes;
- el [criterio 6.4](../../frontend/6-4_dimensions-images/) (dimensiones de las imágenes): detalla `srcset` y `sizes`, la densidad de las pantallas y el redimensionamiento de las imágenes que envían los colaboradores;
- el [criterio 4.15](../../ux-ui/4-15_controle-usages/) (control de los usos): una compresión más fuerte puede formar parte de un modo sobrio;
- el [criterio 6.3](../../frontend/6-3_compression-ressources/) (compresión de los recursos): su [«Puesta en práctica»](../../frontend/6-3_compression-ressources/#rgesn-mise-en-oeuvre) pide no confundirlo con el 5.2. Trata de la compresión de los archivos de texto durante la transferencia (gzip, Brotli): una imagen JPEG o WebP no gana nada con ella; una imagen SVG, que es un archivo de texto, sí.

{{% /tab %}}
{{< /tabs >}}
