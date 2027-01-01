---
weight: 200
title: "6.2 - Almacenamiento en caché en el lado del usuario"
description: "Criterio 6.2 del RGESN: ajustar las cabeceras de caché según el tipo de recurso (archivos versionados, páginas, datos), comprobar el comportamiento más allá de la visita inmediata y documentar la estrategia de caché."
icon: "cached"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital mecanismos de almacenamiento en caché para todos los contenidos transferidos que controla?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Frontend |
| **Criterio** | 6.2 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no se basa en el uso de un servidor |
| **Perfiles implicados** | Administrador de sistemas, Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El objetivo es reducir el peso de los datos intercambiados. Una parte de la huella energética de los servicios digitales está vinculada al volumen de los datos intercambiados en las redes, en particular cuando los datos se transmiten por redes de radio (redes móviles, por ejemplo). La reducción del volumen de los datos intercambiados en las redes para una aplicación dada es, por tanto, un eje importante de ecodiseño. En la mayoría de los casos, esta reducción podrá hacerse sin degradar la experiencia de usuario.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

La estrategia de caché debe adaptarse al contexto de aplicación, al tipo de contenidos (imágenes, archivos CSS, JavaScript, etc.) que se transfieren con frecuencia del servidor al cliente y al escenario de uso. Implantar un mecanismo de caché en el lado del usuario, en el frontend (caché HTTP, por ejemplo). La gestión del modo sin conexión (offline) es a veces muy pertinente, a veces no.

Cuando sea probable que una misma información se solicite varias veces, dar preferencia a un almacenamiento temporal local para evitar un tráfico de red innecesario. Por ejemplo, es posible almacenar datos de uso frecuente en el navegador web, para limitar los intercambios con el servidor.

Comprobar que ninguno de los datos destinados a intercambiarse es superfluo y que las informaciones transmitidas no son redundantes.

El criterio 6.2 trata de la caché en el lado del cliente. La caché en el lado del servidor, por su parte, se trata en el criterio 7.1.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio, se implanta un mecanismo de caché en el lado del usuario, cuando la solución es pertinente. En cuanto a los medios de prueba, acceder varias veces al servicio y comprobar si los contenidos se recuperan de la caché en lugar del servidor.

Explicitar en la declaración de ecodiseño del servicio la estrategia de caché del frontend, incluida su optimización en función del tipo de contenido, del contexto de aplicación y de los escenarios de uso.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Administrador de sistemas

**1. Versionar los archivos estáticos.** Las herramientas de compilación añaden una huella al nombre de los archivos (Webpack, Vite, Hugo con `fingerprint`, Symfony AssetMapper…). El nombre cambia cuando cambia el contenido: el archivo puede guardarse entonces en caché durante un año, sin riesgo de versión caducada.

**2. Ajustar las cabeceras por tipo de recurso.** Con Nginx, si los archivos versionados están en un directorio dedicado:

```nginx
# Archivos versionados por la herramienta de compilación: un año, sin revalidación
location /build/ {
    add_header Cache-Control "public, max-age=31536000, immutable";
}

# Páginas HTML: se conservan, pero se revalidan en cada visita (304 si no han cambiado)
location / {
    add_header Cache-Control "no-cache";
}

# Área privada: nada en caché
location /cuenta/ {
    add_header Cache-Control "private, no-store";
}
```

Atención a una regla de Nginx: según su [documentación](https://nginx.org/en/docs/http/ngx_http_headers_module.html), las directivas `add_header` de un nivel superior solo se aplican «{{< lang en >}}if and only if there are no add_header directives defined on the current level{{< /lang >}}». Un `add_header` en un bloque `location` hace desaparecer, por tanto, las cabeceras de seguridad definidas en el nivel `server`, salvo que se repitan (o que se utilice `add_header_inherit`, desde Nginx 1.29.3).

**3. Guardar en caché las respuestas de API estables** (fichas RWEB 0072 y 0021). Lo más sencillo es enviar un `Cache-Control` desde la propia API: `fetch()` utiliza la caché HTTP del navegador, sin código adicional.

```http
GET /api/municipios?departamento=44

HTTP/2 200
Cache-Control: public, max-age=86400
ETag: "municipios-44-2026-10"
```

El almacenamiento local (`localStorage`, IndexedDB) solo se justifica para datos que la caché HTTP no cubre, por ejemplo para un funcionamiento sin conexión. No debe contener datos personales en un equipo compartido.

**4. Elegir el modo sin conexión caso por caso.** Un service worker que conserve las pantallas esenciales es muy útil para un agente que trabaja sobre el terreno, en una zona con mala cobertura (véase el [criterio 2.3](../../specifications/2-3_connexion-bas-debit/)). En un sitio de contenidos que se consulta puntualmente, a menudo hace descargar más de lo que ahorra.

**5. Probar más allá de la visita inmediata.** La prueba del RGESN, volver al servicio y comprobar que los contenidos proceden de la caché, la superan casi todos los sitios cuando se vuelve al cabo de un minuto: incluso un archivo sin `Cache-Control` se reutiliza, durante un tiempo que el navegador deduce de su fecha de modificación (véase la pestaña [«Lo que dicen las cabeceras HTTP»](#complement-ce-que-disent-les-en-tetes-http)). Para juzgar una estrategia:

- en las herramientas de desarrollo, pestaña **Red**, añadir la columna `Cache-Control` (clic derecho en los encabezados de las columnas, «Encabezados de respuesta») y comprobar el valor de cada tipo de recurso;
- volver al servicio al día siguiente, o después de una puesta en producción: la columna «Tamaño» señala un archivo reutilizado desde la caché con la mención «caché de disco» («{{< lang en >}}disk cache{{< /lang >}}» en inglés), y el estado 304, una revalidación;
- en la línea de comandos, `curl -sI https://example.com/build/app.css | grep -i cache-control`.

**6. Documentar** la estrategia en la declaración de ecodiseño. Por ejemplo: «Archivos estáticos versionados (CSS, JavaScript, fuentes, imágenes de interfaz): un año (`immutable`). Páginas HTML: revalidación en cada visita (`no-cache`). Área privada: ninguna caché (`no-store`). Lista de los municipios: un día. Sin modo sin conexión, ya que el servicio se consulta puntualmente.»

{{% /tab %}}

{{% tab tabName="Lo que dicen las cabeceras HTTP" id="Ce que disent les en-têtes HTTP" %}}

Perfiles implicados: Desarrollador, Administrador de sistemas

La caché del navegador obedece a las cabeceras que envía el servidor, definidas por la norma [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111) y documentadas por [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching). Bastan cuatro directivas en la mayoría de los casos:

| Cabecera | Efecto | Para qué |
|---|---|---|
| `Cache-Control: public, max-age=31536000, immutable` | Se reutiliza un año sin contactar con el servidor | Archivos versionados (`app.7a0495ae.css`) |
| `Cache-Control: max-age=3600` + `ETag` | Se reutiliza una hora y después se revalida | Archivos no versionados (`/css/style.css`) |
| `Cache-Control: no-cache` + `ETag` | Se conserva, pero se revalida en cada uso: 304 sin contenido si no ha cambiado | Páginas HTML |
| `Cache-Control: private, no-store` | Nunca se almacena | Páginas y datos personales |

**Sin cabecera, el navegador adivina.** A falta de una duración explícita, la RFC 9111 autoriza una duración «heurística», calculada según la antigüedad del archivo (`Last-Modified`): «{{< lang en >}}A typical setting of this fraction might be 10%{{< /lang >}}». El [código fuente de Chromium](https://chromium.googlesource.com/chromium/src/+/main/net/http/http_response_headers.cc) aplica exactamente esta regla. Un archivo modificado hace 30 días se conserva 3 días; un archivo sin `Last-Modified` nunca se reutiliza sin volver a pasar por el servidor. La caché funciona, por tanto, a menudo sin cabecera, pero al azar de las fechas de modificación, lo que no es una estrategia.

**La revalidación cuesta una petición, no una descarga.** Gracias al `ETag` o al `Last-Modified`, el navegador pregunta «¿ha cambiado este archivo?» y recibe una respuesta 304 de unos cientos de bytes. Es económico en volumen, pero cada revalidación sigue siendo una ida y vuelta, que cuenta en el presupuesto de peticiones del [criterio 6.1](../6-1_poids-requetes-ecran/).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

El [GR491](https://gr491.isit-europe.org/en/) (INR) trata la caché en la [recomendación n.º 3 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3), con prioridad **High**: [«¿Utiliza los mecanismos de caché para limitar los intercambios?»](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-the-reduction-of-the-volumes-of-exchanges-c558db) Su prueba cita tres puntos de control: «sin directiva no-cache, caché del navegador, caché de API». Explica también dónde situar la caché: «Cuanto más cerca está la caché del solicitante al que debe servir, menores son el volumen de datos en tránsito y la longitud del camino que recorren los datos.» La caché del navegador es la más cercana que existe; es el objeto del 6.2.

La prueba «sin directiva no-cache» requiere un matiz. `no-cache` no desactiva la caché: la respuesta se conserva, pero se revalida en cada uso, y el servidor responde «304» sin devolver el contenido si no ha cambiado. Es la directiva adecuada para una página HTML (véase la pestaña [«Lo que dicen las cabeceras HTTP»](#complement-ce-que-disent-les-en-tetes-http)). La directiva que hay que buscar es `no-store`, que prohíbe cualquier almacenamiento.

El criterio [«¿El framework o la tecnología utilizada no bloquea las cachés del navegador?»](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-use-of-certain-frameworks-in-particular-24658e), también con prioridad **High**, se refiere a las aplicaciones de página única, que «dificultan la gestión de la caché en el dispositivo del usuario».

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Administrador de sistemas

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula seis fichas al criterio 6.2. Las tres principales cubren los tres niveles de la caché en el lado del usuario.

**Los archivos.** [**RWEB 0075: «Añadir encabezados Expires o Cache-Control»**](https://rweb.greenit.fr/es/fiches/RWEB_0075-anadir-encabezados-expires-o-cache-control) pide que la vida útil de los CSS, scripts e imágenes sea «lo más larga posible, para que el navegador no vuelva a pedirlos al servidor». Su ejemplo de Nginx aplica `expires max` a una larga lista de extensiones. Según la [documentación de Nginx](https://nginx.org/en/docs/http/ngx_http_headers_module.html), `max` fija una caducidad el 31 de diciembre de 2037 y un `Cache-Control` de 10 años. No supone ningún riesgo para un archivo cuyo nombre cambia en cada modificación, pero sí para un archivo que mantiene el mismo nombre: `/css/style.css`, una vez modificado, se seguiría sirviendo en su versión antigua durante años. El principio de validación de la ficha, **ninguna** cabecera `Expires` o `Cache-Control` ausente, sigue siendo correcto.

**Las respuestas de la API.** [**RWEB 0072: «Almacenar en caché las respuestas de Ajax»**](https://rweb.greenit.fr/es/fiches/RWEB_0072-almacenar-en-cache-las-respuestas-de-ajax) se refiere a las respuestas «que no cambiarán en un futuro próximo», como una lista de ciudades, con un umbral del 10 % de respuestas no almacenadas en caché como máximo. [**RWEB 0021: «Limitar el número de llamadas a las API HTTP»**](https://rweb.greenit.fr/es/fiches/RWEB_0021-limitar-el-numero-de-llamadas-a-las-api-http), vinculada a los criterios 6.2 y [7.1](../../backend/7-1_cache-serveur/), da duraciones que hay que adaptar: una llamada al día para opiniones de clientes, una por hora para un muro de una red social mostrado en el sitio.

**Los datos.** [**RWEB 0064: «Almacenar datos estáticos localmente»**](https://rweb.greenit.fr/es/fiches/RWEB_0064-almacenar-datos-estaticos-localmente) cita los almacenamientos del navegador (IndexedDB, Web Storage, Cache Storage) para evitar las idas y vueltas con el servidor.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Administrador de sistemas

La ficha [**«{{< lang en >}}Optimize caching and support offline access{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) detalla el criterio de éxito «{{< lang en >}}Client-side caching{{< /lang >}}» con más precisión que el RGESN:

- «{{< lang en >}}use cache-friendly approaches such as versioned filenames for resources that change over time{{< /lang >}}»: nombres de archivo **versionados**, la condición de una caché larga sin riesgos;
- «{{< lang en >}}Verify caching behavior using both initial and repeat visits to ensure that resources are reused where intended without causing stale or inconsistent content or broken functionality{{< /lang >}}»: la prueba del RGESN, completada con el riesgo inverso, un contenido caducado;
- «{{< lang en >}}Ensure any content with authorization-based access restrictions does not remain accessible after logout{{< /lang >}}»: una exigencia de **seguridad** que el RGESN no formula.

Su criterio «{{< lang en >}}Offline access{{< /lang >}}» («{{< lang en >}}Keep essential content and functionality available during network interruptions{{< /lang >}}») coincide con la frase del RGESN sobre el modo sin conexión, «a veces muy pertinente, a veces no». La palabra importante es **essential**: un modo sin conexión que precarga todo el sitio en la primera visita hace descargar páginas que quizá el usuario no visite nunca.

La ficha [**«{{< lang en >}}Use Content Delivery Networks (CDNs) when beneficial{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) recuerda un límite menos conocido: la caché de los navegadores está ahora **compartimentada** por sitio («{{< lang en >}}cache partitioning{{< /lang >}}»). Una biblioteca cargada desde una CDN pública ya no se comparte entre los sitios que la utilizan; se descarga una vez por sitio.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) valida los criterios 6.2 y [7.1](../../backend/7-1_cache-serveur/) juntos, con el «almacenamiento en caché de los archivos estáticos por parte del navegador» en el lado del dispositivo.

Se analizaron cuatro sitios el 20 de octubre de 2026 en Chromium 155: una primera visita y después una segunda en una pestaña nueva. En la segunda visita, todos sirven más del 90 % de sus recursos desde la caché. La prueba del RGESN, aplicada tal cual, los valida, por tanto, a todos. Para ir más lejos, se anotaron las cabeceras de cada recurso y se aplicó la regla de Chromium, para estimar qué seguiría en caché **un día después**, sin ninguna puesta en producción entre tanto:

| Sitio | Estrategia observada | Al cabo de un día |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Archivos versionados (`/build/app.7a0495ae.css`) conservados un año; página HTML revalidada | 32 recursos de 36 en caché |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | La mayoría de los archivos sin `Cache-Control`: duración adivinada por el navegador | 47 de 52 en caché, 4 por revalidar |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | La mayoría de los archivos sin `Cache-Control`; página HTML `no-store` | 28 de 45 en caché, 16 por revalidar |
| [Sitio del RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (GitHub Pages) | Todos los archivos a 10 minutos (`max-age=600`) | 0 de 29 en caché, 28 por revalidar |

**DiaLog** aplica la estrategia de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre): su página de inicio pasa de 1042 KB en la primera visita a 7 KB en la segunda. Los sitios sin `Cache-Control` funcionan correctamente, pero al azar de la antigüedad de sus archivos. El Museo de Arte de Nantes, de hecho, clasifica el criterio como **«En curso de validación»** en su [declaración de ecodiseño](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/): «La caché en el lado del cliente no está implantada.»

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

- el [criterio 6.1](../6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): la caché es la primera palanca de este presupuesto; en la segunda visita, una caché bien ajustada reduce el peso de una pantalla de cerca de 1 MB a unos pocos kilobytes (véanse los casos prácticos);
- el [criterio 2.3](../../specifications/2-3_connexion-bas-debit/) (conexión de baja velocidad o sin conexión): para la cuestión del modo sin conexión;
- el [criterio 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (peticiones durante la introducción de datos): una lista de sugerencias guardada en caché evita volver a pedir los mismos resultados con cada pulsación;
- el [criterio 2.10](../../specifications/2-10_services-tiers/) (servicios de terceros): desde que la caché está compartimentada por sitio, un recurso de terceros ya no se comparte entre sitios, lo que aconseja alojar uno mismo sus recursos;
- el [criterio 6.3](../6-3_compression-ressources/) (compresión de los recursos): un archivo precomprimido en el despliegue se guarda en caché como los demás, siempre que se envíe la cabecera `Vary: Accept-Encoding`;
- el [criterio 7.1](../../backend/7-1_cache-serveur/) (caché de servidor): completa la caché del navegador en el lado del servidor, en la familia Backend;
- el [criterio 6.7](../6-7_domaine-unique/) (dominio único): completa este: unos recursos servidos desde el propio dominio conservan las cabeceras de caché que se han elegido.

{{% /tab %}}
{{< /tabs >}}
