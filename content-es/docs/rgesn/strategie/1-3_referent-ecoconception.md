---
weight: 300
title: "1.3 - Referente de ecodiseño"
description: "Criterio 1.3 del RGESN: por qué y cómo designar a uno o varios referentes de ecodiseño digital en un proyecto o una organización."
icon: "badge"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Cuenta el servicio digital con al menos un referente identificado en ecodiseño digital?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.3 |
| **Fase** | Todas las fases |
| **Prioridad** | Recomendado |
| **Dificultad** | Baja |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable del proyecto, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El ecodiseño digital abarca un ámbito muy amplio, difícil de dominar por completo en cada fase del proyecto.

Es indispensable que los profesionales que intervienen en él puedan apoyarse en todo momento en una o varias **personas de referencia** que puedan **asistirlos** en las mejores prácticas que deben aplicar.

La función de referente de ecodiseño es importante para **garantizar la coherencia entre la aplicación de las medidas de ecodiseño, su seguimiento y su continuidad**.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

El o los referentes, internos o externos, se aseguran de la **aculturación de los equipos de proyecto** en el ecodiseño de servicios digitales, con el fin **de fomentar que se tenga en cuenta**.

El referente de ecodiseño hará que se mantenga una **documentación técnica** interna, para que las **técnicas de ecodiseño estén escritas** y **se compartan** en el equipo encargado del servicio digital, y garantizar así su continuidad.

Se asegura también de que se realice una **revisión periódica** que dé cuenta del proceso de ecodiseño del servicio, y de la **actualización de su declaración de ecodiseño**.

**Comprueba que los equipos** implicados en el diseño del servicio digital han sido **sensibilizados** (o incluso **formados**) en ecodiseño.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar los nombres del o de los referentes y las **certificaciones o cualificaciones obtenidas**.

El referente podrá encargarse, en particular, del seguimiento de la aplicación del marco general de ecodiseño de servicios digitales.

El criterio se valida si un **contacto** (nominal o genérico) **consta en la declaración de ecodiseño** del servicio o en cualquier otro documento público fácilmente accesible.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

**1. Escribir el mandato del referente.** Sin mandato, el papel sigue siendo simbólico, como muestran los [«Casos prácticos»](#plus-loin-retours-dexperience) de los ministerios franceses. Basta con una carta de misión de una página:

- el alcance: qué servicios, qué equipos;
- el tiempo asignado, en días o en porcentaje de la jornada;
- el poder de decisión, sobre el que pregunta el [GR491](#sources-inr-gr491): ¿puede el referente, por ejemplo, retrasar una puesta en producción que supere el presupuesto fijado en el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/)?
- la dependencia jerárquica y un suplente, para que el papel sobreviva a una marcha.

**2. Publicar un contacto genérico.** El medio de prueba acepta un contacto nominal o genérico. Una dirección funcional, por ejemplo `ecodiseno@example.com`, sigue siendo válida cuando la persona cambia de puesto; su nombre figura en la documentación interna.

**3. Llevar un registro de las cualificaciones**, que el medio de prueba pide comprobar. El criterio no designa ninguna certificación: anotar para cada referente las formaciones realizadas, su fecha y el certificado obtenido, y situar su nivel en el [marco de competencias de la DINUM](#sources-referentiel-de-competences).

**4. Intervenir en cada fase**, puesto que el criterio las concierne a todas:

| Fase | Papel del referente | Criterios |
|---|---|---|
| Exploración | cuestionar la utilidad y las necesidades antes de cualquier desarrollo | [1.1](../1-1_evaluation-utilite/), [1.2](../1-2_cibles-utilisatrices/) |
| Diseño | participar en las revisiones de diseño | [2.6](../../specifications/2-6_revue-conception-code/) |
| Implementación | hacer comprobar el presupuesto de cada página en integración continua | [6.1](../../frontend/6-1_poids-requetes-ecran/) |
| Explotación | organizar la revisión periódica y actualizar la declaración | [1.4](../1-4_revue-ecoconception/) |

**5. Escribir las decisiones**, para que las técnicas de ecodiseño «estén escritas» y «se compartan», como pide la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio. Un formato ligero es el registro de decisión de arquitectura (ADR), propuesto por [Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions): un archivo Markdown corto por decisión, versionado con el código. Por ejemplo, para un servicio ficticio:

```markdown
# 7. Sin vídeo de fondo en la página de inicio

Fecha: 2026-12-12. Estado: aceptada.

## Contexto
La maqueta prevé un vídeo en bucle de 12 MB como fondo de la página de inicio.

## Decisión
Sustituirlo por una imagen fija en WebP (criterios RGESN 4.1 y 4.6).

## Consecuencias
La página de inicio respeta el presupuesto de peso del criterio 6.1.
```

**6. Documentar** en la declaración de ecodiseño: el contacto, el alcance del referente, las formaciones realizadas y la fecha de la última revisión.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

La guía de Designers Éthiques [«¿Cómo iniciar un proceso de ecodiseño como diseñador?»](https://designersethiques.org/en/topics/eco-design/how-to-get-started-with-an-eco-design-approach-as-a-designer) se dirige a los diseñadores, pero sus tres etapas pueden guiar a un referente de otra profesión (desarrollo, operaciones, arquitectura…):

- [1. Adquirir competencias](https://designersethiques.org/en/topics/eco-design/how-to-get-started-with-an-eco-design-approach-as-a-designer/1-upskilling);
- [2. Aplicar](https://designersethiques.org/en/topics/eco-design/how-to-get-started-with-an-eco-design-approach-as-a-designer/2-implementing), sobre todo para un diseñador o un desarrollador frontend, aunque puede inspirar a un desarrollador backend, un arquitecto o un responsable de operaciones;
- [3. Sensibilizar y sumar apoyos](https://designersethiques.org/en/topics/eco-design/how-to-get-started-with-an-eco-design-approach-as-a-designer/3-raising-awareness-and-onboarding-supporters).

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

El criterio 1.3 del RGESN se hace eco de la [recomendación n.º 2](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=2) del [GR491](https://gr491.isit-europe.org/en/) (INR): «Prever, preparar y validar la disponibilidad de los recursos humanos de la tecnología digital responsable».

Esta recomendación va más allá de la mera designación de un referente y pregunta, entre otras cosas:

- **Identificación**: ¿hay una lista de los referentes de tecnología digital responsable y se comunica a los actores del proyecto?
- **Sensibilización**: ¿están las partes interesadas internas y externas sensibilizadas, o incluso formadas o certificadas?
- **Competencias técnicas**: ¿se dispone de las competencias más pertinentes en cada componente del proyecto?
- **Poder de decisión**: ¿tienen las partes interesadas margen para tomar decisiones con impacto en la tecnología digital responsable?
- **Mejora continua**: ¿existe una estrategia de sensibilización de los compañeros, socios y clientes con niveles de progresión?

{{% /tab %}}

{{% tab tabName="MiNumEco / DINUM" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable del proyecto

A escala del Estado francés, la [misión interministerial de tecnología digital ecorresponsable (MiNumEco)](https://ecoresponsable.numerique.gouv.fr/a-propos/), codirigida por la DINUM y el ministerio de Transición Ecológica, anima una **red de referentes de tecnología digital ecorresponsable**, con un referente por ministerio. Esta red se encarga del seguimiento de las hojas de ruta ministeriales y de la recopilación de los indicadores de huella ambiental de los servicios digitales públicos.

Este funcionamiento en red (referente local + coordinación interministerial) se puede trasladar directamente a una organización o a un gran programa con varios equipos de producto.

Para profundizar, MiNumEco ha publicado una serie de vídeos en los que referentes ministeriales describen su papel de forma concreta: [serie «Référents»](https://ecoresponsable.numerique.gouv.fr/ressources/videos/serie/referents/) (en francés: presentación de la red, retos de la tecnología digital responsable, acciones realizadas en los ministerios, papel de la DINUM).

{{% /tab %}}

{{% tab tabName="Marco de competencias" id="Référentiel de compétences" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable del proyecto

Para facilitar la incorporación de un referente (u objetivar las competencias ya presentes en el equipo), la DINUM ha publicado un [marco de competencias en tecnología digital ecorresponsable (en francés, beta, diciembre de 2024)](https://ecoresponsable.numerique.gouv.fr/actualites/referentiel-competences-beta/), en forma de archivo de Excel descargable.

Abarca **9 ámbitos** (usos cotidianos, green IT, ecodiseño de aplicaciones, datos/IA, hardware, alojamiento, redes/telecomunicaciones, medición del impacto ambiental, compras) evaluados en **5 niveles**, desde «no necesario» hasta «experto capaz de definir una estrategia». Se dirige a todas las profesiones digitales de la administración francesa y puede servir de base para la descripción de un puesto de referente de ecodiseño o para un plan de capacitación.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C dedican dos recomendaciones a este papel:

- [**«{{< lang en >}}Assign a sustainability advocate{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#assign-a-sustainability-advocate): nombrar a un responsable de la sostenibilidad digital, con conocimientos técnicos, y darle «{{< lang en >}}the resources, budget, tools, and time{{< /lang >}}» (los recursos, el presupuesto, las herramientas y el tiempo) necesarios para sus objetivos, si hace falta con un grupo de trabajo. Es el mandato de la etapa 1 de la [«Puesta en práctica»](#complement-mise-en-oeuvre);
- [**«{{< lang en >}}Inform, raise awareness, and train for sustainability{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#inform-raise-awareness-and-train-for-sustainability): formar a su llegada, y después periódicamente, a todas las personas vinculadas al proyecto, incluidos quienes toman las decisiones, en los retos climáticos de lo digital y en las reglas internas de la organización.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

La red de referentes de tecnología digital ecorresponsable de los ministerios franceses, animada por MiNumEco desde 2021, ilustra a la vez el interés y los límites del papel de referente en una gran organización (fuente: [Acteurs Publics](https://acteurspublics.fr/articles/numerique-ecoresponsable-la-voie-reste-a-baliser-dans-les-ministeres/), en francés):

- Cada ministerio designa a uno o varios empleados como referentes, pero la aplicación sigue siendo **heterogénea** de un ministerio a otro: a falta de indicadores armonizados, «cada uno hacía lo que podía».
- El **ministerio de Cultura** obtuvo el sello «Numérique Responsable» (julio de 2024) y señala un efecto concreto del papel de referente: una política de control de los proyectos, que cuestiona a cada responsable, redujo las solicitudes de proyectos digitales de unas cuarenta en 2021 a unas quince al año como máximo.
- El **ministerio del Interior** orientó la acción de sus referentes hacia la reutilización y la reparación del parque de equipos.
- El papel de referente choca a veces con **prioridades contradictorias**: en los ministerios de Justicia y de Europa y Asuntos Exteriores, las exigencias de seguridad obligan a retirar equipos que todavía funcionan, en contra de los objetivos de sobriedad.

Esta experiencia muestra que un referente aislado tiene poca influencia sin **objetivos cifrados, un mandato claro y una coordinación entre equipos**. El criterio 1.3 solo pide un contacto en la declaración de ecodiseño: el mandato de la etapa 1 de la [«Puesta en práctica»](#complement-mise-en-oeuvre) cubre esa carencia.

A escala de una administración local, y no de un ministerio, la [declaración de ecodiseño del Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) ilustra una aplicación sencilla y directa del criterio: un referente con nombre y apellidos figura explícitamente como contacto de ecodiseño para toda Nantes Métropole, y no proyecto por proyecto; el criterio aparece como «Validado».

La [declaración de ecodiseño de Alt Impact](https://altimpact.fr/ecoconception-du-site/) (sitio de la ADEME, desarrollado por la agencia Whodunit) nombra a un referente del lado del proveedor y no del cliente: el director técnico y responsable de calidad de Whodunit. Situar al referente en el proveedor y no en el cliente es una variante interesante del criterio, pertinente cuando los conocimientos técnicos necesarios están sobre todo en la agencia.

La [declaración de ecodiseño de Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) ilustra un caso en el que el referente no es solo un contacto administrativo, sino un colaborador reconocido del ecosistema: su referente, desarrollador de la asociación, contribuyó a la nueva edición del catálogo [RWEB «{{< lang fr >}}Écoconception web : les 115 bonnes pratiques{{< /lang >}}»](https://rweb.greenit.fr/es) (Collectif GreenIT) y al [marco general para una IA frugal](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) (AFNOR Spec 2314, con la comisaría general francesa de desarrollo sostenible), dos marcos ya citados en otras páginas de este sitio.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

- el [criterio 1.4](../1-4_revue-ecoconception/) (revisión de ecodiseño): el referente organiza las revisiones y deja constancia de ellas;
- el [criterio 1.5](../1-5_objectifs-environnementaux/) (objetivos ambientales): el referente hace el seguimiento del cumplimiento de los objetivos;
- el [criterio 2.6](../../specifications/2-6_revue-conception-code/) (revisión de diseño y de código): el referente vela por que el ecodiseño figure en estas revisiones.

{{% /tab %}}
{{< /tabs >}}

