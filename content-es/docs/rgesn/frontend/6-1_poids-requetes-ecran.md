---
weight: 100
title: "6.1 - Peso máximo y límite de peticiones por pantalla"
description: "Criterio 6.1 del RGESN: calcular un presupuesto de peso y de peticiones a partir de la conexión prevista, medirlo sin olvidar los workers ni los iframes, automatizarlo en la integración continua y publicarlo en la declaración de ecodiseño."
icon: "speed"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Se impone el servicio digital un peso máximo y un límite de peticiones por pantalla?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Frontend |
| **Criterio** | 6.1 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no se basa en el uso de una pantalla |
| **Perfiles implicados** | Desarrollador, Diseñador UX/UI, Responsable de producto |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.1/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir o limitar los datos descargados.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Por pantalla se entiende aquí «pantalla virtual» y no física. Si el servicio digital es un sitio web, la pantalla designa la página; en una API, la pantalla designa la respuesta del servidor.

Definir y seguir indicadores de:

- Peso máximo por pantalla, teniendo en cuenta todos los recursos descargados (componentes de interfaz, datos, contenidos, scripts, hojas de estilo...). Por ejemplo, para una página web (con todos los recursos cargados) que pesa 2 MB, el objetivo sería bajar a 1 MB. Según el contexto, este objetivo puede ser mucho más bajo.
- Peticiones cliente/servidor máximas por pantalla, teniendo en cuenta todos los recursos descargados (componentes de interfaz, datos, contenidos, scripts, hojas de estilo...). Por ejemplo, para un sitio web, sería interesante tener menos de 30 peticiones por página en lugar de 100.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Mostrar en la declaración de ecodiseño:

- El peso máximo por pantalla definido y proporcionado, y respetar este límite;
- El número máximo de peticiones por pantalla definido, precisando si la limitación del número de peticiones se refiere solo a la carga de la página web o también a su funcionamiento (por ejemplo, para una página web con un formulario de entrada: ¿incluye el número de peticiones las de control de los campos?).

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador

**1. Medir una pantalla a mano.** En las herramientas de desarrollo del navegador, pestaña **Red**:

- marcar **Inhabilitar caché**, para medir una primera carga;
- recargar la página y leer la parte inferior del panel: número de peticiones, bytes **transferidos** (el peso en la red, el del criterio) y tamaño de los recursos una vez descomprimidos;
- desplazar la página y utilizar sus funciones: los recursos que se cargan bajo demanda (imágenes diferidas, mapa, búsqueda) se suman al contador.

**2. No olvidar nada.** El RGESN pide contar «todos los recursos descargados». Tres trampas, encontradas al medir los sitios de los casos prácticos:

- **los workers**: un mapa MapLibre carga sus teselas desde un Web Worker. Una herramienta que solo observa la propia página los ignora. En el mapa de DiaLog, la medición pasa así de 36 a 57 peticiones una vez tenidos en cuenta los workers;
- **los iframes de otro dominio** (vídeo, mapa, formulario integrados): son páginas de pleno derecho, con sus propias peticiones, que cuentan en la pantalla (véase el [criterio 2.10](../../specifications/2-10_services-tiers/) sobre los servicios de terceros);
- **las protecciones contra robots**: una herramienta automatizada puede recibir una página de verificación en lugar del sitio. En las mediciones de los casos prácticos, uno de los sitios devolvió una página de verificación de más de 1 MB: el resultado no decía nada del propio sitio.

**3. Automatizar el control** en la integración continua. El archivo `budget.json` de Lighthouse se suprimió en su versión 12; siguen disponibles las aserciones de [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md) sobre la auditoría `resource-summary`:

```json
{
  "ci": {
    "collect": {
      "url": ["http://localhost:8080/", "http://localhost:8080/mapa"]
    },
    "assert": {
      "assertions": {
        "resource-summary:total:size": ["error", {"maxNumericValue": 900000}],
        "resource-summary:total:count": ["error", {"maxNumericValue": 40}]
      }
    }
  }
}
```

El peso se expresa aquí en **bytes**. El control falla en cuanto una pantalla supera el presupuesto, antes de la puesta en producción. Hay que enumerar las pantallas más pesadas, no solo la página de inicio, y comprobar una vez a mano, en la pestaña Red, que la herramienta cuenta correctamente los workers y los iframes de estas pantallas. Las demás herramientas de medición se resumen en la página [Herramientas para el desarrollo frontend](../../../outils/par-metier/dev-front/).

**4. En una API**, la «pantalla» es la respuesta del servidor. El presupuesto se refiere entonces al tamaño de las respuestas: paginación con un tamaño de página por defecto razonable, selección de los campos útiles, compresión ([criterio 6.3](../6-3_compression-ressources/)).

**5. Precisar el alcance**, como exige el medio de prueba: ¿el presupuesto se refiere solo a la carga o también a la utilización de la pantalla? En un formulario, los controles de los campos envían peticiones (véase el [criterio 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/)); en un mapa, cada desplazamiento carga nuevas teselas.

**6. Documentar** en la declaración de ecodiseño. Por ejemplo: «Presupuesto por pantalla, medido en la primera carga, con la caché inhabilitada, sin interacción: 900 KB transferidos y 40 peticiones como máximo, workers e iframes incluidos. No se cuentan las peticiones de control de los campos de formulario. Control automático en cada fusión con Lighthouse CI en las 5 pantallas más pesadas.»

{{% /tab %}}

{{% tab tabName="Calcular el presupuesto" id="Calculer son budget" %}}

Perfiles implicados: Responsable de producto, Diseñador UX/UI

El RGESN pide un peso máximo «proporcionado». Designers Éthiques propone partir del tiempo de visualización previsto (véase la pestaña [«Designers Éthiques»](#sources-designers-ethiques)); el cálculo es sencillo: el peso que transfiere una conexión en un tiempo dado equivale a **velocidad × duración ÷ 8**. Sin contar la latencia, que añade un retraso a cada ida y vuelta:

| Velocidad de la conexión | En 3 s | En 5 s | En 10 s |
|---|---:|---:|---:|
| 512 kbit/s (conexión fija de baja velocidad del [criterio 2.3](../../specifications/2-3_connexion-bas-debit/)) | 192 KB | 320 KB | 640 KB |
| 750 kbit/s («Regular 3G») | 281 KB | 469 KB | 938 KB |
| 1,5 Mbit/s | 563 KB | 938 KB | 1875 KB |

El cálculo inverso es igual de elocuente: a 512 kbit/s, una página de 1 MB necesita cerca de **16 segundos**.

Para situar estos valores, el [HTTP Archive](https://httparchive.org/reports/page-weight) mide cada mes millones de páginas. En noviembre de 2026, la página mediana pesa unos **2,6 MB para 69 peticiones** en móvil (3 MB y 74 peticiones en ordenador). Una cuarta parte de las páginas móviles pesa menos de unos 1,2 MB, y una décima parte, menos de 510 KB. Los ejemplos del RGESN (1 MB, 30 peticiones) sitúan, por tanto, una página entre las más ligeras de la web, aproximadamente en el quinto más ligero.

El cálculo permite comprobar también que un presupuesto publicado cumple lo que promete. La declaración de [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) apunta a un servicio «utilizable cómodamente con el nivel "Regular 3G", es decir, 750 kbps», y fija para ello 2 MB por página. A 750 kbit/s, 2 MB necesitan más de **21 segundos**. Se respeta el presupuesto (véanse los casos prácticos), pero no garantiza la comodidad anunciada: habría que apuntar a unos 470 KB para una visualización en 5 segundos.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Responsable de producto

El [GR491](https://gr491.isit-europe.org/en/) (INR) plantea la cuestión del peso en la [recomendación n.º 10 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=10), con prioridad **High**: [«¿Está limitado el volumen de los datos presentes en el equipo de los usuarios?»](https://gr491.isit-europe.org/en/crit.php?id=10-frontend-all-items-transfered-to-user-device-have-6a7990) Su prueba es casi la del RGESN: «¿Está definido un volumen máximo de los componentes transferidos al dispositivo del usuario?» Recuerda que estos elementos pesan dos veces: en las transferencias de red y «en los tratamientos necesarios para manipularlos en el dispositivo del usuario».

Para las peticiones, el consejo [«¿Existe un seguimiento del número de peticiones?»](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-operations-carried-out-on-the-front-27449c), en la [recomendación n.º 6](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6), cambia de escala: «¿Cuántas peticiones se utilizan para un recorrido de usuario?» Una pantalla ligera puede formar parte de un recorrido pesado si hacen falta diez pantallas para realizar una tarea. Es el vínculo con el [criterio 4.3](../../ux-ui/4-3_parcours-navigation/) (recorridos de navegación).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula cinco fichas al criterio 6.1, pero ninguna sobre el peso de las páginas. Tres tratan de las peticiones:

- [**RWEB 0047: «Limitar el número de solicitudes HTTP»**](https://rweb.greenit.fr/es/fiches/RWEB_0047-limitar-el-numero-de-solicitudes-http), vinculada a los criterios 6.1 y [4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/), fija un umbral numérico: **40 peticiones HTTP** como máximo por página. El RGESN da como ejemplo menos de 30. La ficha justifica este umbral desde el punto de vista del servidor: «cuanto mayor es el número de peticiones por página, menos páginas podrá servir por servidor». Sus técnicas (concatenar los archivos JS y CSS, agrupar los iconos, cargar las imágenes bajo demanda) son en parte anteriores a HTTP/2, que hace pasar varias peticiones por una misma conexión. El coste de una petición ha bajado en la red, pero cada una sigue siendo un intercambio que el servidor debe tratar.
- [**RWEB 0112: «Evitar las redirecciones»**](https://rweb.greenit.fr/es/fiches/RWEB_0112-evitar-las-redirecciones): cada redirección es una petición más, sin contenido útil. Principio de validación: **una** redirección como máximo.
- [**RWEB 0062: «Optimizar el tamaño de las cookies»**](https://rweb.greenit.fr/es/fiches/RWEB_0062-optimizar-el-tamano-de-las-cookies) recuerda que una cookie «se incluye en cada petición HTTP»: su peso se multiplica por el número de peticiones de la pantalla.

Las otras dos tratan de las páginas de error estáticas ([RWEB 0020](https://rweb.greenit.fr/es/fiches/RWEB_0020-mostrar-paginas-de-error-estaticas)) y de los procesamientos JavaScript demasiado largos ([RWEB 0053](https://rweb.greenit.fr/es/fiches/RWEB_0053-evitar-los-tiempos-de-bloqueo-con-tratamientos-de-javascript-demasiado-largos)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Responsable de producto

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 6.1 en su sección [**3. Evaluar y medir**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/3-assessing-and-measuring), apartado «Establecer un presupuesto ambiental».

Propone razonar a la inversa: «En lugar de diseñar la página y medirla después», preguntarse «¿cuál es el peso máximo que debe tener mi página para poder verse rápidamente sean cuales sean las condiciones (red, aparato)?». Su ejemplo es un sitio de horarios de tren, consultado desde un smartphone en el tren, «con una red potencialmente débil», y que debe mostrarse en menos de 3 segundos. El peso máximo se deriva de estas condiciones (véase la pestaña [«Calcular el presupuesto»](#complement-calculer-son-budget)).

Entre las preguntas que hay que hacerse, la última da el sentido del criterio: «¿A quién estoy excluyendo actualmente si mi servicio requiere la transferencia de X MB de datos?»

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) asocia también al diseñador a la elección del límite de peticiones, porque «todo lo que el diseñador vaya a añadir en su maqueta afectará a este número: variaciones de fuentes, imágenes, plugins…».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Responsable de producto

La ficha [**«{{< lang en >}}Set goals based on performance and energy impact{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#set-goals-based-on-performance-and-energy-impact) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) pide, en su criterio de éxito «Performance goals»: «{{< lang en >}}Set clear performance and environmental goals for the project, including limits on requests, elements rendered, or other measurable resource use{{< /lang >}}».

El W3C adopta los mismos límites que el RGESN (peticiones, recursos consumidos) y añade otro: el número de **elementos mostrados**. Una página puede ser ligera en la transferencia y costosa para el dispositivo si contiene miles de elementos que hay que maquetar. El segundo criterio de la ficha, «{{< lang en >}}Energy intensity{{< /lang >}}», va en el mismo sentido: los renderizados complejos, ricos en scripts y en elementos multimedia, «{{< lang en >}}increase the computational complexity of rendering{{< /lang >}}».

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Tres servicios públicos han publicado un presupuesto por pantalla, que se presenta en el [criterio 1.5](../../strategie/1-5_objectifs-environnementaux/). Sus páginas se midieron el 20 de octubre de 2026: primera carga en Chromium 155, con la caché inhabilitada, sin desplazamiento ni interacción, workers e iframes incluidos, en una pantalla de ordenador (1366 × 768 píxeles).

| Servicio y presupuesto declarado | Pantalla medida | Peticiones | Peso transferido |
|---|---|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/ecoconception): 40 peticiones, 900 KB | Inicio | 36 | 1034 KB |
| | Mapa de las restricciones | 57 | 2041 KB |
| | Lista de las ordenanzas | 31 | 821 KB |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/): 30 peticiones, 750 KB | Inicio | 53 | 1472 KB |
| [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception): 120 peticiones, 2 MB, 5 dominios | Inicio | 46 (2 dominios) | 1039 KB |

En una pantalla de smartphone (390 × 844), los resultados son parecidos: 37 peticiones y 1034 KB para la página de inicio de DiaLog, 52 peticiones y 1265 KB para la del Museo de Arte de Nantes, 46 peticiones y 1030 KB para SPOTE.

- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca, de hecho, el criterio como **«No validado»**: «Este criterio no puede validarse en este momento a causa de la carga del mapa, que necesita más peticiones.» La medición le da la razón. El mapa supera el presupuesto tanto en peticiones como en peso, y la página de inicio supera por poco el peso previsto. La lista de las ordenanzas lo respeta.
- El **Museo de Arte de Nantes** indica en su declaración «No más de 750 KB de datos transferidos en la primera carga de cada página» y «No más de 30 peticiones», y marca el criterio como **«Validado»**. Sin embargo, su página de inicio supera los dos límites, unas dos veces en peso, cuando el medio de prueba pide «respetar este límite».
- **SPOTE** respeta con holgura su presupuesto, pero este presupuesto es generoso con respecto a la conexión prevista (véase la pestaña [«Calcular el presupuesto»](#complement-calculer-son-budget)).
- [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca el criterio como **«No validado»**: «Ningún límite de peso o de peticiones por pantalla identificado.» El servicio, accesible solo tras iniciar sesión, no se ha medido.

Un presupuesto solo tiene valor si se mide a lo largo del tiempo: es el interés del control automático de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Responsable de producto

- el [criterio 1.5](../../strategie/1-5_objectifs-environnementaux/) (objetivos ambientales): los presupuestos técnicos se presentan ahí como la forma más habitual de objetivo cuantificado, con los presupuestos publicados por DiaLog, SPOTE, el Museo de Arte de Nantes y Alt Impact;
- el [criterio 2.3](../../specifications/2-3_connexion-bas-debit/) (conexión de baja velocidad): da la velocidad de referencia para calcular el presupuesto;
- el [criterio 4.3](../../ux-ui/4-3_parcours-navigation/) (recorridos de navegación): extiende el razonamiento de la pantalla al recorrido, y presenta también Lighthouse CI;
- los criterios [5.1](../../contenus/5-1_format-images/) a [5.4](../../contenus/5-4_compression-videos/) (imágenes y vídeos): tratan los recursos más pesados;
- el [criterio 2.10](../../specifications/2-10_services-tiers/) (servicios de terceros): sus recursos cuentan en el presupuesto de la pantalla;
- el [criterio 6.2](../6-2_cache-navigateur/) (caché del navegador): palanca técnica del presupuesto, evita volver a descargar los recursos de una pantalla a otra;
- el [criterio 6.3](../6-3_compression-ressources/) (compresión de los recursos): palanca técnica del presupuesto, reduce el peso transferido de los recursos de texto;
- el [criterio 6.4](../6-4_dimensions-images/) (dimensiones de las imágenes): palanca técnica del presupuesto, evita transferir píxeles que no se van a mostrar;
- el [criterio 6.5](../6-5_chargement-ressources/) (carga de los recursos útiles únicamente): palanca técnica del presupuesto, retira de la pantalla todo lo que no sirve en ella.

{{% /tab %}}
{{< /tabs >}}
