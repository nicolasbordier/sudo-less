---
weight: 700
title: "5.7 - Formato de archivo adaptado a cada documento"
description: "Criterio 5.7 del RGESN: elegir el formato adaptado al uso (HTML, PDF, vectorial), comprimir los documentos en origen sin perder su accesibilidad y documentar la estrategia de compresión."
icon: "description"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un formato de archivo adaptado al contenido y al contexto de utilización para cada documento?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Contenidos |
| **Criterio** | 5.7 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no se basa en el uso de archivos |
| **Perfiles implicados** | Desarrollador, Responsable de TI |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.7/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir el peso de los archivos que descargan los usuarios.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Definir los parámetros de compresión de los documentos para generar archivos de tamaño reducido.

Tener en cuenta las necesidades específicas del contenido y del contexto de utilización para determinar el formato de archivo más adecuado. Por ejemplo, utilizar una imagen vectorial si es más pertinente que una imagen matricial (o imagen de mapa de bits), constituida por píxeles.

Recurrir, en particular, a un formato de archivo optimizado para la visualización en línea cuando el documento esté destinado a consultarse en línea.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Evaluar el peso del documento en función de su contenido. El criterio se valida si los documentos utilizados para el funcionamiento del servicio digital están comprimidos para reducir su peso y adaptarse al contexto de visualización, de utilización, y a su contenido. La estrategia de compresión de los documentos debe estar documentada y poder ser auditada por un tercero, por ejemplo detallándola en la declaración de ecodiseño del servicio digital.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador

**1. Elegir el formato según el uso**, antes de comprimir:

| Uso del documento | Formato preferible | Por qué |
|---|---|---|
| Se lee en línea (guía, noticia, informe) | Página HTML, PDF como opción | Adaptable, accesible, indexada, se actualiza sin un nuevo archivo |
| Se imprime, se rellena o se firma (formulario, contrato) | PDF etiquetado y linealizado | Maquetación fija, accesible si está etiquetado |
| Datos (tabla de cifras) | CSV u ODS | Reutilizable, mucho más ligero que una tabla en PDF |
| Esquema, logotipo, ilustración sencilla | Vectorial (SVG, formas del procesador de textos) | Unos cientos de bytes, nítido en todos los tamaños |

**2. Ajustar la compresión al exportar**, en la herramienta que produce el documento. Con LibreOffice, en la línea de comandos (probado con LibreOffice 26.2):

```bash
soffice --headless --convert-to 'pdf:writer_pdf_Export:{
  "UseTaggedPDF":{"type":"boolean","value":"true"},
  "ReduceImageResolution":{"type":"boolean","value":"true"},
  "MaxImageResolution":{"type":"long","value":"150"},
  "Quality":{"type":"long","value":"75"}}' informe.odt
```

- **`UseTaggedPDF`** produce un PDF etiquetado y, por tanto, accesible. Ya es el valor por defecto de LibreOffice 26.2.
- **`MaxImageResolution`** reduce las imágenes a 150 ppi, en lugar de los 300 por defecto. Bastan 150 ppi en pantalla y para una impresión corriente; 300 ppi solo se justifican para una impresión cuidada.
- **`Quality`** ajusta la compresión JPEG de las fotos (90 por defecto).

En un documento de prueba que contiene una imagen a página completa, estos ajustes hacen pasar el PDF de 136 KB a 63 KB, y sigue etiquetado. En la interfaz, las mismas opciones se encuentran en **Archivo > Exportar a PDF**. En Word, la resolución de las imágenes se ajusta en **Archivo > Opciones > Avanzadas**, sección «Tamaño y calidad de la imagen»; según [Microsoft](https://support.microsoft.com/fr-fr/office/r%C3%A9duire-la-taille-de-fichier-de-vos-images-dans-microsoft-office-8db7211c-d958-457c-babd-194109eb9535), la resolución de imagen por defecto en Microsoft 365 es de 220 ppi.

**3. Optimizar y linealizar sin pérdida** con [qpdf](https://qpdf.readthedocs.io/), un programa libre:

```bash
qpdf --linearize --object-streams=generate --recompress-flate informe.pdf informe-web.pdf
```

`--linearize` organiza el archivo para la visualización en línea; `--object-streams=generate` y `--recompress-flate` comprimen mejor su estructura interna. Las imágenes, el texto y el etiquetado no cambian (−16 % en el PDF del RGESN).

**4. Controlar** con `pdfinfo` y `pdfimages`, del paquete libre Poppler:

```bash
pdfinfo informe-web.pdf | grep -E 'Tagged|Optimized|File size'
pdfimages -list informe-web.pdf
```

`Tagged: yes` confirma que se conserva el etiquetado y `Optimized: yes`, que el archivo está linealizado. La columna `x-ppi` de `pdfimages` señala las imágenes de resolución excesiva; si una misma imagen aparece en varias líneas con el mismo número de objeto, solo se almacena una vez.

**5. Ofrecer un enlace en lugar de un documento integrado** (ficha [RWEB 0033](#sources-rweb-greenit), [W3C](#sources-w3c-web-sustainability-guidelines)): sin `<iframe>` ni `<embed>` que descarguen el PDF cada vez que se muestra la página. El enlace indica el formato y el peso (véase el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/)), y el navegador abre el PDF en su propio visor si el usuario hace clic.

**6. Documentar en la declaración** la estrategia, como exige el medio de prueba («documentada y poder ser auditada por un tercero»). Por ejemplo: «Los contenidos destinados a la lectura en línea se publican en HTML. Los PDF se exportan desde LibreOffice, etiquetados, con imágenes limitadas a 150 ppi y una calidad JPEG de 75, y se linealizan después con qpdf. Los datos numéricos se ofrecen en CSV.»

{{% /tab %}}

{{% tab tabName="Compresión y accesibilidad" id="Compression et accessibilité" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Para comparar las herramientas, el propio PDF del RGESN ([versión de mayo de 2024](https://ecoresponsable.numerique.gouv.fr/docs/2024/rgesn-mai2024/referentiel_general_ecoconception_des_services_numeriques_version_2024.pdf), en francés, 131 páginas, producido con Word 2019) se procesó el 20 de octubre de 2026 con Ghostscript 10.06 y qpdf 12.4:

| Tratamiento | Peso | Ganancia | Etiquetado (accesible) | Linealizado (visualización rápida) |
|---|---:|---:|---|---|
| Original | 4,18 MB | — | Sí | No |
| Ghostscript, ajuste `/printer` | 3,85 MB | 8 % | **No** | Sí |
| Ghostscript, ajuste `/ebook` | 3,82 MB | 9 % | **No** | Sí |
| Ghostscript, ajuste `/screen` | 1,84 MB | 56 % | **No** | Sí |
| qpdf, sin pérdida | 3,49 MB | 16 % | Sí | Sí |

Tres constataciones:

- **Ghostscript suprime el etiquetado.** Los tres ajustes producen un PDF sin etiquetar: desaparece la estructura que permite a un lector de pantalla leer en orden los títulos, las listas y las tablas. Para un servicio público, sujeto al RGAA (norma francesa de accesibilidad), es una regresión.
- **La compresión fuerte degrada las imágenes.** El ajuste `/screen` divide el peso entre dos reduciendo las imágenes a 72 ppi: se vuelven borrosas y con ruido en cuanto se amplían. Los ajustes `/ebook` y `/printer` ganan poco, porque las imágenes de este documento, a 200 ppi, ya están cerca de su objetivo.
- **qpdf optimiza sin pérdida.** Reorganiza el archivo, comprime mejor su estructura interna y lo linealiza, sin tocar las imágenes ni el etiquetado.

La lección: la compresión de las imágenes se ajusta **en origen**, en el momento de exportar desde el procesador de textos, que produce un PDF etiquetado. Una herramienta que reescribe todo el PDF solo debe emplearse en un documento cuya accesibilidad se compruebe después.

**Linealizado** designa un PDF organizado para la visualización en línea («{{< lang en >}}Fast Web View{{< /lang >}}», «Vista rápida en Web»): la primera página puede mostrarse antes de que termine la descarga. Es el sentido del «formato de archivo optimizado para la visualización en línea» del RGESN, cuando el documento sigue siendo un PDF.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

El [GR491](https://gr491.isit-europe.org/en/) (INR) dedica al tema un criterio **imprescindible** de la [recomendación n.º 5 de la familia Contenidos](https://gr491.isit-europe.org/en/?famille=contents&num_reco=5), con prioridad **High**: [«¿Están comprimidos, optimizados y accesibles los documentos que se pueden descargar?»](https://gr491.isit-europe.org/en/crit.php?id=5-contents-the-documents-available-to-the-user-in-f4269e) Sus pruebas: «¿Están comprimidos todos sus documentos?» y «¿Conoce el usuario los tamaños y formatos de los archivos antes de su operación de descarga?» Su regla de evaluación da un indicador sencillo: «Documentos comprimidos / Documentos disponibles».

La palabra **accesibles** importa. Una compresión mal elegida puede suprimir el etiquetado que hace que un lector de pantalla pueda leer un PDF (véase la pestaña [«Compresión y accesibilidad»](#complement-compression-et-accessibilite)).

El consejo [«En el caso de un documento largo de tipo PDF, ¿es posible descargarlo capítulo por capítulo?»](https://gr491.isit-europe.org/en/crit.php?id=5-contents-large-documents-are-rarely-read-completely-by-5e881c) parte de una constatación: «Los usuarios rara vez leen íntegramente los documentos voluminosos o, al menos, de una sola vez.» Sus pruebas plantean las preguntas adecuadas antes de producir un archivo:

- «¿A partir de qué volumen ofrece una carga segmentada?»
- «¿Es indispensable un archivo descargable y es la mejor solución para el usuario, en comparación con una versión en línea?»
- «¿Está disponible una función de vista previa o de visualización en el navegador?»

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene dos fichas etiquetadas explícitamente «RGESN 5.7».

[**RWEB 0109: «Optimizar los PDF»**](https://rweb.greenit.fr/es/fiches/RWEB_0109-optimizar-los-pdf) pide comprobar, antes de la puesta en línea, la «tasa de muestreo y de compresión de las imágenes, fuentes incorporadas, resolución». Para un informe anual, recomienda imágenes «fuertemente comprimidas y con una resolución máxima de 72 dpi», «incluir solo las fuentes principales» y dividir el informe en capítulos. El valor de 72 dpi es válido para un documento que se lee en pantalla. Para un documento destinado a imprimirse, es demasiado bajo: es ahí donde el RGESN pide adaptarse al «contexto de utilización» (véase la pestaña [«Compresión y accesibilidad»](#complement-compression-et-accessibilite)).

[**RWEB 0033: «No mostrar documentos dentro de las páginas»**](https://rweb.greenit.fr/es/fiches/RWEB_0033-no-mostrar-documentos-dentro-de-las-paginas) parte de una constatación sencilla: «En cada consulta de la página, el archivo se descarga para mostrarse». Recomienda un enlace de descarga, «para que solo lo descarguen los usuarios interesados». Su principio de validación: **ningún** documento mostrado dentro de un contenido.

La ficha [**RWEB 0108: «Comprimir los documentos»**](https://rweb.greenit.fr/es/fiches/RWEB_0108-comprimir-los-documentos), que también cita el [criterio 5.4](../5-4_compression-videos/), propone comprimir los documentos en ZIP, «salvo si la compresión no aporta una ganancia evidente». Está vinculada a los criterios [5.2](../5-2_compression-images/), 5.4 y [5.6](../5-6_compression-audio/), no al 5.7. En el propio PDF del RGESN, un archivo ZIP permite ahorrar un 32 %; pero el usuario tiene que descomprimirlo antes de leer el documento, que el navegador ya no muestra directamente. Sigue siendo preferible optimizar el propio PDF.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 5.7 en su sección [**7.9 Documentos**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger), que también cita el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/) para la indicación del peso: «Comprimir los documentos y elegir el formato de archivo adaptado al uso permite validar el criterio 5.7».

Sobre la compresión, la guía pide evitar «el exceso de calidad de los documentos que se descargan» y recuerda que «en PowerPoint o Keynote, existe una opción para comprimir y reducir el tamaño de las imágenes y del archivo». Cita también el servicio en línea iLovePDF para comprimir los PDF. Como señala el criterio 4.11, enviar un documento a un servicio en línea plantea una cuestión de protección de datos; las herramientas locales de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre) la evitan.

Sobre el formato, la guía retoma el análisis de [Praticable](https://praticable.fr/publications/le-probleme-des-etudes) (en francés) sobre «el pdf, ese formato de cartón»: un PDF es «No adaptable y, por tanto, poco cómodo de leer en móvil», «Poco accesible», «No indexado» y plantea una «Dificultad para actualizarlo». De ahí dos consejos:

- **Proporcionar un resumen** en la página, para evitar una descarga innecesaria;
- **Ofrecer varias versiones** de un mismo documento. La guía da el ejemplo de un informe de GreenIT.fr que se ofrece en PDF completo, en página HTML, en síntesis y en infografía.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador

La ficha [**«{{< lang en >}}Reduce the impact of downloadable and physical documents{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-impact-of-downloadable-and-physical-documents) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026), que también cita el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/) para la indicación del peso, cubre además lo esencial del criterio 5.7:

- **{{< lang en >}}Optimized documents{{< /lang >}}**: «{{< lang en >}}Optimize and compress downloadable documents, provide them in accessible formats that suit different user needs, and choose open, widely supported formats (such as HTML) over proprietary file formats.{{< /lang >}}»
- **{{< lang en >}}Optimized delivery{{< /lang >}}**: «{{< lang en >}}When a document is reused, generate and store it once on the server so it can be reused efficiently{{< /lang >}}».
- **{{< lang en >}}Labels and choice{{< /lang >}}**: «{{< lang en >}}Avoid embedding documents directly in pages; instead provide download or browser-view links.{{< /lang >}}»

El primer punto asocia, como el GR491, compresión y **accesibilidad**, y cita HTML como formato de referencia: es el «formato de archivo optimizado para la visualización en línea» del RGESN. El segundo se refiere a los documentos generados bajo demanda (certificados, exportaciones): producirlos una vez y conservarlos, en lugar de volver a generarlos en cada descarga. El tercero corresponde a la etapa 5 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

**El propio marco.** El PDF del RGESN (mayo de 2024, 4,18 MB) ilustra la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) de su criterio 5.7. Según `pdfimages`, sus 11 imágenes a página completa a 200 ppi pesan por sí solas 2,19 MB, es decir, **más de la mitad del archivo**. Las páginas de capítulo, un triángulo en degradado y un texto corto, están guardadas como fotos JPEG de 1654 × 2338 píxeles (146 KB en el caso de la página «Contenidos»). El mismo triángulo, dibujado en SVG, cabe en **420 bytes**, y el texto sigue siendo texto. Es exactamente el ejemplo del RGESN: «utilizar una imagen vectorial si es más pertinente que una imagen matricial».

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca el criterio como **«Validado»**: «Estrategia de compresión de los documentos: el archivo de Word que el usuario puede exportar es ligero (por debajo de 100 KB)». La declaración da el resultado, no la estrategia en sí (formato, ajustes, herramientas), que según el medio de prueba debe «poder ser auditada por un tercero». El PDF de la declaración, comprimido con iLovePDF según sus metadatos, pesa 185 KB para 13 páginas, pero no está etiquetado.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) lo marca como **«No validado»**: «El producto genera informes en formato PDF de poco peso. Pero todavía no se ha definido ninguna estrategia.» No bastan unos archivos ligeros: el medio de prueba pide una estrategia documentada.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo marcan como **«No aplicable»** (evaluación del 28 de mayo de 2024), aunque validan el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/#plus-loin-retours-dexperience) mostrando el peso de sus archivos descargables. El criterio solo sería «N/A» si el servicio no ofreciera ningún archivo.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador

- el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (pesos y formatos de archivo esperados): el 4.11 pide **anunciar** el peso y el formato y el 5.7, **reducirlos**. El 4.11 presenta también la compresión de los PDF **subidos** por los usuarios, con el caso medido de Territoires en Transitions;
- el [criterio 4.7](../../ux-ui/4-7_choix-sobre-format/) (formato más sobrio): antes de elegir el formato de un archivo, preguntarse si hace falta un archivo;
- los criterios [5.1](../5-1_format-images/) y [5.2](../5-2_compression-images/) (formato y compresión de las imágenes): las imágenes de un documento obedecen a las mismas reglas que las de una página, vectorial cuando es posible y resolución adaptada a la visualización;
- el [criterio 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (funcionalidades de gran impacto): una exportación de documento generada bajo demanda es una de ellas;
- el [criterio 5.8](../5-8_archivage-suppression/) (archivo y supresión de los contenidos): el documento más ligero sigue siendo el que se retiró cuando dejó de ser útil.

{{% /tab %}}
{{< /tabs >}}
