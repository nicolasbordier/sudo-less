---
weight: 400
title: "6.4 - Dimensiones de las imágenes adaptadas a la visualización"
description: "Criterio 6.4 del RGESN: clasificar las imágenes (vectoriales, de tamaño fijo, fluidas), ajustar srcset y sizes teniendo en cuenta la densidad de la pantalla, redimensionar al subirlas las imágenes de los colaboradores y controlar el resultado en varios contextos de visualización."
icon: "photo_size_select_large"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Muestra el servicio digital mayoritariamente imágenes cuyas dimensiones originales corresponden a las dimensiones del contexto de visualización?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Frontend |
| **Criterio** | 6.4 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no incluye gráficos ni elementos multimedia |
| **Perfiles implicados** | Desarrollador, Diseñador UX/UI |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir o limitar los datos descargados ofreciendo un redimensionamiento en el servidor para las imágenes con una definición demasiado grande. Se trata también de minimizar el consumo de energía del dispositivo.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Las imágenes matriciales (o imágenes de mapa de bits) que ofrece un servicio digital se muestran en su tamaño original o se ofrecen en múltiples definiciones, para no cargar una imagen con una definición significativamente superior a la del contexto de visualización que utiliza el cliente.

Al añadir las imágenes matriciales al servicio digital, se requieren las dimensiones de visualización o se realiza un redimensionamiento en el servidor, en el momento en que un colaborador añade el archivo.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio, las imágenes del servicio digital deben entrar en una de las tres categorías siguientes:

- Imágenes vectoriales;
- Imágenes matriciales, mostradas en su tamaño original (sin redimensionamiento);
- En el caso de las imágenes fluidas (la imagen ocupa un porcentaje del ancho del elemento padre), existen varias variantes de las imágenes con definiciones diferentes, y se ofrece la mejor a la pantalla, en función del contexto de visualización.

Si el servicio digital permite que un colaborador añada imágenes, debe realizarse un redimensionamiento en el servidor para las imágenes que superen un cierto tamaño o una cierta definición de imagen.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Clasificar las imágenes según las tres categorías del medio de prueba.**

| Categoría del RGESN | Ejemplos | Qué prever |
|---|---|---|
| Imagen vectorial | Logotipo, icono, esquema | Un SVG optimizado (véase el [criterio 5.1](../../contenus/5-1_format-images/)) |
| Imagen matricial de tamaño fijo | Avatar, miniatura | Un archivo con las dimensiones de visualización, más una versión 2x |
| Imagen fluida | Foto a todo el ancho, ilustración en una columna | Varios anchos, con `srcset` y `sizes` |

**2. Imágenes de tamaño fijo: una versión 1x y una versión 2x.** No es útil una versión 3x.

```html
<img src="avatar-48.webp" srcset="avatar-48.webp 1x, avatar-96.webp 2x"
     width="48" height="48" alt="…">
```

**3. Imágenes fluidas: anchos espaciados unas 1,5 veces y un `sizes` fiel al CSS.** Producir los anchos una vez, en la compilación o al guardar la imagen (véase el ejemplo de Hugo del [criterio 5.2](../../contenus/5-2_compression-images/)):

```html
<img src="foto-600.webp"
     srcset="foto-400.webp 400w, foto-600.webp 600w, foto-900.webp 900w, foto-1350.webp 1350w"
     sizes="(min-width: 62em) 600px, (min-resolution: 3dppx) 67vw, 100vw"
     width="600" height="400" alt="…">
```

La condición `(min-resolution: 3dppx) 67vw` limita las pantallas de densidad 3 a la densidad 2, porque 3 × 2/3 = 2. Probado en Chromium 155: un smartphone de 390 píxeles y densidad 3 descarga la versión de 900 píxeles en lugar de la de 1350. `sizes="auto"` no permite esta limitación.

**4. Imágenes de fondo CSS.** `srcset` no se aplica a ellas: prever una versión por punto de ruptura, e [`image-set()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/image/image-set) para las densidades.

```css
.banner { background-image: url("mapa-800.webp"); }
@media (min-width: 40em) {
  .banner { background-image: image-set("mapa-1366.webp" 1x, "mapa-2732.webp" 2x); }
}
```

**5. Redimensionar al subirlas las imágenes de los colaboradores**, **sustituyendo el original**: si no, sigue siendo la versión más grande del `srcset`, y las pantallas más densas lo reciben.

- **WordPress** solo reduce las imágenes de más de 2560 píxeles ([filtro `big_image_size_threshold`](https://developer.wordpress.org/reference/hooks/big_image_size_threshold/)). El umbral se baja en el tema: `add_filter( 'big_image_size_threshold', fn() => 1920 );`
- **Drupal** ofrece unas «{{< lang en >}}Maximum image dimensions{{< /lang >}}» en los ajustes de cada campo de imagen, vacías por defecto.
- **Sin CMS**, ImageMagick al guardar la imagen: `magick envio.jpg -auto-orient -resize '1920x1920>' -quality 82 imagen.jpg` (el sufijo `>` solo reduce las imágenes más grandes).

**6. Controlar en tres contextos de visualización** con la emulación de las herramientas de desarrollo: ordenador de densidad 1 (1366 × 768), ordenador de densidad 2 (1440 × 900) y smartphone de densidad 3 (390 × 844). Desplazar toda la página y pegar después este script en la consola. Vuelve a cargar cada imagen para leer el ancho real del archivo y lo compara con su ancho útil:

```js
const dpr = window.devicePixelRatio;
const lineas = await Promise.all([...document.images]
  .filter((img) => img.currentSrc && !/\.svg(\?|#|$)/i.test(img.currentSrc) && img.getClientRects().length > 0)
  .map(async (img) => {
    const archivo = new Image();
    archivo.src = img.currentSrc;
    await archivo.decode().catch(() => {});
    const util = Math.round(img.getBoundingClientRect().width * dpr);
    return {image: img.currentSrc.split('/').pop(), archivo: archivo.naturalWidth, util,
            ratio: Number((archivo.naturalWidth / util).toFixed(2))};
  }));
console.table(lineas.sort((a, b) => b.ratio - a.ratio));
console.log(`${lineas.filter((l) => l.ratio <= 1.5).length} / ${lineas.length} imágenes matriciales a menos de 1,5 veces su tamaño útil (densidad ${dpr})`);
```

Las imágenes de fondo CSS, que no controlan ni este script ni el indicador «{{< lang en >}}Improve image delivery{{< /lang >}}» de [Lighthouse 13](https://developer.chrome.com/blog/moving-lighthouse-to-insights), se comprueban en la pestaña **Red**. [RespImageLint](https://ausi.github.io/respimagelint/) señala además los `sizes` que no corresponden a la maquetación.

**7. Documentar** en la declaración de ecodiseño. Por ejemplo: «Logotipos y pictogramas en SVG. Fotos en cuatro anchos con `srcset` y `sizes`, densidad limitada a 2. Imágenes de los colaboradores reducidas a 1920 píxeles al guardarse. Control en cada puesta en producción en tres contextos de visualización: ninguna imagen matricial a más de 1,5 veces su ancho útil.»

{{% /tab %}}

{{% tab tabName="Densidad de pantalla y srcset" id="Densité d'écran et srcset" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**El contexto de visualización se cuenta en píxeles físicos.** Una pantalla de densidad 2 muestra 2 × 2 píxeles físicos por píxel CSS (`window.devicePixelRatio`). El ancho útil de una imagen es, por tanto, su ancho de visualización multiplicado por la densidad:

| Dispositivo | Ancho de la pantalla | Densidad | Ancho útil de una imagen a todo el ancho |
|---|---:|---:|---:|
| Ordenador portátil habitual | 1366 px | 1 | 1366 px |
| Ordenador con pantalla de alta densidad | 1440 px | 2 | 2880 px |
| Smartphone reciente | 390 px | 3 | 1170 px |

**Sin `sizes`, el navegador supone una imagen a todo el ancho.** Elige en el `srcset` antes de la maquetación, según el atributo `sizes`, que vale `100vw` por defecto. Prueba en Chromium 155, con una imagen mostrada a 300 píxeles en un ordenador de 1366 píxeles: con `sizes="100vw"`, descarga la versión de **1600 píxeles**, más de cinco veces demasiado ancha. Con `sizes="auto"`, toma la de 400 píxeles.

**`sizes="auto"` lee el ancho real**, pero solo con `loading="lazy"`, cuando la imagen se carga después de la maquetación. Para los navegadores que no son compatibles ([MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img#sizes)), se mantiene una lista después de `auto`: `sizes="auto, (min-width: 62em) 600px, 100vw"`. WordPress lo añade por sí mismo desde su [versión 6.7](https://make.wordpress.org/core/2024/10/18/auto-sizes-for-lazy-loaded-images-in-wordpress-6-7/).

**La densidad 3, un sobrecoste que el ojo no ve.** En 2019, Twitter limitó sus imágenes a la densidad 2: según su [blog de ingeniería](https://blog.x.com/engineering/en_us/topics/infrastructure/2019/capping-image-fidelity-on-ultra-high-resolution-devices), se cargaban entonces «{{< lang en >}}roughly 33% faster while using 1/3rd less data, and with no visible quality change{{< /lang >}}». Medida el 21 de octubre de 2026 en un smartphone de 390 × 844 píxeles, la página de inicio del Museo de Arte de Nantes da:

| Densidad de la pantalla | Peso de las 11 fotos | Peso de la página |
|---|---:|---:|
| 3 | 1460 KB | 1928 KB |
| 2 | 899 KB | 1368 KB |

El RGESN no prohíbe quedarse por debajo de la definición de la pantalla: limitar a la densidad 2 es una decisión sobria, que hay que validar en pantallas reales (véase la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre)).

{{% /tab %}}

{{% tab tabName="El coste para el dispositivo" id="Le coût pour le terminal" %}}

Perfiles implicados: Desarrollador

El RGESN se refiere «también» al consumo de energía del dispositivo. Antes de mostrar una imagen, el navegador debe **decodificarla** píxel por píxel y después reducirla. Prueba del 21 de octubre de 2026 en Chromium 155 (`createImageBitmap`, mediana de 40 decodificaciones, procesador AMD Ryzen 7 7735HS):

| Imagen (WebP) | Archivo original | Decodificación | Al tamaño de visualización | Decodificación |
|---|---:|---:|---:|---:|
| Banner del sitio del RGESN | 1920 × 1080 px | 12,5 ms | 792 × 446 px | 3,5 ms |
| Fondo de mapa de DiaLog | 2377 × 1137 px | 20,2 ms | 1366 × 653 px | 9,0 ms |

Estos tiempos son cortos en un ordenador reciente, pero se repiten en cada página, porque la caché evita la descarga, no la decodificación. Se alargan en los dispositivos antiguos (véase el [criterio 2.2](../../specifications/2-2_anciens-terminaux/)).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

La [recomendación n.º 9 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) del [GR491](https://gr491.isit-europe.org/en/) (INR) pregunta: [«¿Se ponen a disposición las alternativas de formatos de imagen mediante srcset?»](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-the-selection-of-the-different-sizes-of-3611a0) Añade una reserva: «Esta técnica no siempre es la más eficaz desde el punto de vista de la tecnología digital responsable», de ahí su prueba: «¿Se han medido las ganancias con la utilización de srcset?»

La reserva está fundada: `srcset` elige la imagen más **nítida** para la pantalla, no la más ligera. En smartphone, las fotos de la página de inicio del Museo de Arte de Nantes pesan 1460 KB con densidad 3, frente a 899 KB con densidad 2 (véase la pestaña [«Densidad de pantalla y srcset»](#complement-densite-decran-et-srcset)).

El criterio [«¿Se tratan los redimensionamientos de imágenes previamente y de forma estática (en el servidor)?»](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-services-use-multiple-sizes-of-the-same-91e489), con prioridad **High**, se detalla en el [criterio 5.2](../../contenus/5-2_compression-images/).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) no tiene una ficha etiquetada «RGESN 6.4». La más próxima, que también cita el [criterio 5.2](../../contenus/5-2_compression-images/), es [**RWEB 0048: «No cambiar el tamaño de las imágenes en el navegador»**](https://rweb.greenit.fr/es/fiches/RWEB_0048-no-cambiar-el-tamano-de-las-imagenes-en-el-navegador), con una nota de **4/5** en impacto ambiental y **5/5** en prioridad: «el tamaño de visualización de una imagen en el navegador debe ser lo más próximo posible al del archivo de imagen descargado». Aporta:

- **una medición**: «Compare el número de píxeles de la imagen cargada con el número de píxeles que se muestran realmente»; el tamaño de visualización lo fija sobre todo el CSS;
- **un umbral**, que el RGESN no da: los kilobytes descargados innecesariamente deben ser **inferiores o iguales al 5 % del total**. DiaLog y el sitio del RGESN lo superan en ordenador;
- **un ejemplo que hay que corregir**: en `srcset="image_3ko.png 640w, image_41ko.png 1920w"`, el descriptor `w` debe dar el ancho real del archivo, aquí 70 y 350 píxeles. Y sin el atributo `sizes`, el navegador supone que la imagen ocupa todo el ancho de la pantalla.

Para las imágenes vectoriales, [**RWEB 0038: «Evitar el uso de imágenes matriciales para la interfaz»**](https://rweb.greenit.fr/es/fiches/RWEB_0038-evitar-el-uso-de-imagenes-matriciales-para-la-interfaz) (véase el [criterio 5.1](../../contenus/5-1_format-images/)): un logotipo en SVG nunca tiene unas dimensiones incorrectas.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita el criterio 6.4 en su sección [**7.1 Imágenes**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images). Pide al diseñador que proporcione cada imagen «en varias resoluciones al desarrollador», «como mínimo una para ordenador y otra para móvil». Dos precisiones:

- **la versión móvil depende de la densidad de la pantalla.** Un smartphone de 375 píxeles de ancho y densidad 3 muestra 1125 píxeles físicos: una versión móvil de 375 píxeles se vería borrosa;
- **el ejemplo de código es de dirección artística.** `<picture>` con condiciones `media` impone una versión según el ancho de la pantalla, sin tener en cuenta su densidad. Es la técnica para un **encuadre** diferente; para la misma imagen en varios tamaños, `srcset` y `sizes` dejan elegir al navegador.

La guía remite también a [«{{< lang fr >}}La petite clinique des images responsives{{< /lang >}}»](https://nicolas-hoizey.com/talks/2018/10/06/la-petite-clinique-des-images-responsives/) (en francés), de Nicolas Hoizey, que pasa revista a los errores habituales.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

La ficha [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) pide: «{{< lang en >}}Resize, optimize, and compress media for different screen sizes, devices, and user needs.{{< /lang >}}»

Las palabras «{{< lang en >}}user needs{{< /lang >}}» van más lejos que el RGESN: una persona que amplía la página para leerla necesita imágenes más nítidas. Limitar la resolución de las imágenes (véase la pestaña [«Densidad de pantalla y srcset»](#complement-densite-decran-et-srcset)) es, por tanto, una decisión que hay que tomar con conocimiento de causa.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Se analizaron tres páginas de inicio el 21 de octubre de 2026 en Chromium 155, desplazadas por completo, en los tres contextos de la etapa 6 de la [«Puesta en práctica»](#complement-mise-en-oeuvre), imágenes de fondo CSS incluidas. El peso evitable se estima volviendo a codificar a su tamaño útil las imágenes más de 1,5 veces demasiado anchas. SPOTE, en mantenimiento ese día, no pudo medirse.

| Sitio | Imágenes matriciales mostradas | Con `srcset` | Más de 1,5 veces demasiado anchas (densidad 1 / 2 / 3) | Peso evitable (densidad 1) |
|---|---:|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) | 12 | 0 | 6 / 1 / 0 | ~120 KB (11 %) |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | de 9 a 11 | todas | 1 / 0 / 0 | ~24 KB (1 %) |
| [Sitio del RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | 2 | 0 | 2 / 1 / 2 | ~77 KB (14 %) |

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca el criterio como **«No validado»**, a causa de su fondo de mapa, que «debería prever varias variantes para adaptarse al tamaño de la pantalla». La medición le da la razón: esta imagen de fondo tiene 2377 píxeles de ancho para 1366 mostrados, y pesa 211 KB en lugar de unos 110.

**El Museo de Arte de Nantes** marca el criterio como **«Validado»** en su [declaración de ecodiseño](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/). Es cierto que cada foto existe en un número de anchos de entre cuatro y nueve. Pero la versión más grande de cada foto es el **original que envió** el colaborador: la imagen de la cabecera de la página figura ahí en JPEG de calidad máxima, **4,7 MB** frente a 628 KB de la versión de 1720 píxeles. En un ordenador de densidad 2, el navegador la elige, y la página pasa de 2,1 a 6,2 MB. Lo que falta es el redimensionamiento al subir la imagen, que pide el medio de prueba.

**El sitio del RGESN** solo muestra dos imágenes matriciales, ambas demasiado grandes: un banner de 1920 píxeles mostrado a 792 (109 KB, unos 41 KB con el tamaño adecuado) y un logotipo de 681 píxeles mostrado a 144 (11,5 KB, unos 3 KB), que ganaría si estuviera en SVG.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

- los criterios [4.6](../../ux-ui/4-6_contenu-porteur-information/) (contenido que aporta información) y [4.7](../../ux-ui/4-7_choix-sobre-format/) (formato más sobrio): ante todo, preguntan si la imagen es útil;
- el [criterio 6.1](../6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): las imágenes son a menudo la mayor parte del peso de una página; el 6.4 es, por tanto, una palanca importante de este presupuesto, que hay que medir en varias densidades de pantalla;
- el [criterio 5.1](../../contenus/5-1_format-images/) (formato de las imágenes): una imagen vectorial entra de oficio en la primera categoría;
- el [criterio 5.2](../../contenus/5-2_compression-images/) (compresión de las imágenes): el 6.4 ajusta el número de píxeles y el 5.2, el peso de cada píxel;
- el [criterio 2.5](../../specifications/2-5_terminaux-affichage/) (dispositivos de visualización): presenta las imágenes adaptables;
- el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (pesos y formatos de archivo esperados): informar a los colaboradores de las dimensiones esperadas y reducir la imagen antes del envío;
- el [criterio 6.5](../6-5_chargement-ressources/) (carga de los recursos útiles únicamente): la carga diferida y las imágenes que se descargan sin mostrarse.

{{% /tab %}}
{{< /tabs >}}
