---
weight: 100
title: "Contribuir"
description: "Cómo contribuir a sudo-less.dev: informar de un error, proponer un caso práctico o una herramienta, mejorar una ficha."
icon: "handshake"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

**sudo-less.dev** es un proyecto de código abierto y las contribuciones son bienvenidas. Puede:

- **Informar de un error, de un enlace roto o de un problema de accesibilidad** mediante una issue: la página [Informar de un problema](../signaler-un-probleme/) explica cómo hacerlo.
- **Proponer un caso práctico o una herramienta que falte** mediante una [pull request](https://github.com/nicolasbordier/sudo-less/pulls).
- **Mejorar una ficha existente**: precisar una puesta en práctica, corregir una fuente, añadir un ejemplo real.

---

## Revisión de las contribuciones {id="relecture-des-contributions"}

La persona que mantiene el proyecto revisa cada contribución antes de integrarla, al igual que cada uno de sus propios commits. La revisión comprueba en particular:

- **el contenido**: las fuentes se citan y se fechan; cada medición indica su fecha, su herramienta y sus condiciones; los ejemplos medidos se refieren a servicios externos, no a este sitio; una ficha se lee en 10 minutos como máximo;
- **el código**: ningún servicio de terceros, fuente tipográfica ni biblioteca nuevos sin justificación; se comparan el peso y el número de peticiones de las páginas afectadas antes y después del cambio; un recurso solo se carga si sirve para algo;
- **la accesibilidad**: las citas se escriben entre comillas «», que la publicación convierte en citas HTML; en las páginas en francés, los pasajes en inglés, citas incluidas, se rodean con el shortcode `{{</* lang en */>}}…{{</* /lang */>}}`, para que un lector de pantalla los pronuncie en inglés; los nombres propios, como los de las herramientas, no lo necesitan. En una página traducida, los títulos que se dejan en francés se rodean con `{{</* lang fr */>}}…{{</* /lang */>}}`. Los pasos numerados de una ficha empiezan por `**1. …**`, `**2. …**`: la publicación los convierte en una lista. La primera columna de una tabla nombra lo que describe cada fila, porque sirve de encabezado de fila.

Una funcionalidad nueva pasa también por la [revisión de diseño](../revue-conception/), que describe sus consecuencias ambientales antes de desarrollarla.

---

## Añadir o corregir una herramienta {id="ajouter-ou-corriger-un-outil"}

Las tablas de la sección [Herramientas](../../outils/) no se escriben en las páginas: se generan a partir de archivos de datos.

- `data/outils/catalogue.yaml` describe cada herramienta una sola vez: nombre, dirección, editor, categoría, gratuidad y, en su caso, su estado (proyecto archivado, parado).
- `data/outils/par-metier/` y `data/outils/par-phase-projet/` contienen un archivo por página. Cada archivo enumera las herramientas prioritarias y después las complementarias de la página, remitiendo a los identificadores del catálogo, con lo que aporta cada herramienta y el criterio del RGESN al que sirve.

Para añadir una herramienta, se inscribe en el catálogo y se añade después una línea en cada página correspondiente. Una corrección hecha en el catálogo, como una dirección nueva, se aplica a todas las páginas que citan la herramienta. La página [Todas las herramientas](../../outils/tous-les-outils/) se actualiza sola. Un identificador ausente del catálogo detiene la compilación del sitio: una herramienta mal referenciada no se puede publicar. Preferentemente, la herramienta se presenta también en la ficha del criterio al que sirve.

---

## Traducir una página {id="traduire-une-page"}

Las páginas en francés están en `content/`, su traducción al inglés en `content-en/`, su traducción al español en `content-es/` y su traducción al alemán en `content-de/`. Una página aún no traducida sigue siendo accesible: los enlaces de las páginas traducidas llevan entonces a la versión francesa, con la mención «{{< lang en >}}in French{{< /lang >}}», «en francés» o «{{< lang de >}}auf Französisch{{< /lang >}}».

- **Ubicación**: la traducción conserva la ruta y el nombre de archivo de la página francesa. La dirección es, por tanto, la misma, precedida de `/en/`, `/es/` o `/de/`.
- **Fecha**: el encabezado recoge en `source_lastmod` la fecha `lastmod` de la versión francesa traducida, por ejemplo `source_lastmod: "2026-12-26"`. En cada publicación, la compilación del sitio enumera las traducciones cuya página francesa ha cambiado desde entonces.
- **Pestañas**: cada pestaña traducida recibe en `id` el nombre de la pestaña francesa, por ejemplo `{{%/* tab tabName="Implementation" id="Mise en œuvre" */%}}`. Un enlace a una pestaña funciona así en todos los idiomas.
- **Texto oficial**: las pestañas «Ficha RGESN» en inglés reproducen palabra por palabra la [traducción al inglés de la Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf). Cuando su sentido se aparta del texto francés, lo señala una nota que empieza por «{{< lang en >}}Editor's note{{< /lang >}}». No existe una versión oficial en español ni en alemán: estas pestañas se traducen del francés, y cada ficha indica que esa traducción no es oficial.
- **Citas**: se escriben entre comillas inglesas (“ ”) en inglés, entre comillas sin espacios («») en español y entre comillas alemanas („ “) en alemán; los pasajes que se dejan en francés se rodean con el shortcode `{{</* lang fr */>}}…{{</* /lang */>}}`.

Los textos de la interfaz están en `i18n/`, los de la página de inicio en `data/accueil/` y los de las tablas de herramientas en `data/outils-en/`, `data/outils-es/` y `data/outils-de/`. Estos últimos siguen los archivos franceses: el catálogo solo contiene los campos traducidos, y cada página conserva las mismas líneas, en el mismo orden. En cada publicación, la compilación del sitio señala las tablas cuyas líneas han cambiado en francés.

---

## Vida útil de los contenidos {id="durée-de-vie-des-contenus"}

Un contenido desfasado induce a error y hace más pesado el sitio: cada página se suma al índice de búsqueda y al menú de todas las demás. Cada ficha muestra la versión y la fecha del texto oficial que trata, así como la fecha de su propia actualización. Entre dos revisiones, las páginas se enriquecen al ritmo de las novedades: herramientas, casos prácticos, fuentes.

| Contenido | Se conserva mientras… | Después |
|---|---|---|
| Ficha RGESN | el criterio exista en la versión vigente del RGESN | Cuando el RGESN evoluciona, la ficha se actualiza en un plazo de 3 meses. Si el criterio se suprime, la ficha se retira y redirige al criterio más cercano; si se fusionan varios criterios, también se fusionan sus fichas. |
| Cualquier página | su última actualización tenga menos de 12 meses | La página se revisa: texto del criterio, enlaces, herramientas y casos prácticos. Entonces se actualiza, se fusiona con otra o se retira. |
| Herramienta citada | su sitio responda y la herramienta tenga mantenimiento | La herramienta se retira en la revisión si su sitio ha desaparecido. Si está archivada o no ha publicado ninguna versión en los últimos 2 años, se retira, salvo si no tiene un equivalente con mantenimiento: permanece entonces entre las herramientas complementarias, con su estado escrito antes de su descripción. |
| Caso práctico | su fuente esté en línea | La fuente se sustituye por su copia en el [Web Archive](https://web.archive.org/) si existe; si no, el caso se retira. También se retira cuando lo sustituye un caso más reciente de la misma organización. |
| Medición fechada | tenga menos de 2 años | La medición se repite o se retira. |

- **Fecha de actualización**: la fecha `lastmod` del encabezado solo cambia si cambia el contenido: texto, fuente, medición, herramienta o ejemplo. Corregir una errata, retocar el formato o modificar el menú no la cambia. Al principio de una ficha, esta fecha va seguida de un enlace al historial de su archivo, que permite encontrar el texto publicado en una fecha determinada.
- **Aviso automático**: en cada publicación, la compilación del sitio enumera las páginas cuya última actualización tiene más de 12 meses. La persona que mantiene el sitio decide para cada una: actualización, fusión o retirada.
- **Archivo**: el sitio solo publica la versión vigente de cada página. Las versiones anteriores y las páginas retiradas permanecen en el [historial del repositorio](https://github.com/nicolasbordier/sudo-less/commits/main/), sin ninguna otra copia en línea.
- **Datos técnicos**: el sitio no almacena ningún dato de los visitantes. En GitHub, el archivo de cada despliegue caduca al cabo de 1 día, la caché de compilación se elimina tras 7 días sin uso, y los registros de compilación, tras 30 días.
- **Seguimiento**: en cada actualización de la [declaración de ecodiseño](../declaration-ecoconception/) se anotan en ella el peso del sitio compilado y el del índice de búsqueda.

---

## Reutilizar las fichas con un agente de IA {#agents-ia}

Las 78 fichas del RGESN existen también en formatos pensados para los programas: agente de IA, asistente interno, base documental. Estos archivos se generan en cada publicación, a partir de los mismos textos que las páginas, en los cuatro idiomas.

| Archivo | Dirección | Contenido |
|---|---|---|
| **Índice de los criterios** | <a href="../../rgesn/index.json">es/docs/rgesn/index.json</a> | Para cada criterio: pregunta, temática, fase, prioridad, dificultad, perfiles, fecha de actualización y dirección de la versión Markdown de la ficha. Un criterio por línea, para poder leerlo por partes |
| **Ficha en Markdown** | La de la ficha, seguida de `index.md`, por ejemplo para la <a href="../../rgesn/ux-ui/4-1_lecture-automatique/index.md">ficha 4.1</a> | El texto completo, pestañas incluidas, precedido de los mismos datos, de la dirección de la ficha y de la licencia |

- **Con un agente de IA**: indíquele la dirección del índice. En él elige los criterios útiles y después lee solo las fichas correspondientes. Por ejemplo: «Lee el índice de los criterios del RGESN [dirección del índice]. Elige los que sirven para revisar un formulario, diez como máximo, y lee la versión Markdown de sus fichas. Revisa después el código de mi formulario. En cada observación, indica el número del criterio y la dirección de la ficha.»
- **En una base documental**: copie los archivos una vez y después recupere solo aquellos cuya fecha `updated` haya cambiado, en lugar de descargarlos con cada pregunta.
- **En todos los casos**: una IA puede deformar lo que lee. Conserve la dirección de la ficha en sus respuestas, para comprobar el texto y sus fuentes.

---

## Licencias {id="licences"}

Este proyecto utiliza una doble licencia:

| Ámbito | Licencia | Archivo |
|---|---|---|
| **Código** (plantillas, configuración, recursos técnicos y ejemplos de código escritos para las fichas) | [MIT](https://opensource.org/licenses/MIT) | [LICENSE](https://github.com/nicolasbordier/sudo-less/blob/main/LICENSE) |
| **Contenido editorial** (fichas, textos, análisis en `content/`, `content-en/`, `content-es/` y `content-de/`, salvo los ejemplos de código) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es) | [LICENSE-CONTENT](https://github.com/nicolasbordier/sudo-less/blob/main/LICENSE-CONTENT) |

En resumen: puede reutilizar, modificar y redistribuir libremente el código y el contenido, incluso con fines comerciales, siempre que cite sudo-less.dev y comparta sus modificaciones del contenido editorial con la misma licencia CC BY-SA 4.0. Puede copiar un ejemplo de código en cualquier programa, incluso propietario, sin tener que publicar su código.

**Textos citados.** Los extractos de otras fuentes, incluido el código, conservan su licencia de origen, tanto en las páginas como en las versiones Markdown. Licencias comprobadas el 31 de diciembre de 2026:

| Fuente | Licencia |
|---|---|
| RGESN, texto francés | [{{< lang fr >}}Licence Ouverte{{< /lang >}} 2.0](https://github.com/etalab/licence-ouverte/blob/master/LO.md) (licencia abierta del Estado francés) |
| RGESN, traducción inglesa de la Arcep | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es) |
| GR491 (INR) | [{{< lang fr >}}Licence Ouverte{{< /lang >}} 2.0](https://gr491.isit-europe.org/mentions-legales) |
| Guía de ecodiseño de Designers Éthiques | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es) |
| {{< lang en >}}Web Sustainability Guidelines{{< /lang >}} (W3C) | [Licencia del W3C para programas y documentos](https://www.w3.org/copyright/software-license-2023/) |
| RWEB y RIA (GreenIT) | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es): sin modificaciones ni usos comerciales |

Para cualquier otra fuente, la licencia debe comprobarse en su sitio.
