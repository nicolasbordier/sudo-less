---
weight: 700
title: "6.7 - Recursos estáticos en un mismo dominio"
description: "Criterio 6.7 del RGESN: servir todos los recursos en HTTP/2 o HTTP/3, agrupar los recursos estáticos en un solo nombre de dominio y comprobar el protocolo y los dominios de cada página."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Aloja el servicio digital todos los recursos estáticos transferidos que emite en un mismo dominio?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Frontend |
| **Criterio** | 6.7 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no utiliza el protocolo HTTP |
| **Perfiles implicados** | Administrador de sistemas, Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.7/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Permitir la disminución del tamaño de los intercambios y de las peticiones utilizando HTTP/2 o HTTP/3 en lugar de HTTP/1.1 y limitando el número de dominios diferentes para los recursos utilizados. Se trata así de optimizar la carga de los servidores.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Activar HTTP/2 o HTTP/3 y limitar el número de dominios diferentes para los recursos utilizados, en particular para aprovechar la multiplexación que ofrecen HTTP/2 o HTTP/3.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si (condiciones acumulativas):

- Todos sus recursos son compatibles con HTTP/2 o HTTP/3;
- Los recursos estáticos, excluidos los servicios de terceros, se transfieren a través de un solo nombre de dominio en un instante «t».

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Administrador de sistemas, Desarrollador

**1. Anotar el protocolo y los dominios de cada tipo de página.** En la pestaña **Red** de las herramientas de desarrollo, mostrar las columnas **Protocolo** (`h2`, `h3` o `http/1.1`) y **Dominio** (Protocol y Domain en inglés). O bien pegar este script en la consola, después de la carga:

```js
const hosts = {};
for (const r of [...performance.getEntriesByType('navigation'), ...performance.getEntriesByType('resource')]) {
  const { host } = new URL(r.name);
  if (!host) continue;
  const h = (hosts[host] ??= { peticiones: 0, protocolos: new Set() });
  h.peticiones++;
  h.protocolos.add(r.nextHopProtocol || 'desconocido');
}
console.table(Object.fromEntries(Object.entries(hosts).map(([nombre, h]) => [nombre, { peticiones: h.peticiones, protocolos: [...h.protocolos].join(', ') }])));
```

Probado el 30 de octubre de 2026 en Chromium 155. El protocolo de un dominio de terceros aparece como `desconocido`: el navegador solo lo comunica con una cabecera `Timing-Allow-Origin` ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/nextHopProtocol)). Para un dominio concreto, curl responde directamente:

```sh
curl -sI --http2 -o /dev/null -w 'HTTP/%{http_version}\n' https://example.com/
```

**2. Activar HTTP/2 en todas partes**: en el dominio principal, pero también en los de la API, de los elementos multimedia o de la CDN. Con Nginx 1.25.1 y posteriores, basta una línea `http2 on;` en el bloque `server`. Las configuraciones de Nginx y de Apache, incluido HTTP/3, se detallan en el [criterio 3.3](../../architecture/3-3_evolution-protocoles/).

**3. Agrupar los recursos estáticos en un solo dominio**, preferiblemente el de las páginas: la conexión ya abierta para el HTML sirve también para los estilos, scripts, imágenes y fuentes.

- Alojar uno mismo las bibliotecas y las fuentes en lugar de cargarlas desde una CDN pública (véase el [criterio 4.8](../../ux-ui/4-8_polices-caracteres/)).
- En un mapa, servir los iconos y las fuentes del estilo desde el dominio del servicio; las teselas de un proveedor siguen siendo un servicio de terceros.
- El medio de prueba no exige que este dominio sea el de las páginas. Un dominio estático distinto, como `static.example.com`, sigue siendo conforme si es el único, pero cuesta una conexión más.

**4. Retirar los `preconnect` y `dns-prefetch`** hacia los dominios abandonados (véase el [criterio 6.5](../6-5_chargement-ressources/)).

**5. Documentar** en la declaración de ecodiseño. Por ejemplo: «Todos los recursos servidos en HTTP/2. Estilos, scripts, imágenes y fuentes alojados en example.com. Servicios de terceros: analítica web.»

{{% /tab %}}

{{% tab tabName="Por qué un solo dominio" id="Pourquoi un seul domaine" %}}

Perfiles implicados: Administrador de sistemas, Desarrollador

**Cada dominio cuesta una conexión.** Antes del primer byte, el navegador resuelve el nombre (DNS), abre una conexión TCP y negocia el cifrado TLS. Medición del 30 de octubre de 2026 en Chromium 155, con una conexión de fibra, en los sitios de los casos prácticos: de 17 a 84 ms para la conexión y el cifrado, más hasta 38 ms de DNS, por cada nuevo dominio. En una red móvil, cada intercambio con el servidor es más largo.

**HTTP/1.1 multiplica las conexiones.** En HTTP/1.1, una conexión solo transporta una petición a la vez: el navegador abre varias por dominio, seis en la medición del Museo de Arte de Nantes. En HTTP/2, una sola conexión transporta todas las peticiones en paralelo (la multiplexación) y comprime las cabeceras.

**El «{{< lang en >}}domain sharding{{< /lang >}}» se ha vuelto perjudicial.** Repartir los recursos en varios dominios permitía eludir el límite de HTTP/1.1. Según [MDN](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Connection_management_in_HTTP_1.x), en HTTP/2, «{{< lang en >}}domain sharding is no longer useful{{< /lang >}}» e «{{< lang en >}}is even detrimental to performance{{< /lang >}}».

**HTTP/3 no es obligatorio.** El RGESN acepta HTTP/2 o HTTP/3. El navegador solo utiliza HTTP/3 una vez anunciado, casi siempre mediante la cabecera `Alt-Svc` de una primera respuesta en HTTP/2. Según el [Web Almanac 2024](https://almanac.httparchive.org/en/2024/http), entre el 21 y el 22 % de las páginas de inicio se siguen sirviendo en HTTP/1.1, y hasta el 29 % de las peticiones que no pasan por una CDN.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

En la [recomendación n.º 6 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) del [GR491](https://gr491.isit-europe.org/en/) (INR), el criterio [«¿Cuántos dominios diferentes se utilizan?»](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-caching-mechanisms-and-the-implementation-of-06b0b8), con prioridad **Low**, pregunta: «¿Utiliza más de 5 dominios diferentes? ¿Está realmente justificado?» Sus precisiones: «El uso de numerosos dominios es ineficaz tanto desde el punto de vista del rendimiento como de la tecnología digital responsable», mientras que la caché y el acceso a los recursos se facilitan «cuando el número de fuentes es reducido».

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Administrador de sistemas, Arquitecto de software

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula tres fichas al criterio 6.7:

- [**RWEB 0083: «Privilegiar HTTP/2 a HTTP/1»**](https://rweb.greenit.fr/es/fiches/RWEB_0083-privilegiar-http-2-a-http-1) (con una nota de **4/5** en impacto ambiental y **5/5** en prioridad) presenta la multiplexación, la priorización y la compresión de las cabeceras. Su principio de validación: **ninguna** petición en HTTP/1. Cita también el «push de servidor», que ya no hay que utilizar: Chrome lo [desactivó](https://developer.chrome.com/blog/removing-push) en 2022, en su versión 106, en favor de la respuesta `103 Early Hints`;
- [**RWEB 0082: «Limitar el número de dominios que sirven a los recursos»**](https://rweb.greenit.fr/es/fiches/RWEB_0082-limitar-el-numero-de-dominios-que-sirven-a-los-recursos): cada dominio necesita una conexión más. Su umbral de **cinco** dominios es el del GR491; el RGESN es más estricto con los recursos estáticos, con **un solo** dominio, excluidos los servicios de terceros. Su única excepción es un dominio separado para los recursos estáticos: su ejemplo separa el servidor de aplicaciones, `www.domain.tld`, del servidor de medios «cookie-less», `media.domain.tld`, para no enviar una cookie con cada imagen. Es una práctica pensada para HTTP/1.1: HTTP/2 comprime las cabeceras repetidas ([HPACK, RFC 7541](https://www.rfc-editor.org/rfc/rfc7541)), mientras que un dominio más sigue costando una conexión más;
- [**RWEB 0081: «Hospedar recursos (CSS/JS) en un dominio sin cookies»**](https://rweb.greenit.fr/es/fiches/RWEB_0081-hospedar-recursos-(css-js)-en-un-dominio-sin-cookies) parte del almacenamiento: para no multiplicar los dominios, «lo más sencillo es agrupar todos los recursos estáticos en un solo servicio de almacenamiento en línea», como el servicio S3 de Amazon. Su principio de validación coincide con el RGESN: **como máximo un** dominio que sirva recursos estáticos con una cookie.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Administrador de sistemas, Arquitecto de software

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren las dos condiciones del criterio:

- el criterio de éxito «{{< lang en >}}Protocol efficiency{{< /lang >}}» de la ficha [**«{{< lang en >}}Assess the impact and requirements of data processing{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing), que también cita el [criterio 3.3](../../architecture/3-3_evolution-protocoles/), pide «{{< lang en >}}adopt modern standards like HTTP/2 or HTTP/3 for better performance and lower network overhead{{< /lang >}}»;
- la ficha [**«{{< lang en >}}Use Content Delivery Networks (CDNs) when beneficial{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) afecta a la segunda, porque una CDN sirve a menudo los recursos estáticos desde un dominio aparte. El W3C solo la recomienda «{{< lang en >}}only where it provides clear benefits{{< /lang >}}» y, para un público únicamente local, aconseja «{{< lang en >}}prefer geographically close hosting instead{{< /lang >}}».

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las páginas de inicio se analizaron el 30 de octubre de 2026 en Chromium 155, en la primera carga y después de desplazarlas por completo. El protocolo del sitio se comprobó con curl.

| Sitio | Protocolo del sitio | Dominios de los recursos estáticos del sitio | Dominios de terceros | Conexiones abiertas |
|---|---|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/), inicio | HTTP/2 | 1 | 1 | 2 |
| [DiaLog](https://dialog.beta.gouv.fr/carte), mapa | HTTP/2 | 1 | 4 | 6 |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | **HTTP/1.1** | 1 | 3 | 9, de las cuales 6 hacia el sitio |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | HTTP/2 | 1 | 1 | 2 |
| [Sitio del RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | HTTP/2 | 1 | 1 | 2 |

**Todos agrupan sus recursos estáticos en su propio dominio.** Ninguno anuncia HTTP/3 para este dominio, lo que no se exige.

**El Museo de Arte de Nantes** marca el criterio como **«Validado»** en su [declaración de ecodiseño](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/): «Los recursos estáticos están efectivamente agrupados en un mismo dominio (pero no deberían utilizarse cookies para ellos).» La agrupación se confirma, pero el sitio responde en **HTTP/1.1**, tanto al navegador como a curl: no se cumple la primera condición. El navegador abre seis conexiones cifradas hacia el sitio, y cada petición lleva sus cabeceras enteras, cookies incluidas. Como el servidor es Nginx, activar HTTP/2 cabe en una línea y resolvería también la cuestión de las cookies.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca el criterio como **«Validado»**: los recursos alojados se «distribuyen mediante HTTP2 desde nuestro propio dominio». Es exacto en el caso de la página de inicio, cuya analítica web procede de un servicio de terceros, stats.beta.gouv.fr. La página del mapa carga además los iconos y las fuentes del estilo de mapa desde openmaptiles.github.io y openmaptiles.geo.data.gouv.fr, este último en HTTP/1.1. Alojados en dialog.beta.gouv.fr, pasarían por la conexión ya abierta. Las teselas del IGN, el instituto geográfico francés (data.geopf.fr), siguen siendo un servicio de terceros.

**SPOTE** envía una cookie de unos cincuenta bytes con cada uno de sus 34 recursos estáticos: menos de 2 KB en total, en HTTP/2. Un dominio sin cookies, como propone el ejemplo de RWEB 0082, no aportaría casi nada.

**El sitio del RGESN**, alojado en GitHub Pages, lo sirve todo en HTTP/2 desde su propio dominio; solo su analítica web procede de stats.data.gouv.fr. [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca el criterio como «Validado»: «Todos los recursos están alojados en face.din.developpement-durable.gouv.fr», y su servidor responde también en HTTP/2.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

- el [criterio 3.3](../../architecture/3-3_evolution-protocoles/) (evolución de los protocolos): la configuración de HTTP/2 y HTTP/3;
- el [criterio 6.1](../6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): HTTP/2 reduce el coste de cada petición, no su número;
- el [criterio 6.3](../6-3_compression-ressources/) (compresión de los recursos): HTTP/2 comprime las cabeceras y el 6.3, el contenido;
- el [criterio 4.8](../../ux-ui/4-8_polices-caracteres/) (fuentes tipográficas): unas fuentes alojadas en el dominio del servicio;
- el [criterio 2.10](../../specifications/2-10_services-tiers/) (servicios de terceros): excluidos de la segunda condición, cada uno añade, sin embargo, un dominio.

{{% /tab %}}
{{< /tabs >}}
