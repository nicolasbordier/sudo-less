---
weight: 100
title: "5.1 - Formato de archivo adaptado a cada imagen"
description: "Criterio 5.1 del RGESN: elegir el formato adecuado para cada imagen (SVG, WebP, AVIF, JPEG XL), prever un formato alternativo para los navegadores no compatibles y comprobar el umbral del 75 % de imágenes en un formato eficiente."
icon: "image"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un formato de archivo adaptado al contenido y al contexto de visualización de cada imagen?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Contenidos |
| **Criterio** | 5.1 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no utiliza imágenes matriciales (o mapas de bits) |
| **Perfiles implicados** | Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.1/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

La reducción de los volúmenes de datos transmitidos asociados a las imágenes matriciales (o imágenes de mapa de bits) es una palanca de optimización del tráfico de internet y de minimización del consumo de recursos asociado. El objetivo es, por tanto, optimizar el peso de los archivos que descargan los usuarios utilizando formatos de imagen eficientes.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Elegir el formato de imagen adaptado al tipo de imagen y al contexto de visualización:

- Formato vectorial (ejemplo: SVG): utilizar este formato cuando sea posible (ilustraciones, iconos, logotipos, gráficos...);
- Formato matricial, compresión sin pérdida o «lossless» (es el modo de compresión del PNG): para ilustraciones con colores planos (sustituir el PNG, poco eficiente, por imágenes WebP o JPEG XL, en modo «compresión sin pérdida»);
- Formato matricial, compresión con pérdida (es el modo de compresión del JPEG): para fotos o ilustraciones con miles de colores (sustituir el JPEG, poco eficiente, por imágenes WebP, AVIF o JPEG XL en modo «compresión con pérdida»).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar periódicamente que las imágenes matriciales ya no están en los formatos JPEG, PNG o GIF. Utilizar WebP, AVIF, JPEG XL o un formato de imagen más eficiente para las imágenes matriciales. El criterio se valida si más del 75 % de las imágenes matriciales utilizadas para el servicio digital están en un formato eficiente (WebP, AVIF, JPEG XL o un formato de imagen más eficiente).

Un servicio digital que ofrezca cada imagen en dos formatos (ejemplo: JPEG XL con un fallback a JPEG / PNG para los navegadores no compatibles) valida también el criterio si uno de los formatos es WebP, AVIF, JPEG XL o un formato de imagen más eficiente.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador

**1. Elegir el formato según el tipo de imagen**, siguiendo la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN:

| Tipo de imagen | Formato preferible | Alternativa |
|---|---|---|
| Icono, logotipo, esquema, gráfico | SVG optimizado (o CSS, glifo) | — |
| Ilustración con colores planos, captura de pantalla | WebP sin pérdida | PNG |
| Foto | AVIF o WebP con pérdida | JPEG |

**2. Convertir una vez, al publicar** (y no cada vez que se muestra, véase la pestaña [GR491](#sources-inr-gr491)), por ejemplo en la línea de comandos:

```bash
# Foto: AVIF y WebP con pérdida
avifenc -q 60 foto.jpg foto.avif
cwebp -q 75 foto.jpg -o foto.webp

# Ilustración con colores planos: WebP sin pérdida
cwebp -lossless esquema.png -o esquema.webp

# SVG: supresión de los metadatos innecesarios
npx svgo logo.svg
```

Sin línea de comandos, [Squoosh](https://squoosh.app/), una aplicación web de código abierto de Google Chrome Labs, hace la misma conversión en el navegador: AVIF, WebP y JPEG XL, además de MozJPEG y OxiPNG para los formatos alternativos. Según el [README del proyecto](https://github.com/GoogleChromeLabs/squoosh), las imágenes se procesan en local, sin enviarse a un servidor; en cambio, el sitio utiliza Google Analytics. Su uso para ajustar la calidad, imagen por imagen, corresponde al [criterio 5.2](../5-2_compression-images/#complement-mise-en-oeuvre).

En un sitio estático, el generador puede encargarse de ello en la compilación. Con Hugo, por ejemplo, una sola línea produce una versión WebP redimensionada, que se guarda en caché entre dos compilaciones:

```go-html-template
{{ $foto := resources.Get "images/foto.jpg" }}
{{ $webp := $foto.Resize "800x webp q75" }}
<img src="{{ $webp.RelPermalink }}" width="{{ $webp.Width }}" height="{{ $webp.Height }}" alt="…">
```

**3. Ofrecer varios formatos con `<picture>`.** El navegador toma el primer formato que sabe mostrar y solo descarga ese:

```html
<picture>
  <source srcset="foto.avif" type="image/avif">
  <source srcset="foto.webp" type="image/webp">
  <img src="foto.jpg" alt="…" width="800" height="533" loading="lazy">
</picture>
```

**4. Comprobar el umbral del 75 %**, página por página. Desplazar primero la página hasta el final: una imagen con carga diferida solo se cuenta una vez cargada. En la consola de las herramientas de desarrollo, este script cuenta las imágenes matriciales que se muestran realmente y la parte servida en un formato eficiente:

```js
const matriciales = [...document.images]
  .map((img) => img.currentSrc)
  .filter((src) => src && !src.startsWith('data:') && !/\.svg(\?|$)/i.test(src));
const eficientes = matriciales.filter((src) => /\.(webp|avif|jxl)(\?|$)/i.test(src));
console.log(`${eficientes.length} / ${matriciales.length} imágenes matriciales en un formato eficiente`,
  `(${Math.round((100 * eficientes.length) / matriciales.length)} %)`);
```

La propiedad `currentSrc` da el archivo que ha elegido realmente el navegador en un `<picture>`. El script se fía de la extensión del archivo. Ahora bien, un servicio de imágenes como el de Next.js (`/_next/image?url=foto.jpg…`), o una CDN que elige el formato según la cabecera `Accept`, puede servir WebP en una dirección terminada en .jpg. La columna **Tipo** de la pestaña **Red**, filtro **Img**, da el formato recibido realmente; enumera también las imágenes de fondo CSS, que el script no cuenta.

**5. Documentar en la declaración** los formatos elegidos por tipo de imagen, la alternativa y la parte medida. Por ejemplo: «Fotos en AVIF con alternativa JPEG, ilustraciones en WebP sin pérdida, iconos en SVG. En las 5 páginas más consultadas, 46 imágenes matriciales de 50 (92 %) se sirven en AVIF o WebP (medición del 13 de diciembre de 2026).»

{{% /tab %}}

{{% tab tabName="Compatibilidad de los navegadores" id="Compatibilité des navigateurs" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

Los tres formatos que cita el RGESN no tienen la misma compatibilidad. Según los datos de [Can I use](https://caniuse.com/) consultados el 13 de diciembre de 2026, en porcentaje de los navegadores utilizados en el mundo:

| Formato | Compatibilidad completa | Observación |
|---|---:|---|
| [WebP](https://caniuse.com/webp) | 97,22 % | Se puede utilizar solo en la mayoría de los casos |
| [AVIF](https://caniuse.com/avif) | 96,58 % | Prever una alternativa (WebP o JPEG) para los navegadores antiguos |
| [JPEG XL](https://caniuse.com/jpegxl) | 62,53 % (+ 15,2 % parcial) | Añadido hace poco a Chrome y Firefox; todavía no compatible con Edge ni Samsung Internet. Alternativa indispensable |

El RGESN cita JPEG XL en igualdad con WebP y AVIF, pero en diciembre de 2026, en un servicio que solo utilizara JPEG XL faltarían imágenes para una parte importante de sus usuarios. Para este caso, el medio de prueba prevé explícitamente la validación «en dos formatos».

Esta alternativa coincide con el [criterio 2.4](../../specifications/2-4_anciennes-versions-os/) (versiones antiguas de sistemas operativos y navegadores): un formato reciente sin alternativa excluye precisamente a los usuarios de los dispositivos más antiguos. Con el elemento `<picture>`, el navegador solo descarga **uno** de los formatos ofrecidos. Prever una alternativa no cuesta nada, por tanto, en transferencia a los navegadores recientes, solo un poco de almacenamiento en el servidor.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

El criterio 5.1 tiene una correspondencia directa en la [recomendación n.º 2 de la familia Contenidos](https://gr491.isit-europe.org/en/?famille=contents&num_reco=2) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Reducir la huella de los contenidos estáticos». Su criterio [«¿Se han comprimido previamente las imágenes en un formato adaptado a su visualización?»](https://gr491.isit-europe.org/en/crit.php?id=2-contents-the-transmission-of-compressed-data-is-essential-8898dc) está clasificado como **imprescindible**, con prioridad **High**. Su primera prueba coincide con la regla del doble formato del RGESN: «¿Utiliza cada imagen un formato estándar de la web y ofrece una alternativa para ciertos formatos optimizados que podrían no estar disponibles en todos los entornos?»

Sus precisiones aportan un matiz que el RGESN no aborda: «los algoritmos de compresión consumen recursos técnicos de procesamiento, de almacenamiento intermedio. Cuando las compresiones se realizan en cada petición de intercambio, el beneficio de la compresión puede desaparecer o incluso aumentar el impacto.» Convertir una imagen a AVIF o a WebP debe hacerse, por tanto, **una vez**, al publicar o en la compilación, y no cada vez que se muestra.

En la familia Frontend, el criterio [«¿Se han evaluado los distintos formatos de imagen disponibles para quedarse solo con el más eficiente?»](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-digital-services-use-images-for-illustration-or-f902bc), también con prioridad **High**, propone un indicador fácil de seguir: «¿Cuál es el volumen total de las imágenes del servicio?»

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene dos fichas etiquetadas explícitamente «RGESN 5.1», ambas con una nota de **4/5** en impacto ambiental y **4/5** en prioridad.

[**RWEB 0038: «Evitar el uso de imágenes matriciales para la interfaz»**](https://rweb.greenit.fr/es/fiches/RWEB_0038-evitar-el-uso-de-imagenes-matriciales-para-la-interfaz) parte de la primera línea de la «Puesta en práctica» del RGESN, el formato vectorial, y la lleva más lejos: antes incluso que el SVG, recomienda sustituir las imágenes de interfaz por estilos CSS o glifos, para que el internauta no tenga «ningún recurso adicional que descargar». Su ejemplo cuantifica la diferencia para una imagen de 198 × 198 píxeles:

| Formato | Peso |
|---|---:|
| Matricial sin comprimir | 118 KB |
| JPEG (compresión al 90 %) | 6,5 KB |
| PNG | 3,8 KB |
| SVG minificado | 0,7 KB |

Principio de validación: **5** imágenes matriciales como máximo por URL probada, para la interfaz.

[**RWEB 0049: «Optimizar las imágenes»**](https://rweb.greenit.fr/es/fiches/RWEB_0049-optimizar-las-imagenes) trata las imágenes matriciales. Da un orden de magnitud entre formatos: «De media, una imagen .webp es un 30 % más ligera que una imagen .jpg o .png, pero un 20 % más pesada que una imagen .avif». Muestra también cómo ofrecer dos formatos con el elemento `<picture>`, dejando que el navegador elija.

Una tercera ficha, [**RWEB 0100: «Optimizar las imágenes vectoriales»**](https://rweb.greenit.fr/es/fiches/RWEB_0100-optimizar-las-imagenes-vectoriales), no vinculada al RGESN, recuerda que el SVG no es ligero por naturaleza. Los archivos exportados desde un programa de dibujo contienen a menudo metadatos innecesarios para la visualización, que herramientas como SVGO suprimen.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 5.1 en su sección [**7.1 Imágenes**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). Recuerda lo que está en juego: según los datos del HTTP Archive que cita, las imágenes representaban en 2022 «de media el 44 % del peso de una página web».

La guía aporta dos matices útiles para la elección del formato:

- **El SVG no siempre es el más ligero**: «Si un archivo .svg es muy complejo, puede ser más pesado que un archivo .png. Conviene hacer pruebas y tomar la decisión más pertinente.»
- **¿WebP o AVIF?** La guía cuantifica el impacto de un formato con poca compatibilidad: «En abril de 2025, al menos el 1,12 % de la población francesa no tenía una versión de navegador compatible con el formato AVIF», es decir, «más de 570 000 personas», frente a «solo el 0,35 %» en el caso de WebP. De ahí su recomendación: utilizar WebP «si no tiene las competencias técnicas necesarias para prever una alternativa al AVIF».

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) extrae la misma regla: «si elige el formato AVIF o JPEG XL, el servicio digital deberá codificar sus imágenes en un segundo formato para tener en cuenta los navegadores web que todavía no son compatibles con estos formatos (fallback en JPEG / PNG o WebP)».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador

La ficha [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026), que también cita el [criterio 5.2](../5-2_compression-images/#sources-w3c-web-sustainability-guidelines), cubre el 5.1 en su criterio de éxito **{{< lang en >}}Optimized media{{< /lang >}}**: «{{< lang en >}}Use widely supported, efficient formats that enable native presentation or playback where possible.{{< /lang >}}» Su ejemplo de código es un elemento `<picture>` que ofrece el AVIF y después el WebP, con un JPEG como último recurso: el esquema de la etapa 3 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca este criterio como **«Validado»**: «La mayoría de las imágenes están en formato svg y webp. Algunas están en PNG, pero son muy ligeras, de entre 1 y 4 KB.» La justificación combina las dos palancas del criterio: el vectorial (SVG) cuando es posible y un formato matricial eficiente (WebP) en los demás casos. Los pocos PNG restantes no ponen en cuestión la validación, ya que el umbral se refiere a la **proporción** de imágenes (más del 75 %) y no a su peso.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) lo marca como **«No aplicable»**: «Las únicas imágenes utilizadas son los logotipos y banners que se cargan una sola vez (producto web de tipo SPA), cuyo peso de datos transferidos es inferior a 40 KB.» No obstante, el RGESN solo prevé la no aplicabilidad si el servicio «no utiliza imágenes matriciales». Si estos logotipos y banners son imágenes matriciales, el criterio se aplica en sentido estricto. Su escaso peso justifica que no sean una prioridad, no que se declare el criterio no aplicable.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«Validado»**: «Por defecto, las imágenes se ofrecen en los formatos WebP o SVG.» Sin embargo, su página de inicio sirve 11 imágenes en JPEG, incluso cuando el navegador anuncia que acepta AVIF y WebP (observación del 13 de diciembre de 2026): por debajo del umbral del 75 %, el criterio no se valida. Su imagen de cabecera se ofrece en varios anchos, sin nada entre 1720 y 2500 píxeles. Una pantalla de 1920 píxeles carga, por tanto, el original de 4,7 MB, frente a 628 KB de la variante de 1720 píxeles: es el ámbito del [criterio 5.2](../5-2_compression-images/).

Dos sitios que también cita el [criterio 4.15](../../ux-ui/4-15_controle-usages/) aplican la regla del doble formato (observación del 13 de diciembre de 2026). [Niji](https://www.niji.fr/en/) sirve sus fotos en un `<picture>` en AVIF, después WebP y después JPEG como último recurso. El [Low-tech Lab](https://lowtechlab.org/en/news-blog) sirve las fotos de sus artículos en WebP, con una alternativa en JPEG; sin embargo, uno de los tres artículos consultados solo tiene la versión WebP.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador

- el [criterio 4.7](../../ux-ui/4-7_choix-sobre-format/) (formato más sobrio): va antes del 5.1 y pregunta si bastaría un texto en lugar de la imagen;
- el [criterio 4.6](../../ux-ui/4-6_contenu-porteur-information/) (contenido que aporta información): para una imagen animada, pregunta primero si la animación aporta información;
- el [criterio 5.2](../5-2_compression-images/) (compresión de las imágenes): el 5.1 elige el formato y el 5.2 ajusta la calidad y el tamaño. Una foto en AVIF de 4000 píxeles de ancho sigue siendo más pesada que un JPEG redimensionado a su tamaño de visualización: el ejemplo de [Designers Éthiques](../5-2_compression-images/#sources-designers-ethiques) pasa de 1,4 MB a 72 KB;
- el [criterio 2.4](../../specifications/2-4_anciennes-versions-os/) (versiones antiguas de sistemas operativos y navegadores): la regla del doble formato se deriva de él (véase la pestaña [«Compatibilidad de los navegadores»](#complement-compatibilite-des-navigateurs)).

{{% /tab %}}
{{< /tabs >}}
