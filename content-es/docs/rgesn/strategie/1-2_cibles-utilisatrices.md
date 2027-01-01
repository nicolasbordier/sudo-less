---
weight: 200
title: "1.2 - Público objetivo"
description: "Criterio 1.2 del RGESN: cómo definir el público objetivo, las necesidades de negocio y las expectativas reales de los usuarios de un servicio digital."
icon: "person_search"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---
## ¿Ha definido el servicio digital su público objetivo, las necesidades de negocio y las expectativas reales de los usuarios objetivo?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.2 |
| **Fase** | Exploración |
| **Prioridad** | Prioritario |
| **Dificultad** | Baja |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable del proyecto, Responsable de marketing de producto |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Para responder con la mayor precisión posible a los usuarios del servicio digital, es indispensable **conocer su público objetivo: sus usos, sus necesidades y sus comportamientos**, con el fin de no sobrecargar los servicios digitales de funcionalidades y contenidos, ni empobrecerlos hasta el punto de que no respondan a las expectativas. Sin identificar las categorías de usuarios primarios y secundarios, es difícil dimensionar correctamente el servicio digital.

Las incertidumbres llevan a extrapolar las necesidades, a menudo más allá de las expectativas reales. También puede ocurrir que no se responda a las «necesidades correctas» porque se conoce mal a los usuarios o porque se responde solo a lo que pide el cliente. Todo ello acaba siendo una mala inversión de recursos y de tiempo, y genera impactos ambientales. Hay que **evitar cualquier funcionalidad no esencial**. Por otra parte, es importante **comprobar si uno o varios servicios existentes responden ya a la necesidad**, para no duplicarlos.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Para la **definición del público objetivo**, hay que movilizar las herramientas y los componentes de la fase de investigación UX (UX research): estudio de la competencia, análisis de lo existente, definición de personas, entrevistas o encuestas a los usuarios, observación, etc.

Para identificar las necesidades de negocio y las expectativas reales de los usuarios objetivo, se podrán seguir las siguientes etapas:

- **Entrevistas** con las distintas partes interesadas y los perfiles profesionales implicados;
- **Investigación UX** con los usuarios objetivo;
- **Definir los usuarios** primarios y secundarios;
- Práctica asociada: los enfoques ágiles;
- **Observación de las estadísticas de uso** en el caso de un servicio ya existente.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Dar acceso a estos documentos de referencia de la fase de investigación: entrevistas con usuarios, estudio UX, benchmark, personas, estudio de marketing, etc., que permitan definir con precisión los usuarios objetivo. A partir de estos elementos, también deberían ser accesibles investigaciones, observaciones, encuestas u otros trabajos que permitan definir con precisión las necesidades de negocio o las expectativas reales de los usuarios objetivo.

Para validar este criterio, el **perfil del público objetivo, así como el análisis de las necesidades de negocio y de las expectativas de los usuarios, deberían constar claramente en la declaración de ecodiseño** del servicio digital, junto con las decisiones tomadas en ese sentido.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable del proyecto, Responsable de marketing de producto

**1. Buscar primero un servicio existente**, como pide el objetivo del criterio. En el sector público francés, consultar el catálogo de las [startups de Estado](https://beta.gouv.fr/startups/) y el software publicado en [code.gouv.fr](https://code.gouv.fr/); en los demás casos, el estudio de la competencia y el mapa de aplicaciones de la organización. Anotar, para cada servicio encontrado, las necesidades que cubre y lo que le falta. Este registro sirve también para el [criterio 1.1](../1-1_evaluation-utilite/).

**2. Escribir las hipótesis de público** antes de investigar: usuarios primarios, que utilizan el servicio, y secundarios, que reciben su resultado o lo administran. Las protopersonas del [taller de DesignGouv](#sources-designgouv) sirven para esta etapa. Cada hipótesis se convierte en una pregunta que hay que comprobar sobre el terreno.

**3. Preguntar al público lo que hace, no lo que le gustaría.** Pedir que cuente la última vez que se presentó la necesidad (herramienta utilizada, tiempo empleado, dificultad encontrada) en lugar de preguntar si le interesaría una funcionalidad: a esa pregunta, la respuesta es casi siempre sí, y así es como se acumulan las funcionalidades nunca utilizadas que describe [RWEB](#sources-rweb-greenit). Anotar de paso los dispositivos y las conexiones utilizados: alimentan el [criterio 2.1](../../specifications/2-1_profils-materiels/).

**4. Vincular cada funcionalidad a una necesidad observada.** Basta con una matriz. Lo que no está vinculado a ninguna necesidad documentada queda fuera del alcance, o espera una prueba. Por ejemplo, para un servicio ficticio:

| Funcionalidad | Necesidad observada | Público | Prueba | Decisión |
|---|---|---|---|---|
| Búsqueda por municipio | encontrar información local | primario | 9 entrevistas de 12 | aceptada |
| Exportación en PDF | transmitir a su superior | secundario | 2 entrevistas de 12 | sustituida por un enlace para compartir |
| Flujo de noticias | ninguna | — | petición del cliente | descartada |

**5. En un servicio existente, medir el uso de cada funcionalidad** con la herramienta de analítica web ya implantada, dentro de los límites del [criterio 1.6](../1-6_collecte-donnees/#complement-mise-en-oeuvre), y después retirar lo que no se usa (ficha RWEB 0003 de la pestaña [«RWEB (GreenIT)»](#sources-rweb-greenit)).

**6. Documentar** en la declaración de ecodiseño: el público primario y secundario, el método (número de entrevistas, periodo, otras fuentes), las necesidades aceptadas y las funcionalidades descartadas, con su motivo. El medio de prueba pide también «dar acceso» a los documentos de la fase de investigación: conservarlos, anonimizados, a disposición de un auditor.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Responsable del proyecto, Responsable de marketing de producto

La guía de ecodiseño de Designers Éthiques dedica una etapa entera a la definición de la necesidad, antes de cualquier diseño: [Definir la necesidad y eliminar lo que no es esencial](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/2-define-the-must-haves-and-eliminate-the-non-essential).

Recuerda que una gran parte de las funcionalidades solicitadas no se usa nunca (véanse las cifras de la ficha RWEB 0001 en la pestaña [«RWEB (GreenIT)»](#sources-rweb-greenit)), lo que subraya la importancia de conocer bien los usos, las necesidades y los comportamientos de los usuarios objetivo antes de diseñar un servicio.

Para ilustrarlo, la guía contrapone la página de inicio depurada de Google (un logotipo, un campo de búsqueda) a la histórica de Yahoo! (tiempo, bolsa, noticias, horóscopo, publicidad…): conocer bien las necesidades reales evita la sobrecarga funcional.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Responsable del proyecto, Responsable de marketing de producto

Tres fichas del [catálogo RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tratan este criterio:

- [RWEB 0001 — «Eliminar funcionalidades no esenciales»](https://rweb.greenit.fr/es/fiches/RWEB_0001-eliminar-funcionalidades-no-esenciales): hasta un 45 % de las funcionalidades solicitadas no se utiliza nunca y un 70 % puede considerarse no esencial; reducir el alcance funcional desde el diseño limita el impacto ambiental y mejora la usabilidad.
- [RWEB 0002 — «Cuantificar con precisión la necesidad»](https://rweb.greenit.fr/es/fiches/RWEB_0002-cuantificar-con-precision-la-necesidad): cifrar con precisión cada dimensión funcional (tasa de compresión de las imágenes, tiempo de respuesta máximo, número de elementos mostrados…) según la necesidad real en lugar de quedarse con los valores por defecto, para no sobredimensionar el servicio.
- [RWEB 0003 — «Eliminar características no utilizadas»](https://rweb.greenit.fr/es/fiches/RWEB_0003-eliminar-caracteristicas-no-utilizadas): medir el uso real de las funcionalidades en producción y desactivar o eliminar las que no se utilizan o se utilizan poco, para aligerar la aplicación y su huella (cálculo, almacenamiento, red, mantenimiento).

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable del proyecto

El criterio 1.2 del RGESN retoma directamente una de las preguntas de la [recomendación n.º 1](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=1) del [GR491](https://gr491.isit-europe.org/en/) (INR): «Definir y validar las necesidades y los retos del proyecto para anticipar los impactos».

Esta recomendación propone una lista de preguntas más amplia que el criterio 1.2, en particular:

- ¿Está definido el público (principal y secundario), para precisar la necesidad de negocio?
- ¿Están identificados los equipos de los usuarios? *(útil sobre todo para anticipar las limitaciones de obsolescencia y accesibilidad de los dispositivos)*
- ¿Está expresada la necesidad de negocio?
- ¿Es posible cubrir la necesidad de otra manera, evitando lo digital?

{{% /tab %}}

{{% tab tabName="DesignGouv" %}}

Perfiles implicados: Responsable del proyecto, Responsable de marketing de producto

[DesignGouv](https://design.numerique.gouv.fr/), el equipo interministerial francés dedicado al diseño de los servicios públicos digitales, ofrece formaciones gratuitas (en francés) que ayudan a definir el público objetivo:

- [Introducción a la investigación con usuarios](https://design.numerique.gouv.fr/formations/recherche-utilisateur/introduction-recherche-utilisateur/): los fundamentos (por qué, cuándo y cómo realizar una investigación con usuarios);
- [Encuadrar la investigación con usuarios](https://design.numerique.gouv.fr/formations/recherche-utilisateur/atelier-cadrer-recherche-utilisateur/): taller práctico para definir objetivos de investigación precisos, construir protopersonas y priorizar los segmentos de usuarios que se van a estudiar.

Los equipos de la administración francesa también pueden solicitar gratuitamente el acompañamiento de expertos en investigación con usuarios a través del dispositivo [Commando UX](https://design.numerique.gouv.fr/commando-ux/).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable del proyecto, Responsable de marketing de producto

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C piden, en [**«{{< lang en >}}Understand user requirements or constraints{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#understand-user-requirements-or-constraints), identificar «{{< lang en >}}the primary and secondary users, and affected communities{{< /lang >}}» (los usuarios primarios y secundarios y las comunidades afectadas), y después apoyarse en la investigación, las pruebas, la analítica y las opiniones para comprender sus necesidades. Añaden que hay que implicar a los usuarios durante todo el proyecto («{{< lang en >}}Involve users throughout the project{{< /lang >}}»).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="3" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Ejemplos de servicios digitales que han documentado su público objetivo en un proceso de ecodiseño:

- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr): la declaración de ecodiseño distingue explícitamente a los usuarios primarios (empleados públicos que difunden la normativa de circulación, servicios de terceros que la integran) de los beneficiarios finales (usuarios de la carretera que consultan la información a través de su herramienta de navegación).
- [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (polo ministerial de Ecología): «La identificación de las personas que utilizan este servicio digital fue objeto de una investigación UX desde su primer diseño, se estudian las necesidades de negocio y las expectativas reales», con un público limitado a los empleados públicos en situación profesional.
- [Casos prácticos del RGESN - Numérique écoresponsable (MiNumEco, en francés)](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/): recopilación de experiencias de organizaciones que han aplicado el RGESN, incluida su manera de identificar el público objetivo.

{{% /tab %}}

{{% tab tabName="Normas internacionales" id="Normes internationales" %}}

Perfiles implicados: Responsable del proyecto

La especificación técnica [ISO/IEC TS 20125-1](https://www.iso.org/standard/86105.html) (febrero de 2026) dedica su primera etapa, «{{< lang en >}}Requirements gathering, definition and prioritisation{{< /lang >}}», a identificar a los usuarios y sus necesidades: véase la pestaña [«Normas internacionales»](../1-1_evaluation-utilite/#plus-loin-normes-internationales) del criterio 1.1.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable del proyecto, Responsable de marketing de producto

- el [criterio 1.1](../1-1_evaluation-utilite/) (evaluación de la utilidad): las necesidades del público fundamentan la evaluación de la utilidad;
- el [criterio 2.1](../../specifications/2-1_profils-materiels/) (perfiles de equipos): el público determina los dispositivos y las conexiones que hay que admitir;
- el [criterio 4.3](../../ux-ui/4-3_parcours-navigation/) (recorridos de navegación): los recorridos se diseñan a partir de las necesidades del público;
- el [criterio 9.1](../../algorithmie/9-1_necessite-entrainement/) (necesidad de un entrenamiento): un aprendizaje solo se justifica por una necesidad documentada de este público.

{{% /tab %}}
{{< /tabs >}}
