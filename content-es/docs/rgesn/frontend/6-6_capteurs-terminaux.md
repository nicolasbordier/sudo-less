---
weight: 600
title: "6.6 - Uso de los sensores limitado a la necesidad del servicio"
description: "Criterio 6.6 del RGESN: activar la geolocalización, la cámara o el micrófono solo a petición del usuario, ofrecer una alternativa sin sensor, detener el sensor en cuanto deja de usarse y desactivar los sensores no utilizados con la cabecera Permissions-Policy."
icon: "sensors"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Restringe el servicio digital el uso de los sensores de los dispositivos de los usuarios a la necesidad del servicio?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Frontend |
| **Criterio** | 6.6 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital funciona sin usar sensores de los dispositivos de los usuarios |
| **Perfiles implicados** | Desarrollador, Diseñador UX/UI |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.6/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir o limitar los datos que se intercambian con el servicio digital, entre ellos datos personales (como la webcam, el micrófono o la geolocalización, por ejemplo).

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Prever mecanismos de alerta, de información y de consentimiento, y una validación antes de cualquier activación de un sensor del dispositivo por parte del usuario. Se trata de limitar la activación de los sensores a los momentos en los que son realmente necesarios para el buen funcionamiento del servicio, o mediante la activación de una funcionalidad que el usuario solicite expresamente. La definición del «momento en el que son realmente necesarios» debe objetivarse para cada uso: el uso de los sensores debe ser mínimo por defecto, pero también puede ofrecerse al usuario un «modo degradado» que permita responder al uso esencial deseado, optimizando los recursos de hardware y en particular la batería, sin llegar al funcionamiento nominal o ideal.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar que se muestran mecanismos de alerta y de consentimiento antes de cualquier activación de un sensor del dispositivo aceptada por el usuario. Examinar periódicamente que el tiempo de utilización de los sensores de los dispositivos de los usuarios se minimiza.

El criterio se valida si se pone en marcha un mecanismo de alerta y de consentimiento para cualquier activación de un sensor del dispositivo.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Inventariar los sensores** y, para cada uno, la funcionalidad que lo justifica, la precisión necesaria y la alternativa sin sensor: geolocalización, cámara, micrófono, pero también acelerómetro, giroscopio u orientación.

**2. Activar el sensor solo a petición, con una alternativa.** La entrada de texto sigue siendo el recorrido principal; la geolocalización es una ayuda, que se explica antes de la ventana del navegador:

```html
<label for="municipio">Municipio o código postal</label>
<input id="municipio" name="municipio" autocomplete="postal-code">
<button type="button" id="mi-ubicacion">Usar mi ubicación</button>
<p>Su ubicación sirve únicamente para encontrar los lugares más cercanos. No se guarda.</p>
```

```js
// mostrarAlrededorDe y ofrecerEntrada: funciones del servicio
document.querySelector('#mi-ubicacion').addEventListener('click', () => {
  navigator.geolocation.getCurrentPosition(mostrarAlrededorDe, ofrecerEntrada, {
    enableHighAccuracy: false,  // ubicación aproximada
    maximumAge: 10 * 60 * 1000, // reutiliza una ubicación de menos de 10 minutos
    timeout: 10000,
  });
});
```

Según [MDN](https://developer.mozilla.org/es/docs/Web/API/Geolocation/getCurrentPosition), `enableHighAccuracy: true` puede provocar «{{< lang en >}}increased power consumption (with a GPS chip on a mobile device for example){{< /lang >}}»; `false`, el valor por defecto, deja que el aparato ahorre sus recursos. Es el «modo degradado» del RGESN. Para un seguimiento continuo (`watchPosition`), llamar a `clearWatch()` en cuanto deje de ser útil.

**3. Detener el sensor en cuanto deja de usarse.** Retirar el vídeo de la página no apaga la cámara. En una prueba en Chromium 155, dos segundos después de retirar el elemento `<video>`, la pista sigue activa (`live`); solo `stop()` la pasa a `ended`.

```js
let flujo;
async function abrirCamara(video) {
  // Definición y frecuencia limitadas a la necesidad
  flujo = await navigator.mediaDevices.getUserMedia({ video: { width: 640, height: 480, frameRate: 15 } });
  video.srcObject = flujo;
}
function cerrarCamara(video) {
  flujo?.getTracks().forEach((pista) => pista.stop());
  video.srcObject = null;
}
```

En la prueba, la cámara se abrió efectivamente en 640 × 480 a 15 imágenes por segundo. Cerrar también la cámara cuando se oculta la página (evento `visibilitychange`, véase el [criterio 5.5](../../contenus/5-5_ecoute-seule/)).

**4. Desactivar los sensores no utilizados** con la cabecera `Permissions-Policy`. Para un servicio sin sensores, con Nginx:

```nginx
add_header Permissions-Policy "accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=()" always;
```

Un servicio que geolocaliza a sus usuarios sustituye `geolocation=()` por `geolocation=(self)`.

**5. Comprobar.** Al abrir cada página, no debe aparecer ninguna solicitud de autorización. El panel **Sensores** (Sensors) de las herramientas de desarrollo de Chrome simula una ubicación o una orientación. Para «examinar periódicamente» el tiempo de utilización, medir en el código el tiempo entre la apertura y la detención del sensor.

**6. Documentar** en la declaración de ecodiseño. Por ejemplo: «Geolocalización ofrecida como opción, al hacer clic, con precisión estándar; búsqueda por municipio o código postal siempre disponible. Cámara detenida en cuanto termina la lectura del documento. Demás sensores desactivados con la cabecera Permissions-Policy.» Un servicio sin sensores marca el criterio como «No aplicable».

{{% /tab %}}

{{% tab tabName="Permisos del navegador" id="Permissions du navigateur" %}}

Perfiles implicados: Desarrollador

**La autorización del navegador no basta.** La geolocalización, la cámara y el micrófono solo funcionan con el acuerdo del usuario, dado en una ventana del navegador. Esta ventana no dice por qué el servicio necesita el sensor, y si se concede el acceso de forma duradera, el navegador ya no vuelve a pedirlo. La información y la activación en el momento adecuado siguen correspondiendo, por tanto, al servicio.

**La cabecera `Permissions-Policy` desactiva lo que no se usa.** Prueba del 30 de octubre de 2026 en Chromium 155, en una página que pide la ubicación, con la autorización concedida:

| Configuración | Resultado |
|---|---|
| Sin cabecera | Ubicación obtenida |
| `Permissions-Policy: geolocation=()` | Denegación inmediata, sin ventana: «{{< lang en >}}Geolocation has been disabled in this document by permissions policy{{< /lang >}}» |
| `Permissions-Policy: geolocation=(self)` | Ubicación obtenida |
| iframe de otro origen, sin atributo `allow` | Denegación inmediata |
| iframe de otro origen, con `allow="geolocation"` | Ubicación obtenida |
| El mismo iframe, página con `geolocation=(self)` | Denegación inmediata |

Los iframes de otros orígenes están, por tanto, protegidos por defecto. La cabecera bloquea sobre todo los scripts de terceros cargados en la propia página, y documenta los sensores que utiliza el servicio. Según [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy), una lista vacía `()` desactiva la funcionalidad «{{< lang en >}}in top-level and nested browsing contexts{{< /lang >}}».

**El código de un sensor no es su uso.** No basta con buscar `geolocation` en el JavaScript de un servicio: el de DiaLog contiene todo el código de geolocalización de MapLibre, sin llamarlo nunca (véanse los casos prácticos). El control se refiere a las llamadas reales.

{{% /tab %}}

{{% tab tabName="Aplicaciones nativas" id="Applications natives" %}}

Perfiles implicados: Desarrollador

Las mismas reglas son válidas para una aplicación Android o iOS. El catálogo [Best Practices Mobile](https://github.com/cnumr/best-practices-mobile) del CNUMR las describe como defectos de código: sensor que se deja activo cuando la aplicación pasa a segundo plano («{{< lang en >}}Sensor Leak{{< /lang >}}»), geolocalización más precisa o más frecuente de lo necesario («{{< lang en >}}Thrifty Geolocation{{< /lang >}}»), eventos de sensor entregados uno por uno («{{< lang en >}}Sensor Coalesce{{< /lang >}}»). Con las API actuales:

| Regla | Android | iOS |
|---|---|---|
| Detener el sensor en cuanto deja de usarse | `SensorManager.unregisterListener()` en `onPause()`, `removeLocationUpdates()` | `stopUpdatingLocation()`, `stopAccelerometerUpdates()` |
| La precisión justa necesaria | `Priority.PRIORITY_BALANCED_POWER_ACCURACY` del proveedor de ubicación de Google Play; permiso `ACCESS_COARSE_LOCATION` si basta una ubicación aproximada | `desiredAccuracy = kCLLocationAccuracyHundredMeters` (precisión de cien metros) |
| Una ubicación puntual en lugar de un seguimiento | `getCurrentLocation()` | `requestLocation()` |
| Agrupar o espaciar las mediciones | `registerListener(…, maxReportLatencyUs)` | `accelerometerUpdateInterval`; dejar `pausesLocationUpdatesAutomatically` en `true`, su valor por defecto |

**Estos defectos se detectan en el código.** Las extensiones de SonarQube [creedengo](https://github.com/green-code-initiative/creedengo-rules-specifications/blob/main/RULES.md) señalan, en Android e iOS, un sensor o una localización que nunca se detienen (reglas GCI514 y GCI513) y una precisión de geolocalización demasiado alta (GCI524); solo en Android, eventos no agrupados (GCI500). Los ejemplos de Android del catálogo han envejecido en parte: la API `Camera` que cita está obsoleta desde Android 5.0, en favor de `camera2` ([documentación](https://developer.android.com/reference/android/hardware/Camera)).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

La [recomendación n.º 7 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Limitar el uso de componentes de hardware o sensores en los dispositivos de los usuarios», añade un argumento que el RGESN no da: el uso de los sensores «puede provocar un desgaste prematuro y, en caso de avería, empujar a la renovación del dispositivo». Contiene:

- [«¿Se utilizan los sensores según la necesidad real, y no de forma permanente?»](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-technical-operations-carried-out-on-the-49de3d), con prioridad **Medium**, que hay que revisar en cada actualización;
- [«¿Están disponibles las funciones de pausa?»](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-optimizing-the-uses-of-the-physical-components-298221);
- el consejo [«¿Se han implantado algoritmos predictivos para evitar el uso de sensores físicos?»](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-physical-sensors-provide-data-known-to-be-7a13ec), cuya prueba ayuda a objetivar la necesidad: «¿Qué pérdida de precisión acepta el negocio?»;
- el consejo [«¿Se trata la inaccesibilidad de un sensor […] para que el servicio pueda, no obstante, funcionar (si es posible)?»](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-inaccessibility-of-physical-components-of-the-10ccbf): un servicio que funciona sin sensor sigue siendo utilizable en un dispositivo antiguo o con el sensor averiado.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) de Designers Éthiques cita el criterio 6.6: «Evitar recurrir a sensores de los dispositivos de los usuarios.» Sus tres ejemplos son otras tantas alternativas que hay que prever desde el diseño:

- «geolocalizar al usuario no es forzosamente necesario si está disponible una simple búsqueda por código postal»;
- «evitar utilizar la webcam para la doble autenticación si puede bastar el SMS»;
- «dar preferencia a la escritura frente al uso del micrófono».

Es el «modo degradado» del RGESN: el uso esencial sigue siendo posible sin sensor, lo que sirve también a las personas que deniegan el acceso o no tienen el sensor.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) no hablan de los sensores, pero se les aplican dos criterios de éxito:

- «{{< lang en >}}API requests{{< /lang >}}», en la ficha [**«{{< lang en >}}Use sustainable JavaScript and APIs{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis): «{{< lang en >}}Only call client-side or server-side APIs when needed{{< /lang >}}»;
- «{{< lang en >}}Data ownership{{< /lang >}}», en la ficha [**«{{< lang en >}}Promote responsible data practices{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices): «{{< lang en >}}Only collect and retain personal data for a defined purpose and for no longer than necessary{{< /lang >}}».

Una ubicación, una imagen o un sonido son datos personales: el objetivo del 6.6 coincide aquí con el RGPD y con el [criterio 1.6](../../strategie/1-6_collecte-donnees/).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las páginas se analizaron el 30 de octubre de 2026 en Chromium 155, en emulación de smartphone. Se vigilaron las llamadas a las API de sensores (geolocalización, cámara, micrófono, orientación, movimiento) desde la carga y después durante el desplazamiento.

**Ni DiaLog, ni el Museo de Arte de Nantes, ni SPOTE, ni el sitio del RGESN utilizan sensores**, y ninguno envía una cabecera `Permissions-Policy`. Las declaraciones lo dicen de dos formas:

- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) y [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marcan el criterio como **«No aplicable»**: «Sin uso de sensores de los dispositivos de los usuarios» (DiaLog). El análisis lo confirma en el caso de DiaLog, incluido su mapa de las restricciones. Sin embargo, su JavaScript contiene `getCurrentPosition` y `watchPosition`: es el control de geolocalización de MapLibre, que se entrega con la biblioteca, pero que está ausente del mapa;
- el [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) lo marca como **«Validado»**: «No se utilizan los sensores de los dispositivos de los usuarios.» El RGESN prevé «No aplicable» en este caso, y un criterio no aplicable no cuenta en la puntuación.

[Prix des carburants](https://www.prix-carburants.gouv.fr/), el comparador público francés de precios de los carburantes, muestra un uso sobrio. La búsqueda se hace «Por municipio o código postal»; la geolocalización es una opción, que la página no activa al abrirse. Su cabecera `Permissions-Policy` solo autoriza la geolocalización al propio sitio (`geolocation=(self)`) y desactiva los demás sensores: `accelerometer=()`, `camera=()`, `gyroscope=()`, `magnetometer=()`, `microphone=()`…

[cartes.gouv.fr](https://cartes.gouv.fr/explorer-les-cartes/) y [France services](https://www.france-services.gouv.fr/) ofrecen también la geolocalización sin activarla al abrirse, pero sin cabecera `Permissions-Policy`.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

- el [criterio 1.6](../../strategie/1-6_collecte-donnees/) (recogida de datos): una ubicación, una imagen o un sonido son datos personales;
- el [criterio 2.2](../../specifications/2-2_anciens-terminaux/) (dispositivos antiguos): un servicio que funciona sin sensor sigue siendo utilizable cuando falta el sensor o ya no funciona;
- los criterios [2.10](../../specifications/2-10_services-tiers/) y [4.4](../../ux-ui/4-4_activation-service-tiers/) (servicios de terceros): un script de terceros no debe activar ningún sensor, lo que impide la cabecera `Permissions-Policy`;
- el [criterio 4.1](../../ux-ui/4-1_lecture-automatique/) (reproducción automática): como un vídeo, un sensor no se pone en marcha sin una acción del usuario;
- el [criterio 6.5](../6-5_chargement-ressources/) (carga de los recursos útiles únicamente): el código de un sensor que nunca se usa es también un recurso cargado para nada.

{{% /tab %}}
{{< /tabs >}}
