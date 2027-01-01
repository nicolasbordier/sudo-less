---
weight: 300
title: "2.3 - Conexión de baja velocidad o sin conexión"
description: "Criterio 2.3 del RGESN: por qué y cómo garantizar que un servicio digital se pueda utilizar con una conexión de baja velocidad (3G, 512 kbit/s) o sin conexión."
icon: "wifi_off"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Se puede utilizar el servicio digital con una conexión de baja velocidad o sin conexión?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.3 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Si el servicio digital se dirige a un público amplio, el **nivel de conectividad no se controla**. Es necesario velar por **no excluir a determinados públicos** que no tienen acceso a altas velocidades: además de permitir reducir la brecha digital, es una buena práctica para el medio ambiente.

En efecto, los usuarios no siempre son conscientes de qué ralentiza un servicio digital: ¿la conexión de red, el servicio digital o el dispositivo utilizado? Un servicio digital **más ligero** necesita muchos menos recursos de red para funcionar.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

**Probar el uso del servicio con conexiones de baja velocidad**, medir y mejorar el tiempo de respuesta. Los contenidos pueden servirse en **calidad degradada** cuando sea necesario.

Se recomienda que las **aplicaciones nativas** prevean un **modo sin conexión** para las funcionalidades que técnicamente se puedan ofrecer sin conexión.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El uso del servicio deberá probarse con conexiones de baja velocidad (**3G en movilidad** y **512 kbit/s en fijo**) o sin conexión.

El criterio se **valida** si el servicio digital se puede utilizar **sin conexión a la red** o con una **conexión de baja velocidad**. La velocidad mínima se presentará en la **declaración de ecodiseño**.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Responsable de TI

**1. Fijar los dos perfiles de prueba** del medio de prueba, 3G en movilidad y 512 kbit/s en fijo, precisando la velocidad de subida y la latencia, que el criterio no indica. Por ejemplo:

| Perfil | Bajada | Subida | Latencia |
|---|---|---|---|
| 3G, perfil «Regular 3G» de las herramientas de desarrollo de Firefox | 750 kbit/s | 250 kbit/s | 100 ms |
| Fijo de baja velocidad | 512 kbit/s | 256 kbit/s | 100 ms |

**2. Calcular el tiempo mínimo** antes de probar: el peso transferido fija un límite inferior. A 512 kbit/s, cada MB transferido requiere cerca de 16 segundos (8000 kbit ÷ 512), sin contar la latencia: un recorrido que transfiere 3 MB no baja de 47 segundos. Es el presupuesto del [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) el que hace que un servicio sea utilizable a baja velocidad.

**3. Probar los recorridos críticos con cada perfil**, en el navegador con un perfil personalizado de las herramientas de desarrollo (véase [«Herramientas de prueba»](#complement-outils-de-test)), o de forma automática. Con sitespeed.io, según su documentación, el perfil fijo se escribe así (en Linux, la limitación requiere antes `sudo modprobe ifb numifbs=1` en la máquina anfitriona):

```sh
docker run --cap-add=NET_ADMIN --rm sitespeedio/sitespeed.io \
  -c custom --downstreamKbps 512 --upstreamKbps 256 --latency 100 \
  --connectivity.engine throttle https://example.com/
```

**4. Comprobar que nada caduca antes del final.** A baja velocidad, lo que rompe el servicio son a menudo los tiempos de espera, más que la lentitud: una petición abandonada por el cliente al cabo de 10 segundos, un envío de archivo cortado por el servidor. Calcular la duración de cada envío a la velocidad de subida: 5 MB a 256 kbit/s requieren más de 2 min 30 (40 000 kbit ÷ 256 = 156 s).

**5. Prever una versión degradada** de los contenidos pesados, como permite la puesta en práctica: imágenes más pequeñas, vídeo en definición reducida ([criterio 5.3](../../contenus/5-3_definition-videos/)), carga bajo demanda. Lo más seguro es dejar que el usuario elija, por ejemplo con un enlace a una versión ligera. La API Network Information (`navigator.connection`), que estima la velocidad, solo existe en los navegadores basados en Chromium: puede sugerir esta elección, no sustituirla.

**6. Para una aplicación nativa, probar el modo sin conexión** (pestaña [«Modo sin conexión»](#complement-mode-hors-ligne)) en modo avión, en cada funcionalidad que pueda prescindir de la red.

**7. Documentar** en la declaración de ecodiseño: los perfiles probados (velocidades y latencia), la fecha, el resultado y la duración de cada recorrido crítico, y lo que funciona sin conexión.

{{% /tab %}}

{{% tab tabName="Modo sin conexión" id="Mode hors ligne" %}}

Perfiles implicados: Desarrollador

Para las **aplicaciones nativas**, el modo sin conexión que recomienda el criterio se basa en concreto en una arquitectura llamada **offline-first**, articulada en torno a tres componentes:

- **Almacenamiento local persistente**: conservar en local (base de datos [Room](https://developer.android.com/training/data-storage/room) en Android, [Core Data](https://developer.apple.com/documentation/coredata) en iOS, o una solución multiplataforma basada en SQLite como [SQLDelight](https://sqldelight.github.io/sqldelight/) o [WatermelonDB](https://watermelondb.dev/)) los datos ya consultados, para que la aplicación los muestre incluso sin red en lugar de fallar con una pantalla vacía.
- **Cola de acciones escritas sin conexión** («outbox»): cualquier acción del usuario que requiera la red (envío de un formulario, «me gusta», modificación) se guarda localmente y se repite automáticamente al recuperar la conexión, mediante una tarea diferida ([WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager) en Android, [Background Tasks](https://developer.apple.com/documentation/backgroundtasks) en iOS), en lugar de fallar en silencio o bloquear al usuario.
- **Indicación clara del estado de sincronización**: avisar al usuario de que está consultando datos en caché o de que hay acciones pendientes de envío, para evitar cualquier confusión sobre lo que el servidor ha tenido realmente en cuenta.

La **gestión de los conflictos** (un mismo dato modificado sin conexión y también, entretanto, en el servidor) debe anticiparse desde el diseño: estrategia de «la última escritura gana», fusión o resolución manual por parte del usuario según la criticidad del dato.

{{% /tab %}}

{{% tab tabName="Herramientas de prueba" id="Outils de test" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Para probar este criterio, tres enfoques complementarios:

- Las **herramientas de desarrollo de los navegadores** (gratuitas) simulan una velocidad reducida en local. En Firefox, abrir las herramientas (`F12`), ir a la pestaña **Red** y elegir un perfil en el menú de limitación de la velocidad, por ejemplo **Regular 3G** (750 kbit/s), el perfil 3G de la etapa 1 de la [«Puesta en práctica»](#complement-mise-en-oeuvre). Chrome y Edge permiten además crear un perfil personalizado, por ejemplo el perfil fijo de 512 kbit/s.
- [WebPageTest](https://www.webpagetest.org/) (oferta gratuita) ejecuta la prueba en máquinas repartidas por el mundo, cuya conexión limita según perfiles predefinidos (entre ellos 3G): la medición no depende ni del equipo ni de la red de la persona que prueba.
- Para **automatizar esta prueba en CI/CD**: [sitespeed.io](https://www.sitespeed.io/documentation/sitespeed.io/connectivity/), con el comando de la etapa 3 de la [«Puesta en práctica»](#complement-mise-en-oeuvre), o [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci), que acepta una velocidad personalizada mediante `settings.throttling` (véase la página [Implementación](../../../outils/par-phase-projet/implementation/)). Por defecto, Lighthouse carga la página sin limitación y después calcula el tiempo que habría tardado a esa velocidad; `throttlingMethod: 'devtools'` limita realmente la conexión.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Responsable de RSE/sostenibilidad digital

El criterio 2.3 coincide con la [recomendación n.º 6 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Asegurarse de que el uso del servicio permite controlar los impactos», que trata directamente de los flujos intercambiados, la palanca concreta para que un servicio sea utilizable a baja velocidad: ¿están limitados los flujos intercambiados? ¿Se hace un seguimiento del número de peticiones? ¿Se evalúan y se reducen los volúmenes intercambiados (compresión, minificación)? ¿Hay archivos duplicados? ¿A cuántos dominios diferentes se recurre?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador, Responsable de TI

El capítulo [«Probar, evaluar y mantener»](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) de la guía de Designers Éthiques cita explícitamente este criterio 2.3, con una recomendación directamente aplicable: «comprobar que el servicio funciona bien con conexiones degradadas, por ejemplo 3G». El objetivo que recuerda es el mismo que el del RGESN: evitar que los usuarios se sientan obligados a renovar su equipo o su suscripción para acceder al servicio.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren los dos aspectos del criterio:

- [**«{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support) pide probar con conexiones lentas, limitadas o inestables («{{< lang en >}}slow, restricted or unstable connections{{< /lang >}}»);
- [**«{{< lang en >}}Optimize caching and support offline access{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access) pide mantener los contenidos y las funciones esenciales disponibles durante un corte de la red («{{< lang en >}}Keep essential content and functionality available during network interruptions{{< /lang >}}»), por ejemplo con una Progressive Web App y un Service Worker. Extiende así a la web el modo sin conexión que el RGESN recomienda para las aplicaciones nativas.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) aporta cifras de su prueba: «La página de inicio sin autenticación, con un peso total de alrededor de 1,35 MB de datos transferidos (comprimidos), tarda unos 15 segundos en cargarse completamente, y en ser utilizable, con un perfil de conexión **Regular 3G** (750 kbps).» Este tiempo corresponde al límite inferior que da la etapa 2 de la [«Puesta en práctica»](#complement-mise-en-oeuvre): 1,35 MB a 750 kbit/s requieren al menos 14,4 segundos. La página con autenticación da el mismo resultado, y las páginas siguientes son más rápidas, ya que el servicio es una aplicación de página única (SPA). En cambio, la declaración no prueba el perfil fijo de 512 kbit/s que también exige el medio de prueba.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) documentan una prueba que va más allá de la mera simulación en DevTools: probado en Firefox con el perfil «Regular 2G» (250 kbit/s) tras vaciar la caché, una velocidad inferior a los dos umbrales del medio de prueba, y validado después en condiciones reales **en un tren, incluso en túneles y con cortes de red** (con un vídeo como prueba). Gracias a Next.js y a una arquitectura PWA, el texto se carga primero, las imágenes llegan después con lazy loading, y un sistema de caché permite consultar sin conexión los contenidos ya cargados, «lo que resulta práctico en el tren, por ejemplo.»

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de TI, Desarrollador

- el [criterio 2.1](../2-1_profils-materiels/) (perfiles de equipos): el perfil de conexión que hay que tener en cuenta;
- el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): el peso fija el tiempo de carga a baja velocidad;
- el [criterio 6.2](../../frontend/6-2_cache-navigateur/) (caché del navegador): un recurso en caché no vuelve a pasar por la red;
- el [criterio 6.3](../../frontend/6-3_compression-ressources/) (compresión de los recursos): menos datos que transferir;
- el [criterio 6.5](../../frontend/6-5_chargement-ressources/) (carga de los recursos útiles únicamente): transferir solo lo que se usa.

{{% /tab %}}
{{< /tabs >}}
