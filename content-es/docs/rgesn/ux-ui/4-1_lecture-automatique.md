---
weight: 100
title: "4.1 - Desactivación de la reproducción automática"
description: "Criterio 4.1 del RGESN: por qué y cómo desactivar por defecto la reproducción automática de animaciones, vídeos y sonidos para limitar la captación de la atención y los recursos movilizados."
icon: "play_disabled"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Incluye el servicio digital únicamente animaciones, vídeos y sonidos cuya reproducción automática está desactivada?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.1 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Baja |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Desarrollador, Diseñador UX/UI, Responsable de calidad |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.1/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Cuanto más tiempo pasa un usuario en un sitio o una aplicación, mayor es la huella ambiental asociada a ese uso, ya que los recursos de red y del sistema del dispositivo se movilizan durante más tiempo. Si bien corresponde al usuario decidir cuánto tiempo desea dedicar a cada uso, las prácticas de desarrollo del sitio o de la aplicación en cuestión pueden influir directamente en esta duración, en particular mediante prácticas de captación de la atención.

La reproducción automática de contenidos, en particular de vídeos, forma parte de los mecanismos establecidos para mantener la atención del usuario. La activación de contenidos y su precarga sin el consentimiento del usuario deben evitarse desde una perspectiva de sobriedad de los usos.

Este criterio permite dar el control al usuario para limitar el uso de recursos no necesarios.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Desactivar por defecto la carga y la reproducción automáticas de contenidos de vídeo y/o de sonido en los ajustes del servicio. Si no es posible, permitir que el usuario suprima estas funcionalidades con un botón o una interfaz directamente accesible y visible.

En la medida de lo posible, no utilizar gráficos animados que el usuario no pueda controlar, o que solo pueda controlar en parte (en particular, imágenes gif animadas). Deberán evitarse en especial los fondos de vídeo y/o de audio con reproducción automática, si su finalidad es puramente estética.

Para las animaciones consideradas esenciales para las funcionalidades del servicio, ofrecer al usuario la posibilidad de pausar estos elementos. Cuando la animación visual dure más de 4 segundos o un sonido dure más de 2 segundos, dotar sistemáticamente al objeto multimedia de los medios de control necesarios: inicio, parada, silencio o volumen. Permitir desactivarlos de forma sencilla en cuanto estos contenidos superen los 4 segundos y minimizar su tamaño (véanse los criterios 5.3, 5.4 y 5.5).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar que el servicio no incluye reproducción automática de contenido por defecto. Si no es posible, asegurarse de que el servicio digital ofrece al usuario la posibilidad de suprimir fácilmente la carga o la reproducción automática de vídeos o contenidos de audio. Las posibilidades de supresión deben destacarse en el servicio digital (por ejemplo, con un botón de desactivación visible en la interfaz de usuario).

Convendrá también limitar a lo estrictamente necesario el número de animaciones visuales no controlables y fijar objetivos cuantitativos que no se deban superar. Las animaciones no controlables consideradas esenciales para las funcionalidades del servicio deberán poder pausarse por el usuario en cuanto superen los 4 segundos para la animación visual y los 2 segundos para el audio.

El criterio se valida si el servicio no se basa en una funcionalidad de reproducción automática por defecto y sin control, y si limita el uso de animaciones visuales, parpadeos o desplazamientos automáticos no controlables, siguiendo las condiciones mencionadas.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Inventariar los elementos multimedia y las animaciones**, modelo de página por modelo de página. En la consola de las herramientas de desarrollo (`F12`), este script enumera los elementos multimedia con reproducción automática y las animaciones en curso:

```js
console.table([...document.querySelectorAll('video, audio, iframe, img[src*=".gif"]')]
  .map(e => ({ balise: e.tagName,
               autoplay: e.tagName === 'IMG' || (e.autoplay ?? /autoplay=1/.test(e.src)),
               preload: e.preload, source: e.currentSrc || e.src })));
console.table(document.getAnimations().map(a => ({
  cible: a.effect?.target?.tagName, duree_ms: a.effect?.getTiming().duration,
  repetitions: a.effect?.getTiming().iterations })));
```

El resultado se anota en una tabla, por ejemplo para un servicio ficticio:

| Elemento | Reproducción automática | Duración | Acción |
|---|---|---|---|
| Vídeo de fondo de la página de inicio | sí, en bucle | infinita | suprimir ([criterio 4.6](../4-6_contenu-porteur-information/)) |
| Vídeo de presentación | no | 2 min | añadir `preload="none"` |
| GIF del tutorial | sí | 6 s | convertir en vídeo, con controles |
| Apertura del menú | al hacer clic | 0,3 s | ninguna |

**2. No reproducir ni precargar nada sin una acción del usuario**: retirar `autoplay` y añadir `preload="none"`, como pide la ficha [RWEB 0106](#sources-rweb-greenit):

```html
<video controls preload="none" poster="presentation.jpg" src="presentation.webm"></video>
```

Para un reproductor de terceros (YouTube, Vimeo), insertarlo solo al hacer clic en una imagen de vista previa, como pide el [criterio 4.4](../4-4_activation-service-tiers/).

**3. Sustituir los GIF animados por un vídeo**, claramente más ligero ([RWEB 0099](#sources-rweb-greenit)). La conversión se hace con [ffmpeg](https://ffmpeg.org/); las opciones se detallan en [esta guía de conversión](https://sidneyliebrand.io/blog/converting-gif-to-web-safe-video-formats-using-ffmpeg):

```bash
ffmpeg -i tutoriel.gif -c:v vp9 -b:v 0 -crf 40 tutoriel.webm
ffmpeg -i tutoriel.gif -movflags +faststart -pix_fmt yuv420p \
  -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" tutoriel.mp4
```

El `scale` evita un error de codificación con las dimensiones impares, frecuentes en las capturas de pantalla. Como el GIF dura más de 4 segundos, el vídeo conserva sus controles y solo empieza al hacer clic:

```html
<video controls preload="none" poster="tutoriel.jpg">
  <source src="tutoriel.webm" type="video/webm">
  <source src="tutoriel.mp4" type="video/mp4">
</video>
```

**4. Respetar la preferencia del sistema** del usuario con la media query `prefers-reduced-motion`, que cita el [W3C](#sources-w3c-web-sustainability-guidelines):

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

**5. Dotar de controles lo que dure** más de 4 segundos (animación) o 2 segundos (sonido): pausa, parada, volumen. El RGAA, la norma francesa de accesibilidad, ya pide estos controles a partir de 5 segundos para un movimiento ([criterio 13.8](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#13.8), tomado del [criterio WCAG 2.2.2 «{{< lang en >}}Pause, Stop, Hide{{< /lang >}}»](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)) y de 3 segundos para un sonido ([criterio 4.10](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#4.10)): un control de accesibilidad existente cubre, por tanto, gran parte de la exigencia. Un vídeo que sale de la pantalla puede además pausarse con la [Intersection Observer API](https://developer.mozilla.org/es/docs/Web/API/Intersection_Observer_API), nativa del navegador, como propone el [GR491](#sources-inr-gr491).

**6. Documentar en la declaración** el resultado del inventario y el objetivo cuantificado que pide el medio de prueba. Por ejemplo: «Ningún vídeo ni sonido se reproduce sin una acción del usuario. Objetivo: ninguna animación no controlable de más de 4 segundos; dos animaciones de menos de un segundo (menú, carga).»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El criterio 4.1 coincide con la [recomendación n.º 9 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Implementar las soluciones técnicas de menor impacto», que plantea dos criterios directamente trasladables: «¿Es una acción del usuario la que activa el "play"?» y «¿Se pausan / detienen automáticamente los vídeos o las animaciones que están fuera de la zona activa?». Esta segunda pregunta va más allá del texto del RGESN, que trata de la activación inicial, pero no explícitamente del caso de un vídeo que sigue reproduciéndose fuera del campo de visión del usuario (desplazamiento de la página, cambio de pestaña).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) cubre este criterio con dos fichas complementarias:

- [**RWEB 0106: «Evitar la reproducción y carga automática de vídeos y sonidos»**](https://rweb.greenit.fr/es/fiches/RWEB_0106-evitar-la-reproduccion-y-carga-automatica-de-videos-y-sonidos): traduce la recomendación en dos atributos HTML precisos: retirar el atributo `autoplay` de las etiquetas `<video>` y `<audio>`, y añadir `preload="none"` para impedir que el navegador descargue el archivo multimedia mientras el usuario no haya iniciado la reproducción. Principio de validación: ningún elemento `<video>` o `<audio>` sin uno de estos dos atributos.
  ```html
  <video src="fichiervideo.webm" preload="none"></video>
  <audio controls src="fichieraudio.mp3" preload="none"></audio>
  ```
- [**RWEB 0099: «Limitar el uso de gifs animados»**](https://rweb.greenit.fr/es/fiches/RWEB_0099-limitar-el-uso-de-gifs-animados): el GIF animado es claramente más pesado que un vídeo equivalente. La ficha cita dos ejemplos medidos: 90 KB en GIF frente a 36 a 38 KB en WebM o MP4, y 5,45 MB frente a 266 a 274 KB, es decir, un factor superior a 20. Recomienda un vídeo que se comporte como un GIF, `<video autoplay loop muted playsinline>`. Este vídeo sigue siendo una animación con reproducción automática: a partir de 4 segundos, debe poder pausarse, y el RGESN pide evitar las que son puramente decorativas. La conversión se detalla en la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 4.1 en dos secciones:

- [**7.2 Vídeos y sonidos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio): «Desactivar la reproducción automática de los vídeos y los sonidos permite validar en parte el criterio 4.1 del marco general de ecodiseño de servicios digitales.» La guía ilustra el coste de la reproducción automática con dos casos medidos: una página con vídeo de fondo que transfiere más de **17,8 MB** antes de cualquier desplazamiento (Hennessy), y la página de inicio de La Chaîne Météo, con **13,7 MB**. Recuerda también que desactivar la reproducción automática beneficia a los usuarios de lectores de pantalla, a quienes molesta un sonido que empieza sin avisar.
- [**7.3 Animaciones**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-3-animations): retoma la prohibición de los gráficos animados no controlables (los GIF en particular) e impone medios de control en cuanto una animación visual supera los **5 segundos** o un sonido supera los **3 segundos**. Estos umbrales son algo más permisivos que los del RGESN (4 y 2 segundos): retoman los criterios WCAG [2.2.2 «{{< lang en >}}Pause, Stop, Hide{{< /lang >}}»](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) (5 segundos) y [1.4.2 «{{< lang en >}}Audio Control{{< /lang >}}»](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html) (3 segundos). La guía vincula también este tema con el [criterio 4.6](../4-6_contenu-porteur-information/): una animación sin información útil debe suprimirse, y no dotarse de controles.

Su [matriz de captología](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (en francés, documento de trabajo, versión 0.1) puntúa también la reproducción automática: 20 puntos si el servicio la utiliza, más 10 sin sonido o 30 con sonido, en un total que se convierte en una nota de la A a la G. Permite comprobar el criterio en un servicio existente, junto con los demás procedimientos de captación de la atención.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren este criterio con tres recomendaciones complementarias:

- [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use): «{{< lang en >}}Disable autoplay for audio, video, and other media by default. Ensure users can control playback and resolution. Inform users about media length, format, and expected data use.{{< /lang >}}»
- [**«{{< lang en >}}Ensure animation is proportionate and easy to control{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-animation-is-proportionate-and-easy-to-control): «{{< lang en >}}Let users start, pause, stop, or control animated and moving content{{< /lang >}}» y limitar el número y la frecuencia de las animaciones para reducir la distracción y la carga de renderizado.
- [**«{{< lang en >}}Use media queries that support sustainability goals{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-media-queries-that-support-sustainability-goals): recomienda aprovechar la media query CSS `prefers-reduced-motion`, que permite desactivar o atenuar automáticamente las animaciones para los usuarios que han pedido esta preferencia en su sistema operativo.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«Validado»**: «El servicio digital no ofrece contenidos basados en animaciones, vídeos o sonidos.» Sin elementos multimedia, el criterio se cumple de entrada.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como **«Validado»** (evaluación del 28 de mayo de 2024): «Es bastante raro encontrar animaciones/vídeos/sonidos en el medio, pero cuando los hay, la reproducción automática está desactivada.» La justificación cubre la reproducción automática, pero no el objetivo cuantificado sobre las animaciones no controlables que piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle).

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marca también este criterio como **«Validado»**: «Desde el diseño, se decidió no incluir componentes con reproducción automática.» Sin embargo, su página de inicio carga la biblioteca de animación GSAP y su extensión ScrollTrigger, diseñada para las animaciones al desplazarse, así como la biblioteca de carruseles Swiper (observación del 13 de diciembre de 2026). El medio de prueba pide limitar las animaciones no controlables y fijar un objetivo cuantificado: la declaración no da ni lo uno ni lo otro.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

- el [criterio 4.6](../4-6_contenu-porteur-information/) (contenido que aporta información): un elemento multimedia que no aporta información no tiene por qué reproducirse;
- el [criterio 6.5](../../frontend/6-5_chargement-ressources/) (carga de los recursos útiles únicamente): no precargar un elemento multimedia que nadie reproduce;
- el [criterio 5.5](../../contenus/5-5_ecoute-seule/) (solo audio): ofrecer el sonido sin la imagen;
- el [criterio 4.4](../4-4_activation-service-tiers/) (activación de un servicio de terceros): un reproductor de vídeo de terceros solo se carga bajo demanda.

{{% /tab %}}
{{< /tabs >}}
