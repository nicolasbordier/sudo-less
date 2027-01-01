---
weight: 400
title: "5.4 - Modo de compresión de los vídeos eficiente y adaptado"
description: "Criterio 5.4 del RGESN: codificar los vídeos de 720p o más con un códec eficiente (AV1, VP9 o HEVC) y H.264 como alternativa, con tasa de bits variable limitada, comprobar su decodificación por hardware y adaptar la codificación del audio."
icon: "video_settings"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Ofrece el servicio digital vídeos cuyo modo de compresión es eficiente y está adaptado al contenido y al contexto de visualización?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Contenidos |
| **Criterio** | 5.4 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no ofrece vídeos |
| **Perfiles implicados** | Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

La mayor parte del tráfico en internet está vinculada a la visualización de vídeos (el vídeo representa cerca del 68 % del tráfico de internet en 2023 según el informe de Sandvine The Global Internet Phenomena Report). Ahora bien, el transporte de datos digitales se apoya en infraestructuras y en el uso de equipos y dispositivos que tienen una huella ambiental que hay que minimizar. El empleo de un códec de vídeo eficiente (a fecha de hoy: AV1, VP9 y HEVC) permite reducir significativamente el ancho de banda utilizado.

Por otra parte, el modo de decodificación del códec de vídeo por parte del dispositivo influye directamente en el consumo energético del aparato. Si el códec no está acelerado por hardware por el procesador gráfico (GPU), la reproducción del vídeo será posible, pero a través del microprocesador (CPU). En ese caso, el consumo de energía del dispositivo será mayor, lo que disminuirá la autonomía de un dispositivo con batería y posiblemente su vida útil.

El objetivo es, por tanto, optimizar el tamaño de los flujos que descargan los usuarios y los recursos movilizados gracias al uso de un códec y de una codificación eficientes.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Los vídeos se ofrecen con al menos un códec eficiente (a fecha de hoy: AV1, VP9 y HEVC), teniendo en cuenta la eficiencia de compresión del códec y su aceleración por hardware en las definiciones de 720p o más. H.264 puede ofrecerse como complemento del códec eficiente.

Para ahorrar ancho de banda en las escenas fáciles de codificar, debe darse preferencia a una codificación con tasa de bits variable. Este modo de codificación puede asociarse en ciertos casos a un límite para la tasa de bits máxima, con el fin de garantizar que los contenidos más complejos sigan siendo reproducibles con una conexión a internet de baja velocidad.

Por otra parte, la calidad de codificación del vídeo debería adaptarse a la necesidad del usuario. Por ejemplo, utilizar el nivel de calidad más bajo sin degradar visualmente el vídeo en el contexto de utilización.

La calidad de codificación de los flujos de audio debería adaptarse a la necesidad del usuario:

- Optimización del bitrate (tasa de bits), de la ratio (tasa de compresión) y de la frecuencia de muestreo dentro del formato;
- Elección adaptada del número de canales: estéreo para la música o mono para los diálogos (véase el criterio 5.6, dedicado al audio).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el servicio cumple las siguientes condiciones:

- Los vídeos están codificados con una tasa de bits variable, sea cual sea el códec de vídeo utilizado. Este modo de codificación puede asociarse en ciertos casos a un límite para la tasa de bits máxima, con el fin de garantizar que los contenidos más complejos sigan siendo reproducibles con una conexión a internet de baja velocidad.
- Los vídeos disponibles en el servicio digital tienen una definición inferior a 720p o se ofrecen con un códec de vídeo eficiente, a fecha de hoy AV1, VP9 o HEVC. El códec H.264 puede utilizarse como alternativa, en caso de incompatibilidad, siempre que se ofrezca un códec más eficiente a los dispositivos compatibles.
- El códec o los códecs utilizados están acelerados por hardware en la mayoría del parque de dispositivos.
- Se documentan en la declaración de ecodiseño del servicio digital el códec o los códecs de vídeo y audio utilizados para cada definición de vídeo, el tipo de codificación de vídeo: tasa de bits fija, variable, variable con tasa máxima/presencia de HDR, y el tipo de codificación de audio: tasa de bits, número de canales.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador

**1. Codificar una vez, antes de la puesta en línea.** Partiendo del vídeo en 720p del [criterio 5.3](../5-3_definition-videos/), con FFmpeg:

```bash
# Versión principal: AV1 + Opus (WebM), tasa de bits variable limitada
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" \
       -c:v libsvtav1 -preset 6 -crf 35 -maxrate 1500k -bufsize 3000k \
       -c:a libopus -b:a 24k -ac 1 video-720p.webm

# Alternativa: H.264 + AAC (MP4), misma lógica
ffmpeg -i source.mp4 -vf "scale=-2:'min(720,ih)'" \
       -c:v libx264 -preset slow -crf 23 -maxrate 1500k -bufsize 3000k \
       -c:a aac -b:a 64k -ac 1 -movflags +faststart video-720p.mp4
```

- **`-crf`** fija una calidad objetivo en lugar de una tasa de bits: es la tasa de bits variable que pide el RGESN. Cuanto más alto es el valor, más ligero es el archivo (35 es el valor por defecto de SVT-AV1 y 23, el de x264).
- **`-maxrate` y `-bufsize`** limitan la tasa de bits a 1,5 Mbit/s de media en 2 segundos. Este límite se elige según la conexión más lenta prevista (véase el [criterio 2.3](../../specifications/2-3_connexion-bas-debit/)).
- **Audio**: `-ac 1` pasa la pista a mono para un vídeo hablado. Según la [wiki de Xiph.Org](https://wiki.xiph.org/Opus_Recommended_Settings), a Opus le bastan 24 kbit/s en mono para la voz, y de 64 a 96 kbit/s en estéreo para la música.

**2. Ajustar la calidad según el resultado visual**, como en las imágenes en el [criterio 5.2](../5-2_compression-images/): codificar un fragmento difícil (movimientos rápidos, texto en pantalla, degradados) con varios niveles de calidad.

```bash
for crf in 35 40 45; do
  ffmpeg -ss 00:01:00 -t 20 -i source.mp4 -vf "scale=-2:'min(720,ih)'" -an \
         -c:v libsvtav1 -preset 6 -crf $crf fragmento-crf$crf.webm
done
```

Ver los fragmentos **a su tamaño de visualización real** y quedarse con el valor más alto sin defectos visibles, una vez por **tipo de vídeo** (conferencia grabada, captura de pantalla, animación…).

**3. Ofrecer las dos versiones en el elemento `<video>`.** Gracias al parámetro `codecs`, el navegador toma la primera fuente que sabe reproducir, sin descargar las demás:

```html
<video controls preload="none" width="1280" height="720" poster="conferencia.webp">
  <source src="video-720p.webm" type='video/webm; codecs="av01.0.05M.08, opus"'>
  <source src="video-720p.mp4" type='video/mp4; codecs="avc1.64001F, mp4a.40.2"'>
</video>
```

AV1 solo se coloca en primer lugar si la mayoría del parque lo decodifica por hardware; si no, ocupa su lugar una versión VP9. `preload="none"` evita cualquier descarga antes del clic (véase el [criterio 4.1](../../ux-ui/4-1_lecture-automatique/)).

**4. Comprobar la codificación.** `ffprobe`, que se suministra con FFmpeg, da los códecs, la definición y el número de canales que hay que indicar en la declaración:

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,channels,sample_rate \
        -of default=nw=1 video-720p.webm
```

La tasa de bits segundo a segundo muestra si la codificación es realmente variable y si se respeta el límite:

```bash
ffprobe -v error -select_streams v:0 -show_entries packet=pts_time,size -of csv=p=0 video-720p.webm \
  | awk -F, '{ s = int($1); b[s] += $2 * 8 } END { for (i in b) printf "%d s : %d kbit/s\n", i, b[i] / 1000 }' \
  | sort -n
```

Prueba con una secuencia de 10 segundos: 5 segundos de color plano y después 5 segundos de ruido, el contenido más difícil de comprimir (720p, SVT-AV1 3.1.2):

| | Sin límite | Con límite de 1,5 Mbit/s |
|---|---:|---:|
| Tasa de bits en el color plano | unos pocos kbit/s | unos pocos kbit/s |
| Tasa de bits en el ruido, segundo a segundo | de 13,8 a 19,6 Mbit/s | de 1,1 a 2,8 Mbit/s |
| Peso del archivo | 10,8 MB | 1,3 MB |

El límite contiene la escena compleja, a costa de su calidad. No es un límite estricto: SVT-AV1 autoriza un exceso del 50 % ([`mbr-overshoot-pct`](https://gitlab.com/AOMediaCodec/SVT-AV1/-/blob/master/Docs/Parameters.md)), y el codificador VP9 `libvpx-vp9` lo respeta todavía menos.

**5. Comprobar la decodificación por hardware** en dispositivos representativos del parque. En Chrome o Edge, abrir el panel **Media** de las herramientas de desarrollo (menú «Más herramientas»): durante la reproducción, **Hardware decoder** vale `true` si el procesador gráfico decodifica el vídeo. En **Decoder name**, `Dav1dVideoDecoder` (AV1) o `VpxVideoDecoder` (VP9) señalan una decodificación por software.

**6. Documentar en la declaración** los códecs y el tipo de codificación de cada definición, como exige el medio de prueba. Por ejemplo:

| Definición | Códec de vídeo | Codificación de vídeo | Códec de audio | Codificación de audio |
|---|---|---|---|---|
| 720p | AV1 (WebM), alternativa H.264 (MP4) | Tasa de bits variable limitada a 1,5 Mbit/s, sin HDR | Opus, alternativa AAC | 24 kbit/s mono (alternativa: 64 kbit/s mono) |

{{% /tab %}}

{{% tab tabName="Códecs y decodificación por hardware" id="Codecs et décodage matériel" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

El RGESN cita tres códecs eficientes (AV1, VP9 y HEVC) y acepta H.264 como alternativa. Según [Can I use](https://caniuse.com/) (consultado el 13 de diciembre de 2026), en porcentaje de los navegadores utilizados en el mundo, y la [documentación de MDN sobre los códecs de vídeo](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Video_codecs):

| Códec | Compatibilidad | Decodificación por hardware | Papel |
|---|---:|---|---|
| [AV1](https://caniuse.com/av1) | 81,04 % (+ 15,2 % parcial) | Dispositivos recientes. Safari solo reproduce AV1 con un decodificador por hardware: Mac M3 y posteriores, iPhone 15 Pro, iPhone 16 y posteriores (MDN) | Códec principal, si el parque lo decodifica por hardware |
| VP9 ([WebM](https://caniuse.com/webm)) | 96,65 % (contenedor WebM) | Bastante habitual (MDN) | Códec eficiente con la compatibilidad más amplia |
| [HEVC](https://caniuse.com/hevc) | 17,91 % (+ 76,89 % parcial) | En Chrome, Edge y Firefox, compatibilidad a menudo limitada a los dispositivos con decodificador por hardware | Códec patentado, sujeto a licencia (MDN) |
| [H.264](https://caniuse.com/mpeg4) | 97,54 % | Muy extendida (MDN) | Solo como alternativa, a partir de 720p |

**Reproducible no significa decodificado por hardware.** Chrome y Firefox reproducen AV1 en todos los dispositivos gracias a un decodificador por software (dav1d), es decir, mediante el procesador cuando el dispositivo no tiene decodificador por hardware. La condición de la «mayoría del parque de dispositivos» depende del público: AV1 puede cumplirla en una herramienta interna utilizada en ordenadores recientes; para un servicio destinado al gran público, consultado también en dispositivos antiguos (véase el [criterio 2.1](../../specifications/2-1_profils-materiels/)), VP9 es la opción más segura.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

El [GR491](https://gr491.isit-europe.org/en/) (INR) no tiene ningún criterio sobre los códecs de vídeo. Sin embargo, su consejo sobre el audio, [«¿Están los CÓDECS de los sonidos comprimidos al máximo?»](https://gr491.isit-europe.org/en/crit.php?id=3-contents-lower-sound-quality-and-sampling-reduce-the-415cb5) ([recomendación n.º 3 de la familia Contenidos](https://gr491.isit-europe.org/en/?famille=contents&num_reco=3)), plantea el equilibrio que está en el centro del 5.4: la compresión reduce los datos intercambiados, pero necesita «más recursos de CPU para decodificar».

El RGESN lo resuelve con la aceleración por hardware: un códec muy eficiente, pero decodificado por el procesador, desplaza el impacto de la red al dispositivo.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) solo tiene una ficha etiquetada «RGESN 5.4»: [**RWEB 0108: «Comprimir los documentos»**](https://rweb.greenit.fr/es/fiches/RWEB_0108-comprimir-los-documentos), que recomienda comprimir los archivos que se pueden descargar, incluidos los vídeos. En un vídeo, esta palanca apenas actúa: una compresión ZIP solo ahorra un 2,2 % en el vídeo AV1 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre). Todo se decide en la codificación.

Más útil es la ficha [**RWEB 0098: «Optimizar y generar los medios antes de importarlos a un CMS»**](https://rweb.greenit.fr/es/fiches/RWEB_0098-optimizar-y-generar-los-medios-antes-de-importarlos-a-un-cms), con una nota de **4/5** en impacto ambiental y **5/5** en prioridad: recomienda codificar los elementos multimedia antes de importarlos, con FFmpeg por ejemplo, en lugar de hacerlo con plugins de CMS «consumidores en términos de CPU, de memoria RAM, de red y de almacenamiento».

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 5.4 en su sección [**7.2 Vídeos y sonidos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio). Su ejemplo: HandBrake reduce «un vídeo HD de 1 min 35 s en 720p» en un 38 %. Esta ganancia procede sobre todo del paso a 720p, es decir, de la **definición**, que corresponde al [criterio 5.3](../5-3_definition-videos/). El 5.4 trata de otra palanca, con la misma definición: el **códec** y su **ajuste**. Los dos se suman.

La guía habla de «compresión sin pérdida de calidad perceptible». Sin embargo, todos los códecs que cita el RGESN comprimen **con pérdida**: ajustarlos consiste en elegir una pérdida que no se vea.

{{% /tab %}}

{{% tab tabName="The Shift Project" %}}

Perfiles implicados: Desarrollador

La guía [**«Cómo reducir en 5 minutos el peso de un vídeo manteniendo una buena calidad»**](https://theshiftproject.org/app/uploads/2025/05/Guide-Reduire-le-poids-de-vos-videos-en-5-minutes_V6.pdf) (en francés), de Gauthier Roussilhe y The Shift Project (2019), detalla un ajuste del programa libre [HandBrake](https://handbrake.fr/):

| Ajuste de la guía | Valor | Con respecto al criterio 5.4 |
|---|---|---|
| Codificador de vídeo | «H264 (x264)» | A partir de 720p, H.264 ya solo se acepta como alternativa a un códec más eficiente |
| Calidad | «{{< lang en >}}Constant Quality{{< /lang >}}», valor 22 (de 19 a 23 en 720p, de 20 a 24 en 1080p) | Tasa de bits variable: conforme |
| Dimensiones | 1280 × 720 | Definición, que corresponde al [criterio 5.3](../5-3_definition-videos/) |
| Audio | Estéreo, se conserva la tasa de bits original | Por adaptar: el RGESN pide mono para los diálogos |

El método sigue siendo válido con otro codificador: HandBrake ofrece AV1 (SVT-AV1) desde su [versión 1.6.0](https://github.com/HandBrake/HandBrake/blob/master/NEWS.markdown), pero el valor 22 solo sirve para x264. La guía termina con una constatación que va más allá de la compresión: reducir el peso de sus vídeos «me ha hecho cuestionar la utilidad de su presencia. He decidido suprimir tres de ellos».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

La ficha [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) coincide con el 5.4:

- «{{< lang en >}}Use widely supported, efficient formats that enable native presentation or playback where possible.{{< /lang >}}»
- «{{< lang en >}}Use hardware-accelerated playback when available and compatible with security requirements.{{< /lang >}}»

Un reproductor que decodifica él mismo el vídeo, en JavaScript o en WebAssembly, renuncia al decodificador por hardware del dispositivo.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca los criterios [5.3](../5-3_definition-videos/), 5.4 y [5.5](../5-5_ecoute-seule/) como **«No aplicable»**: «Sin vídeos». Es el caso previsto por el RGESN para el 5.4, no para el [5.3](../5-3_definition-videos/#plus-loin-retours-dexperience).

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«Validado»**, al igual que los criterios [5.3](../5-3_definition-videos/#plus-loin-retours-dexperience) y [5.6](../5-6_compression-audio/), y se remite a las plataformas: «La optimización de los vídeos la asume directamente YouTube.» Sin embargo, el medio de prueba pide documentar los códecs, el tipo de codificación y la tasa de bits de audio de cada definición: la declaración no da ninguno.

Netflix indica, en una [entrada de su blog técnico](https://netflixtechblog.com/av1-now-powering-30-of-netflix-streaming-02f592242d80) de diciembre de 2025 que recoge [Streaming Media Blog](https://www.streamingmediablog.com/2025/12/netflix-av1.html), que AV1 representa alrededor del **30 %** de las visualizaciones, por detrás de H.264. Las sesiones en AV1 consumen **un tercio menos de ancho de banda**, con un **45 %** menos de interrupciones por carga. El **88 %** de los televisores y descodificadores certificados entre 2021 y 2025 son compatibles con AV1. Netflix mantiene H.264 para los demás dispositivos: es el esquema del 5.4, un códec eficiente acompañado de una alternativa.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador

- el [criterio 5.3](../5-3_definition-videos/) (definición de los vídeos): el 5.3 trata de la **definición** y el 5.4, del **códec**. Por debajo de 720p, el medio de prueba del 5.4 acepta solo H.264, siempre que la codificación tenga una tasa de bits variable;
- el [criterio 5.6](../5-6_compression-audio/) (compresión del audio): la elección entre mono y estéreo;
- el [criterio 5.5](../5-5_ecoute-seule/) (solo audio): la pista de sonido es entonces lo único que se transfiere;
- el [criterio 2.10](../../specifications/2-10_services-tiers/) (servicios de terceros): un vídeo de YouTube integrado también debe validar el 5.4. Un clic derecho en el reproductor y después «Estadísticas para nerds» muestra los códecs recibidos;
- el [criterio 2.3](../../specifications/2-3_connexion-bas-debit/) (baja velocidad): la velocidad de referencia para elegir el límite.

{{% /tab %}}
{{< /tabs >}}
