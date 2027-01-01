---
weight: 500
title: "6.5 - Carga de los recursos útiles únicamente"
description: "Criterio 6.5 del RGESN: diferir la carga de las imágenes, los iframes y los vídeos fuera de pantalla sin retrasar la imagen principal, cargar el JavaScript de una funcionalidad cuando se usa, limitar los estilos a los componentes utilizados y detectar los recursos que se descargan sin mostrarse nunca."
icon: "downloading"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Evita el servicio digital activar la carga de recursos y de contenidos no utilizados para cada funcionalidad?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Frontend |
| **Criterio** | 6.5 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital no utiliza una interfaz gráfica |
| **Perfiles implicados** | Desarrollador, Diseñador UX/UI |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.5/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir o limitar los datos descargados y optimizar el consumo energético de los dispositivos.

A menudo es más sencillo para el equipo de desarrollo cargar todos los componentes, empaquetados en un archivo comprimido, sea cual sea la funcionalidad. El resultado es que el usuario carga componentes que no se utilizarán forzosamente. Utilizar solo lo que es realmente necesario para el funcionamiento del servicio permite ahorrar recursos informáticos.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Los recursos y componentes solo deben cargarse cuando se utilizan realmente.

Prever mecanismos de carga progresiva para los elementos gráficos y multimedia que necesitan una descarga. Por ejemplo: streaming para el vídeo, carga únicamente de las imágenes o los recursos que se muestran en pantalla («{{< lang en >}}lazy loading{{< /lang >}}») cuando el usuario llega a ellos al desplazar la página (Ilustración: [Documentación de MDN sobre la carga progresiva](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading)).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar el contenido de los recursos cargados y su utilización efectiva, asegurándose de que corresponden a las funcionalidades realmente utilizadas: para validar este criterio, no debe haber recursos cargados innecesariamente.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Hacer el inventario.** Para cada tipo de página (inicio, lista, ficha, mapa…), abrir la pestaña **Red**, con la caché inhabilitada, sin desplazar la página ni hacer clic: cada recurso debe corresponder a un elemento visible o a una funcionalidad de la página.

**2. Imágenes e iframes: `loading="lazy"` por debajo de la primera pantalla, nunca por encima.**

```html
<!-- Imagen principal, visible al abrir la página: carga normal, prioridad alta -->
<img src="banner.webp" width="1200" height="600" fetchpriority="high" alt="…">

<!-- Más abajo en la página: carga diferida -->
<img src="foto.webp" width="600" height="400" loading="lazy" alt="…">
<iframe src="https://example.com/formulario/" width="600" height="800" loading="lazy" title="…"></iframe>
```

**3. JavaScript: cargar el código de una funcionalidad cuando se usa**, con `import()`:

```js
// Módulo de búsqueda: se descarga solo con el primer clic
document.querySelector('#abrir-busqueda').addEventListener('click', async () => {
  const { abrirBusqueda } = await import('./busqueda.js');
  abrirBusqueda();
});

// Módulo del mapa: se descarga cuando su contenedor se acerca a la pantalla
const contenedor = document.querySelector('#mapa');
new IntersectionObserver(async (entradas, observador) => {
  if (!entradas[0].isIntersecting) return;
  observador.disconnect();
  const { init } = await import('./mapa.js');
  init(contenedor);
}, { rootMargin: '600px' }).observe(contenedor);
```

Las herramientas de compilación convierten cada `import()` en un archivo separado, salvo si la biblioteca se importa también de forma estática en otro lugar. Con Symfony, un controlador Stimulus se carga bajo demanda gracias al comentario `/* stimulusFetch: 'lazy' */`, situado antes de `export default class` ([documentación de StimulusBundle](https://symfony.com/bundles/StimulusBundle#lazy-stimulus-controllers)).

**4. CSS: cargar solo los componentes utilizados.** El [DSFR](https://github.com/GouvernementFR/dsfr#readme) se carga por componentes, y cada archivo existe en versión `.main`, sin los estilos para Internet Explorer 11: comprimido, `dsfr.main.min.css` 1.15.4 pesa 77,3 KB en lugar de 94,1 KB, y solo el núcleo, 24,9 KB. Con otro framework CSS, [PurgeCSS](https://purgecss.com/) retira los selectores no utilizados; con Hugo, la opción [`build.buildStats`](https://gohugo.io/configuration/build/#build-stats) le proporciona las clases de todas las páginas.

**5. Comprobar cada precarga.** Cada `preload`, `prefetch` o `preconnect` debe servir a todos los visitantes de la página. La consola de Chrome señala un `preload` no utilizado, y el panel **Rendimiento** (Performance), una preconexión no utilizada («Unused preconnect»).

**6. Medir el código no utilizado.** En Chrome y Edge, abrir el panel [Cobertura](https://developer.chrome.com/docs/devtools/coverage) (Coverage) con `Ctrl+Mayús+P`, «Mostrar Cobertura», hacer clic en su botón de actualización y utilizar después la página. Mide lo que no se ha usado durante la grabación, no lo que es innecesario: en los cuatro sitios analizados, entre el 61 y el 91 % del código no se usa en la página de inicio. La palanca son los grandes bloques innecesarios para **todos** los visitantes, como una biblioteca que solo se usa en otra página. [webpack-bundle-analyzer](https://github.com/webpack/webpack-bundle-analyzer) o [rollup-plugin-visualizer](https://github.com/btd/rollup-plugin-visualizer) muestran las bibliotecas que contiene un archivo.

**7. Detectar las imágenes que se descargan sin mostrarse**, con este script que se pega en la consola después de desplazar la página (también aparece el icono del sitio; es normal):

```js
const mostradas = new Set();
const anadir = (url) => { try { mostradas.add(new URL(url, document.baseURI).href.split('#')[0]); } catch {} };
for (const el of document.querySelectorAll('*')) {
  if (!el.getClientRects().length || getComputedStyle(el).visibility === 'hidden') continue;
  if (el.currentSrc) anadir(el.currentSrc);
  if (el.tagName === 'use') anadir(el.getAttribute('href') || el.getAttribute('xlink:href'));
  for (const pseudo of [null, '::before', '::after']) {
    const cs = getComputedStyle(el, pseudo);
    for (const valor of [cs.backgroundImage, cs.maskImage, cs.webkitMaskImage]) {
      for (const m of String(valor).matchAll(/url\("?([^")]+)"?\)/g)) anadir(m[1]);
    }
  }
}
const lineas = performance.getEntriesByType('resource')
  .filter((r) => /\.(avif|webp|png|jpe?g|gif|svg)(\?|#|$)/i.test(r.name) && !mostradas.has(r.name.split('#')[0]))
  .map((r) => ({archivo: r.name.split('/').pop(), KB: r.transferSize ? Math.round(r.transferSize / 100) / 10 : '?'}));
console.table(lineas);
console.log(`${lineas.length} imagen(es) descargada(s) sin elemento visible`);
```

**8. Documentar** en la declaración de ecodiseño. Por ejemplo: «Imágenes por debajo de la primera pantalla con carga diferida, nunca la imagen principal. Biblioteca cartográfica cargada solo en las páginas que muestran un mapa. Control en cada puesta en producción: ningún recurso descargado sin elemento visible ni funcionalidad correspondiente.»

{{% /tab %}}

{{% tab tabName="La carga diferida" id="Le chargement différé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**El navegador carga por adelantado.** Una imagen con `loading="lazy"` se descarga cuando se acerca a la pantalla. En una prueba del 30 de octubre de 2026, Chromium 155 carga todo lo que se encuentra a menos de esta distancia por debajo de la pantalla, como prevé su [código fuente](https://chromium.googlesource.com/chromium/src/+/main/third_party/blink/renderer/core/frame/settings.json5):

| Conexión estimada por Chromium | Imágenes | Iframes |
|---|---:|---:|
| 4G y más rápida | 1250 px | 2500 px |
| 3G | 2500 px | 3500 px |
| 2G | 6000 px | 6000 px |

Firefox 158 se limita a unos 600 píxeles. En una página de dos o tres pantallas, el atributo no cambia, por tanto, casi nada en Chromium.

**Nunca en la imagen principal.** Solo se pediría después de las hojas de estilo: en una prueba en Chromium 155, 0,65 s después de la página en lugar de 7 ms. Según el [Web Almanac 2025](https://almanac.httparchive.org/en/2025/performance#lcp-lazy-loading), entre el 16 y el 17 % de las páginas cometen este error.

**Vídeos y servicios de terceros.** `preload="none"` para un vídeo (véase el [criterio 4.1](../../ux-ui/4-1_lecture-automatique/)), una fachada para el reproductor o el mapa de un servicio de terceros (véanse los criterios [2.10](../../specifications/2-10_services-tiers/) y [4.4](../../ux-ui/4-4_activation-service-tiers/)).

**Hay que comprobarlo en la pestaña Red.** Lighthouse ya no controla la carga diferida desde su [versión 13](https://developer.chrome.com/blog/moving-lighthouse-to-insights): comparar el peso de la página al abrirla y después de desplazarla por completo.

{{% /tab %}}

{{% tab tabName="Descargado sin mostrarse" id="Téléchargé sans être affiché" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

Una variante de logotipo para el modo oscuro o el contenido de una ventana cerrada pueden descargarse sin mostrarse nunca. Prueba del 30 de octubre de 2026, con el mismo resultado en Chromium 155 y Firefox 158:

| Elemento oculto | ¿Se descarga? |
|---|---|
| `<img>` con `display: none` o `visibility: hidden` | Sí |
| `<img loading="lazy">` con `display: none` | **No** |
| Imagen de fondo CSS de un elemento con `display: none` | No |
| Imagen de fondo CSS en una media query que no se aplica | No |
| `<picture>` con varios `<source media="…">` | Solo la fuente elegida |
| SVG externo llamado con `<use href="…">`, incluso en un `<dialog>` cerrado | **Sí** |

De ahí tres reglas:

- una variante que se puede detectar con una media query (modo oscuro, ancho de pantalla): `<picture>` y `media`;
- una imagen oculta con `display: none`: `loading="lazy"`;
- una ventana que se abre pocas veces: insertar su contenido al abrirla.

Ejemplo: la ventana «Ajustes de visualización» del DSFR, cerrada, llama a sus tres pictogramas con `<use href>`. Cada visitante los descarga: 11,5 KB en el sitio del RGESN, 22,2 KB en SPOTE.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

En la familia Frontend del [GR491](https://gr491.isit-europe.org/en/) (INR):

- la [recomendación n.º 9](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) pregunta: [«¿Aporta una ganancia el lazy load (peso de la página, recurso de CPU)?»](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-when-loading-the-service-on-the-user-5657e6) Estima que actúa «sin reducir realmente el volumen de carga». Sin embargo, lo reduce para cada visitante que no desplaza toda la página: 528 KB en el Museo de Arte de Nantes;
- la [recomendación n.º 3](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) contiene dos criterios con prioridad **High**: [«¿Permiten las bibliotecas utilizadas tomar solo los componentes realmente útiles?»](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-very-often-components-from-public-libraries--4f3e4c) y [«¿Se identifican y se retiran las dependencias no utilizadas?»](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-dependency-trees-provide-the-mapping-of-components-2dac91), que hay que controlar con «{{< lang en >}}CHROME : console / coverage{{< /lang >}}».

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula seis fichas al criterio 6.5:

- [**RWEB 0051: «Usar la carga perezosa»**](https://rweb.greenit.fr/es/fiches/RWEB_0051-usar-la-carga-perezosa) (con una nota de **5/5** en impacto ambiental y **5/5** en prioridad): `loading="lazy"` en las imágenes y los iframes que quedan por debajo de la primera pantalla;
- [**RWEB 0046: «Cargar datos o código solo cuando sea indispensable»**](https://rweb.greenit.fr/en/fiches/RWEB_0046-only-load-datacode-when-necessary): sin `preload`, `prefetch` ni `preconnect` para un recurso «utilizado únicamente en ciertas condiciones»;
- [**RWEB 0015: «Utilizar sólo las partes esenciales de las bibliotecas JavaScript y frameworks CSS»**](https://rweb.greenit.fr/es/fiches/RWEB_0015-utilizar-solo-las-partes-esenciales-de-las-bibliotecas-javascript-y-frameworks-css) (con una nota de **4/5** en impacto ambiental y **5/5** en prioridad). Los «17 KB» que ahorra la versión «slim» de jQuery son sin comprimir: la diferencia es solo de 6 KB en gzip;
- [**RWEB 0035: «Limitar el número de CSS»**](https://rweb.greenit.fr/es/fiches/RWEB_0035-limitar-el-numero-de-css) (con una nota de **4/5** en impacto ambiental y **5/5** en prioridad): una hoja por media query, a la que el navegador resta prioridad. La descarga de todos modos: en Chromium 155 y Firefox 158, una hoja `media="print"` se descarga en cada carga;
- [**RWEB 0069: «Utilizar algunos forks de aplicación orientados "rendimiento"»**](https://rweb.greenit.fr/es/fiches/RWEB_0069-utilizar-algunos-forks-de-aplicacion-orientados-rendimiento) (elegir bien el tema y limitar las extensiones en un CMS) y [**RWEB 0022: «Promover un desarrollo personalizado para un CMS»**](https://rweb.greenit.fr/es/fiches/RWEB_0022-promover-un-desarrollo-personalizado-para-un-cms) (preferir un desarrollo a medida a un CMS), porque «cada extensión añade sus datos en la base, sus archivos CSS y JavaScript». En WordPress, el [RWP](https://rwp.greenit.fr/) (en francés) aconseja suprimir las extensiones no utilizadas ([RWP 3.05](https://rwp.greenit.fr/fr/fiches/RWP_3.05-limiter-le-nombre-d_extensions)) y, desde la instalación, lo que no sirve, como el script de los emojis que se añade a cada página ([RWP 1.02](https://rwp.greenit.fr/fr/fiches/RWP_1.02-nettoyer-des-l-installation), cuyo código para los degradados utiliza una función obsoleta desde WordPress 6.3).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques trata el tema en tres apartados:

- [**7.1 Imágenes**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-1-images): «Diferir la carga de las imágenes» con `loading="lazy"`, pero nunca las visibles al abrir la página, que se retrasarían;
- [**7.2 Vídeos y sonidos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio): un reproductor HTML5 que «solo carga el vídeo una vez que el usuario pulsa el botón play». Solo es cierto con `preload="none"`: si no, Chromium lee el principio y el final del archivo antes de cualquier clic;
- [**7.5 Plugins y widgets**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party): «¿Necesitan todos los usuarios cargar el mapa?» La pregunta sirve también para su código, como muestra DiaLog.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026):

- [**«{{< lang en >}}Modularize bandwidth-heavy components{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#modularize-bandwidth-heavy-components): módulos «{{< lang en >}}that load only when needed{{< /lang >}}», sin una división excesiva, que «{{< lang en >}}can increase overhead, reduce caching efficiency{{< /lang >}}»;
- [**«{{< lang en >}}Minify and remove unused code{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#minify-and-remove-unused-code): «{{< lang en >}}Identify and remove unused or dead code{{< /lang >}}»;
- [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) y [**«{{< lang en >}}Address unsustainable practices in your supply chain as if they were your own{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own): una fachada para los elementos multimedia pesados y los contenidos de terceros.

Atención al ejemplo de [**«{{< lang en >}}Defer the loading of non-critical resources{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#defer-the-loading-of-non-critical-resources): su `<link rel="prefetch">` hace descargar una página a cada visitante, la abra o no. El nivel `conservative` de las Speculation Rules, que utiliza [WordPress 6.8](https://make.wordpress.org/core/2025/03/06/speculative-loading-in-6-8/), solo precarga al inicio del clic.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Se analizaron cuatro páginas de inicio el 30 de octubre de 2026 en Chromium 155, sin caché ni consentimiento de cookies, en una pantalla de 1366 × 768 píxeles, y de nuevo después de desplazarlas por completo. El código no utilizado se mide como lo hace el panel Cobertura.

| Sitio | Peso en la carga | Añadido por el desplazamiento | JavaScript: transferido, no ejecutado | CSS: transferido, no utilizado |
|---|---:|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) | 1042 KB | 132 KB | 536 KB, 66 % | 71 KB, 79 % |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | 1475 KB | 528 KB | 228 KB, 67 % | 89 KB, 86 % |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | 1038 KB | 0 | 194 KB, 76 % | 150 KB, 91 % |
| [Sitio del RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | 595 KB | 0 | 65 KB, 61 % | 138 KB, 91 % |

Estas proporciones son habituales (véase la etapa 6 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre)); las constataciones siguientes se refieren a lo que no sirve a ningún visitante.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca el criterio como **«Validado»**. Sin embargo, su página de inicio, sin mapa, descarga MapLibre GL JS, la biblioteca cartográfica (276 KB comprimida): en el [código fuente](https://github.com/MTES-MCT/dialog), cuatro controladores Stimulus la importan sin el comentario `stimulusFetch: 'lazy'`. Si se hicieran diferidos, la página de inicio volvería a estar por debajo del presupuesto de 900 KB que se ha fijado DiaLog (véase el [criterio 6.1](../6-1_poids-requetes-ecran/)).

**El Museo de Arte de Nantes** clasifica el criterio como **«En curso de validación»** en su [declaración de ecodiseño](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/). Su carga diferida es eficaz: 528 KB de imágenes solo se descargan al desplazar la página. Pero la imagen principal (628 KB) lleva `loading="lazy"` junto a `fetchpriority="high"`: solo se pide a los 0,28 s, después de la hoja de estilo.

**SPOTE** no utiliza la carga diferida: cuatro imágenes (350 KB, la tercera parte de la página), situadas a más de 2000 píxeles de la parte superior, se descargan al abrir la página. El sitio carga también dos versiones del JavaScript del DSFR, la 1.12.1 y la 1.14.2.

**El sitio del RGESN** descarga su logotipo blanco para el modo oscuro (10,9 KB), oculto en modo claro, y los pictogramas de la ventana «Ajustes de visualización». Su hoja `utility.min.css` (41 KB), que contiene las clases de los 1038 iconos del DSFR, solo se utiliza en un 0,2 %. Las versiones `.main` del DSFR le harían ganar 38 KB comprimidos.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

- el [criterio 6.1](../6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): el 6.5 completa las palancas de este presupuesto; la caché ([6.2](../6-2_cache-navigateur/)), la compresión ([6.3](../6-3_compression-ressources/)) y el redimensionamiento ([6.4](../6-4_dimensions-images/)) aligeran un recurso y el 6.5 lo retira;
- el [criterio 4.1](../../ux-ui/4-1_lecture-automatique/) (reproducción automática): `preload="none"` para los vídeos y los sonidos;
- el [criterio 4.2](../../ux-ui/4-2_defilement-infini/) (desplazamiento infinito): la paginación en lugar del desplazamiento infinito;
- los criterios [2.10](../../specifications/2-10_services-tiers/) (servicios de terceros) y [4.4](../../ux-ui/4-4_activation-service-tiers/) (activación de los servicios de terceros): la fachada para los servicios de terceros;
- los criterios [2.9](../../specifications/2-9_composants-interface/) (componentes de interfaz listos para usar) y [3.1](../../architecture/3-1_architecture-composants/) (componentes ecodiseñados): elegir bibliotecas modulares antes del desarrollo.

{{% /tab %}}
{{< /tabs >}}
