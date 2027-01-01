---
weight: 600
title: "2.6 - Revisión de diseño y de código"
description: "Criterio 2.6 del RGESN: por qué y cómo integrar la reducción de los impactos ambientales, por funcionalidad, en una revisión de diseño y después en una revisión de código."
icon: "rate_review"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## ¿Se ha diseñado el servicio digital con una revisión de diseño y una revisión de código que incluyan entre sus objetivos la reducción de los impactos ambientales de cada funcionalidad?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.6 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Arquitecto de software, Desarrollador, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.6/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Para llegar a la solución más sobria posible sin dejar de responder a la necesidad, hay que apostar por la **inteligencia colectiva** de todo el equipo. Y para ello no basta con validar el diseño mediante la revisión de código, una buena práctica hoy bastante extendida.

Es necesario, y será positivo para el equipo y para el proyecto, **reflexionar antes del desarrollo** sobre las decisiones de diseño y de arquitectura, con el objetivo, en particular, de **minimizar los impactos ambientales**.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Con la participación de todo el equipo y de todos los perfiles, se realiza una **revisión de diseño** antes del desarrollo para elegir la solución que responda a la necesidad y minimice al mismo tiempo los impactos ambientales.

Después, si se ha producido código para implementar la solución, se realiza una **revisión de código** tras el desarrollo.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

¿Qué proceso de desarrollo se ha establecido? El criterio se **valida** si:

- Se ha realizado una **revisión de diseño** que tenga en cuenta la huella ambiental del servicio: desde el diseño, el equipo de proyecto debería poder definir un **árbol de consecuencias** del servicio digital que represente, por funcionalidad, los impactos directos e indirectos del servicio digital, para que todo el equipo valide las funcionalidades con conocimiento de los posibles impactos ambientales (véase la metodología **Empreinte Projet** de la ADEME).
- Se ha realizado una **revisión de código** destinada a minimizar el coste ambiental del servicio tras el diseño, para los servicios basados en código informático.

Estas revisiones se referencian, en su caso, en la **declaración de ecodiseño** del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de software, Desarrollador

**1. Situar la revisión de diseño antes del desarrollo de cada funcionalidad**, por ejemplo al refinar el backlog, con todos los perfiles implicados: producto, diseño, desarrollo, operaciones. El medio de prueba pide un árbol de consecuencias por funcionalidad, cuya forma da el método Empreinte Projet de la ADEME (pestaña [«Empreinte Projet (ADEME)»](#sources-empreinte-projet-ademe)). Para una funcionalidad bastan unas pocas ramas: efectos directos (datos, cálculo, dispositivos), efectos indirectos y riesgos de efectos rebote.

**2. Someter cada funcionalidad a las mismas preguntas**, cada una de las cuales remite a un criterio:

| Pregunta | Criterios |
|---|---|
| ¿A qué necesidad observada responde? | [1.2](../../strategie/1-2_cibles-utilisatrices/#complement-mise-en-oeuvre) |
| ¿Qué datos recopila y durante cuánto tiempo los conserva? | [1.6](../../strategie/1-6_collecte-donnees/), [7.2](../../backend/7-2_durees-conservation/) |
| ¿Cuánto pesa la pantalla y con cuántas peticiones? | [6.1](../../frontend/6-1_poids-requetes-ecran/) |
| ¿Qué elementos multimedia y en qué formato? | [4.6](../../ux-ui/4-6_contenu-porteur-information/), [4.7](../../ux-ui/4-7_choix-sobre-format/) |
| ¿Qué biblioteca o qué servicio de terceros añade? | [2.9](../2-9_composants-interface/), [2.10](../2-10_services-tiers/) |
| ¿Qué procesamiento en el servidor y con qué frecuencia? | [7.3](../../backend/7-3_traitement-arriere-plan/) |

**3. Dejar constancia de la decisión**, por ejemplo en un registro de decisión de arquitectura, el formato propuesto en el [criterio 1.3](../../strategie/1-3_referent-ecoconception/#complement-mise-en-oeuvre).

**4. Dotar la revisión de código de una plantilla de solicitud de fusión.** En GitHub, un archivo `.github/pull_request_template.md` rellena previamente cada pull request:

```markdown
## Ecodiseño
- [ ] Nueva dependencia: peso medido, alternativa nativa examinada (criterios 2.9, 4.5)
- [ ] Imágenes en el formato y con las dimensiones adecuados (5.1, 6.4)
- [ ] Ninguna petición dentro de un bucle, ninguna consulta periódica evitable
- [ ] Respuestas en caché cuando sea posible (6.2, 7.1)
- [ ] Periodo de conservación definido para los datos y los registros (7.2)
```

Los controles automáticos, como el presupuesto del criterio 6.1 y los linters, se ejecutan antes de la revisión, que se centra en lo que las herramientas no ven (véase [«Herramientas»](#complement-outils)).

**5. Referenciar las revisiones en la declaración de ecodiseño**, como pide el medio de prueba: dónde se encuentran los árboles de consecuencias y las decisiones, y qué lista de control se usa para la revisión de código.

{{% /tab %}}

{{% tab tabName="Herramientas" id="Outils" %}}

Perfiles implicados: Arquitecto de software, Desarrollador

Esta revisión en dos tiempos se apoya en herramientas distintas según la fase:

- **Revisión de diseño**: [EcoSimulateur](https://www.figma.com/community/plugin/1430170108116488365/ecosimulateur) (plugin de Figma) da una respuesta inmediata sobre el impacto de una maqueta mientras todavía se pueden modificar las decisiones. Para buscar otra solución antes de fijar una elección que sería costoso deshacer, los [40 principios de innovación de TRIZ](https://innover-malin.com/triz-pour-les-nuls-partie-2-40-principes-d-innovation/) (en francés: segmentar, simplificar, hacerlo de otra manera…) sirven de guía de taller. Véase la página [Herramientas > UX Designer](../../../outils/par-metier/ux-designer/).
- **Revisión de código**: [GreenIT-Analysis](https://github.com/cnumr/GreenIT-Analysis), [EcoSonar](https://github.com/green-code-initiative/EcoSonar) y las herramientas de medición por proceso (Scaphandre, GreenFrame) permiten objetivar el coste ambiental del código producido; véase el detalle completo en las páginas [Herramientas > Dev Front](../../../outils/par-metier/dev-front/) y [Herramientas > Dev Back](../../../outils/par-metier/dev-back/).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Empreinte Projet (ADEME)" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

El medio de prueba remite a este método para construir el **árbol de consecuencias** de cada funcionalidad. La herramienta web Empreinte Projet de la ADEME y su guía metodológica se presentan en la pestaña [«Empreinte Projet (ADEME)»](../../strategie/1-1_evaluation-utilite/#sources-empreinte-projet-ademe) del criterio 1.1. Solo cambia el alcance: el 1.1 cuestiona la utilidad del servicio en su conjunto, antes del proyecto; el 2.6 aplica el mismo árbol a **cada funcionalidad**, durante la revisión de diseño.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Arquitecto de software, Desarrollador

El criterio 2.6 coincide con la [recomendación n.º 1 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=1) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Validar el alcance y la cobertura funcional del proyecto», que lleva la cuestión más allá del árbol de consecuencias: ¿se considera cada función en relación con su importancia real? ¿Tienen las funciones secundarias un impacto menor que las principales? ¿Se reutilizan los datos del análisis del ciclo de vida cuando se adapta un servicio existente en lugar de recalcularlos cada vez? ¿Es la funcionalidad la que guía las decisiones técnicas, y no el atractivo de una tecnología de moda?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) sitúan esta revisión ya en la ideación, en [**«{{< lang en >}}Integrate sustainability into every stage of the ideation process{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#integrate-sustainability-into-every-stage-of-the-ideation-process). El criterio de éxito «{{< lang en >}}Wireframes and prototypes{{< /lang >}}» pide probar pronto las ideas, con maquetas y prototipos rápidos, para «{{< lang en >}}avoid unnecessary development work and resource use{{< /lang >}}» (evitar trabajo de desarrollo y uso de recursos innecesarios). «{{< lang en >}}Environmental ideation{{< /lang >}}» pide tener en cuenta los límites planetarios desde esta fase, por ejemplo con historias de usuario relativas al clima («{{< lang en >}}climate-specific user stories{{< /lang >}}»).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**, con una justificación de una sola frase: «No se ha identificado ninguna revisión de diseño hasta la fecha.» La declaración no dice nada de la revisión de código. Para contar en este criterio, esta debe, como la revisión de diseño, tener en cuenta la huella ambiental del servicio.

El [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marca este criterio como «En curso de validación»: «se ha realizado una revisión de diseño en forma de revisión visual de las maquetas del sitio». La declaración no menciona ninguna revisión de código. Tampoco dice si la revisión de las maquetas tuvo en cuenta la huella ambiental, con el árbol de consecuencias que piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como **«No validado»**: «por defecto, ecodiseñamos cada funcionalidad, pero no tenemos una revisión humana externa dedicada para cada adición.» Sin embargo, el criterio no pide una revisión externa, sino una revisión de diseño realizada con todo el equipo y, después, una revisión de código. Unos reflejos de ecodiseño sobre la marcha no bastan; una revisión formalizada, aunque sea interna, permitiría validar el criterio.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software, Desarrollador

- el [criterio 1.4](../../strategie/1-4_revue-ecoconception/) (revisión de ecodiseño): la revisión de conjunto, a intervalos regulares;
- el [criterio 3.1](../../architecture/3-1_architecture-composants/) (componentes ecodiseñados): la elección de los componentes se debate en la revisión de diseño;
- el [criterio 2.9](../2-9_composants-interface/) (componentes de interfaz): su impacto se examina antes de integrarlos;
- el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): un umbral que se puede comprobar automáticamente en cada modificación.

{{% /tab %}}
{{< /tabs >}}
