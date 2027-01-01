---
weight: 1100
title: "4.11 - Información sobre los pesos y formatos de archivo esperados"
description: "Criterio 4.11 del RGESN: por qué y cómo mostrar el peso y el formato de los archivos que se pueden descargar, y limitar de forma proporcionada los archivos que se suben, antes de cualquier transferencia."
icon: "upload_file"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## ¿Informa el servicio digital al usuario, antes de la transferencia, de los pesos y formatos de archivo esperados?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.11/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.11 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no se basa en una transferencia de archivos cliente/servidor en un formulario |
| **Perfiles implicados** | Diseñador UX/UI, Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.11/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Limitar los intercambios cliente/servidor de archivos voluminosos informando al usuario de los requisitos previos esperados.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

- **Archivos descargados**: indicar con claridad al usuario, como mínimo para los archivos de más de 10 MB y antes de la transferencia, los pesos y los formatos de archivo esperados: un tipo de archivo, un tamaño máximo de imagen, etc.
- **Archivos subidos (o upload)**: no es posible enviar el formulario si no se respetan los requisitos indicados de peso y de formato de archivo. No obstante, el límite establecido debe tener en cuenta todos los usos, incluidos los que requieran el envío de archivos voluminosos, porque bloquear el trámite digital del usuario sería contraproducente. También es importante admitir los nuevos formatos de archivo (ejemplo: imágenes WebP y AVIF además de las imágenes JPEG y PNG) para no imponer al usuario una etapa de conversión contraproducente.

Nota: las limitaciones deberán definirse de forma proporcionada para no generar efectos secundarios negativos en la accesibilidad del servicio, teniendo en cuenta el público objetivo.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si:

- **Archivos descargados**: la información sobre los pesos y formatos de archivo esperados para el servicio se muestra correctamente al usuario antes de la transferencia, como mínimo para los archivos de más de 10 MB. Un medio de prueba puede consistir en comprobar que se muestra antes de la transferencia del archivo con distintos tipos y tamaños de archivos.
- **Archivos subidos o upload**: se aplican limitaciones de peso y de formatos de archivo, y se muestran con claridad al usuario del servicio digital (salvo en situaciones específicas en las que tales limitaciones perjudicarían el uso del servicio).

Controlar la aplicación comprobando que los límites de peso y de formatos de archivo se especifican y después se aplican correctamente al enviar el formulario.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Inventariar los archivos intercambiados**, en los dos sentidos. Por ejemplo, para un servicio ficticio:

| Archivo | Sentido | Peso | Información mostrada antes de la transferencia |
|---|---|---|---|
| Informe anual | descarga | 4,2 MB | «PDF, 4,2 MB» en el enlace |
| Exportación de datos | descarga | hasta 85 MB | peso estimado ([criterio 4.12](../4-12_impacts-fonctionnalites/)) |
| Justificante de domicilio | subida | 5 MB como máximo | formatos aceptados y peso máximo debajo del campo |

**2. Descarga: escribir el peso y el formato en el enlace**, sin petición adicional (véase la pestaña [DSFR](#sources-systeme-de-design-de-letat-dsfr)):

```html
<a href="/docs/informe-anual-2025.pdf" download>
  Descargar el informe anual de 2025
  <span>PDF, 4,2 MB</span>
</a>
```

**3. Subida: anunciar los límites y comprobar después el archivo en cuanto se elige**, antes de cualquier envío:

```html
<label for="justificante">Justificante de domicilio</label>
<p id="justificante-ayuda">
  Formatos aceptados: PDF, JPEG, PNG, WebP o AVIF. Peso máximo: 5 MB.
</p>
<input id="justificante" name="justificante" type="file" required
       accept=".pdf,.jpg,.jpeg,.png,.webp,.avif"
       aria-describedby="justificante-ayuda justificante-error">
<p id="justificante-error"></p>
```

```js
const PESO_MAX = 5 * 1024 * 1024; // 5 MB
const EXTENSIONES = ['pdf', 'jpg', 'jpeg', 'png', 'webp', 'avif'];

const campo = document.querySelector('#justificante');
const error = document.querySelector('#justificante-error');

campo.addEventListener('change', () => {
  const archivo = campo.files[0];
  let mensaje = '';

  if (archivo) {
    const extension = archivo.name.split('.').pop().toLowerCase();
    if (!EXTENSIONES.includes(extension)) {
      mensaje = 'No se acepta este formato. Formatos aceptados: PDF, JPEG, PNG, WebP o AVIF.';
    } else if (archivo.size > PESO_MAX) {
      const peso = (archivo.size / 1024 / 1024).toFixed(1).replace('.', ',');
      mensaje = `Este archivo pesa ${peso} MB. El peso máximo es de 5 MB.`;
    }
  }

  campo.setCustomValidity(mensaje);
  campo.setAttribute('aria-invalid', String(mensaje !== ''));
  error.textContent = mensaje;
});
```

- El texto de ayuda es visible antes de elegir el archivo, como piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) («se muestran con claridad al usuario»), y está vinculado al campo con `aria-describedby`, como en el [criterio 4.10](../4-10_format-saisie/).
- `accept` solo filtra el selector de archivos: el usuario puede elegir «Todos los archivos». Sigue siendo necesaria la comprobación con JavaScript.
- `archivo.size` se conoce desde la selección: un archivo demasiado pesado se señala **antes** de enviarse.
- `setCustomValidity()` hace que el campo no sea válido, de modo que el navegador bloquea el envío: «no es posible enviar el formulario si no se respetan los requisitos [...]». Con `novalidate`, como en la ficha [4.10](../4-10_format-saisie/#complement-mise-en-oeuvre), ya no bloquea nada: hay que añadir el script de esa ficha, que comprueba cada campo en el envío y muestra este mensaje.
- WebP y AVIF figuran en la lista: es la admisión de los «nuevos formatos» que pide el RGESN.

**4. Elegir un límite proporcionado y aplicarlo también en el servidor.** Una foto hecha con un smartphone pesa a menudo varios megabytes: un límite de 1 MB obligaría a muchos usuarios a reducir su foto, la etapa «contraproducente» que el RGESN pide evitar. Si la imagen se muestra después en pequeño, es mejor reducirla automáticamente que rechazarla. El servidor aplica el mismo límite, ya que la comprobación del navegador puede eludirse, por ejemplo con Nginx:

```nginx
client_max_body_size 5m;
```

Comprueba también el **tipo real** del archivo, a partir de su contenido y no de su extensión.

**5. Documentar en la declaración** los archivos afectados y la información mostrada. Por ejemplo: «Los documentos que se pueden descargar indican su formato y su peso en el enlace. La entrega de justificantes anuncia los formatos aceptados y el límite de 5 MB, que se comprueba antes del envío.»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

El criterio 4.11 tiene una correspondencia directa en la [recomendación n.º 7 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) del [GR491](https://gr491.isit-europe.org/en/) (INR), tres de cuyos criterios de la categoría «Transferencias» cubren la subida de archivos:

- [«¿Informa a los usuarios de las restricciones de volumen y formato de los archivos aceptados?»](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-front-end-operations-may-require-file-transfers-between-f3484f), con prioridad **High**, con estas pruebas: «¿Se limitan y se muestran a los usuarios los volúmenes y formatos de los archivos?» y «¿Cuál es el tamaño máximo autorizado?»;
- [«¿Permiten las subidas únicamente la lista de los tipos de archivos autorizados?»](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-files-transferred-by-the-user-generate-f0aaa8);
- [«¿Se redimensionan y se convierten a un formato ligero en el lado del cliente, antes de la transferencia, las imágenes que se van a subir?»](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-image-transfers-introduce-peculiarities-related-to-the-1a93df)

Mostrar los tipos y volúmenes aceptados permite «evitar cargas de transferencia, almacenamientos y tratamientos que estarían condenados al fracaso». Y el coste de un archivo subido no se detiene en su transferencia: «genera tratamientos, flujos de intercambio, espacios de almacenamiento, una redundancia para proteger los datos, copias de seguridad».

El tercer criterio va más lejos que el RGESN: en lugar de rechazar una imagen demasiado pesada, **redimensionarla y convertirla en el navegador** antes del envío. El propio GR491 señala su límite: estos tratamientos «necesitan recursos de procesamiento, espacios de almacenamiento intermedios y crean nuevos archivos».

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 4.11 en su sección [**7.9 Documentos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger), y trata los dos sentidos:

- **Descarga**: «Antes de cualquier descarga por parte del usuario, indicar el peso y el formato del documento.» Para un documento generado, cuyo peso no se conoce antes de la exportación, la guía propone «indicar un peso aproximado (media de las exportaciones, por ejemplo)», un caso que el RGESN no trata.
- **Subida**: «indicar bien los formatos aceptados y el peso máximo autorizado» y «no permitir el envío del formulario si los archivos no corresponden a los requisitos».

La guía propone también, si no se admite WebP, «informar de antemano al usuario de que solo se aceptan los jpeg y png». El RGESN va más lejos: pide **admitir** WebP y AVIF, para evitar al usuario una conversión.

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), que también citan los criterios [4.9](../4-9_requetes-saisie-utilisateur/) y [4.10](../4-10_format-saisie/), da un orden de magnitud concreto en su sección **Documentos**: «Limitar el peso de los archivos subidos: por ejemplo, a 300 KB una foto que se publica en línea.»

{{% /tab %}}

{{% tab tabName="Sistema de diseño del Estado francés (DSFR)" id="Système de design de l'État (DSFR)" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

Para los servicios públicos franceses, el [sistema de diseño del Estado](https://www.systeme-de-design.gouv.fr/) (DSFR, en francés) hace obligatorio mostrar el peso y el formato. Su [variante «enlace de descarga»](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/component/link/_part/doc/design/index.md) pide «Precisar el formato y el peso del archivo de forma sistemática», además de «Anteponer al nombre del documento la mención "Descargar"» e «Indicar el idioma del documento si es distinto del idioma de la página actual».

El DSFR va, por tanto, más lejos que el RGESN: no fija ningún umbral, mientras que el RGESN solo lo exige «como mínimo para los archivos de más de 10 MB». Su código se presenta así:

```html
<a download="true" href="image.jpg" class="fr-link fr-link--download">
  Descargar el documento lorem ipsum
  <span class="fr-link__detail">JPG – 61,88 KB</span>
</a>
```

El DSFR propone también rellenar este detalle automáticamente con el atributo `data-fr-assess-file`. **Punto de atención**: según [su código fuente](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/core/script/assess/assess-file.js), el script envía una petición `HEAD` a cada archivo cada vez que se muestra la página, para una información que no cambia. Es mejor escribir el peso en la página en el momento de la publicación. Además, el antiguo componente «Descarga de archivo» del DSFR está [obsoleto](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/component/download/_part/doc/index.md), en favor de esta variante del componente Enlace.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

La [guía de ecodiseño redactada por Gauthier Roussilhe y su equipo para la ADEME](https://gauthierroussilhe.com/book/ademe/DOCS.html), que también cita el [criterio 4.8](../4-8_polices-caracteres/), dedica una ficha entera a la **gestión de los documentos subidos**, a partir del caso de «Territoires en Transitions». Los asesores suben ahí «documentos de prueba», PDF en un 90 %. La ficha parte de una constatación: «El almacenamiento de los documentos de prueba puede representar a la larga el mayor peso del servicio».

Plantea una regla: «Todos los archivos publicados en línea (subidos) deben comprimirse (sin perder legibilidad)». El equipo midió el efecto en el conjunto de los documentos subidos por una administración local en 4 años (66 documentos):

| | Antes de la compresión | Después de la compresión | Ganancia |
|---|---:|---:|---:|
| PDF (44 documentos) | 132 101 KB | 58 764 KB | 56 % |
| Conjunto (66 documentos) | 143 490 KB | 70 153 KB | 51 % |

Solo se comprimieron los PDF: los demás formatos (XLSX, DOCX, PPTX, JPEG) quedaron idénticos, por lo que toda la ganancia procede de los PDF. Si la compresión queda a cargo de los usuarios, la ficha recomienda explicar el proceso «en el espacio de entrega del servicio». Es el mismo lugar en el que el criterio 4.11 pide mostrar los límites de peso y de formato.

**Punto de atención**: las herramientas que cita la ficha (I Love PDF, AvePDF, SmallPDF) son servicios en línea. Enviarles documentos administrativos plantea una cuestión de protección de datos. Una compresión local (Ghostscript, `qpdf`) o en el servidor evita confiar estos documentos a un tercero.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren la descarga en la ficha [**«{{< lang en >}}Reduce the impact of downloadable and physical documents{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-impact-of-downloadable-and-physical-documents), criterio de éxito «{{< lang en >}}Labels and choice{{< /lang >}}»:

- «{{< lang en >}}Show users the document name, format, size, and a short summary before download.{{< /lang >}}»
- «{{< lang en >}}Let users choose the most suitable format and language.{{< /lang >}}»

El W3C añade el **nombre** del documento y un **breve resumen**, que a menudo permite saber si se necesita el documento antes de descargarlo. Recomienda también ofrecer varios formatos, por ejemplo una versión HTML junto al PDF.

Para la subida, la ficha [**«{{< lang en >}}Reduce data transfer with compression{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) pide «{{< lang en >}}Compress media files such as images, video, and audio before uploading anywhere{{< /lang >}}», en el mismo sentido que el tercer criterio citado en la pestaña [GR491](#sources-inr-gr491).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca este criterio como **«Validado»** en cuanto a la descarga: «El usuario puede descargar el archivo de Word correspondiente a la ordenanza. Se indican el peso máximo y el formato.» La ordenanza se genera bajo demanda, y su peso exacto no se conoce de antemano: indicar un peso **máximo** responde al caso de los documentos generados, para el que Designers Éthiques propone un peso aproximado.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) también lo marca como **«Validado»**, reconociendo un límite: «El servicio digital limita los formatos para la subida de archivos adjuntos, en el lado del cliente. Pero la información al usuario no es directa en el formulario.» El peso se limita a 3 MB, y se avisa al usuario si su archivo es demasiado pesado. Así, solo descubre los límites después de elegir su archivo, cuando el medio de prueba pide que se «muestren con claridad» antes de la transferencia. Bastaría una línea de texto de ayuda debajo del campo para corregir este punto.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo validan: «Hemos adoptado la costumbre de indicar el peso y el formato de todos los archivos que el usuario podría descargar» (evaluación del 28 de mayo de 2024). La justificación solo trata de la descarga, sin un ejemplo verificable.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«En curso de validación»**, con esta única justificación: «Por probar en páginas que ofrezcan al usuario transferir o descargar archivos.» La evaluación, por tanto, todavía no se ha hecho.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

- el [criterio 4.10](../4-10_format-saisie/) (formato de entrada esperado): la misma lógica, aplicada a los archivos. Un texto rechazado cuesta unos kilobytes; un archivo rechazado tras el envío, varios megabytes;
- el [criterio 4.7](../4-7_choix-sobre-format/) (formato más sobrio): el 4.7 elige el formato y el 4.11 anuncia su peso;
- el [criterio 4.12](../4-12_impacts-fonctionnalites/) (funcionalidades de gran impacto): la misma información, para una exportación o un vídeo en alta calidad;
- el [criterio 5.7](../../contenus/5-7_format-documents/) (formato de los documentos): la compresión de los propios documentos, con la ficha [RWEB 0109: «Optimizar los PDF»](https://rweb.greenit.fr/es/fiches/RWEB_0109-optimizar-los-pdf).

{{% /tab %}}
{{< /tabs >}}
