---
weight: 300
title: "5.3 - Definición de vídeo adaptada al contenido y al dispositivo"
description: "Criterio 5.3 del RGESN: limitar la definición de los vídeos por defecto según el dispositivo (de 480p a 1440p), ofrecer un modo de «sobriedad energética» memorizado y documentar estas decisiones en la declaración de ecodiseño."
icon: "hd"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital, para cada vídeo, una definición adaptada al contenido y al contexto de visualización?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Contenidos |
| **Criterio** | 5.3 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A para la difusión de vídeos por multicast/broadcast |
| **Perfiles implicados** | Desarrollador, Arquitecto de software, Responsable del proyecto |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

A veces el contenido de vídeo está en alta definición cuando el contexto de visualización no la necesita, lo que tiene por efecto aumentar el consumo energético del dispositivo y la cantidad de datos transferidos. Es importante, por tanto, ajustar con precisión la definición de vídeo por defecto al dispositivo utilizado y dar autonomía al usuario para limitar los impactos ambientales de sus usos permitiéndole reducir o aumentar la definición del vídeo.

El objetivo es, así, limitar los recursos informáticos y el consumo energético asociado a la visualización de vídeos.

- El criterio es aplicable a los vídeos difundidos en unicast, término que define una conexión de red punto a punto, es decir, de un host a otro (único) host. Es el modo de difusión que se utiliza en internet.
- El criterio no es aplicable al multicast/broadcast, ya que esto generaría una multiplicación de los flujos contraproducente. Las difusiones de tipo multicast/broadcast solo afectan a ciertos modos de difusión de televisión (por ejemplo: TDT, ciertos flujos transmitidos a través del descodificador de TV) y designan una forma de difusión de un emisor único a un grupo de receptores.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

La puesta en práctica difiere según si el servicio digital puede ofrecer o no varias definiciones de vídeo para un mismo contenido.

Si el servicio digital puede ofrecer varias definiciones de vídeo para un mismo contenido:

- Establecer una definición por defecto, que no debe superar las definiciones del modo «calidad estándar» que se define a continuación.
- Definir un modo de «sobriedad energética» (que también puede llamarse «ahorro de datos») que debe ser de fácil acceso en la interfaz. Su activación baja la definición, de manera que no se superen las definiciones del modo de «sobriedad energética» que se define a continuación. El servicio digital debe poder memorizar esta elección y aplicarla en las siguientes reproducciones de vídeos.
- De forma opcional, ofrecer un modo de «alta calidad», que se utilice solo a petición del usuario (informándole, en su caso, de que el uso de este modo de «alta calidad» puede tener un impacto en la cantidad de datos transmitidos y en el consumo energético).

Definición máxima según el dispositivo y el modo:

| Dispositivo | Modo «sobriedad energética» | Modo «calidad estándar» | Modo «alta calidad» |
|---|---:|---:|---:|
| Smartphone | 480p como máximo | 720p como máximo | Sin restricción |
| Tableta | 720p como máximo | 1080p como máximo | Sin restricción |
| PC | 720p como máximo | 1080p como máximo | Sin restricción |
| TV | 1080p como máximo | 1440p como máximo | Sin restricción |
| Tipo de pantalla desconocido | 720p como máximo | 1080p como máximo | Sin restricción |

Si el servicio digital unicast no puede gestionar varias definiciones de vídeo para un mismo contenido, elegir la definición más baja posible sin que ello altere su comprensión o la experiencia de usuario: definición de vídeo de 720p, que puede elevarse a 1080p para un contenido difícil de leer (por ejemplo: vídeos con texto en un cuerpo de letra pequeño).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Probar, también periódicamente, la reproducción de los vídeos en distintos dispositivos para comprobar que estos vídeos, en los modos «calidad estándar» y «sobriedad energética», tienen un formato adaptado a estos dispositivos.

Controlar la facilidad de acceso al modo de «sobriedad energética» (que también puede llamarse «ahorro de datos») tal como se describe en la parte «Puesta en práctica».

Para validar este criterio, documentar en la declaración de ecodiseño las definiciones que se ofrecen según los tipos de dispositivos, la acción del modo de «sobriedad energética», su ubicación y su capacidad para memorizar la elección del usuario.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

**1. Codificar una sola definición por vídeo**, el caso más habitual. El RGESN pide entonces 720p, o 1080p si el vídeo contiene texto en letra pequeña. Con ffmpeg:

```bash
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" -c:v libx264 -crf 23 -preset slow \
       -c:a aac -b:a 128k -movflags +faststart video-720p.mp4
```

`scale=-2:'min(720,ih)'` reduce la altura a 720 píxeles como máximo, conservando las proporciones. Una fuente más pequeña mantiene su definición: con `scale=-2:720`, un vídeo en 480p se ampliaría a 720p, más pesado sin ser más nítido. En un vídeo vertical, la definición se lee en el ancho: utilizar `scale='min(720,iw)':-2`. La elección del códec corresponde al criterio [5.4](../5-4_compression-videos/).

**2. O bien ofrecer varias definiciones, en streaming adaptativo** (HLS o DASH). El reproductor elige la definición según la velocidad de conexión: con una buena conexión, un smartphone puede recibir 1080p. Hay que **limitar**, por tanto, la definición según el dispositivo y el modo elegido. Con [hls.js](https://github.com/video-dev/hls.js):

```js
const LIMITES = {
  sobrio:    { smartphone: 480, otro: 720 },
  estandar: { smartphone: 720, otro: 1080 },
};
const modo = localStorage.getItem('modo-video') ?? 'estandar';
const dispositivo = matchMedia('(max-width: 600px)').matches ? 'smartphone' : 'otro';
const alturaMax = LIMITES[modo][dispositivo];

const hls = new Hls({ capLevelToPlayerSize: true });
hls.loadSource('/videos/conferencia/index.m3u8');
hls.attachMedia(document.querySelector('#video'));

hls.on(Hls.Events.MANIFEST_PARSED, () => {
  for (let indice = hls.levels.length - 1; indice > 0; indice--) {
    if (hls.levels[indice].height > alturaMax) hls.removeLevel(indice);
  }
});
```

- **`hls.removeLevel()`** retira, en cuanto se lee el manifiesto, las definiciones que superan el límite, conservando siempre la más ligera.
- **No limitar con `hls.autoLevelCapping`**: con `capLevelToPlayerSize: true`, hls.js lo recalcula en cada redimensionamiento. Probado con hls.js 1.7.3, el modo sobrio cargaba entonces 720p en smartphone.
- **`capLevelToPlayerSize: true`** limita además la definición al tamaño real del reproductor: una miniatura no carga una definición de pantalla completa.
- **`localStorage`** memoriza el modo elegido, como exige el RGESN. Un botón «Ahorro de datos» junto al reproductor cambia este valor (véase el ejemplo del [criterio 4.15](../../ux-ui/4-15_controle-usages/)).

**3. Comprobar los archivos**, «también periódicamente», como pide el medio de prueba. `ffprobe`, que se suministra con FFmpeg, da la definición, la frecuencia de imágenes y la duración:

```bash
ffprobe -v error -select_streams v:0 \
        -show_entries stream=width,height,avg_frame_rate:format=duration \
        -of default=nw=1 video-720p.mp4
```

Para una videoteca entera, este bucle enumera los vídeos por encima de 720p, leyendo la definición en el lado más corto:

```bash
for f in videos/*.mp4; do
  ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$f" \
    | awk -F, -v f="$f" '{ d = ($1 < $2) ? $1 : $2; if (d > 720) print f " : " d "p" }'
done
```

Hay que justificar cada caso en que se supere el límite, por ejemplo por un texto en letra pequeña. Sin terminal de comandos, [MediaInfo](https://mediaarea.net/en/MediaInfo) muestra las mismas informaciones.

**4. Comprobar la reproducción.** En streaming adaptativo, solo la reproducción muestra la definición que se carga realmente. En emulación de smartphone y después en tamaño PC, iniciar el vídeo en cada modo, esperar unos diez segundos y leer la definición en la consola:

```js
const v = document.querySelector('video');
`${v.videoWidth}×${v.videoHeight}`
```

**5. Documentar en la declaración** las definiciones por dispositivo y por modo, la ubicación del botón «Ahorro de datos», la memorización de la elección y las definiciones observadas, como exige el medio de prueba.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable del proyecto

El [GR491](https://gr491.isit-europe.org/en/) (INR) recuerda, en el criterio [«¿Está optimizada la duración de los vídeos que se han validado como necesarios?»](https://gr491.isit-europe.org/en/crit.php?id=3-contents-the-impact-of-video-streams-is-linked-524018) (prioridad **High**), que «el impacto de los flujos de vídeo está vinculado a la duración del vídeo, a la calidad de las imágenes y del sonido, al número de difusiones». La definición es solo una de las palancas: acortar el montaje reduce también el volumen transferido.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Responsable del proyecto

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene una ficha etiquetada explícitamente «RGESN 5.3»: [**RWEB 0107: «Adaptar los vídeos a los contextos de visualización»**](https://rweb.greenit.fr/es/fiches/RWEB_0107-adaptar-los-videos-a-los-contextos-de-visualizacion). Recomienda «prever varios formatos (tamaño, frame rate, compresión de audio, etc.) según el contexto de reproducción de los vídeos», optimizados «idealmente en la posproducción». Su ejemplo, una ayuda al usuario de 15 segundos grabada en 1680 × 1050:

| Versión | Peso |
|---|---:|
| Sin optimizar | 49 MB |
| Optimizada para 1024 × 720 (MPEG-4 / H.264 / AAC) | 3 MB |
| Optimizada para 480 × 320 (MPEG-4 / H.264 / AAC) | 1,2 MB |

Su principio de validación: **ningún** vídeo en 1080p o más en smartphone, coherente con el límite de 720p del RGESN. La ficha sugiere, en su defecto, YouTube o Vimeo; la definición por defecto y la memorización del modo sobrio dependen entonces de la plataforma (véase la pestaña [«Criterios relacionados»](#plus-loin-critere-associe)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Responsable del proyecto

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 5.3 en su sección [**7.2 Vídeos y sonidos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio). Añade un criterio de elección, el **tipo de contenido**: «para una conferencia, una entrevista o un MOOC, basta con 480p»; para un tutorial, la guía prefiere 720p.

Las dos lógicas se complementan: el RGESN fija **límites por dispositivo** y la guía ayuda a bajar **por debajo** de estos límites según lo que muestra el vídeo. Invita también a cuestionar el propio vídeo: «¿Puedo hacerlo más corto?», u «ofrecer solo el sonido para la música o las conferencias».

Su recurso [«RGESN, lo que deben hacer los diseñadores»](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) propone una «opción sobria a 420p»: el RGESN dice **480p**; se trata probablemente de una errata.

{{% /tab %}}

{{% tab tabName="Recomendación de la Arcom" id="Recommandation de l'Arcom" %}}

Perfiles implicados: Responsable del proyecto, Desarrollador

La [recomendación de la Arcom del 26 de julio de 2023](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (en francés), que se detalla en el [criterio 4.15](../../ux-ui/4-15_controle-usages/), pide a los servicios de vídeo:

- una funcionalidad de «sobriedad energética» «de fácil acceso», por ejemplo «con uno o dos "clics"», que aplique «automáticamente el conjunto de los ajustes más respetuosos con el medio ambiente»;
- poner en valor «la propuesta por defecto […] de una calidad de imagen sobria desde el punto de vista energético».

La Arcom no fija ninguna definición máxima: el RGESN la completa con sus límites por dispositivo.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Responsable del proyecto

La ficha [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) pide: «{{< lang en >}}Ensure users can control playback and resolution{{< /lang >}}» y «{{< lang en >}}Provide the option to disable data-intensive media or offer lower-bandwidth alternatives{{< /lang >}}». El RGESN va más lejos: límites numéricos, un modo sobrio **memorizado** y una definición **por defecto** ya limitada.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) y [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marcan este criterio como **«No aplicable»**, por no tener vídeos. Sin embargo, el RGESN solo prevé la no aplicabilidad para la difusión multicast o broadcast: sin vídeos, el criterio se cumple de oficio. Prescindir de los vídeos sigue siendo la forma más sobria de tratar el tema, si es una elección: el [criterio 4.7](../../ux-ui/4-7_choix-sobre-format/) pide dar preferencia al formato más ligero capaz de transmitir la información.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«Validado»**: «La optimización de los vídeos la asume directamente YouTube.» Sin embargo, el medio de prueba pide documentar las definiciones por dispositivo, la ubicación del modo sobrio y la memorización de la elección, de lo que la declaración no dice nada. Un reproductor de YouTube integrado elige él mismo su definición: el servicio no la controla (véase la pestaña [«Criterios relacionados»](#plus-loin-critere-associe)).

La [ayuda de Netflix](https://help.netflix.com/es/node/87) (consultada el 20 de octubre de 2026) da la medida de las diferencias, por hora de visualización:

| Ajuste | Datos utilizados por hora |
|---|---:|
| Bajo («calidad de vídeo básica») | hasta 0,3 GB |
| Medio («calidad de vídeo estándar») | hasta 0,7 GB |
| Alto, alta definición | hasta 3 GB |
| Alto, ultra alta definición (4K) | hasta 7 GB |

Netflix **memoriza** el ajuste por perfil, pero la opción por defecto, «Automático», busca «la mejor calidad posible» según la conexión. Es lo contrario del RGESN, que limita la definición por defecto, sea cual sea la conexión.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable del proyecto, Desarrollador

- el [criterio 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (funcionalidades de gran impacto): informar al usuario antes del modo de «alta calidad»;
- el [criterio 4.15](../../ux-ui/4-15_controle-usages/) (modo sobrio): el modo de «sobriedad energética» es su aplicación al vídeo;
- el [criterio 4.1](../../ux-ui/4-1_lecture-automatique/) (reproducción automática): ninguna reproducción sin una acción del usuario;
- el [criterio 4.4](../../ux-ui/4-4_activation-service-tiers/) (activación de los servicios de terceros): el **promotor del proyecto** decide de antemano si aloja sus vídeos o los integra desde una plataforma. En el segundo caso, la definición por defecto y el modo sobrio dependen de la plataforma, y el servicio ya no puede garantizar el criterio;
- los criterios [5.4](../5-4_compression-videos/) (compresión de los vídeos) y [5.5](../5-5_ecoute-seule/) (solo audio): complementan este.

{{% /tab %}}
{{< /tabs >}}
