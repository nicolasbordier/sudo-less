---
weight: 600
title: "5.6 - Compresión adaptada de los contenidos de audio"
description: "Criterio 5.6 del RGESN: codificar los contenidos de audio con un códec eficiente (Opus, AAC), en mono para la voz, mantenerse por debajo de 1 MB por minuto y documentar los códecs y las tasas de bits utilizados."
icon: "audiotrack"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Ofrece el servicio digital contenidos de audio cuyo modo de compresión está adaptado al contenido y al contexto de escucha?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Contenidos |
| **Criterio** | 5.6 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no ofrece contenido de audio |
| **Perfiles implicados** | Desarrollador, Responsable de TI |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.6/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir el tamaño de los contenidos de audio que descargan los usuarios y, por tanto, los recursos informáticos necesarios.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Para reducir el tamaño de los contenidos de audio, contemplar las siguientes acciones:

- Utilizar códecs de audio eficientes (a fecha de hoy: Opus, AAC, HE-AAC, HE-AAC v2, HD-AAC, Dolby E-AC-3 o Dolby AC-4), evitando los formatos más voluminosos. Todos los navegadores web son compatibles con un flujo de solo audio (sin vídeo que acompañe al flujo de audio) con el códec Opus, en un contenedor WebM, y con el códec AAC, en un contenedor MP4.
- Optimizar el bitrate (tasa de bits), la ratio (tasa de compresión) y la frecuencia de muestreo dentro del formato.
- Hacer una elección adaptada: estéreo para la música o mono para los diálogos.
- Evitar una ratio peso en megabytes/duración en minutos superior a 1.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el servicio cumple las siguientes condiciones:

- Los contenidos de audio disponibles en el servicio digital se ofrecen con un códec de audio eficiente, a fecha de hoy Opus, AAC o Dolby AC-4 (puede ofrecerse un códec no eficiente como fallback, siempre que se ofrezca un códec más eficiente a los dispositivos compatibles).
- El códec o los códecs de audio utilizados y el tipo de codificación de audio (tasa de bits, número de canales) se documentan en la declaración de ecodiseño del servicio digital.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador

**1. Codificar una vez, antes de la puesta en línea** (ficha [RWEB 0104](#sources-rweb-greenit)), a partir del archivo original sin comprimir. Según el contenido:

```bash
# Voz (pódcast, conferencia, entrevista): Opus mono, 24 kbit/s
ffmpeg -i entrevista.wav -c:a libopus -b:a 24k -ac 1 entrevista.webm

# Alternativa y canal RSS: AAC mono, 48 kbit/s a 24 kHz
ffmpeg -i entrevista.wav -c:a aac -b:a 48k -ac 1 -ar 24000 -movflags +faststart entrevista.m4a

# Música: Opus estéreo, 96 kbit/s
ffmpeg -i concierto.wav -c:a libopus -b:a 96k concierto.webm
```

- **Tasa de bits**: 24 kbit/s en mono para un audiolibro o un pódcast y de 64 a 96 kbit/s en estéreo para la música son los valores de la [wiki de Xiph.Org](https://wiki.xiph.org/Opus_Recommended_Settings), que invita a ajustarlos escuchando el resultado.
- **Canales**: `-ac 1` pasa a mono, como pide el RGESN para los diálogos. Una entrevista grabada en estéreo no contiene, por lo general, información espacial útil.
- **Frecuencia de muestreo**: con Opus, no hay nada que ajustar. El propio codificador elige la banda de frecuencias que restituye según la tasa de bits, y restituye toda la banda audible desde 16 kbit/s en mono para la voz, según la misma wiki. Con AAC, 48 kbit/s a 24 kHz se mantiene en la horquilla de Apple Podcasts para el mono (véase la pestaña [«Formatos y compatibilidad»](#complement-formats-et-compatibilite)).
- **Calidad**: volver a escuchar el resultado con auriculares, en un pasaje exigente (voz aguda, música de cabecera, risas). Si aparecen defectos, subir un punto, como en las imágenes en el [criterio 5.2](../5-2_compression-images/).

**2. Ofrecer los dos formatos en el elemento `<audio>`.** El navegador toma el primero que sabe reproducir y solo descarga ese:

```html
<audio controls preload="none">
  <source src="entrevista.webm" type='audio/webm; codecs="opus"'>
  <source src="entrevista.m4a" type='audio/mp4; codecs="mp4a.40.2"'>
</audio>
<p><a href="entrevista.m4a" download>Descargar la entrevista (AAC, 22 MB)</a></p>
```

`preload="none"` evita cualquier descarga antes de la reproducción (ficha [RWEB 0106](https://rweb.greenit.fr/es/fiches/RWEB_0106-evitar-la-reproduccion-y-carga-automatica-de-videos-y-sonidos), [criterio 4.1](../../ux-ui/4-1_lecture-automatique/)). El enlace de descarga indica el peso del archivo, como pide el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/) por encima de 10 MB.

**3. Controlar el umbral de 1 MB por minuto** en todos los archivos de audio publicados, con `ffprobe` (que se suministra con FFmpeg):

```bash
for f in *.webm *.m4a *.mp3; do
  [ -e "$f" ] || continue
  ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$f" \
    | awk -F, -v f="$f" '{ r = $2 / 1e6 / ($1 / 60); printf "%s: %.2f MB/min%s\n", f, r, (r > 1 ? "  <- por encima de 1 MB/min" : "") }'
done
```

Probado el 20 de octubre de 2026 con una fuente de prueba de 60 segundos (ruido y sonido sinusoidal), el comando muestra 0,17 MB/min para el Opus mono a 24 kbit/s, 0,37 MB/min para el AAC mono a 48 kbit/s y 1,44 MB/min, por encima del umbral, para un MP3 a 192 kbit/s.

**4. Documentar en la declaración** el códec, la tasa de bits y los canales de cada tipo de contenido, como exige el medio de prueba. Por ejemplo:

| Tipo de contenido | Códec | Alternativa | Tasa de bits | Canales |
|---|---|---|---:|---|
| Pódcast y entrevistas | Opus (WebM) | AAC (MP4), utilizado también en el canal RSS | 24 kbit/s (alternativa: 48 kbit/s) | Mono |
| Música | Opus (WebM) | AAC (MP4) | 96 kbit/s (alternativa: 128 kbit/s) | Estéreo |

{{% /tab %}}

{{% tab tabName="El umbral de 1 MB por minuto" id="Le seuil de 1 Mo par minute" %}}

Perfiles implicados: Desarrollador

El umbral de la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) se convierte en tasa de bits: 1 MB por minuto (1 000 000 bytes) corresponde a unos **133 kbit/s**. El peso de un archivo de audio depende casi únicamente de su tasa de bits y de su duración. Por minuto, con la tasa de bits nominal:

| Codificación | Tasa de bits | Peso por minuto | Una hora |
|---|---:|---:|---:|
| WAV, calidad CD (sin comprimir) | 1411 kbit/s | 10,6 MB | 635 MB |
| MP3 o AAC estéreo | 192 kbit/s | 1,44 MB | 86 MB |
| AAC estéreo | 160 kbit/s | 1,20 MB | 72 MB |
| MP3 o AAC estéreo | 128 kbit/s | 0,96 MB | 58 MB |
| Opus estéreo (música) | 96 kbit/s | 0,72 MB | 43 MB |
| AAC mono (voz) | 48 kbit/s | 0,36 MB | 22 MB |
| Opus mono (voz) | 24 kbit/s | 0,18 MB | 11 MB |

Tres enseñanzas:

- **El umbral es amplio.** Un MP3 a 128 kbit/s, un ajuste habitual, queda justo por debajo. El umbral descarta los archivos sin comprimir o codificados con una tasa de bits alta, no los ajustes medios.
- **Para la voz, se puede apuntar mucho más bajo.** Una entrevista de una hora pesa 58 MB en MP3 estéreo a 128 kbit/s y 11 MB en Opus mono a 24 kbit/s, es decir, cinco veces menos.
- **El umbral no es una condición del medio de prueba.** El RGESN lo sitúa en la [«Puesta en práctica»](#rgesn-mise-en-oeuvre): solo el códec y la documentación condicionan la validación. Sigue siendo un buen indicador de control, como en la ficha [RWEB 0105](#sources-rweb-greenit).

La [guía de The Shift Project](../5-4_compression-videos/#sources-the-shift-project) (en francés) considera «mínima» la ganancia por debajo de 160 kbit/s en la pista de sonido de un vídeo, y aconseja mantener la tasa de bits original. En un contenido de solo audio, ese ajuste supera el umbral: 1,2 MB por minuto a 160 kbit/s.

{{% /tab %}}

{{% tab tabName="Formatos y compatibilidad" id="Formats et compatibilité" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Según [Can I use](https://caniuse.com/) (consultado el 13 de diciembre de 2026), en porcentaje de los navegadores utilizados en el mundo:

| Códec | Compatibilidad | Observación | Según el RGESN |
|---|---:|---|---|
| [Opus](https://caniuse.com/opus) | 93,29 % (+ 4,07 % parcial) | Safari en macOS: solo a partir de macOS 15.4 | Eficiente |
| [AAC](https://caniuse.com/aac) | 95,11 % (+ 2,43 % parcial) | Firefox: solo en un contenedor MP4, si el sistema proporciona el decodificador | Eficiente |
| [MP3](https://caniuse.com/mp3) | 97,54 % | Reproducible en todas partes | Solo como alternativa |

La afirmación del RGESN («Todos los navegadores web son compatibles» con Opus en WebM y AAC en MP4) es, por tanto, cierta con unas pocas excepciones, que se compensan: ofrecer **los dos** cubre la casi totalidad de los navegadores.

Otros dos criterios intervienen en la elección:

- **Las licencias.** Según [MDN](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Audio_codecs), AAC es un formato sujeto a patentes («{{< lang en >}}patent-encumbered{{< /lang >}}»), mientras que las patentes del MP3 han expirado. Opus es libre.
- **Los pódcast.** Un canal RSS solo ofrece en la práctica un archivo por episodio (una única etiqueta `enclosure`), sin alternativa posible. Ahora bien, según sus [requisitos de audio](https://podcasters.apple.com/support/893-audio-requirements), Apple Podcasts solo acepta en los canales RSS «{{< lang en >}}MP3 or AAC formats{{< /lang >}}», y recomienda AAC con insistencia («{{< lang en >}}strongly{{< /lang >}}»). Para el mono, Apple indica de 40 a 80 kbit/s a 22,05 o 24 kHz, sin distinguir la voz de la música. Un pódcast difundido por RSS estará, por tanto, en **AAC**, con Opus como versión principal en el sitio si se desea.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

El [GR491](https://gr491.isit-europe.org/en/) (INR) dedica dos consejos al sonido. El primero, [«¿Está adaptada la definición del sonido?»](https://gr491.isit-europe.org/en/crit.php?id=9-frontend-the-sounds-broadcast-by-the-service-are-c9e848), en la [recomendación n.º 9 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=9), propone una prueba sencilla: «¿Se especifica la calidad de sonido esperada?» Enumera las palancas: «sus duraciones, el número de repeticiones, la calidad del sonido y, por último, el tipo de codificación (códec) utilizado».

El segundo, [«¿Están los CÓDECS de los sonidos comprimidos al máximo?»](https://gr491.isit-europe.org/en/crit.php?id=3-contents-lower-sound-quality-and-sampling-reduce-the-415cb5), que también cita el [criterio 5.4](../5-4_compression-videos/), pide comprobar que la calidad reducida siga siendo «comprensible».

Los dos consejos advierten del coste de la decodificación: ciertos códecs muy comprimidos exigirían «muchos recursos de procesamiento, lo que atenúa fuertemente el beneficio global». En el vídeo, es una cuestión real (véase el [criterio 5.4](../5-4_compression-videos/#complement-codecs-et-decodage-materiel)). En el audio, pesa poco: según [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaCapabilities/decodingInfo), la API Media Capabilities de los navegadores considera que todos los códecs de audio compatibles son eficientes en energía («{{< lang en >}}All supported audio codecs report `powerEfficient` as true{{< /lang >}}»).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene dos fichas etiquetadas «RGESN 5.6». La más directa es [**RWEB 0105: «Adaptar los sonidos a los contextos de escucha»**](https://rweb.greenit.fr/es/fiches/RWEB_0105-adaptar-los-sonidos-a-los-contextos-de-escucha). De ella procede el umbral del RGESN: su principio de validación cuenta las «pistas de audio cuya ratio peso en megabytes/duración en minutos es superior a 1», con un objetivo de **cero**.

La ficha y el RGESN difieren en los códecs. La ficha recomienda el MP3, que el RGESN solo acepta como alternativa. Su principio de validación cuenta como defectos los «códecs de audio propietarios (no libres)», entre ellos AAC, que el RGESN considera eficiente. **Opus**, con una alternativa en **MP3** a 128 kbit/s como máximo, satisface a los dos, salvo en los canales RSS de pódcast, en los que AAC sigue siendo necesario (véase la pestaña [«Formatos y compatibilidad»](#complement-formats-et-compatibilite)).

La ficha [**RWEB 0104: «Codificar sonidos fuera del CMS»**](https://rweb.greenit.fr/es/fiches/RWEB_0104-codificar-sonidos-fuera-del-cms), con una nota de **4/5** en impacto ambiental y **5/5** en prioridad, añade un principio de organización: convertir y optimizar los sonidos antes de ponerlos en línea, porque «un servidor web no está optimizado para (re)codificar archivos de audio».

La segunda ficha etiquetada 5.6, [**RWEB 0108: «Comprimir los documentos»**](https://rweb.greenit.fr/es/fiches/RWEB_0108-comprimir-los-documentos), se refiere a los archivos que se descargan (véase el [criterio 5.4](../5-4_compression-videos/#sources-rweb-greenit)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 5.6 en su sección [**7.2 Vídeos y sonidos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-2-video-and-audio), que también citan los criterios [5.3](../5-3_definition-videos/) a [5.5](../5-5_ecoute-seule/): «Ofrecer audios cuyo modo de compresión sea eficiente y esté adaptado al contenido y al contexto de escucha permite validar el criterio 5.6».

La guía aconseja: «muchas bandas sonoras pueden comprimirse en mp3 con programas como Adobe Audition, el codificador gratuito Lame o incluso sitios gratuitos sin una pérdida notable para el usuario final». Según el RGESN, el MP3 solo es un formato alternativo: Opus o AAC dan un archivo más ligero con la misma calidad.

Añade que «en el sector musical o cinematográfico, será preferible no comprimir los archivos». El consejo es válido para la producción y el archivo, en los que un fichero se volverá a trabajar: MDN recomienda entonces evitar la compresión con pérdida, que se agrava en cada nueva codificación. Para la **difusión**, incluso musical, el RGESN pide, por el contrario, un códec eficiente, en estéreo y con una tasa de bits adaptada.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren el 5.6 en dos fichas. [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), que también cita el [criterio 5.4](../5-4_compression-videos/#sources-w3c-web-sustainability-guidelines), pide utilizar formatos «{{< lang en >}}widely supported, efficient{{< /lang >}}». [**«{{< lang en >}}Reduce data transfer with compression{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) añade, en su criterio de éxito **{{< lang en >}}Media compression{{< /lang >}}**: «{{< lang en >}}Compress media files such as images, video, and audio before uploading anywhere to reduce storage and transfer requirements.{{< /lang >}}» Es la etapa 1 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre): codificar antes de la puesta en línea.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca el criterio 5.6 como **«No aplicable»**: «Sin audio».

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) también lo marcan como **«No aplicable»** (evaluación del 28 de mayo de 2024), sin justificación. Sin embargo, su declaración indica, en el [criterio 5.5](../5-5_ecoute-seule/#plus-loin-retours-dexperience), que sus entrevistas existen «en formato pódcast»: si el servicio ofrece estos episodios, el criterio se aplica.

Tres archivos de audio públicos, procedentes de dos servicios, analizados con `ffprobe` el 20 de octubre de 2026:

| Archivo | Códec | Canales | Tasa de bits | Peso por minuto |
|---|---|---|---:|---:|
| Crónica del pódcast de France Inter [«{{< lang fr >}}Signé Anne Rosencher{{< /lang >}}»](https://radiofrance-podcast.net/podcast09/podcast_34fde451-ca3d-463e-b8b3-fe132776cd78.xml) (3 min 1 s, episodio del 3 de julio de 2026) | AAC | Estéreo | 192 kbit/s | 1,46 MB |
| Versión de audio de una entrevista de 56 min en [Framatube](https://framatube.org/) (PeerTube), archivo para los pódcast | AAC | Estéreo | 109 kbit/s | 0,83 MB |
| La misma entrevista, versión de audio del reproductor HLS | AAC | Estéreo | 129 kbit/s | 0,98 MB |

Todos estos archivos utilizan un códec eficiente según el RGESN: se cumple la condición de códec del medio de prueba. Pero se trata de voz, codificada en estéreo con una tasa de bits pensada para la música:

- **Radio France** supera el umbral de 1 MB por minuto. Sin embargo, el canal RSS anuncia 2 896 000 bytes para este episodio, lo que correspondería a 128 kbit/s; el archivo servido pesa 4 405 209. En AAC mono a 48 kbit/s, dentro de la horquilla de Apple para el mono, la crónica pesaría cuatro veces menos.
- **PeerTube** conserva la tasa de bits de audio del archivo enviado (con un límite de 384 kbit/s) y fuerza el estéreo cuando vuelve a codificar el sonido, como indica un comentario de su [código fuente](https://github.com/Chocobozzz/PeerTube/blob/develop/packages/ffmpeg/src/ffmpeg-default-transcoding-profile.ts) («{{< lang en >}}Force stereo as it causes some issues with HLS playback in Chrome{{< /lang >}}»). El ajuste del audio se hace, por tanto, **antes** del envío, como recomienda la ficha [RWEB 0104](#sources-rweb-greenit). En Opus mono a 24 kbit/s, esta entrevista de 56 minutos pesaría unos 10 MB, frente a 47 y 55 MB.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador

- el [criterio 5.4](../5-4_compression-videos/) (compresión de los vídeos) remite al 5.6 para la pista de sonido de los vídeos: los mismos códecs, la misma elección entre mono y estéreo;
- el [criterio 5.5](../5-5_ecoute-seule/) (solo audio): solo se transfiere la pista de sonido, y su tasa de bits determina la ganancia;
- el [criterio 4.7](../../ux-ui/4-7_choix-sobre-format/) (formato más sobrio): en una conferencia o una entrevista, el audio solo puede sustituir al vídeo;
- el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (pesos y formatos de archivo esperados): un episodio de una hora en MP3 a 128 kbit/s supera los 10 MB, por lo que su peso debe mostrarse antes de la descarga;
- el [criterio 4.1](../../ux-ui/4-1_lecture-automatique/) (reproducción automática): un sonido que no se inicia solo no se descarga para nada.

{{% /tab %}}
{{< /tabs >}}
