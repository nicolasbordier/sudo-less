---
weight: 300
title: "6.3 - Compresión de los recursos transferidos"
description: "Criterio 6.3 del RGESN: comprimir todos los archivos de texto (HTML, CSS, JavaScript, SVG, JSON), elegir entre gzip, Brotli y Zstandard según el momento de la compresión, minificar el código y comprobar el resultado para cada tipo de archivo."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Ha implantado el servicio digital técnicas de compresión para los recursos transferidos que controla?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Frontend |
| **Criterio** | 6.3 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no utiliza una conexión a internet |
| **Perfiles implicados** | Desarrollador, Administrador de sistemas, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir la cantidad de recursos transferidos en la red mediante la compresión de los datos.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Implantar la compresión y la minificación (reducción del tamaño del código) de los archivos de scripts. Atención, no obstante, a no generar un consumo de recursos si se necesita potencia de cálculo para «descomprimir» los archivos: la compresión sistemática de tipo «.tgz», por ejemplo, para archivos pequeños puede ser contraproducente. Este criterio se aplica únicamente a los archivos de texto (HTML, CSS, JavaScript, por ejemplo).

Procurar implantar una compresión de extremo a extremo (ejemplo: [Documentación de Mozilla sobre la compresión en HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression)). Habrá que recurrir a mecanismos de compresión de flujos para minimizar el volumen del tráfico intercambiado. Favorecer, cuando sea posible, el mecanismo de compresión más eficiente.

Por ejemplo, para HTTP existen varios protocolos de compresión, en particular Brotli y GZIP.

No confundir con el criterio 5.2 sobre la compresión de las imágenes (que no aborda la compresión durante la transferencia).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si las peticiones del servicio digital utilizan un mecanismo de compresión de los datos en el frontend. Para el protocolo HTTP y la compresión de HTML, se aconsejan los mecanismos de compresión Brotli o GZIP.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Administrador de sistemas

**1. Enumerar lo que debe comprimirse**: todos los archivos de texto (HTML, CSS, JavaScript, **SVG**, JSON, XML, WebAssembly), no los formatos ya comprimidos (JPEG, PNG, WebP, AVIF, MP4, WOFF2).

**2. Minificar en la compilación** con [esbuild](https://esbuild.github.io/), [Terser](https://terser.org/), [Lightning CSS](https://lightningcss.dev/) o [cssnano](https://cssnano.github.io/cssnano/); `hugo build --minify` para el HTML de un sitio Hugo; [SVGO](https://svgo.dev/) para los SVG. Comprobar después que el servicio sigue funcionando.

**3. Precomprimir los archivos estáticos en el despliegue**, con el nivel máximo, conservando el original:

```sh
# Archivos de texto de 256 bytes o más: .gz (gzip 9) y .br (Brotli 11) junto al original
find public -type f -size +255c \
  \( -name '*.html' -o -name '*.css' -o -name '*.js' -o -name '*.svg' -o -name '*.json' -o -name '*.xml' \) \
  -exec gzip -k -n -9 {} \; -exec brotli -k -q 11 {} \;
```

Algunas herramientas lo hacen ellas mismas, como [Symfony AssetMapper](https://symfony.com/doc/current/frontend/asset_mapper.html) con su opción `precompress`.

**4. Configurar el servidor** para servir los archivos precomprimidos y comprimir el resto sobre la marcha. Con Nginx:

```nginx
# Archivos precomprimidos en el despliegue (.gz, .br), servidos sin recalcular
gzip_static on;          # módulo gzip_static, ausente de la compilación por defecto, pero presente en los paquetes habituales
brotli_static on;        # módulo ngx_brotli

# Páginas y respuestas de API generadas en cada petición
gzip on;
gzip_comp_level 5;       # 1 por defecto
brotli on;               # módulo ngx_brotli
brotli_comp_level 5;     # 6 por defecto

# text/html siempre se comprime; los demás tipos deben enumerarse
gzip_types   text/css application/javascript text/javascript application/json image/svg+xml text/xml text/plain application/wasm;
brotli_types text/css application/javascript text/javascript application/json image/svg+xml text/xml text/plain application/wasm;

gzip_min_length 256;     # 20 bytes por defecto
brotli_min_length 256;
gzip_vary on;            # añade Vary: Accept-Encoding
gzip_proxied any;        # comprime también las respuestas a las peticiones que pasan por un proxy o una CDN
```

Sin `gzip_types`, solo se comprime el HTML ([documentación de Nginx](https://nginx.org/en/docs/http/ngx_http_gzip_module.html)). Con Apache, son los módulos `mod_deflate` y `mod_brotli`; con Caddy, `encode` y la opción `precompressed` de `file_server`. La cabecera `Vary: Accept-Encoding` indica a las cachés que la respuesta depende de lo que acepta el cliente (véase el [criterio 6.2](../6-2_cache-navigateur/)).

**5. Comprobar de extremo a extremo**, desde el exterior, porque una CDN o un proxy pueden cambiar el resultado. En la pestaña **Red**, añadir la columna `Content-Encoding` y comparar, para cada tipo de archivo, el tamaño transferido con el tamaño del recurso. En la línea de comandos:

```sh
for f in / /build/app.css /build/app.js /images/logo.svg; do
  for ae in br gzip; do
    printf '%-20s %-5s ' "$f" "$ae"
    curl -s -o /dev/null -D - -H "Accept-Encoding: $ae" "https://example.com$f" | grep -i '^content-encoding' || echo 'sin comprimir'
  done
done
```

Lighthouse ya no basta: desde su versión 13, solo comprueba la compresión del documento HTML principal.

**6. Vigilar la seguridad.** En HTTPS, una respuesta comprimida que contenga a la vez un secreto (un token CSRF) y un texto introducido por el usuario puede quedar expuesta al ataque BREACH. Los frameworks habituales se protegen de él, como [Django](https://docs.djangoproject.com/en/stable/ref/csrf/): no es una razón para desactivar la compresión de los archivos estáticos.

**7. Documentar** en la declaración de ecodiseño. Por ejemplo: «Archivos estáticos minificados y precomprimidos en el despliegue en Brotli 11 y gzip 9. Páginas HTML y respuestas de API comprimidas sobre la marcha (Brotli 5, gzip 5), a partir de 256 bytes. Control por tipo de archivo en cada puesta en producción.»

{{% /tab %}}

{{% tab tabName="Gzip, Brotli, Zstandard" %}}

Perfiles implicados: Desarrollador, Administrador de sistemas

El RGESN advierte de la potencia de cálculo necesaria para «descomprimir». Para juzgarlo, la hoja de estilo y el JavaScript minificados del [Sistema de diseño del Estado francés](https://www.systeme-de-design.gouv.fr/) (DSFR 1.15.4) se comprimieron con cada algoritmo:

| Algoritmo y nivel | CSS (728 KB) | JavaScript (115 KB) | Compresión del CSS | Descompresión del CSS |
|---|---:|---:|---:|---:|
| gzip 1 (por defecto en Nginx) | 125,3 KB | 36,4 KB | 3 ms | 1,2 ms |
| gzip 6 | 94,1 KB | 30,0 KB | 10 ms | 1,0 ms |
| gzip 9 | 93,6 KB | 29,9 KB | 21 ms | 1,0 ms |
| Brotli 5 | 79,2 KB | 28,5 KB | 6 ms | 0,6 ms |
| Brotli 11 | 62,2 KB | 25,9 KB | 774 ms | 0,6 ms |
| Zstandard 3 | 98,9 KB | 32,0 KB | 1 ms | 0,4 ms |

**La descompresión no cuesta casi nada**: 1,2 ms como máximo. La transferencia, en cambio, se cuenta en segundos: a 512 kbit/s (la velocidad del [criterio 2.3](../../specifications/2-3_connexion-bas-debit/)), esta hoja de estilo necesita 11,4 s sin compresión, 1,5 s en gzip 6 y 1 s en Brotli 11.

**La compresión cuesta al servidor en los niveles altos**: 774 ms en Brotli 11. De ahí dos ajustes:

- para un **archivo estático**, comprimir una vez con el nivel máximo (Brotli 11, gzip 9) y servir el archivo precomprimido;
- para una **respuesta generada en cada petición**, un nivel intermedio: Brotli 5 es más rápido y más eficaz que gzip 6. Gzip 1, el valor por defecto de Nginx, deja un archivo un tercio más pesado.

**Zstandard comprime rápido**: varias veces más rápido que gzip 6, con un archivo entre un 5 y un 7 % más pesado. Solo lo entiende el navegador del 84 % de los usuarios, frente al 97 % en el caso de Brotli ([Can I Use](https://caniuse.com/zstd), consultado el 13 de diciembre de 2026): gzip sigue siendo necesario como alternativa.

**Los archivos pequeños.** La advertencia del RGESN se verifica por debajo de unos cientos de bytes:

| Archivo | Tamaño | gzip 9 | Brotli 11 |
|---|---:|---:|---:|
| Respuesta JSON para un municipio ([API Découpage administratif](https://geo.api.gouv.fr/decoupage-administratif)) | 51 B | 68 B | 50 B |
| Icono SVG del DSFR (`arrow-right-line`) | 89 B | 97 B | 76 B |
| Icono SVG del DSFR (`account-pin-circle-line`) | 575 B | 340 B | 320 B |
| Lista de los municipios de Loira Atlántico (JSON) | 8039 B | 2095 B | 1734 B |

Por debajo de un centenar de bytes, gzip **aumenta** el peso del archivo y Brotli no gana casi nada. Por eso los servidores fijan un umbral: 20 bytes por defecto en Nginx, 512 en [Caddy](https://caddyserver.com/docs/caddyfile/directives/encode), 256 en GitHub Pages.

{{% /tab %}}

{{% tab tabName="Minificar y comprimir" id="Minifier et compresser" %}}

Perfiles implicados: Desarrollador

El RGESN pide la compresión **y** la minificación. Mediciones del 21 de octubre de 2026, con las versiones que publican los propios proyectos:

| Archivo | Tamaño bruto | gzip 6 | Brotli 11 |
|---|---:|---:|---:|
| jQuery 3.7.1, código fuente | 285,3 KB | 84,1 KB | 69,5 KB |
| jQuery 3.7.1, minificado | 87,5 KB | 30,4 KB | 27,4 KB |
| DSFR 1.15.4, CSS fuente | 868,6 KB | 102,8 KB | 68,4 KB |
| DSFR 1.15.4, CSS minificado | 728,0 KB | 94,1 KB | 62,2 KB |

**La compresión hace lo esencial**: divide cada archivo entre 3 y 13. Una vez comprimidos los archivos en gzip, la minificación aporta todavía un 64 % en jQuery, pero menos del 10 % en la hoja de estilo del DSFR. Suprime lo que la compresión no puede suprimir: los comentarios y, en JavaScript, los nombres de variables largos.

**En la práctica**, minificar el JavaScript es indispensable; minificar el CSS y el HTML es un complemento poco costoso. Una hoja de estilo comprimida sigue siendo pesada si la página solo utiliza una parte: es el tema del [criterio 6.5](../6-5_chargement-ressources/).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Administrador de sistemas

La [recomendación n.º 7 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) del [GR491](https://gr491.isit-europe.org/en/) (INR) pregunta, con prioridad **High**: [«¿Se comprimen los archivos intercambiados?»](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-volume-of-data-transferred-increases-the-daf76e) Su prueba va más lejos que el RGESN: «¿Es eficaz la compresión?» Un servicio puede comprimir sus páginas y olvidar sus SVG (véanse los casos prácticos). Aconseja también que los datos estén «disponibles en forma comprimida»: comprimir los archivos estáticos **una vez**, en el despliegue, y no en cada petición.

La [recomendación n.º 6](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) retoma la advertencia del RGESN: su criterio sobre los [volúmenes de intercambio](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-essential-exchanges-must-make-it-possible-f67021) previene de que la compresión y la descompresión «pueden anular el beneficio de la compresión de los intercambios». Las mediciones de la pestaña [«Gzip, Brotli, Zstandard»](#complement-gzip-brotli-zstandard) sitúan este riesgo: está en la compresión con niveles altos, no en la descompresión.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula dos fichas al criterio 6.3, con el mismo principio de validación estricto: **ningún** archivo sin tratar.

- [**RWEB 0076: «Comprimir archivos CSS, JavaScript, HTML y SVG»**](https://rweb.greenit.fr/es/fiches/RWEB_0076-comprimir-archivos-css-javascript-html-y-svg) añade el **SVG** a los ejemplos del RGESN: es un archivo de texto, que se comprime como una hoja de estilo. Su ejemplo de Nginx requiere dos precisiones. Los módulos Brotli no forman parte de Nginx: proceden del proyecto [ngx_brotli](https://github.com/google/ngx_brotli), que tiene un paquete en Debian. Y `brotli on` por sí solo únicamente comprime el HTML, porque `brotli_types` vale por defecto `text/html`;
- [**RWEB 0077: «Minificar archivos CSS, JavaScript, HTML y SVG»**](https://rweb.greenit.fr/es/fiches/RWEB_0077-minificar-archivos-css-javascript-html-y-svg): entre las herramientas citadas, Babel-minify, que se quedó en beta, no tiene versiones nuevas desde 2022. [HTMLMinifier](https://github.com/j9t/html-minifier), abandonado en 2019, vuelve a mantenerse desde su versión 5 (noviembre de 2026). [Terser](https://terser.org/), [cssnano](https://cssnano.github.io/cssnano/), [htmlnano](https://github.com/maltsev/htmlnano) y [SVGO](https://svgo.dev/) se siguen manteniendo.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Administrador de sistemas

La ficha [**«{{< lang en >}}Reduce data transfer with compression{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) pide comprimir las respuestas del servidor «{{< lang en >}}while balancing processing costs{{< /lang >}}». Conviene leer de cerca su ejemplo de Apache:

- enumera los tipos que hay que comprimir, entre ellos `image/svg+xml` y `application/json`, y omite los formatos ya comprimidos (JPEG, PNG, WOFF2);
- restablece la cabecera `Accept-Encoding` que alteran ciertos proxies o antivirus: un caso concreto de la compresión «de extremo a extremo» del RGESN;
- solo activa gzip. Brotli necesita el módulo [`mod_brotli`](https://httpd.apache.org/docs/2.4/mod/mod_brotli.html).

La ficha [**«{{< lang en >}}Minify and remove unused code{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#minify-and-remove-unused-code) añade una condición a la minificación: «{{< lang en >}}Ensure that minification does not introduce any errors{{< /lang >}}».

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Se analizaron cuatro páginas de inicio el 21 de octubre de 2026 en Chromium 155. Cada archivo de texto alojado en el sitio se volvió a pedir después con curl aceptando solo gzip, solo Brotli o solo Zstandard, y se comprimió después en Brotli para estimar la ganancia posible.

| Sitio | Compresión ofrecida | Archivos de texto: bruto → transferido | Archivos sin comprimir | Estimación, todo en Brotli |
|---|---|---:|---|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) | gzip | 2638 KB → 553 KB | 11 iconos SVG (3,4 KB) | 435 KB (−21 %) |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | Brotli y gzip | 1581 KB → 309 KB | 9 SVG (8,1 KB) | 278 KB (−10 %) |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | gzip | 2253 KB → 416 KB | 24 SVG (61 KB) | 287 KB (−31 %) |
| [Sitio del RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (GitHub Pages) | gzip | 1648 KB → 247 KB | 8 iconos SVG de menos de 256 bytes (1,7 KB) | 180 KB (−27 %) |

**Todos validan el criterio tal como está redactado**: sus páginas, hojas de estilo y scripts llegan comprimidos. Ninguno ofrece Zstandard. La prueba del GR491, «¿Es eficaz la compresión?», muestra tres márgenes de mejora:

- **los SVG olvidados**: DiaLog y SPOTE no comprimen ninguno. En SPOTE, hay pictogramas de 3 a 15 KB que gzip reduciría a la mitad. Es lo que ocurre cuando falta `image/svg+xml` en la lista de los tipos comprimidos;
- **Brotli, poco utilizado**: solo lo emplea el Museo de Arte de Nantes, pero no para su página HTML. Y su hoja de estilo principal solo se ofrece en Brotli: un cliente que solo acepta gzip la recibe sin comprimir (492 KB). En los demás, Brotli reduciría todavía los archivos de texto entre un 21 y un 31 %;
- **GitHub Pages no se puede configurar**: el sitio del RGESN solo tiene gzip, y los archivos de menos de 256 bytes no se comprimen, un umbral razonable.

**Lo que dicen las declaraciones.** [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca el criterio como «Validado». La evolución que prevé su declaración, «comprimir más los logotipos de las organizaciones», corresponde en realidad al [criterio 5.2](../../contenus/5-2_compression-images/). El [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) clasifica el criterio como «En curso de validación»: «Algunos archivos (en particular JS) no están comprimidos.» Sin embargo, todos sus scripts llegan comprimidos. Lo que falta es la **minificación** de su gestor de consentimiento: `tarteaucitron.services.js` (220 KB) y `tarteaucitron.js` (112 KB) se sirven en su versión fuente. SPOTE, por su parte, se limita a «compactar» su JavaScript principal (540 KB) con SPIP, que conserva los nombres de las variables.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

- el [criterio 6.1](../6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): la compresión es la palanca menos costosa de este presupuesto; divide el peso de los archivos de texto entre cinco y siete en los sitios medidos, sin tocar el código;
- el [criterio 5.2](../../contenus/5-2_compression-images/) (compresión de las imágenes), que no hay que confundir con este: una imagen JPEG o WebP no gana nada si se comprime en gzip;
- el [criterio 6.2](../6-2_cache-navigateur/) (caché del navegador): un archivo precomprimido y versionado se guarda en caché durante un año;
- el [criterio 4.8](../../ux-ui/4-8_polices-caracteres/) (fuentes tipográficas): el formato WOFF2 ya integra la compresión Brotli;
- el [criterio 3.3](../../architecture/3-3_evolution-protocoles/) (evolución de los protocolos): frente a un JSON comprimido, los formatos binarios sin esquema solo ganan ya alrededor de un 8 %;
- el [criterio 6.5](../6-5_chargement-ressources/) (carga de los recursos útiles únicamente): toma el relevo, al no enviar en absoluto el código innecesario.

{{% /tab %}}
{{< /tabs >}}
