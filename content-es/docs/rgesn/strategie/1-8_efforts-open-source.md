---
weight: 800
title: "1.8 - Esfuerzos de código abierto"
description: "Criterio 1.8 del RGESN: por qué y cómo publicar el código fuente de un servicio digital con licencia libre para prolongar su vida útil y la del hardware asociado."
icon: "share"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Ha realizado el servicio digital esfuerzos de código abierto?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.8 |
| **Fase** | Todas las fases |
| **Prioridad** | Recomendado |
| **Dificultad** | Alta |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable del proyecto, Responsable de desarrollo, Responsable jurídico |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.8/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El **código abierto** permite reutilizar el código en otros proyectos y evita así un **derroche de recursos**. Publicar el código fuente de un servicio digital en formato libre permite **prolongar la vida útil del servicio** apoyándose en la colaboración con las comunidades de desarrolladores e investigadores para corregir posibles defectos o añadir nuevas funcionalidades. También refuerza su **auditabilidad** y su **transparencia**, incluso desde el punto de vista ambiental.

El código abierto es también una palanca para **prolongar la vida útil del hardware** asociado al uso de un servicio digital. Por ejemplo, las aplicaciones o los controladores abiertos asociados a un objeto conectado (altavoz, reloj inteligente, etc.) o a un periférico (impresora, etc.) permiten suplir el fin de vida de los programas «propietarios» necesarios para su uso.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

**Publicar el código fuente del servicio digital** con licencia libre para los elementos que **no estén sujetos a obligaciones de confidencialidad**, y dentro de los límites de los **derechos de propiedad intelectual** aplicables.

Cuando sea posible, debe darse preferencia al **uso de código abierto** para el diseño y el desarrollo del servicio.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El **código fuente** del servicio digital se publica como código abierto cuando no está sujeto a restricciones de confidencialidad o a derechos de propiedad intelectual.

Si algunas partes del código del servicio digital **no se publican como código abierto**, los motivos de esta decisión deberán **justificarse en la declaración de ecodiseño del servicio digital** para que un tercero pueda auditarlos. En su caso, el proveedor deberá dar cuenta de sus **esfuerzos por abrir la totalidad o parte** de su código fuente. Cuando sea posible, el servicio digital debería **utilizar código abierto** para su propio funcionamiento.

El criterio se **valida** si el código del servicio se publica con licencia libre **o** si las decisiones y los esfuerzos realizados en este ámbito se justifican en la declaración de ecodiseño del servicio digital.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de desarrollo, Responsable jurídico

**1. Reutilizar antes de desarrollar**, como también pide el criterio: buscar un componente libre existente en el [SILL](https://code.gouv.fr/sill/) o en [code.gouv.fr](https://code.gouv.fr/fr/), los catálogos franceses (pestaña [«code.gouv.fr / DINUM»](#sources-codegouvfr-dinum)), y después en los registros de paquetes habituales, comprobando su licencia y su mantenimiento (fecha del último commit, número de mantenedores). La elección de los componentes corresponde también al [criterio 3.1](../../architecture/3-1_architecture-composants/).

Para publicar después el código, los tres obstáculos citados por Les e-novateurs (véanse los [«Casos prácticos»](#plus-loin-retours-dexperience)), las claves de API, el historial de Git y el README, se tratan en este orden.

**2. Buscar los secretos** en los archivos y en todo el historial, con [Gitleaks](https://github.com/gitleaks/gitleaks) (código abierto):

```sh
gitleaks dir -v .                       # archivos actuales
gitleaks git -v --log-opts="--all" .    # historial de todas las ramas
```

La opción `--redact` oculta los secretos en el informe, lo que resulta útil en integración continua.

**3. Revocar cada secreto encontrado**, antes de cualquier reescritura. La documentación de git-filter-repo lo recuerda: una clave revocada ya no da acceso a nada, y eso puede bastar sin tocar el historial.

**4. Publicar en un repositorio nuevo** en lugar de hacer público el repositorio privado. Las plataformas de desarrollo guardan referencias que no se pueden reescribir (`refs/pull/*`, `refs/merge-requests/*`) y que conservan los commits antiguos ([git-filter-repo](https://github.com/newren/git-filter-repo/blob/main/Documentation/git-filter-repo.txt)). Dos opciones.

**Sin el historial**, cuando no merece una limpieza:

```sh
git checkout --orphan publicacion
git commit -m "Publication initiale"
git push https://git.example.com/servicio-publico.git publicacion:main
```

Probado el 30 de octubre de 2026 con Git 2.54 en un repositorio ficticio: el repositorio publicado solo contiene un commit, sin el archivo `.env` retirado antes. Los archivos actuales deben haber superado `gitleaks dir`.

**Con el historial**, retirando archivos y cadenas sensibles en un clon nuevo, con [git-filter-repo](https://github.com/newren/git-filter-repo) 2.47 o más reciente:

```sh
git filter-repo --sensitive-data-removal --invert-paths --path .env
git filter-repo --sensitive-data-removal --replace-text secretos.txt
```

El archivo `secretos.txt` contiene una cadena por línea, que se sustituye por `***REMOVED***`.

**5. Indicar la licencia en cada archivo.** Tras elegir la licencia (pestaña [«code.gouv.fr / DINUM»](#sources-codegouvfr-dinum)), la herramienta [REUSE](https://reuse.software/) de la FSFE añade una cabecera SPDX a cada archivo, descarga el texto de la licencia y comprueba que no falte nada:

```sh
reuse annotate --copyright "Ministerio de Ejemplo" --license EUPL-1.2 --recursive src/
reuse download --all
reuse lint
```

**6. Escribir el README**: qué hace el servicio, cómo instalarlo y ejecutarlo en local, cómo contribuir, a quién contactar.

**7. Dar visibilidad al repositorio.** Una administración francesa declara su cuenta de organización en code.gouv.fr: escribir a floss@numerique.gouv.fr o proponer una adición al archivo [`comptes-organismes-publics.yml`](https://github.com/codegouvfr/codegouvfr-data/blob/main/comptes-organismes-publics.yml). Las cuentas personales no se incluyen. En otros países, buscar el catálogo público equivalente.

**8. Documentar** en la declaración de ecodiseño: la dirección del repositorio, la licencia y las partes no publicadas con su motivo (confidencialidad, propiedad intelectual de terceros), como exige el medio de prueba.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="code.gouv.fr / DINUM" %}}

Perfiles implicados: Responsable del proyecto, Responsable jurídico

Para un organismo público francés, la apertura del código fuente no es solo una buena práctica de ecodiseño: es una **obligación legal**. Desde la ley francesa por una República Digital, el código fuente producido por una administración es un **documento administrativo comunicable**, sujeto a las mismas obligaciones de apertura que las bases de datos públicas. Según la [documentación de code.gouv.fr](https://code.gouv.fr/documentation/) (en francés), esta obligación afecta a las administraciones locales de más de 3500 habitantes y a los organismos públicos de más de 50 empleados, para un código «terminado» cuya propiedad intelectual pertenezca al organismo.

El [polo de código abierto y bienes comunes digitales de la DINUM](https://code.gouv.fr/fr/), que dirige esta política desde la circular del primer ministro del 27 de abril de 2021, ofrece varios recursos directamente aprovechables:

- [code.gouv.fr](https://code.gouv.fr/fr/) reúne los códigos fuente y las bibliotecas publicados por las administraciones, para favorecer su **reutilización** en lugar de un nuevo desarrollo (véase la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio);
- su [guía de licencias libres](https://code.gouv.fr/fr/doc/licences-libres-dinum/) (en francés) enumera, para un código fuente público, las licencias reconocidas a la vez por la FSF y la OSI: permisivas (**MIT**, **Apache 2.0**, **BSD**) o con reciprocidad (**GPL v3**, **AGPL v3**, **LGPL v3**, **MPL 2.0**, **EPL 2.0**, **EUPL 1.2**). Añade la familia francesa **CeCILL** (CEA, CNRS, Inria), reconocida por una sola de las dos: la CeCILL 2.1 por la OSI, las CeCILL-B y CeCILL-C por la FSF;
- el [catálogo interministerial de software libre (SILL)](https://code.gouv.fr/sill/) recoge el software libre recomendado para la administración, al que conviene dar preferencia al elegir componentes de terceros.

{{% /tab %}}

{{% tab tabName="beta.gouv.fr" %}}

Perfiles implicados: Responsable del proyecto

El [manifiesto de beta.gouv.fr](https://beta.gouv.fr/manifeste) (en francés) hace del código abierto un principio fundacional y no una opción: «A cambio de esta autonomía, el equipo garantiza la mayor transparencia posible sobre su trabajo (**código fuente abierto**, medición pública del impacto, presupuesto abierto, demostraciones frecuentes, documentación fácilmente accesible).» Las startups de Estado publican así su código por defecto, en la organización [github.com/betagouv](https://github.com/betagouv) (724 repositorios públicos el 12 de diciembre de 2026) o en la de su administración, como DiaLog en [github.com/MTES-MCT/dialog](https://github.com/MTES-MCT/dialog).

Esta política de «código abierto por defecto» ilustra de forma concreta el espíritu del criterio 1.8: la apertura del código no se trata como un esfuerzo puntual que justificar a posteriori, sino como una exigencia de diseño desde el inicio del proyecto.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable del proyecto, Responsable de desarrollo

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C van más allá del uso de software libre en [**«{{< lang en >}}Use and contribute to open source{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-and-contribute-to-open-source): definir una política de código abierto (elección, validación y publicación de los componentes) que favorezca la reutilización y evite las duplicidades, y contribuir periódicamente a los proyectos comunitarios «{{< lang en >}}through code, time, or financial support{{< /lang >}}» (con código, tiempo o apoyo económico).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Tres declaraciones de ecodiseño públicas ilustran los posibles resultados de este criterio:

- [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**, con la siguiente justificación: «A día de hoy, el servicio digital no publica su código fuente con licencia de código abierto.» Es una no conformidad documentada con honestidad.
- [Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan también este criterio como **«No validado»**, pero con una justificación que muestra un trabajo en curso y no una falta de iniciativa: «el código fuente está disponible en GitHub, pero de forma privada. Hay que limpiar las claves de API y el historial de Git y trabajar el README para hacerlo público.» Son los tres obstáculos concretos (secretos incluidos por accidente en los commits, historial que sanear, documentación por escribir) que con más frecuencia bloquean el paso al código abierto de un repositorio existente.
- Por el contrario, [DiaLog](https://dialog.beta.gouv.fr/ecoconception), que aplica el código abierto por defecto de [«beta.gouv.fr»](#sources-betagouvfr), valida el criterio: «El servicio digital publica todo su código como código abierto, con la licencia GPL v3», sin esfuerzo de adecuación a posteriori.

Este contraste recuerda que este criterio, con una dificultad «Alta», se trata mucho más fácilmente **desde el principio** (elegir una licencia y un repositorio público al inicializar el proyecto) que **a posteriori** en un código ya escrito sin esta exigencia, donde subsisten cuestiones de propiedad intelectual, de secretos de negocio mezclados con el código o de dependencias propietarias que hay que aislar antes de la publicación.

El informe [sobre las aportaciones del software libre a la durabilidad de los equipos](https://code.gouv.fr/docs/2023_01_RapportIndiceDurabilite.pdf) (en francés, Pierre-Yves Gibello/OW2 para la DINUM, enero de 2023) documenta, con testimonios de empresas y asociaciones, la relación directa entre este criterio y la **prolongación de la vida útil del hardware** que menciona el objetivo de la ficha RGESN:

- **Fairphone** actualizó su Fairphone 2, lanzado en 2015, a Android 9, compilando él mismo el sistema «{{< lang en >}}without any support from chip-maker Qualcomm{{< /lang >}}» (sin ningún apoyo del fabricante de chips Qualcomm), lo que permite el código abierto de Android. Sistemas libres como /e/OS, vendidos con soporte por [Murena](https://murena.com/), prolongan igualmente la vida de los smartphones.
- **ATF** (empresa de la economía social y solidaria, 350 000 ordenadores reacondicionados al año): su antiguo director de desarrollo declara que «en un viejo Core 2 Duo, Windows ya no funciona, y con Linux va muy bien», y atribuye el problema a una estrategia conjunta de obsolescencia programada entre fabricantes y editores de sistemas operativos propietarios.
- **Fréco / Electrocycle** estima que el 100 % de los ordenadores populares de 2004 a 2015 siguen siendo utilizables y están actualizados con un sistema libre, frente al 0 % con Windows.
- La red **Ordi3.0** (302 estructuras certificadas en 2025, 300 000 ordenadores reacondicionados/año) cita a uno de sus miembros certificados que hace durar los equipos hasta **18 años** gracias a un sistema operativo y un paquete de software de código abierto.

Fuera de este informe, la ADEME cita [Emmabuntüs](https://emmabuntus.org/), una distribución GNU/Linux diseñada para simplificar el reacondicionamiento de ordenadores usados por parte de asociaciones ([ADEME, estado de la cuestión y perspectivas de las iniciativas low-tech, ficha sobre lo digital](https://librairie.ademe.fr/economie-circulaire-et-dechets/5421-demarches-low-tech.html), en francés, 2021).

Estos ejemplos ilustran por qué este criterio va más allá de la mera transparencia del código: el código abierto es una **palanca concreta de sobriedad material**, porque evita reemplazar un equipo que todavía funciona por falta de soporte de software.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable del proyecto, Responsable de desarrollo

- el [criterio 1.9](../1-9_technologies-standard/) (tecnologías estándar): código abierto y formatos estándar se refuerzan mutuamente;
- el [criterio 1.10](../1-10_api-materiel/) (API abiertas para el hardware): la misma apertura, aplicada al hardware;
- el [criterio 3.1](../../architecture/3-1_architecture-composants/) (componentes ecodiseñados): reutilizar un componente libre en lugar de desarrollarlo;
- el [criterio 2.7](../../specifications/2-7_maintenance-decommissionnement/) (mantenimiento y retirada del servicio): un código publicado puede retomarse tras el fin del servicio.

{{% /tab %}}
{{< /tabs >}}
