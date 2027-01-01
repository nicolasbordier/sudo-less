---
weight: 500
title: "5.5 - Modo «solo audio» para los vídeos"
description: "Criterio 5.5 del RGESN: ofrecer un modo «solo audio» que descargue únicamente el sonido, activarlo automáticamente cuando el vídeo ya no se muestra y documentar su funcionamiento."
icon: "headphones"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Ofrece el servicio digital un modo «solo audio» para sus vídeos?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Contenidos |
| **Criterio** | 5.5 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital no ofrece contenido de vídeo con pista de audio |
| **Perfiles implicados** | Desarrollador, Responsable de TI |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.5/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Una parte significativa del tráfico de vídeo en internet está constituida por vídeos que se escuchan (fuente: estudio de Chris Priest, de la Universidad de Bristol, en el Reino Unido, sobre el uso de un botón «solo audio» en la aplicación YouTube, de mayo de 2019):

- Vídeos musicales utilizados como fondo sonoro;
- Pódcast grabados en vídeo que se escuchan y no se ven;
- Programas que se escuchan durante otra actividad.

El primer objetivo es reducir el tráfico permitiendo al usuario cortar el flujo de vídeo mediante una opción «solo audio», «{{< lang en >}}audio only{{< /lang >}}» o «cero píxeles», con el fin de reducir el tráfico que genera el vídeo que no se ve.

El segundo objetivo es reducir el consumo de energía de los dispositivos permitiéndoles activar la escucha de la pista de audio de un vídeo cuando la pantalla está apagada.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Ofrecer una opción que permita al usuario pasar al modo «solo audio» de forma sencilla en el reproductor de vídeo (y, si es posible, volver al modo de vídeo si desea ver de nuevo el vídeo). En modo «solo audio», el reproductor de vídeo deja de descargar el flujo de vídeo y se limita al flujo de audio.

Pasar automáticamente los vídeos a «solo audio» cuando el servicio digital detecta que el contenido ya no se está viendo o que el usuario apaga su pantalla. Por ejemplo:

- Utilización del servicio digital en smartphone / tableta / equipo conectado (aplicación nativa o a través de un navegador web): el hecho de pulsar el botón de suspensión debe pasar el vídeo al modo solo audio, de modo que el usuario pueda seguir escuchando el vídeo limitando mucho el consumo de energía, ya que la pantalla está apagada y solo se transfieren los datos necesarios para el audio.
- Si el servicio digital se utiliza en un navegador web, el hecho de pasar a una pestaña distinta de la del vídeo debe activar el modo «solo audio». Cuando el usuario vuelve a mostrar la pestaña del vídeo, este puede volver al modo de vídeo.

En el caso de un servicio digital que utilice una plataforma de vídeo que no ofrezca un modo «solo audio», una alternativa es ofrecer debajo del vídeo un enlace a la versión de audio, para que el usuario pueda elegir su modo de difusión.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si:

- El servicio ofrece un modo «solo audio» en los vídeos, que puede activarse a petición del usuario y que se activa cuando puede detectarse que el vídeo no se muestra en el dispositivo (por ejemplo: cambio de pestaña en un navegador o de aplicación en un dispositivo, apagado de la pantalla, etc.). En el caso de que los vídeos del servicio ya estén alojados en un servicio de terceros que no ofrezca este modo «solo audio», es posible validar el criterio ofreciendo una grabación «solo audio» debajo de cada vídeo (sin precarga del vídeo asociado).
- Se documentan en la declaración de ecodiseño del servicio digital la ubicación y el funcionamiento del modo «solo audio».

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Responsable de TI

**1. Lo que el navegador no hace por sí solo.** Desde Chrome 62, el navegador desactiva la pista de vídeo de un vídeo que se reproduce en segundo plano, pero solo en streaming MSE ([Chrome for Developers](https://developer.chrome.com/blog/media-updates-in-chrome-61)). En un archivo clásico, la prueba de la etapa 4 muestra que Chromium sigue descargando el vídeo. Como la imagen y el sonido están entrelazados en el archivo, hace falta una **versión de audio separada**.

**2. Producir la versión de audio**, sin volver a codificar; la pista de sonido se recupera tal cual:

```bash
ffmpeg -i conferencia-720p.webm -vn -c:a copy conferencia-audio.webm
ffmpeg -i conferencia-720p.mp4 -vn -c:a copy conferencia-audio.m4a
```

`-vn` suprime la pista de vídeo y `-c:a copy` copia la pista de sonido sin modificarla.

**3. Cambiar entre vídeo y sonido en el mismo reproductor**, a petición o cuando la página ya no se muestra:

```html
<video id="reproductor" controls preload="none" width="1280" height="720" poster="conferencia.webp">
  <source src="conferencia-720p.webm" type='video/webm; codecs="av01.0.05M.08, opus"'>
  <source src="conferencia-720p.mp4" type='video/mp4; codecs="avc1.64001F, mp4a.40.2"'>
</video>
<button type="button" id="solo-audio" aria-pressed="false">Solo audio</button>
```

```js
const reproductor = document.querySelector('#reproductor');
const boton = document.querySelector('#solo-audio');
const VERSIONES = {
  video: [
    { src: 'conferencia-720p.webm', type: 'video/webm; codecs="av01.0.05M.08, opus"' },
    { src: 'conferencia-720p.mp4', type: 'video/mp4; codecs="avc1.64001F, mp4a.40.2"' },
  ],
  audio: [
    { src: 'conferencia-audio.webm', type: 'audio/webm; codecs="opus"' },
    { src: 'conferencia-audio.m4a', type: 'audio/mp4; codecs="mp4a.40.2"' },
  ],
};
let audioElegido = false; // modo «solo audio» solicitado por el usuario
let audioAutomatico = false;    // modo «solo audio» activado al pasar a segundo plano

function cargar(type) {
  const version = VERSIONES[type].find((v) => reproductor.canPlayType(v.type));
  const posicion = reproductor.currentTime;
  const reproduciendo = !reproductor.paused;
  reproductor.src = version.src;      // interrumpe la descarga del archivo anterior
  reproductor.currentTime = posicion; // continúa en el mismo punto
  if (reproduciendo) reproductor.play().catch(() => {});
}

boton.addEventListener('click', () => {
  audioElegido = !audioElegido;
  audioAutomatico = false;
  boton.setAttribute('aria-pressed', audioElegido);
  cargar(audioElegido ? 'audio' : 'video');
});

document.addEventListener('visibilitychange', () => {
  if (document.hidden && !audioElegido && !reproductor.paused) {
    audioAutomatico = true;
    cargar('audio');
  } else if (!document.hidden && audioAutomatico) {
    audioAutomatico = false;
    cargar('video');
  }
});
```

- **`visibilitychange`** se activa cuando el usuario cambia de pestaña, pasa a otra aplicación o apaga la pantalla ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)): son los casos que cita el RGESN.
- **Cambiar `src`** interrumpe la descarga en curso; `currentTime` conserva la posición.
- **El mismo elemento `<video>`** sirve para las dos versiones: como ya tiene autorización para emitir sonido, no lo bloquearán las reglas de reproducción automática. Su imagen de vista previa sigue mostrándose.
- **La vuelta al vídeo** solo es automática si el paso al sonido también lo fue: se respeta una elección explícita del usuario.

**4. Comprobar el comportamiento.** Este código se probó el 20 de octubre de 2026 en Chromium 155, con la regla de reproducción automática más estricta (sonido autorizado solo después de un gesto del usuario) y un vídeo de prueba de 60 segundos (720p, 6,6 Mbit/s) servido a 8 Mbit/s como máximo. Se inicia la reproducción con un clic y después se pasan 10 segundos en otra pestaña:

| Durante los 10 s en segundo plano | Sin cambio | Con cambio |
|---|---:|---:|
| Vídeo descargado | 10,2 MB | 0 (petición interrumpida 0,1 s después del cambio de pestaña) |
| Sonido descargado | incluido en el vídeo | 0,28 MB |
| Reproducción | continúa | continúa, sin otro clic, en la misma posición |

Al volver, el vídeo se reanuda en la posición correcta tras 3 o 4 segundos de carga. Queda por comprobar el comportamiento en Safari, Firefox y smartphones reales con la pantalla apagada. Para controlarlo uno mismo: pestaña **Red**, filtro **Media**, iniciar el vídeo y cambiar después de pestaña. La petición del vídeo debe detenerse y sustituirse por la del archivo de audio.

**5. En streaming adaptativo (HLS, DASH)**, la solución pasa por un flujo de audio **separado** de los flujos de vídeo en el manifiesto. El reproductor puede dejar entonces de descargar los segmentos de vídeo y conservar solo el sonido. Es lo que hace PeerTube cuando está activada la opción correspondiente (véanse los casos prácticos).

**6. Con una plataforma de terceros sin modo «solo audio»**, el medio de prueba acepta una grabación de audio debajo de cada vídeo, sin precarga del vídeo asociado:

```html
<!-- Reproductor de terceros cargado solo al hacer clic -->
<p>Solo escuchar:</p>
<audio controls preload="none" src="conferencia-audio.m4a"></audio>
```

El reproductor de terceros solo debe cargarse entonces al hacer clic (véase el [criterio 4.4](../../ux-ui/4-4_activation-service-tiers/)).

**7. Documentar en la declaración** la ubicación y el funcionamiento del modo «solo audio», como exige el medio de prueba. Por ejemplo: «Un botón "Solo audio", debajo de cada reproductor de vídeo, sustituye el vídeo por su pista de sonido (Opus, 24 kbit/s mono). El paso a solo audio es automático cuando se oculta la pestaña o se apaga la pantalla; el vídeo se reanuda al volver a la pestaña.»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

El [GR491](https://gr491.isit-europe.org/en/) (INR) no tiene ningún criterio sobre el modo «solo audio», pero sigue el camino inverso con [«¿Puede restituirse el sonido del vídeo en forma de texto?»](https://gr491.isit-europe.org/en/crit.php?id=3-contents-access-to-sound-is-difficult-if-not-d013c9), con prioridad **High**. La transcripción da acceso al contenido sin el sonido, y es la más ligera de las versiones. Para una conferencia, ofrecer el vídeo, solo el sonido y la transcripción cubre los tres usos.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) no tiene una ficha etiquetada «RGESN 5.5». Sin embargo, [**RWEB 0106: «Evitar la reproducción y carga automática de vídeos y sonidos»**](https://rweb.greenit.fr/es/fiches/RWEB_0106-evitar-la-reproduccion-y-carga-automatica-de-videos-y-sonidos) responde a una condición del medio de prueba, una versión de audio «sin precarga del vídeo asociado»: pide `preload="none"` en **todas** las etiquetas `<video>` y `<audio>`.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador, Responsable de TI

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 5.5 en su sección [**7.2 Vídeos y sonidos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio). Va más lejos: «ofrecer solo el sonido para la música o las conferencias». En una conferencia grabada en plano fijo, la versión de audio puede convertirse en el formato principal y el vídeo, en la opción (véase el [criterio 4.7](../../ux-ui/4-7_choix-sobre-format/)).

Recuerda también lo contrario: «el 85 % de los vídeos de Facebook se ven sin sonido». Los subtítulos y la transcripción sirven a quienes ven o leen sin escuchar.

{{% /tab %}}

{{% tab tabName="¿De dónde sale el estudio citado?" id="D'où vient l'étude citée ?" %}}

Perfiles implicados: Responsable de TI

El estudio citado en el objetivo del criterio (el RGESN escribe «Priest») es el artículo de Chris Preist, Paul Shabajee y Daniel Schien, [**«{{< lang en >}}Evaluating Sustainable Interaction Design of Digital Services: The Case of YouTube{{< /lang >}}»**](https://research-information.bris.ac.uk/en/publications/evaluating-sustainable-interaction-design-of-digital-services-the/) (CHI 2019). Según su resumen y el [comunicado de la Universidad de Bristol](https://www.sciencedaily.com/releases/2019/05/190506080833.htm):

- la difusión de YouTube representaba unas **10 MtCO2e** en 2016, «{{< lang en >}}approximately that of a city the size of Glasgow{{< /lang >}}»;
- dejar de enviar imágenes a quienes solo escuchan ahorraría **de 100 a 500 ktCO2e** al año, es decir, **del 1 al 5 %** de ese total;
- «{{< lang en >}}most of the energy is used in the network, particularly the mobile network{{< /lang >}}».

Es una **estimación**, basada en datos públicos, no la medición de un botón existente. Cuantifica el tráfico evitado; la pantalla apagada, segundo objetivo del criterio, se suma a ello en el dispositivo.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador

La ficha [**«{{< lang en >}}Use sustainable JavaScript and APIs{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) recomienda la API Page Visibility, la que detecta que un vídeo ya no se muestra. Pero su ejemplo **pone en pausa** el contenido cuando se oculta la página. El RGESN pide otra cosa: **continuar el sonido y detener la imagen**. En un vídeo que se escucha durante otra actividad, la pausa suprimiría el uso en lugar de aligerarlo.

La ficha [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) pide «{{< lang en >}}offer lower-bandwidth alternatives{{< /lang >}}»: la versión de audio de un vídeo es una de ellas.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca los criterios [5.3](../5-3_definition-videos/), [5.4](../5-4_compression-videos/) y 5.5 como **«No aplicable»**: «Sin vídeos».

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«Validado»**, aunque su justificación dice lo contrario: «Este modo se ofrece a través de las integraciones de YouTube, pero solo para los usuarios premium de este servicio. De todos modos, esta funcionalidad no parece pertinente para los vídeos que se ofrecen aquí.» Un modo reservado a los suscriptores de pago de una plataforma de terceros no lo ofrece el servicio. El medio de prueba prevé precisamente este caso: una grabación de audio debajo de cada vídeo (etapa 6 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre)).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo marcan como **«No validado»** (evaluación del 28 de mayo de 2024): «Nuestras entrevistas en vídeo también están disponibles en formato pódcast, pero no hemos integrado visualmente esta posibilidad en el medio.» Si estas entrevistas son vídeos de YouTube integrados, un reproductor del episodio debajo de cada vídeo, sin precarga del vídeo, bastaría para el medio de prueba.

[PeerTube](https://joinpeertube.org/), el programa libre de difusión de vídeo de Framasoft, integra el modo «solo audio» desde su versión 6.3.0. Según su [registro de cambios](https://github.com/Chocobozzz/PeerTube/blob/develop/CHANGELOG.md), cuando el administrador separa los flujos de audio y de vídeo, «{{< lang en >}}an "Audio only" resolution is available in the HLS player{{< /lang >}}». La opción está desactivada por defecto (`split_audio_and_video: false` en el [archivo de configuración](https://github.com/Chocobozzz/PeerTube/blob/develop/config/production.yaml.example)). Según la API pública de cuatro instancias en versión 8.3.1, observación del 20 de octubre de 2026:

| Instancia | Flujo de audio separado («{{< lang en >}}Audio only{{< /lang >}}» en el reproductor) | Resolución solo audio «0p» | Ejemplo |
|---|---|---|---|
| [peertube.fr](https://peertube.fr/) | Sí | No | Vídeo de 6 min: 50,7 MB de imagen en 720p, 5,9 MB de sonido |
| [Framatube](https://framatube.org/) | No | Sí | Entrevista de 56 min: 595 MB en 720p, 55 MB en solo audio |
| Dos instancias de [apps.education.fr](https://portail.apps.education.fr/) | No | No | — |

En Framatube, la versión de audio existe, pero el manifiesto HLS no la declara: el reproductor no puede ofrecerla, aunque dividiría entre once el volumen transferido. En peertube.fr, el sonido es un flujo separado, compartido por todas las definiciones: el reproductor puede detener la imagen sin cortar el sonido.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador

- el [criterio 5.3](../5-3_definition-videos/) (definición de los vídeos): el solo audio es su caso extremo, una definición nula, que PeerTube llama, de hecho, «0p»;
- el [criterio 5.4](../5-4_compression-videos/) (compresión de los vídeos): la pista de sonido es entonces lo único que queda, y su codificación pasa a ser decisiva (véase también el [criterio 5.6](../5-6_compression-audio/));
- el [criterio 4.15](../../ux-ui/4-15_controle-usages/) (modo sobrio): el botón «Solo audio» es uno de sus medios de control;
- los criterios [2.10](../../specifications/2-10_services-tiers/) (servicios de terceros) y [4.4](../../ux-ui/4-4_activation-service-tiers/) (activación de los servicios de terceros): un vídeo de terceros también debe validar el 5.5.

{{% /tab %}}
{{< /tabs >}}
