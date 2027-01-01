---
weight: 600
title: "4.6 - Contenido de vídeo, audio y animado que aporta información"
description: "Criterio 4.6 del RGESN: por qué y cómo limitar el contenido de vídeo, audio y animado a los usos que aportan información, y no a los puramente decorativos."
icon: "smart_display"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital únicamente contenido de vídeo, audio y animado que aporte información?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.6 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Baja |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Desarrollador, Diseñador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.6/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Una parte importante del tráfico de internet está vinculada a la visualización de vídeos. Los contenidos de audio y animados representan también un tamaño mayor que el del texto y la imagen.

En un proceso de ecodiseño, es pertinente minimizar el uso de contenidos multimedia pesados con una finalidad puramente estética, para favorecer soluciones alternativas cuando sean posibles.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Comprobar la pertinencia del uso de vídeos, animaciones y contenidos de audio, es decir, que estos elementos multimedia se ofrecen en el marco de las funciones críticas del servicio y/o aportan información. No recurrir a contenidos de vídeo, animados o de audio puramente decorativos que no aporten ninguna información al usuario.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Evaluar la pertinencia de la decisión de mostrar una animación, un vídeo o un contenido de audio.

El criterio se valida si el servicio no contiene contenido de vídeo, audio o animación con una finalidad puramente decorativa, es decir, que no afecte a las funciones críticas del servicio. En la declaración de ecodiseño del servicio, habrá que documentar el motivo del uso de los contenidos de vídeo, animados y de audio, para demostrar que sirven a las funciones críticas del servicio y/o aportan información al usuario.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Diseñador, Desarrollador

**1. Inventariar los elementos multimedia y las animaciones**, página por página o por modelo de página. Este script, que hay que pegar en la consola de las herramientas de desarrollo (`F12`), enumera los vídeos, los sonidos, los reproductores integrados y los GIF, y después las animaciones en curso, en CSS o JavaScript (Web Animations):

```js
const medias = document.querySelectorAll(
  'video, audio, iframe[src*="youtube"], iframe[src*="vimeo"], iframe[src*="dailymotion"], img[src*=".gif"]'
);
console.table([...medias].map(e => ({
  etiqueta: e.tagName.toLowerCase(),
  fuente: e.currentSrc || e.src || e.querySelector('source')?.src,
  auto: e.tagName === 'IMG' || (e.autoplay ?? /autoplay=1/.test(e.src)),
  bucle: e.loop,
})));
console.table(document.getAnimations().map(a => ({
  elemento: a.effect?.target?.tagName.toLowerCase(),
  clase: a.effect?.target?.getAttribute('class'),
  nombre: a.animationName ?? a.transitionProperty,
  duracion_ms: a.effect?.getTiming().duration,
  repeticiones: a.effect?.getTiming().iterations,
})));
```

Probado el 13 de diciembre de 2026 en Chromium 158. `document.getAnimations()` solo ve las animaciones en curso: desplazarse por la página y abrir los menús antes de ejecutar el script. Un valor `Infinity` en `repeticiones` indica una animación que se ejecuta de forma continua; una fuente vacía, un elemento multimedia cuyo archivo carga más tarde un script. Las animaciones que una biblioteca dibuja imagen por imagen, como Lottie, no aparecen. El panel **Red**, ordenado por tamaño, completa el inventario: da el peso de cada archivo, incluido el de las animaciones Lottie (archivos `.json` o `.lottie`).

**2. Calificar cada elemento** con tres preguntas: ¿qué información aporta? ¿Qué pierde el usuario sin él? ¿Sirve a una función crítica del servicio? Si el usuario no pierde nada, el elemento es decorativo. Algunos casos habituales:

| Elemento | Información que aporta | Veredicto |
|---|---|---|
| Vídeo en bucle de fondo en la página de inicio | ninguna, un ambiente | decorativo |
| Barra de progreso, indicador de carga | el avance de una operación | aporta, como señala la [guía de Designers Éthiques](#sources-designers-ethiques) |
| Tutorial que muestra un gesto | el propio gesto | aporta; formato por elegir en el [criterio 4.7](../4-7_choix-sobre-format/) |
| Animación de apertura de un panel | de dónde viene el panel, adónde se recoge | aporta, si es breve |
| Mascota animada, GIF de ilustración | ninguna | decorativo |
| Sonido al hacer clic en un botón | ninguna | decorativo |

**3. Retirar los elementos decorativos**, o sustituirlos por una imagen fija cuando el diseño lo necesite. Para los elementos que aportan información, limitarse a lo necesario: reproducción bajo demanda ([criterio 4.1](../4-1_lecture-automatique/)) y el formato más ligero (criterio 4.7).

**4. Documentar en la declaración** el motivo de cada elemento multimedia conservado, como exige el medio de prueba. Por ejemplo: «Los vídeos de las páginas de tutoriales muestran gestos de montaje que un texto describe mal; se reproducen bajo demanda. El servicio no tiene animaciones decorativas; el indicador de carga señala el envío de un archivo.»

**5. Impedir que vuelvan los elementos decorativos**: añadir la pregunta «¿qué información aporta este elemento multimedia?» a las revisiones de diseño del [criterio 2.6](../../specifications/2-6_revue-conception-code/) y a las instrucciones de los colaboradores del sitio.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Diseñador

El criterio 4.6 coincide con la [recomendación n.º 8 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=8) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Ingeniería multimedia: aligerar al máximo los elementos multimedia del servicio digital (imágenes, animaciones, contenido…)». Uno de sus criterios plantea una pregunta parecida, centrada en el valor para el usuario y no en la información aportada, y sin mencionar el sonido: «¿Se utilizan los vídeos y las animaciones solo cuando aportan un valor para el usuario?»

La misma recomendación plantea dos preguntas cercanas al [criterio 4.5](../4-5_composants-natifs/):

- «¿Puede ofrecerse la funcionalidad sin llamar a scripts o bibliotecas externas (JS, AJAX, ...)?»
- «¿Pueden responder a la necesidad las funcionalidades y los componentes nativos del sistema?»

La pertinencia de un elemento multimedia (4.6) y el peso técnico de su implementación (4.5) se tratan, por tanto, a menudo juntos.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador, Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente el criterio 4.6** en su sección [**7.3 Animaciones**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-3-animations): «Utilizar animaciones únicamente si aportan información permite validar en parte el criterio 4.6 del marco general de ecodiseño de servicios digitales (convendrá hacer lo mismo con los vídeos y los sonidos).»

La guía señala que las animaciones, «utilizadas a menudo como simples "florituras decorativas"», molestan a algunos usuarios y aumentan el peso de la página. Por el contrario, cita la **barra de carga** como ejemplo de animación que mejora la experiencia de usuario: transmite una información, el avance de una operación.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Perfiles implicados: Desarrollador, Diseñador

La [guía de ecodiseño redactada por Gauthier Roussilhe y su equipo para la ADEME](https://gauthierroussilhe.com/book/ademe/VIDEOS.html) (acompañamiento de la startup de Estado «Territoires en Transitions», 2020-2022) plantea la pregunta del criterio en su ficha sobre los vídeos: «¿Tiene mi vídeo un valor real para el usuario o sirve más bien para captar datos?»

La guía vincula además la cuestión con la captación de la atención, y no solo con el peso técnico:

- «El vídeo se utiliza a veces como mecanismo de captación de la atención con fines comerciales»;
- «Un vídeo que atrae la atención del usuario no es necesariamente un vídeo que le sea útil».

Su recomendación práctica: «Es más importante tener las palabras adecuadas que un vídeo de relleno». Un texto bien escrito puede a veces sustituir un vídeo, en lugar de completarlo o adornarlo.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Diseñador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren este criterio con dos recomendaciones complementarias:

- [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use): «{{< lang en >}}Only include media when it supports user experience or improves understanding and keep the number of media items to a minimum.{{< /lang >}}»
- [**«{{< lang en >}}Design to assist and not to distract{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#design-to-assist-and-not-to-distract) (que también cita el [criterio 4.2](../4-2_defilement-infini/)): «{{< lang en >}}Use decorative design only when it improves the user experience, and make optional assets removable or turned off by default.{{< /lang >}}»

En lugar de prohibir el contenido decorativo, las dos fichas condicionan su presencia a una mejora de la experiencia de usuario. Esta justificación debe documentarse, como piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) del RGESN.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«Validado»**: «El servicio digital no integra contenido de vídeo, audio ni animado.» En un servicio de consulta de datos (tablas, gráficos), el criterio se cumple por la ausencia de elementos multimedia, sin ninguna decisión que tomar.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) lo marca como **«Validado»** con una fórmula parecida: el servicio «no integra contenido de vídeo, audio ni animado a título puramente decorativo».

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo validan dando la razón de los vídeos conservados (evaluación del 28 de mayo de 2024): son «entrevistas realizadas por nosotros o vídeos útiles para ilustrar el artículo». Es el motivo que el medio de prueba pide documentar, dado aquí por categoría y no vídeo por vídeo.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo valida: «No se presenta ningún elemento multimedia puramente decorativo, lo que debería integrarse directamente en la carta editorial.» Incluir la regla en la carta editorial corresponde a la etapa 5 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre). En cambio, la justificación no dice nada de las animaciones al desplazarse que permiten GSAP y su extensión ScrollTrigger, cargadas por la página de inicio (observación del 13 de diciembre de 2026).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador

- el [criterio 4.1](../4-1_lecture-automatique/) (reproducción automática): un elemento multimedia útil se reproduce bajo demanda;
- el [criterio 4.7](../4-7_choix-sobre-format/) (formato más sobrio): el formato más ligero que aporta la misma información;
- el [criterio 5.1](../../contenus/5-1_format-images/) (formato de las imágenes): el formato de archivo de cada imagen;
- el [criterio 6.4](../../frontend/6-4_dimensions-images/) (dimensiones de las imágenes): imágenes del tamaño en que se muestran.

{{% /tab %}}
{{< /tabs >}}
