---
weight: 100
title: "7.1 - Caché de servidor para los datos más utilizados"
description: "Criterio 7.1 del RGESN: identificar las respuestas más costosas y más solicitadas, guardarlas en caché en el servidor con una duración adaptada a cada tipo de contenido, prever su actualización y comprobar que la caché sirve realmente."
icon: "memory"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Recurre el servicio digital a un sistema de caché de servidor para los datos más utilizados?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Backend |
| **Criterio** | 7.1 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio se basa en peticiones que no se pueden almacenar en caché o si no depende de la respuesta de un servidor |
| **Perfiles implicados** | Administrador de sistemas, Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.1/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Limitar el consumo de recursos informáticos.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Identificar los datos, las entradas de API y los recursos más utilizados que hay que guardar en caché para evitar volver a generarlos. Configurar una duración de caducidad para actualizarlos, por ejemplo invalidando automáticamente la caché después de un tiempo determinado o utilizando mecanismos de purga de la caché cuando se realiza una actualización de los datos.

El criterio 7.1 se refiere a la caché en el lado del servidor, que no hay que confundir con el criterio 6.2, que trata de la caché en el lado del cliente.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio:

- Comprobar la configuración de los sistemas de caché de servidor utilizados y asegurarse de que los recursos más utilizados se guardan en caché;
- Examinar la presencia y las reglas de caducidad, que deben estar correctamente configuradas en función de las características de cada funcionalidad;
- Asegurarse de la presencia de un mecanismo de actualización de la caché.

Explicar la estrategia de gestión de la caché en el lado del servidor en la declaración de ecodiseño del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Administrador de sistemas, Desarrollador

**1. Identificar las respuestas que más cuestan.** Añadir la duración de cada petición al registro de Nginx:

```nginx
log_format tiempos '$request_time $upstream_response_time "$request"';
access_log /var/log/nginx/tiempos.log tiempos;
```

Al cabo de unos días, clasificar las direcciones por tiempo de respuesta acumulado:

```sh
awk '{split($4, u, "?"); t[u[1]] += $1; n[u[1]]++} END {for (k in t) printf "%8.1f s %6d %s\n", t[k], n[k], k}' /var/log/nginx/tiempos.log | sort -rn | head -20
```

**2. Guardar las páginas públicas en caché delante de la aplicación**, aquí con Nginx:

```nginx
# Bloque http
proxy_cache_path /var/cache/nginx/paginas levels=1:2 keys_zone=paginas:10m max_size=1g inactive=1h;

# Bloque server
location / {
    proxy_pass http://aplicacion;
    proxy_cache paginas;
    proxy_cache_valid 200 10m;
    proxy_cache_use_stale error timeout updating;
    proxy_cache_background_update on;
    proxy_cache_lock on;
    proxy_cache_bypass $cookie_PHPSESSID;
    proxy_no_cache $cookie_PHPSESSID;
    add_header X-Cache-Status $upstream_cache_status always;
}
```

Las directivas `proxy_cache_bypass` y `proxy_no_cache` descartan a los visitantes que han iniciado sesión. La cabecera `Cache-Control` de la aplicación prevalece sobre `proxy_cache_valid`, y una respuesta que establece una cookie no se conserva ([documentación](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache_valid)). La aplicación debe enviar, por tanto, `Cache-Control: public, s-maxage=…`, sin cookies, en las páginas que se pueden compartir. En un CMS, la extensión de caché hace el mismo trabajo.

La versión libre de Nginx no sabe purgar su caché: la directiva `proxy_cache_purge` está reservada a la oferta comercial ([documentación](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache_purge)). Las páginas se actualizan, por tanto, al caducar, aquí al cabo de 10 minutos. Para purgar al publicar, hace falta una caché que lo permita, como Varnish, o la extensión de caché del CMS.

**3. Guardar en caché los cálculos costosos en la aplicación**, con una caducidad y una invalidación al modificar los datos. Con Symfony:

```php
public function __construct(private TagAwareCacheInterface $cache) {}

public function numeroDeContenidos(int $categoria): int
{
    return $this->cache->get("categoria_{$categoria}_numero", function (ItemInterface $item) use ($categoria) {
        $item->expiresAfter(3600);
        $item->tag("categoria_{$categoria}");
        return $this->repository->contarPorCategoria($categoria);
    });
}

// Cada vez que se modifica un contenido de la categoría:
$this->cache->invalidateTags(["categoria_{$categoria}"]);
```

Con WordPress, la [API Transients](https://developer.wordpress.org/apis/transients/) hace lo mismo (RWP 4.01, cuyo ejemplo comprueba la condición al revés):

```php
$ultimas = get_transient( 'ultimas_entradas' );
if ( false === $ultimas ) {
    $ultimas = get_posts( array( 'numberposts' => 5 ) );
    set_transient( 'ultimas_entradas', $ultimas, HOUR_IN_SECONDS );
}

// Cada vez que se guarda una entrada:
add_action( 'save_post_post', function () {
    delete_transient( 'ultimas_entradas' );
} );
```

Para un resultado que utilizan todos, como una exportación completa, una tarea programada puede volver a generarlo cada noche.

**4. Mantener la caché en memoria** (Redis, Memcached, APCu), como propone RWEB 0073, y activar la caché de opcodes del lenguaje (OPcache para PHP).

**5. Comprobar que la caché sirve realmente.** Llamar varias veces a la misma página y comparar el tiempo hasta el primer byte:

```sh
for i in 1 2 3; do curl -s -o /dev/null -w '%{time_appconnect} %{time_starttransfer}\n' https://example.com/; done
```

El primer número mide la apertura de la conexión, que está incluida en el segundo. La cabecera `X-Cache-Status: HIT` de la etapa 2 confirma una respuesta servida desde la caché.

**6. Documentar** la estrategia en la declaración de ecodiseño. Por ejemplo: «Páginas públicas en caché de Nginx, actualizadas al cabo de 10 minutos. Teselas de mapa en caché durante 5 minutos. Exportación completa regenerada cada noche. Ninguna caché compartida para las páginas de los usuarios que han iniciado sesión.»

{{% /tab %}}

{{% tab tabName="¿Qué guardar en caché?" id="Que mettre en cache ?" %}}

Perfiles implicados: Arquitecto de software, Desarrollador

El medio de prueba pide reglas de caducidad adaptadas a cada funcionalidad. Un ejemplo, para adaptar:

| Respuesta | Caché | Duración | Actualización |
|---|---|---|---|
| Páginas públicas (noticias, fichas) | Página entera, por el proxy inverso o el CMS | de 10 min a 24 h | Purga al publicar |
| Cálculos compartidos costosos (recuentos, teselas de mapa, exportaciones) | De aplicación, en memoria o en archivo | Ritmo de actualización de los datos | Regeneración programada o invalidación al modificar |
| Respuestas de una API de terceros (geocodificación, datos de referencia) | De aplicación | Según su cabecera `Cache-Control` y sus condiciones de uso | Caducidad |
| Datos en tiempo real | Ninguna, o de aplicación | De uno a unos pocos segundos | Caducidad |
| Páginas de un usuario que ha iniciado sesión | Ninguna caché compartida | — | — |

**Las más utilizadas primero.** Una página servida mil veces al día en 1 s cuesta más que una página servida diez veces en 5 s. Las respuestas se clasifican, por tanto, por tiempo total, es decir, su coste multiplicado por su frecuencia (etapa 1 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre)).

**Un sitio estático** (Hugo, Jekyll, Eleventy) lleva esta caché al extremo: cada página se calcula una sola vez, en el despliegue. El criterio se refiere entonces al resto, como una búsqueda o una API.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Arquitecto de software, Desarrollador

En la [recomendación n.º 2 de la familia Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) del [GR491](https://gr491.isit-europe.org/en/) (INR), el criterio [«¿Disponen de sistemas de caché las interacciones entre los componentes?»](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-reduction-of-the-volumes-of-exchanges-8e0b4f), con prioridad **High**, pide un expediente técnico que identifique «las cachés y la estrategia de caché utilizada para cada tipo de flujo». Precisa el arbitraje: «Cuanto más cerca está la caché del solicitante […], menor es el volumen de datos en tránsito»; cuanto más cerca está de la fuente, «más puede compartirse».

En la [recomendación n.º 1](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1), el criterio [«¿Están disponibles en RAM los datos a los que se accede con frecuencia?»](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-consumption-of-processing-resources-is-higher-048895) (prioridad **Medium**) propone un indicador: la «tasa de acceso físico a los datos».

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Administrador de sistemas, Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula cinco fichas al criterio 7.1:

- [**RWEB 0071: «Usar todos los niveles de caché del CMS»**](https://rweb.greenit.fr/es/fiches/RWEB_0071-usar-todos-los-niveles-de-cache-del-cms) cita las extensiones de caché de WordPress (WP Super Cache, W3 Total Cache…). Aconseja también «activar el almacenamiento en caché de las consultas SQL»: MySQL [suprimió](https://dev.mysql.com/doc/refman/8.0/en/mysql-nutshell.html) esta caché en su versión 8.0. El resultado de una consulta costosa se guarda ahora en caché en la aplicación;
- [**RWEB 0073: «Poner caches completamente en RAM (Opcode y Kvs)»**](https://rweb.greenit.fr/es/fiches/RWEB_0073-poner-caches-completamente-en-ram-(opcode-y-kvs)): Memcached, Varnish o APCu evitan las lecturas en disco;
- [**RWEB 0016: «Almacenar en caché los datos calculados que se utilizan con frecuencia»**](https://rweb.greenit.fr/es/fiches/RWEB_0016-almacenar-en-cache-los-datos-calculados-que-se-utilizan-con-frecuencia), vinculada a los criterios [6.2](../../frontend/6-2_cache-navigateur/) y 7.1, toma el ejemplo del número de contenidos de una categoría, que se vuelve a calcular cada vez que se muestra aunque cambia pocas veces;
- [**RWEB 0021: «Limitar el número de llamadas a las API HTTP»**](https://rweb.greenit.fr/es/fiches/RWEB_0021-limitar-el-numero-de-llamadas-a-las-api-http), que también cita el criterio [6.2](../../frontend/6-2_cache-navigateur/), pide conservar en caché las respuestas de una API: una vez al día para opiniones de clientes, dos segundos para un dato en «tiempo real» mostrado a miles de visitantes;
- [**RWEB 0024: «Conectarse a una base de datos solo si es necesario»**](https://rweb.greenit.fr/es/fiches/RWEB_0024-conectarse-a-una-base-de-datos-solo-si-es-necesario), que también cita el criterio [3.2](../../architecture/3-2_architecture-elastique/), aconseja un pool de conexiones y evitar el acceso a la base «cada vez que la aplicación» pueda, lo que permite una caché.

[**RWEB 0074: «Usar una caché HTTP»**](https://rweb.greenit.fr/es/fiches/RWEB_0074-usar-una-cache-http) no está vinculada a ningún criterio, pero corresponde al 7.1: un proxy inverso (Varnish, Nginx) sirve las páginas ya calculadas sin recurrir a la aplicación.

La adaptación de RWEB a WordPress, el [RWP](https://rwp.greenit.fr/) (en francés), retoma los dos niveles: [**RWP 7.02: «Utilizar un sistema de caché»**](https://rwp.greenit.fr/fr/fiches/RWP_7.02-utiliser-un-systeme-de-cache) para las páginas, mediante una extensión, y [**RWP 4.01: «Guardar datos en caché»**](https://rwp.greenit.fr/fr/fiches/RWP_4.01-mettre-des-donnees-en-cache) para los cálculos (etapa 3 de la [«Puesta en práctica»](#complement-mise-en-oeuvre)). Al contrario de lo que indica RWP 7.02, `define('WP_CACHE', true)` no activa ninguna caché: la constante solo carga el archivo `advanced-cache.php` que proporciona la extensión ([documentación](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/)).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de software, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tienen un criterio de éxito «{{< lang en >}}Server-side caching{{< /lang >}}» en la ficha [**«{{< lang en >}}Optimize caching and support offline access{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access). Retoma el 7.1 («{{< lang en >}}Ensure cached content is invalidated and/or refreshed when the underlying content changes{{< /lang >}}») y añade dos reservas:

- aplicar la caché solo donde aporte «{{< lang en >}}a clear benefit{{< /lang >}}», porque una caché hay que mantenerla;
- cuando una copia depende de los derechos del usuario, reservarla a las personas autorizadas, y solo mientras lo sigan siendo.

En la ficha [**«{{< lang en >}}Reduce the number and complexity of database queries{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-number-and-complexity-of-database-queries), el criterio «{{< lang en >}}Reuse of retrieved data{{< /lang >}}» se aplica a escala de una sola petición: leer un dato una vez y reutilizarlo, en lugar de repetir la consulta.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las páginas se llamaron el 30 de octubre de 2026 con curl, varias veces seguidas. El tiempo indicado llega hasta el primer byte de la respuesta, apertura de la conexión incluida.

| Sitio | Declaración | Caché de servidor observada | Primera llamada | Llamadas siguientes |
|---|---|---|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/), inicio | Validado | Ninguna en la página | 0,11 s | de 0,07 a 0,08 s |
| [DiaLog](https://dialog.beta.gouv.fr/carte), tesela de mapa | Validado | Ninguna | 0,75 s | de 0,24 a 0,28 s |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | En curso de validación | WP Super Cache | 0,06 s | de 0,06 a 0,08 s |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Sin detallar | Caché de SPIP, 24 h | 0,93 s | de 0,14 a 0,17 s |
| [Sitio del RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | Conforme (RGESN 2022) | Sitio estático y CDN de GitHub Pages | 0,16 s | 0,04 s |

**El Museo de Arte de Nantes** clasifica el criterio como **«En curso de validación»** en su [declaración de ecodiseño](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/), con esta justificación: «Por ver con el cliente.» Sin embargo, el sitio tiene una caché de servidor, que su página de inicio señala en un comentario: «{{< lang en >}}Dynamic page generated in 1.040 seconds{{< /lang >}}», y después «{{< lang en >}}Cached page generated by WP-Super-Cache{{< /lang >}}». WordPress calcula la página en un segundo aproximadamente, y la caché la sirve en 60 a 80 ms. Faltan, por tanto, la comprobación y la estrategia escrita, no la caché.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca el criterio como **«Validado»**, con una «Caché en el lado del servidor para limitar el n.º de peticiones». Su [código fuente](https://github.com/MTES-MCT/dialog), consultado el 30 de octubre y después el 13 de diciembre de 2026, contiene cuatro:

- la caché de consultas de Doctrine, que conserva la traducción de las consultas DQL a SQL, pero no sus resultados. La caché de resultados está configurada, pero ninguna consulta la utiliza;
- la lista de los gestores de vías, que se conserva un día;
- la exportación CSV completa de la base, que se regenera cada noche a las 3 h. La exportación filtrada se calcula en cada solicitud;
- las imágenes de mapa de la exportación a Word, que dibuja un navegador sin interfaz y que se conservan después en el almacenamiento de archivos. Su clave contiene el trazado: una modificación produce una nueva imagen, sin purga.

La misma declaración indica «Sin caché de aplicación (no es el uso)». Sin embargo, la lista de los gestores y las imágenes de mapa son dos de ellas.

Las teselas del mapa se vuelven a calcular en cada llamada. Su cabecera `Cache-Control: max-age=300, public, s-maxage=300, stale-while-revalidate=300` las autoriza en una caché compartida, pero no hay ninguna delante de la aplicación: las respuestas no llevan ni cabecera `Age` ni `X-Cache`. Una caché de Nginx, como en la etapa 2, serviría la misma tesela a todos los visitantes durante cinco minutos.

**SPOTE**, construido con SPIP, anuncia su caché con la cabecera `X-Spip-Cache: 86400`, es decir, 24 horas. Según la [documentación de SPIP](https://programmer.spip.net/Configuring-the-cache), la caché se invalida «{{< lang en >}}when changes have been made to any content{{< /lang >}}». La declaración de SPOTE no detalla los criterios.

**El sitio del RGESN** se genera de antemano y lo sirve la CDN de GitHub Pages (`X-Cache: HIT`). Su [declaración de ecodiseño](https://ecoresponsable.numerique.gouv.fr/declaration-ecoconception/), publicada el 28 de febrero de 2023 sobre la versión de 2022 del marco, considera el criterio «conforme» en su [tabla de diagnóstico](https://ecoresponsable.numerique.gouv.fr/docs/2023/NumEcoDiag-site-ecoresponsable-numerique-gouv-fr-2023-02-28.ods): «Todas las páginas se generan de antemano».

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca el criterio como **«No validado»**: «Ninguna estrategia de almacenamiento en caché en el lado del servidor implementada.»

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

- el [criterio 6.2](../../frontend/6-2_cache-navigateur/) (caché del navegador): la cabecera `Cache-Control` ajusta las dos cachés a la vez, `max-age` para el navegador y `s-maxage` para las cachés compartidas;
- el [criterio 3.2](../../architecture/3-2_architecture-elastique/) (arquitectura elástica): una caché absorbe los picos de visitas sin añadir servidores;
- el [criterio 2.10](../../specifications/2-10_services-tiers/) (servicios de terceros): conservar en caché las respuestas de una API de terceros le evita llamadas repetidas;
- el [criterio 7.3](../7-3_traitement-arriere-plan/) (procesamiento en segundo plano): un cálculo demasiado largo para una caché corresponde a menudo a una tarea asíncrona.

{{% /tab %}}
{{< /tabs >}}
