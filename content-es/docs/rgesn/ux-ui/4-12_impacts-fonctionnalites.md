---
weight: 1200
title: "4.12 - Información sobre las funcionalidades de gran impacto ambiental"
description: "Criterio 4.12 del RGESN: cómo identificar las funcionalidades más costosas de un servicio (vídeo de alta calidad, exportación, descarga grande) e informar de ello al usuario antes de que las utilice, con equivalencias con fuente."
icon: "eco"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Indica el servicio digital al usuario que el uso de una funcionalidad tiene impactos ambientales importantes?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.12/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.12 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no incluye una IHM |
| **Perfiles implicados** | Diseñador UX/UI, Desarrollador, Arquitecto de software, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.12/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Hacer visibles para el usuario los impactos ambientales de las acciones más costosas. Informar de antemano a los usuarios de los impactos ambientales antes del uso de una funcionalidad, cuando esta sea más costosa en comparación con el resto del servicio.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Para cada funcionalidad del servicio que se considere que tiene impactos ambientales importantes, mostrar una información previa al usuario. Por ejemplo, para cada archivo que se pueda descargar, vídeo en «alta calidad» o elemento multimedia consultado que consuma muchos recursos, o para un procesamiento largo, como una exportación de datos, se muestra previamente al usuario una información relativa al peso del archivo o al tiempo necesario para la operación. Ofrecer, si es posible, una funcionalidad sustitutiva con un menor impacto (por ejemplo: modo «solo audio» en lugar de la visualización de un vídeo de «alta calidad», véase el criterio 5.5).

En caso de que sea posible añadir una información sobre equivalencias en impactos ambientales, procurar precisar la fuente y la metodología, y favorecer un enfoque multicriterio (no solo en equivalente de CO2). El análisis de impacto descrito en el criterio 1.5 puede permitir identificar las funcionalidades con un peso ambiental significativo.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Controlar la aplicación comprobando que las funcionalidades con un impacto ambiental significativo se identifican y se señalan al usuario. Este examen debe documentarse y poder ser auditado por un tercero: dar cuenta de él, si es posible, en la declaración de ecodiseño.

El criterio se valida si el servicio no incluye funcionalidades con un impacto ambiental significativo o si la información relativa a los impactos ambientales se muestra correctamente para las funcionalidades específicas identificadas como generadoras de consecuencias significativas en términos de consumo de ancho de banda, de energía o de recursos informáticos. No es obligatorio añadir una equivalencia con indicadores ambientales en la información mostrada al usuario para validar el criterio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Identificar las funcionalidades afectadas.** Los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) exigen que este examen pueda «documentarse y [...] ser auditado por un tercero». Basta una simple tabla, publicada si es posible en la declaración de ecodiseño. Por ejemplo, para un servicio ficticio:

| Funcionalidad | Orden de magnitud | ¿Se señala? | Alternativa ofrecida |
|---|---|---|---|
| Consulta de una página | ~1 MB | No (referencia) | — |
| Vídeo de una conferencia en 1080p | del orden de 1 GB por hora | Sí | Versión 480p, solo audio, transcripción |
| Exportación completa de los datos | variable, hasta 100 MB | Sí | Exportación filtrada por periodo |

Las funcionalidades que hay que señalar son las que se apartan claramente del uso habitual del servicio. El [análisis de impacto del criterio 1.5](../../strategie/1-5_objectifs-environnementaux/) o una simple observación de la pestaña **Red** de las herramientas de desarrollo permite detectarlas.

**2. Informar antes de la acción y ofrecer una alternativa.** Para un vídeo:

```html
<figure>
  <video controls preload="none" poster="conferencia.jpg">
    <source src="conferencia-480p.mp4" type="video/mp4">
  </video>
  <figcaption>
    Conferencia inaugural (1 h 12 min), vídeo 480p, unos 350 MB.
    <a href="conferencia.mp3">Solo escuchar (MP3, unos 70 MB)</a> ·
    <a href="conferencia-transcripcion.html">Leer la transcripción</a>
  </figcaption>
</figure>
```

- **`preload="none"`**: no se descarga nada antes de que el usuario inicie la reproducción, de modo que la información mostrada precede realmente a la transferencia.
- **Peso estimado**: para un vídeo o un archivo de audio, peso ≈ tasa de bits × duración. Un vídeo codificado a unos 650 kbit/s pesa unos 350 MB para 1 h 12 min; un MP3 a 128 kbit/s, unos 70 MB.
- **Alternativas**: el modo «solo audio» que cita el RGESN, y la transcripción, que es también una exigencia de accesibilidad y cuya diferencia de peso con el vídeo recuerda el [criterio 4.7](../4-7_choix-sobre-format/).

Para una exportación:

```html
<button type="button" aria-describedby="export-info">
  Exportar todos los datos (CSV)
</button>
<p id="export-info">
  Archivo de unos 85 MB, preparación estimada en 2 minutos.
  Para un archivo más ligero, filtre antes el periodo que desea exportar.
</p>
```

El peso anunciado puede calcularse a partir del número de líneas que se exportan o, como propone [Designers Éthiques](#sources-designers-ethiques), a partir de la media de las exportaciones anteriores. El atributo `aria-describedby` hace que los lectores de pantalla lean la información antes de activar el botón.

**3. Documentar en la declaración** la tabla de la etapa 1 y la información mostrada para cada funcionalidad. Por ejemplo: «Se señalan dos funcionalidades: el vídeo de la conferencia (peso anunciado, versiones de audio y texto ofrecidas) y la exportación completa (peso estimado, exportación filtrada ofrecida). El examen se repite con cada nueva funcionalidad.»

{{% /tab %}}

{{% tab tabName="Equivalencias: fuentes y metodología" id="Équivalences : sources et méthodologie" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Diseñador UX/UI

Mostrar una equivalencia ambiental («esta visualización equivale a X km en coche») es **opcional** para validar el criterio. Si se hace, el RGESN plantea dos exigencias: precisar **la fuente y la metodología**, y dar preferencia a un **enfoque multicriterio**, no solo al equivalente de CO2.

**Por qué importan la fuente y la metodología.** El streaming de vídeo da un ejemplo conocido. En 2019, los medios de comunicación difundieron ampliamente una cifra extraída de un informe del Shift Project: 1,6 kg de CO2 por media hora de Netflix. En [un análisis publicado en diciembre de 2020](https://www.iea.org/commentaries/the-carbon-footprint-of-streaming-video-fact-checking-the-headlines), la Agencia Internacional de la Energía (AIE) estima la hora de streaming en unos **36 g de CO2** en 2019, es decir, que la cifra inicial era **unas 90 veces demasiado elevada**. La AIE señala también que el propio Shift Project había corregido en junio de 2020 un error de conversión entre bits y bytes, que dividía su estimación por ocho. Una cifra sin fuente ni metodología no permite detectar este tipo de desviaciones.

**Una fuente pública francesa.** La ADEME ofrece en [Impact CO2](https://impactco2.fr/outils/usagenumerique) (en francés) una calculadora de impacto de los usos digitales (streaming, videoconferencia, correos electrónicos) que cita su fuente, la [Base Empreinte](https://base-empreinte.ademe.fr/) de la ADEME. Cumple, por tanto, la primera exigencia. No cumple la segunda: solo muestra un indicador, las emisiones en CO2e.

**Un enfoque multicriterio.** El [criterio 1.5](../../strategie/1-5_objectifs-environnementaux/) cita los indicadores que hay que considerar en prioridad: el consumo de energía primaria, las emisiones de gases de efecto invernadero, el consumo de agua azul y el agotamiento de los recursos abióticos (metales y minerales). En lo digital, la mayor parte del impacto procede a menudo de la fabricación de los dispositivos. Una información limitada al CO2 del uso puede dar, por tanto, una imagen muy parcial.

En la práctica, el **peso** de un archivo y la **duración** de un procesamiento siguen siendo las informaciones más fiables que se pueden mostrar. Se miden directamente, el usuario puede comprobarlas y no dependen de ningún factor de emisión. Una equivalencia solo tiene interés si se apoya en una metodología pública y citada.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Diseñador UX/UI, Responsable de RSE/sostenibilidad digital

El criterio 4.12 coincide con la [recomendación n.º 2 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=2) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Sensibilizar a las partes interesadas internas y externas sobre la tecnología digital responsable». Dos de sus criterios, clasificados como «Consejo», tratan de la información al usuario:

- [«¿Ha implantado un sistema de presentación del seguimiento de los impactos ambientales, para la explotación del servicio y para cada usuario?»](https://gr491.isit-europe.org/en/crit.php?id=2-uxui-user-engagement-will-encourage-yielding-to-the-0eee66). Una de sus pruebas retoma casi palabra por palabra el ejemplo del RGESN: «¿Se indica sistemáticamente el peso de los archivos que se pueden descargar para sensibilizar sobre el impacto de la funcionalidad?»
- [«Para que los usuarios puedan ser actores de la reducción de sus impactos, ¿tienen acceso a referencias que los inviten a prácticas de tecnología digital responsable?»](https://gr491.isit-europe.org/en/crit.php?id=2-uxui-users-posture-remains-one-of-the-points-1d7f84). Sus pruebas preguntan si «¿permiten unas soluciones alternativas responsables priorizar las decisiones de los usuarios?», el equivalente de la «funcionalidad sustitutiva» del RGESN.

Las precisiones de este segundo criterio explican por qué importa informar al usuario: «la práctica del usuario puede tanto multiplicar los efectos positivos como reducirlos en proporciones importantes».

El GR491 propone también dispositivos más ambiciosos que el RGESN: un «contador ecológico», un «contador del consumo eléctrico [...] por sesión». Deben manejarse con precaución. Un contador permanente es a su vez una funcionalidad, que consume recursos. Y un consumo eléctrico atribuido a una sesión se basa forzosamente en una estimación, cuya fuente y metodología habrá que precisar (véase la pestaña [«Equivalencias»](#complement-equivalences-sources-et-methodologie)). El RGESN se limita deliberadamente a las funcionalidades **significativamente más costosas** que el resto del servicio.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

El recurso de Designers Éthiques [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), que también citan los criterios [4.9](../4-9_requetes-saisie-utilisateur/) a [4.11](../4-11_poids-formats-fichiers/), da tres ejemplos concretos de funcionalidades afectadas en su sección **Interacciones**: «Indicar al usuario cuándo una funcionalidad tiene impactos ambientales importantes (p. ej.: visualización de un vídeo en alta definición, exportación de un gran volumen de datos, búsqueda en una gran base de datos…). Si se citan, por ejemplo, equivalencias en impactos ambientales, citar las fuentes y la metodología de cálculo.»

El RGESN no cita el tercer ejemplo, la búsqueda en una gran base de datos. Recuerda que una funcionalidad costosa no transfiere forzosamente muchos datos: su coste puede situarse en el servidor, en el procesamiento, sin nada visible en el peso de la página.

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services), en su sección [**7.9 Documentos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger), cita **explícitamente** el criterio 4.12 a propósito de las exportaciones: «si la potencia necesaria para exportar es importante o si el archivo resultante va a tener un peso considerable, indicar de antemano al usuario que el uso de esta funcionalidad va a generar un impacto ambiental relativamente nada desdeñable». Para un documento generado cuyo peso no se conoce de antemano, propone «indicar un peso aproximado (media de las exportaciones, por ejemplo)».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren el caso más habitual, el de los elementos multimedia, en la ficha [**«{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), que también citan los criterios [4.6](../4-6_contenu-porteur-information/) y [4.7](../4-7_choix-sobre-format/). Su criterio de éxito «{{< lang en >}}User-controlled media{{< /lang >}}» pide:

- «{{< lang en >}}Inform users about media length, format, and expected data use.{{< /lang >}}»
- «{{< lang en >}}Provide the option to disable data-intensive media or offer lower-bandwidth alternatives.{{< /lang >}}»

Estas dos frases corresponden a los dos aspectos de la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN: informar antes del uso (duración, formato, volumen de datos) y ofrecer después una alternativa más sobria. El W3C habla de volumen de datos («{{< lang en >}}expected data use{{< /lang >}}») y no de impacto ambiental. Es la información más fácil de calcular y de comprobar, y es también la que el RGESN cita en primer lugar («una información relativa al peso del archivo»).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca este criterio como **«Validado»** por la primera vía que prevé el medio de prueba, la ausencia de funcionalidades afectadas: «El servicio no contiene ninguna funcionalidad con un impacto ambiental significativo en comparación con otras: ni vídeos u otros elementos multimedia de alto consumo ni descargas con un peso elevado.» La justificación nombra las categorías examinadas (vídeo, multimedia, descargas) y razona por comparación, lo que permite que un tercero la compruebe.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) también lo marca como **«Validado»**: «No se ha detectado ninguna funcionalidad con un impacto ambiental significativo, salvo los procesos por lotes que [se] ejecutan sin relación con el uso del producto.» El examen detectó una partida costosa, los procesos por lotes, pero la descartó porque ningún usuario los activa. Es coherente con el 4.12, que trata de la información **antes del uso** de una funcionalidad; mencionarlo hace que el examen sea más transparente.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo marcan como **«No aplicable»**: «Como no tenemos funcionalidades con impactos ambientales importantes, este criterio no es aplicable» (evaluación del 28 de mayo de 2024). Sin embargo, el criterio solo es «N/A» para un servicio sin interfaz: en ausencia de funcionalidades afectadas, el medio de prueba prevé marcarlo como **«Validado»**, como hace DiaLog.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«En curso de validación»**: «Esta información todavía no está integrada.» La declaración no dice qué funcionalidades están afectadas; sus vídeos de YouTube integrados son una candidata.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

- el [criterio 4.11](../4-11_poids-formats-fichiers/) (pesos y formatos de archivo esperados): el 4.11 pide el peso de todos los archivos de más de 10 MB y el 4.12, una información antes de cualquier **funcionalidad** costosa, incluso sin archivo (vídeo, procesamiento largo). Para un archivo grande, una sola información, el peso, responde a ambos;
- el [criterio 1.5](../../strategie/1-5_objectifs-environnementaux/) (objetivos ambientales), cuyo análisis de impacto «puede permitir identificar las funcionalidades con un peso ambiental significativo»;
- el [criterio 5.5](../../contenus/5-5_ecoute-seule/) (modo «solo audio» para los vídeos), el ejemplo típico de «funcionalidad sustitutiva»;
- el [criterio 4.15](../4-15_controle-usages/) (control de los usos): una información sobre el conjunto del servicio y un modo sobrio que se aplica en todas partes, y no caso por caso.

{{% /tab %}}
{{< /tabs >}}
