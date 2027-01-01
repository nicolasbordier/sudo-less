---
weight: 900
title: "1.9 - Tecnologías estándar e interoperables"
description: "Criterio 1.9 del RGESN: por qué dar preferencia a tecnologías estándar e interoperables (web en lugar de nativas) para luchar contra la obsolescencia de los dispositivos."
icon: "integration_instructions"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Se ha diseñado el servicio digital con tecnologías estándar interoperables en lugar de tecnologías específicas y cerradas?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.9/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.9 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable de TI, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.9/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El objetivo es **luchar contra la obsolescencia de los equipos inducida por el software**. Todo servicio digital que procure ser lo más **estable y duradero** posible permitirá prolongar el tiempo durante el cual los dispositivos siguen siendo utilizables.

Por lo general, recurrir a **nuevas interfaces de programación (API)** o a **nuevos estándares no admitidos por los dispositivos más antiguos** puede favorecer una obsolescencia rápida de los dispositivos. Así, la **interoperabilidad de los estándares** es un medio para prolongar el tiempo de uso y la vida útil de estos últimos. Del mismo modo, las **aplicaciones nativas** pueden necesitar las últimas versiones del sistema operativo (SO) o incluso las últimas versiones de los equipos para funcionar, lo que induce una obsolescencia del hardware.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Evaluar, **mucho antes del desarrollo**, la viabilidad de diseñar el servicio con **tecnologías estándar** (por ejemplo, web en lugar de aplicaciones nativas) para responder a las necesidades de los usuarios y del negocio. Se trata también de asegurarse de que las **API utilizadas son estándar y están bien admitidas** (API de JavaScript en los navegadores web, por ejemplo).

Apoyarse en tecnologías interoperables permite luchar contra la **obsolescencia del software**. Asimismo, construir el servicio a partir de **componentes de código abierto** permite mantener el control sobre el mantenimiento del código utilizado y, por tanto, mejorar la durabilidad del código y reducir el riesgo de obsolescencia inducida por el software en el hardware.

En caso de que sea **necesaria una aplicación nativa** (por ejemplo, si el servicio digital requiere tratamientos de datos especialmente sensibles), asegurarse de que utiliza estándares **compatibles con los principales sistemas operativos**.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar que el servicio digital es **utilizable mediante una misma interfaz en todos los dispositivos pertinentes** (por ejemplo: una Web App). Si el servicio digital es una aplicación nativa, evaluar la **necesidad de haber optado por desarrollar una aplicación nativa**: ¿limitaciones técnicas, hardware de destino controlado?

El criterio se **valida** si el servicio se basa en **estándares interoperables comunes a los principales ecosistemas** (dispositivos, sistemas operativos, navegadores...).

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador

**1. Comprobar el estado Baseline de una API antes de adoptarla.** El W3C WebDX Community Group publica los estados de todas las funcionalidades web en el paquete [web-features](https://github.com/web-platform-dx/web-features), que se puede leer sin Node.js:

```sh
curl -sL https://cdn.jsdelivr.net/npm/web-features/data.json -o web-features.json
for f in intl structured-clone share; do
  jq -r --arg f "$f" '.features[$f].status | "\($f) : \(.baseline) \(.baseline_high_date // "")"' web-features.json
done
```

```
intl : high 2020-03-28
structured-clone : high 2024-09-14
share : false
```

`high`, `low` y `false` corresponden a los estados «{{< lang en >}}Widely available{{< /lang >}}» (desde la fecha indicada), «{{< lang en >}}Newly available{{< /lang >}}» y «Limited», definidos en la pestaña [«Herramientas»](#complement-outils). Probado el 30 de octubre de 2026 con web-features 3.44.0. Para comprobar todo el código de una vez, eslint-plugin-compat, presentado en el [criterio 2.4](../../specifications/2-4_anciennes-versions-os/), compara las API utilizadas con la lista de navegadores prevista.

**2. Sustituir una biblioteca por una API estándar**, en el espíritu de la recomendación n.º 3 del GR491 (pestaña [«INR - GR491»](#sources-inr-gr491)):

| Necesidad | Biblioteca habitual | API estándar | Widely available desde |
|---|---|---|---|
| Dar formato a fechas y números | Moment.js, Numeral.js | `Intl` | marzo de 2020 |
| Peticiones HTTP cancelables | Axios | `fetch()` y `AbortController` | septiembre de 2021 |
| Copiar un objeto en profundidad | `cloneDeep` de Lodash | `structuredClone()` | septiembre de 2024 |

Para los componentes de interfaz (`<dialog>`, `<details>`…), véase el [criterio 4.5](../../ux-ui/4-5_composants-natifs/).

**3. Detectar la funcionalidad, no el navegador**, para una API todavía «Limited». `navigator.share()` abre el menú para compartir del sistema, pero no existe en todas partes. El enlace funciona para todos; el menú del sistema lo sustituye donde existe:

```html
<a id="compartir" href="mailto:?body=https://example.com/ficha">Compartir por correo electrónico</a>
<script>
  if ('share' in navigator) {
    document.querySelector('#compartir').addEventListener('click', (e) => {
      e.preventDefault();
      navigator.share({ title: document.title, url: location.href });
    });
  }
</script>
```

Probado el 30 de octubre de 2026 en Chromium 155 con Linux, que no tiene `navigator.share`: el enlace sigue siendo un simple enlace. Con un `navigator.share` simulado, el clic llama a la función de compartir con el título y la dirección de la página.

**4. Para una aplicación nativa**, justificar esta elección en la declaración (limitación técnica, hardware de destino controlado), como pide el medio de prueba, con las versiones mínimas de Android y de iOS (véase la pestaña [«Herramientas»](#complement-outils)).

**5. Documentar** en la declaración de ecodiseño: los estándares elegidos (HTML, CSS, API de JavaScript «{{< lang en >}}Widely available{{< /lang >}}»), las excepciones y su solución alternativa.

{{% /tab %}}

{{% tab tabName="Herramientas" id="Outils" %}}

Perfiles implicados: Desarrollador

Para comprobar de forma concreta que una API o una funcionalidad web es «estándar y está bien admitida» antes de adoptarla:

- [**Baseline**](https://web.dev/baseline) (iniciativa intersectorial del W3C WebDX Community Group, apoyada por Google, Microsoft, Apple y Mozilla) da un veredicto único y normalizado por funcionalidad web: **Widely available** (admitida por todos los navegadores principales desde hace al menos 2,5 años), **Newly available** (reciente, todavía no fiable en los dispositivos antiguos) o **Limited** (compatibilidad parcial). Este estado es directamente visible en las páginas de [MDN Web Docs](https://developer.mozilla.org/) y [Can I Use](https://caniuse.com/).
- Una **Web App** (o incluso una [Progressive Web App](https://web.dev/learn/pwa/progressive-web-apps)) sigue siendo, por construcción, la forma más directa de cumplir el criterio: una sola base de código HTML/CSS/JS, interoperable de forma nativa entre sistemas operativos y dispositivos, sin pasar por una tienda de aplicaciones ni imponer una versión mínima del sistema operativo. Dos experiencias con cifras lo confirman (véanse los [«Casos prácticos»](#plus-loin-retours-dexperience)).

En el ámbito móvil, tres referencias complementarias:

- [**Can I Use**](https://caniuse.com/) y **Baseline** cubren también los navegadores móviles (Chrome Android, Safari iOS, Samsung Internet): una funcionalidad «{{< lang en >}}Widely available{{< /lang >}}» lo es también en móvil, no solo en escritorio.
- **Android System WebView**, el motor de renderizado que utilizan las aplicaciones que incorporan contenido web, se actualiza **a través de la Play Store con independencia de la versión de Android** desde Android 5 (2014): un argumento concreto a favor de la web incorporada, ya que un teléfono bloqueado en una versión antigua de Android conserva un motor de renderizado actualizado, a diferencia de las API nativas, fijadas por la versión del sistema, pero solo mientras Google admita esa versión. Desde su versión 139 (agosto de 2025), el código de Chromium, en el que se basan Chrome y WebView, exige al menos Android 10 ([Chromium](https://groups.google.com/a/chromium.org/g/chromium-dev/c/vEZz0721rUY)).
- [**PWABuilder**](https://www.pwabuilder.com/) (Microsoft, código abierto) empaqueta una Progressive Web App existente como aplicación instalable para la Play Store, a través de [Bubblewrap](https://github.com/GoogleChromeLabs/bubblewrap), y para la App Store: útil cuando se exige presencia en una tienda de aplicaciones, sin renunciar por ello a una base de código web única e interoperable.

Si sigue siendo necesaria una aplicación realmente nativa, evitar fijar un `minSdkVersion` (Android) o una versión mínima de iOS superior a la estricta necesidad técnica: cada nivel que se eleva sin justificación excluye de inmediato del servicio a los dispositivos más antiguos, en contra del objetivo del criterio.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de TI, Desarrollador

El criterio 1.9 del RGESN corresponde directamente a la [recomendación n.º 4 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) del [GR491](https://gr491.isit-europe.org/en/) (INR): «Reducir los efectos de obsolescencia», cuyo primer criterio está clasificado como **«Imprescindible»**. Lleva las preguntas más allá de la simple elección entre web y nativo:

- **Retrocompatibilidad**: ¿está definido explícitamente el rango de retrocompatibilidad previsto?
- **Versión ligera**: ¿existe una versión más ligera del servicio para los equipos antiguos o las conexiones limitadas?
- **Compatibilidad futura**: ¿seguirán siendo compatibles los equipos más antiguos, y dentro de qué límites?

La [recomendación n.º 3](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) («Utilizar los entornos y las herramientas que permiten limitar los impactos») de la misma familia añade un criterio directamente aplicable: ¿podría cubrirse la funcionalidad prevista con una **capacidad nativa del navegador**, en lugar de con una dependencia externa?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C piden, en [**«{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), documentar los dispositivos, sistemas y navegadores admitidos, con sus rangos de versiones, y mantener esta compatibilidad «{{< lang en >}}for as long as reasonably possible{{< /lang >}}» (tanto tiempo como sea razonablemente posible). Piden también probar el servicio con conexiones lentas o inestables y en dispositivos antiguos o poco potentes, como los criterios [2.2](../../specifications/2-2_anciens-terminaux/) y [2.3](../../specifications/2-3_connexion-bas-debit/).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) valida este criterio con una justificación sencilla y directamente reutilizable: «El servicio digital es una aplicación web que se basa en estándares interoperables comunes a los principales ecosistemas (dispositivos, sistemas operativos, navegadores…).»

Este caso ilustra bien la lógica del criterio: a diferencia de otros criterios de esta familia (1.7, 1.8), cuyo cumplimiento requiere un esfuerzo específico, elegir una **arquitectura web estándar desde el diseño** hace que el criterio 1.9 sea casi automático, mientras que una aplicación nativa exigiría, a posteriori, justificar esta elección y documentar sus límites de compatibilidad en la declaración de ecodiseño.

Dos experiencias con cifras, documentadas por sus propios equipos de ingeniería, confirman la ganancia en ligereza y compatibilidad de una Web App:

- [**Twitter Lite**](https://web.dev/case-studies/twitter) (2017): la PWA solo pesaba **600 KB** frente a los **23,5 MB** de la aplicación nativa de Android equivalente (del 1 al 3 % de su tamaño), con un tiempo de carga medio un 30 % menor para los usuarios conectados y hasta un 70 % menos de datos gracias a la optimización de las imágenes.
- [**Uber (m.uber.com)**](https://www.uber.com/GB/en/blog/m-uber/) (2017): diseñada para pesar solo **50 KB** y seguir siendo utilizable en redes 2G, el equipo de ingeniería la describe como «{{< lang en >}}compatible with all modern browsers{{< /lang >}}» (compatible con todos los navegadores modernos), con una experiencia cercana a la de la aplicación en los dispositivos de gama baja, «{{< lang en >}}including those not supported by our native client{{< /lang >}}» (incluidos los que no admite nuestro cliente nativo). Es la ilustración más directa de la ganancia en retrocompatibilidad que persigue este criterio.

Más radical aún, [Low-tech Magazine](https://solar.lowtechmagazine.com/es/2018/09/how-to-build-a-low-tech-website/) lleva la misma lógica de sobriedad tecnológica al extremo, sin salirse de los estándares abiertos: sitio **estático** (sin generación en cada visita), sin framework de JavaScript, peso de las imágenes reducido al mínimo, ningún logotipo, ningún vídeo, ninguna cookie ni publicidad. El sitio llega a alojarse en un **servidor alimentado al 100 % con energía solar**, lo que implica una disponibilidad que depende de las horas de sol, reivindicada como tal y no disimulada (fuente: [ADEME, estado de la cuestión y perspectivas de las iniciativas low-tech, ficha sobre lo digital](https://librairie.ademe.fr/economie-circulaire-et-dechets/5421-demarches-low-tech.html), en francés, 2021).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de TI, Desarrollador

- el [criterio 1.8](../1-8_efforts-open-source/) (código abierto): tecnologías abiertas, que todos pueden mantener;
- el [criterio 1.10](../1-10_api-materiel/) (API abiertas para el hardware): interfaces documentadas para el hardware;
- el [criterio 2.4](../../specifications/2-4_anciennes-versions-os/) (versiones antiguas de sistemas operativos y navegadores): las versiones antiguas siguen admitiendo los estándares;
- el [criterio 4.5](../../ux-ui/4-5_composants-natifs/) (componentes nativos): los componentes estándar del navegador o del sistema.

{{% /tab %}}
{{< /tabs >}}
