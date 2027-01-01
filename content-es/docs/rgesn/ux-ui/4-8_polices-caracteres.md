---
weight: 800
title: "4.8 - Limitación de las fuentes tipográficas descargadas"
description: "Criterio 4.8 del RGESN: por qué y cómo limitar el número y el peso de las fuentes tipográficas descargadas, dando preferencia a las fuentes disponibles de forma nativa."
icon: "font_download"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Limita el servicio digital el número de fuentes tipográficas descargadas?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.8 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no incluye texto |
| **Perfiles implicados** | Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.8/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

La descarga de fuentes tipográficas puede aumentar el peso de un servicio digital y los recursos informáticos necesarios para su funcionamiento. Minimizar el número de fuentes descargadas permite acelerar la carga del servicio digital, reducir potencialmente las transferencias de datos a terceros y disminuir la huella ambiental del servicio.

El objetivo es, por tanto, limitar el número de fuentes tipográficas utilizadas para dar preferencia, cuando sea posible, a fuentes disponibles de forma nativa, de modo que no sea necesaria una descarga específica de la fuente utilizada. Se trata también de reducir el tamaño de las fuentes descargadas.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Fijarse como objetivo utilizar como máximo dos fuentes distintas y como máximo cuatro variantes en total por página o «unidad de visualización» si no se utiliza la paginación (o, si es más adecuado un umbral por tamaño de archivo, aspirar a un tamaño máximo de 400 KB para las fuentes descargadas). Comprobar la compresión de las fuentes o el uso de los glifos necesarios. En el contexto de un sitio web, prestar también atención al modo de carga: bloqueante, no bloqueante…

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Deben evaluarse el número y el peso de las fuentes tipográficas utilizadas. El criterio se valida si las fuentes descargadas para el servicio cumplen al menos una de estas condiciones:

- El número de fuentes descargadas se limita a dos (con un máximo de cuatro variantes en total) por página o «unidad de visualización» (si no se utiliza la paginación para el servicio);
- El tamaño de las fuentes descargadas no supera los 400 KB por página o «unidad de visualización».

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

**1. Anotar las fuentes descargadas** en cada modelo de página: pestaña **Red** de las herramientas de desarrollo, con la caché desactivada, filtro **Fuente**. Contar las familias, las variantes (grosor, cursiva) y el peso total, y compararlos con los umbrales de los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle): dos fuentes, cuatro variantes, o 400 KB. Por ejemplo, para un servicio ficticio:

| Página | Fuentes | Variantes | Peso | ¿Conforme? |
|---|---:|---:|---:|---|
| Inicio | 2 | 6 | 310 KB | no: 6 variantes |
| Artículo | 2 | 4 | 220 KB | sí |
| Tras la corrección | 1 | 3 | 95 KB | sí |

También cuentan una fuente de iconos y las fuentes de un reproductor integrado (vídeo, mapa).

**2. Utilizar las fuentes del sistema** cuando la identidad visual lo permita, como recomiendan [RWEB](#sources-rweb-greenit) y [Gauthier Roussilhe](#sources-gauthier-roussilhe): ninguna descarga. La palabra clave `system-ui`, disponible en todos los navegadores habituales desde 2021, designa la fuente de interfaz del sistema:

```css
body { font-family: system-ui, sans-serif; }
```

**3. Si no, reducir la fuente a lo necesario**: el formato WOFF2, una fuente variable si se utilizan varios grosores, y un subconjunto limitado a los caracteres del idioma del contenido. Con [pyftsubset](https://fonttools.readthedocs.io/en/latest/subset/) (`pip install fonttools brotli`), para el español y el francés:

```bash
pyftsubset fuente-completa.ttf \
  --unicodes="U+0020-007E,U+00A0-00FF,U+0152-0153,U+2013-2014,U+2019,U+201C-201D,U+2026,U+202F,U+20AC" \
  --flavor=woff2 --output-file="mifuente-es.woff2"
```

Estos rangos cubren el ASCII, las letras acentuadas, la «ñ», los signos «¿» y «¡» y las comillas latinas (`U+00A0-00FF`), «œ» y «Œ» para el francés, el guion medio y la raya, el apóstrofo tipográfico, las comillas inglesas, los puntos suspensivos, el espacio fino de no separación y el euro. [glyphhanger](https://github.com/zachleat/glyphhanger) puede también analizar las páginas del servicio para encontrar los caracteres que se muestran realmente.

**4. Declarar la fuente** con un `unicode-range` idéntico al subconjunto y una carga no bloqueante, como pide la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN:

```css
@font-face {
  font-family: "MiFuente";
  src: url("mifuente-es.woff2") format("woff2");
  font-display: swap;
  unicode-range: U+0020-007E, U+00A0-00FF, U+0152-0153, U+2013-2014,
                 U+2019, U+201C-201D, U+2026, U+202F, U+20AC;
}
```

`font-display: swap` muestra el texto con la fuente alternativa durante la descarga. El `unicode-range` debe retomar los rangos del subconjunto: un carácter fuera de estos rangos, ausente del archivo, se muestra con la fuente alternativa.

**5. Documentar en la declaración** las fuentes, las variantes y los pesos anotados. Por ejemplo: «Una fuente (MiFuente) en 3 variantes, 95 KB en la página más pesada. El resto de la interfaz utiliza la fuente del sistema.»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

El criterio 4.8 coincide con la misma [recomendación n.º 8 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=8) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Ingeniería multimedia», que también cita el [criterio 4.6](../4-6_contenu-porteur-information/), por uno de sus criterios: «¿Están limitados el número de fuentes tipográficas (fonts) y las variantes de fuentes utilizadas (grosor, caracteres utilizados en el proyecto)?»

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene una correspondencia directa: la ficha [**RWEB 0032: «Favorecer las fuentes (tipo de letra) estándar»**](https://rweb.greenit.fr/es/fiches/RWEB_0032-favorecer-las-fuentes-(tipo-de-letra)-estandar) recomienda preferir las fuentes ya presentes en el dispositivo del usuario (enumeradas en [systemfontstack.com](https://www.systemfontstack.com/)) para evitar cualquier descarga. Si sigue siendo necesaria una fuente personalizada, la ficha recomienda alojarla en el propio servidor, dar preferencia a las fuentes variables, y propone un ejemplo concreto de carga condicional con una media query CSS:

```css
@media (prefers-reduced-data: no-preference) {
  @font-face {
    font-family: "Montserrat";
    src: url("montserrat.woff2") format("woff2");
  }
}
```

**Corrección**: ningún navegador admite `prefers-reduced-data` (véase el [criterio 4.15](../4-15_controle-usages/#sources-w3c-web-sustainability-guidelines)). Una media query desconocida se evalúa como falsa: con este código, la fuente no se descarga nunca, sea cual sea la preferencia del usuario. Principio de validación que adopta RWEB: el número de fuentes descargadas debe ser inferior o igual a dos, exactamente el umbral del criterio del RGESN.

En WordPress, la adaptación [RWP](https://rwp.greenit.fr/) (en francés) trata el caso de las Google Fonts que se cargan desde los servidores de Google. La ficha [**RWP 3.14: «Preferir las fuentes alojadas en el propio servidor a las fuentes de un CDN»**](https://rwp.greenit.fr/fr/fiches/RWP_3.14-preferer-l-utilisation-de-polices-auto-hebergees-aux-polices-cdn) aconseja alojarlas en el sitio, con la extensión OMGF, y conservar solo las variantes utilizadas: como la caché del navegador está separada por sitio, el CDN ya no aporta nada. Desde WordPress 6.5, la biblioteca de fuentes del editor lo hace sin extensión: una Google Font instalada se descarga en el servidor ([anuncio](https://make.wordpress.org/core/2024/03/14/new-feature-font-library/)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 4.8 en su sección [**7.4 Fuentes**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-4-fonts), con dos de los umbrales del RGESN: «Limitar el número de fuentes descargadas a 2 y a 400 KB como máximo permite validar el criterio 4.8 del marco general de ecodiseño de servicios digitales.» No retoma el máximo de cuatro variantes.

La guía recomienda limitarse a 1 o 2 fuentes (por ejemplo, una para los títulos y otra para el cuerpo del texto) y cita una cifra que sitúa la cuestión: **en 2022, el peso medio de una fuente web era de 138 KB**, más del doble que en 2010. Recomienda el formato **WOFF2** (el más comprimido disponible) y las fuentes sin serifa por accesibilidad, y recuerda que las fuentes del sistema más habituales (Arial, Georgia, Times New Roman) vienen preinstaladas desde Windows 7 (2009) y Mac OS X 10.7 (2011).

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Perfiles implicados: Desarrollador

La [guía de ecodiseño redactada por Gauthier Roussilhe y su equipo para la ADEME](https://gauthierroussilhe.com/book/ademe/FONT.html) (acompañamiento de la startup de Estado «Territoires en Transitions», 2020-2022) recomienda, en su ficha dedicada a las fuentes, un trío suficiente en la mayoría de los casos: «un trío normal + cursiva + negrita, combinado con una gama reducida de cuerpos tipográficos y de colores, es más que suficiente».

La guía destaca la estrategia del **System Font Stack** (utilizar en prioridad las fuentes ya instaladas por el sistema operativo) como valor por defecto de `font-family`, recomienda el formato **WOFF2** y recuerda el principio del subconjunto de glifos: «Cuanto menor sea el número de glifos, más ligero será el archivo de la fuente». Cita un caso práctico de Shopify: en 2017, la mera implantación de la precarga (`preload`) de las fuentes mejoró un **50 %** la velocidad de carga de las páginas.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tienen una ficha específica, [**«{{< lang en >}}Use optimized web typography{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-optimized-web-typography), que también cita el [criterio 2.9](../../specifications/2-9_composants-interface/): «{{< lang en >}}Limit the number and complexity of downloaded fonts. When using variable fonts, restrict supported axes and ranges to only those required by the project to reduce file size.{{< /lang >}}»

Detalla también el subconjunto de caracteres, que el RGESN solo menciona («el uso de los glifos necesarios»): «{{< lang en >}}Remove unused font styles, weights, and character sets. Subset fonts based on explicitly supported languages, scripts, and Unicode ranges required by the project.{{< /lang >}}»

Cuando no se conocen los caracteres de antemano (contenido introducido por los usuarios, chino, japonés o coreano y sus miles de glifos), el W3C menciona la **Incremental Font Transfer** ([IFT](https://www.w3.org/TR/IFT/)). El navegador descarga una fuente inicial y después parches que añaden los glifos necesarios para el texto mostrado. La especificación es un borrador de recomendación candidata (versión del 13 de octubre de 2026), sin informe de implementación en esa fecha: es una tecnología que hay que seguir, todavía no para desplegarla.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«Validado»**: «El análisis muestra que solo se descargan dos fuentes y que se trata únicamente de iconos: Fontawesome, Prime Icons (Angular).» Una fuente de iconos entregada como webfont descarga todo el juego de iconos para mostrar solo unos pocos; unos iconos en SVG, importados uno a uno, solo cargan los que se usan.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) lo marca como **«Validado»** con las tres mediciones del medio de prueba: «1 fuente (Marianne)», «3» variantes y un peso máximo de «125 KB».

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«No validado»**. Sin contar YouTube, el sitio carga 2 fuentes, una con 1 variante y otra con 4, de menos de 100 KB; la declaración atribuye el incumplimiento a las fuentes de los vídeos de YouTube integrados. Sin embargo, las 5 variantes ya superan el máximo de 4; solo se respeta el umbral alternativo de 400 KB.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo validan: «Utilizamos únicamente fuentes estándar, no tenemos ninguna personalizada» (evaluación del 28 de mayo de 2024). Sin embargo, el 13 de diciembre de 2026 su página de inicio precarga 8 archivos WOFF2: Luciole y Segoe, en 4 variantes cada una, para un total de 140 KB. El peso se mantiene por debajo de los 400 KB, pero 8 variantes superan el máximo de 4, y la justificación ya no corresponde al sitio.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

- el [criterio 2.9](../../specifications/2-9_composants-interface/) (componentes de interfaz): las fuentes que aporta un sistema de diseño;
- el [criterio 6.7](../../frontend/6-7_domaine-unique/) (dominio único): unas fuentes alojadas en el dominio del servicio;
- el [criterio 6.3](../../frontend/6-3_compression-ressources/) (compresión de los recursos): el formato WOFF2 ya está comprimido;
- el [criterio 6.5](../../frontend/6-5_chargement-ressources/) (carga de los recursos útiles únicamente): cargar solo las variantes y los caracteres utilizados.

{{% /tab %}}
{{< /tabs >}}
