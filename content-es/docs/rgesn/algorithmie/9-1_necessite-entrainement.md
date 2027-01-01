---
weight: 100
title: "9.1 - Necesidad de una fase de entrenamiento"
description: "Criterio 9.1 del RGESN: antes de entrenar un modelo, comprobar que la necesidad está demostrada, probar una solución sin aprendizaje o un modelo existente y fijar un nivel de satisfacción suficiente."
icon: "quiz"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-06"
draft: false
toc: true
---

---

## ¿Se ha planteado el servicio digital la necesidad de una fase de entrenamiento para evitar un uso no justificado y desmedido?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Algoritmia |
| **Criterio** | 9.1 |
| **Fase** | Exploración |
| **Prioridad** | Prioritario |
| **Dificultad** | Baja |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable del proyecto, Responsable de I+D, Responsable de RSE/sostenibilidad digital, Data Scientist |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.1/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

La fase de aprendizaje o de entrenamiento se apoya en una infraestructura digital que, en ciertos casos, puede requerir la utilización de un importante volumen de datos y de cálculos. Muy extendida en el ámbito de la inteligencia artificial, la fase de entrenamiento puede generar un gran consumo de energía y de recursos. El objetivo es, por tanto, reducir la huella ambiental de la fase de aprendizaje evitando recurrir a estas técnicas si la necesidad no está demostrada, o eligiendo un método adaptado y proporcionado a las necesidades y características del servicio digital.

Se tratará, por tanto, de preguntarse por la necesidad de incluir una fase de entrenamiento en el servicio digital.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

No integrar una fase de entrenamiento en el servicio mientras la necesidad no esté demostrada. Para establecer esta necesidad, identificar el público objetivo y sus necesidades (véase «Puesta en práctica» del criterio 1.2) con respecto al servicio digital. Enumerar las funcionalidades del servicio esenciales para estas necesidades y preguntarse si es necesario o no incluir una fase de entrenamiento.

Convendrá preguntarse periódicamente por el valor añadido que se espera de la fase de entrenamiento: ¿mejora significativamente el servicio digital, al añadir una fase de entrenamiento, en la satisfacción de las necesidades de su público objetivo? ¿Es la mejora efectivamente perceptible y útil para el usuario?

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

No incluir una fase de entrenamiento mientras la necesidad no esté demostrada y, en su caso, preferir los métodos de búsqueda clásicos o soluciones existentes ya entrenadas.

Para demostrar la necesidad de una fase de entrenamiento, se tratará de identificar los públicos y las necesidades asociadas, y de hacer accesibles documentos de referencia que recojan los estudios, entrevistas, investigaciones y personas que han permitido definir el público objetivo y su necesidad.

Justificar en la declaración de ecodiseño el vínculo con las funcionalidades del servicio y las razones que explican la necesidad (si es pertinente) de incluir una fase de entrenamiento en el servicio digital, en particular en términos de valor añadido para el usuario. Si las necesidades están claramente establecidas, convendrá definir un nivel de satisfacción suficiente y elegir una cantidad de entrenamiento proporcionada.

El criterio se valida si el servicio no integra ningún aprendizaje no justificado. En caso de que se implante una fase de aprendizaje, los criterios de documentación mencionados anteriormente, que demuestran la utilidad de la fase de entrenamiento y su carácter proporcional con respecto a su público objetivo y a las funcionalidades en cuestión, deberán cumplirse también para validar el criterio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable del proyecto, Responsable de I+D

**1. Partir de las necesidades documentadas**: los estudios, entrevistas y personas del [criterio 1.2](../../strategie/1-2_cibles-utilisatrices/). El medio de prueba pide hacerlos accesibles.

**2. Escribir la hipótesis de valor** de cada funcionalidad de aprendizaje: qué mejora para el usuario y cómo se medirá.

**3. Probar primero la alternativa sin aprendizaje**, de la pestaña [«Antes de entrenar»](#complement-avant-dentrainer), y medir qué le falta.

**4. Fijar un nivel de satisfacción suficiente** antes de empezar: por ejemplo, «90 % de las solicitudes dirigidas al departamento correcto». Delimitará después el método ([criterio 9.2](../9-2_methode-apprentissage/)) y la cantidad de entrenamiento ([criterio 9.3](../9-3_quantite-entrainement/)).

**5. Volver a plantearse la necesidad** en cada revisión de ecodiseño ([criterio 1.4](../../strategie/1-4_revue-ecoconception/)): ¿se utiliza la funcionalidad? ¿Se percibe la mejora?

**6. Documentar** en la declaración de ecodiseño. Sin aprendizaje: «El servicio no utiliza aprendizaje automático.» Con aprendizaje: el vínculo con las necesidades, la alternativa probada y el nivel de satisfacción deseado.

{{% /tab %}}

{{% tab tabName="Antes de entrenar" id="Avant d'entraîner" %}}

Perfiles implicados: Responsable del proyecto, Data Scientist

Para cada funcionalidad que parece requerir aprendizaje, plantear las preguntas en orden y detenerse en la primera respuesta afirmativa:

| Pregunta | En caso afirmativo |
|---|---|
| ¿Está ausente la necesidad de las investigaciones con usuarios ([criterio 1.2](../../strategie/1-2_cibles-utilisatrices/))? | No desarrollar la funcionalidad |
| ¿Responden a la necesidad una regla, un formulario o una búsqueda clásica? | Utilizarlos |
| ¿Responde a ella un modelo ya entrenado o un servicio existente? | Utilizarlo ([criterio 9.3](../9-3_quantite-entrainement/)) |
| Si no | Entrenar, con el método más simple que sea suficiente ([criterio 9.2](../9-2_methode-apprentissage/)) |

Algunos ejemplos de alternativas sin aprendizaje:

| Necesidad | Sin aprendizaje |
|---|---|
| Encontrar un documento | Una búsqueda de texto completo (la de PostgreSQL, o un motor como Meilisearch) |
| Dirigir una solicitud al departamento correcto | Un formulario que pregunte la categoría, o reglas sobre palabras clave |
| Responder a las preguntas frecuentes | Una sección de preguntas frecuentes estructurada y su búsqueda |
| Detectar datos incoherentes | Controles en la introducción de datos y reglas de negocio |

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

RWEB no vincula ninguna ficha a la familia Algoritmia, y el GR491 no tiene ninguna familia dedicada al aprendizaje automático. Las fuentes de la familia Algoritmia son, por tanto, sobre todo el marco de la AFNOR sobre la IA frugal, el RIA del Collectif GreenIT, dedicado a la IA generativa, el documento marco de EcoInfo y las Web Sustainability Guidelines del W3C.

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

La [**AFNOR Spec 2314 «Marco general para la IA frugal»**](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) (en francés, junio de 2024, 100 páginas, consulta gratuita) nació de una iniciativa del ministerio francés de Transición Ecológica, en continuidad con el RGESN. Propone un método de evaluación de los impactos en todo el ciclo de vida y fichas de buenas prácticas. Distingue la **frugalidad** de un servicio de IA, que cuestiona la necesidad y el uso, de la **eficiencia** del sistema técnico. El 9.1 corresponde a la primera.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Perfiles implicados: Responsable del proyecto, Data Scientist

El [RIA](https://ria.greenit.fr/) del Collectif GreenIT (en francés) plantea las mismas preguntas para la IA generativa: no utilizarla si se puede responder a la necesidad sin IA, con reglas de gestión, estadísticas o asistencia humana ([0001](https://ria.greenit.fr/fr/fiches/RIA_0001-envisager-de-se-passer-d-ia)), o con un algoritmo más ligero ([0002](https://ria.greenit.fr/fr/fiches/RIA_0002-envisager-un-algorithme-plus-leger)). Su principio de validación: ninguna funcionalidad de IA generativa sin búsqueda de una alternativa.

{{% /tab %}}

{{% tab tabName="EcoInfo (CNRS)" %}}

Perfiles implicados: Responsable del proyecto, Responsable de I+D

El [documento marco «Evaluación ambiental de proyectos que implican métodos de IA»](https://hal.science/hal-03853135) de EcoInfo (CNRS, versión del 15 de marzo de 2022, en francés) se redactó a petición del mismo ministerio, para sus convocatorias de proyectos. Hace justificar en primer lugar la elección de la IA: ¿está adaptada al contexto, y qué beneficios e impactos aporta con respecto a otros métodos? Cuando un proyecto anuncia un beneficio ambiental, hace comparar también dos escenarios, uno sin IA y otro con ella. Hace enumerar después los efectos posibles del proyecto: obsolescencia, efectos rebote directos o indirectos, transformaciones de la sociedad. Para cada uno, pide una contramedida y la eficacia que se espera de ella; una compensación de carbono no lo es. Estas preguntas completan las de la pestaña [«Antes de entrenar»](#complement-avant-dentrainer), que se refieren a la necesidad.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) hacen de ello un criterio de éxito, «{{< lang en >}}Environmental responsibilities{{< /lang >}}», en la ficha [**«{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies): «{{< lang en >}}Evaluate the need for AI and emerging or disruptive technologies before implementation to avoid unnecessary resource use.{{< /lang >}}»

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 16 de diciembre de 2026.

| Sitio | Declaración | Justificación |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No aplicable | «no se utiliza IA en la actualidad», para toda la familia |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validado | «El sitio no integra ningún mecanismo de aprendizaje automático.» |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validado | — |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) | Familia «Aprendizaje automático» al 100 % (autodiagnóstico de diciembre de 2025) | — (solo la puntuación de la familia) |

**El Museo de Arte de Nantes** aplica el criterio como está previsto: un servicio sin aprendizaje lo valida, y lo dice.

**DiaLog** declara no aplicable toda la familia. Es correcto en los criterios de [9.2](../9-2_methode-apprentissage/) a [9.7](../9-7_strategie-inference/), que suponen un entrenamiento o una inferencia. El 9.1, en cambio, se aplica «a todos los servicios»: se valida desde el momento en que el servicio no utiliza ningún aprendizaje injustificado.

**compar:IA**, servicio del ministerio francés de Cultura, permite comparar dos modelos conversacionales existentes y recoge los votos de los usuarios. No entrena ningún modelo por sí mismo. Sus votos, publicados como conjuntos de datos, pueden servir a otros para ajustar sus modelos (véase el [criterio 9.4](../9-4_donnees-apprentissage/)).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable del proyecto

- el [criterio 1.1](../../strategie/1-1_evaluation-utilite/) (evaluación de la utilidad): la misma pregunta, planteada al servicio entero;
- el [criterio 1.2](../../strategie/1-2_cibles-utilisatrices/) (público objetivo): las necesidades que justifican, o no, el aprendizaje;
- el [criterio 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (funcionalidades de gran impacto): informar al usuario cuando una funcionalidad es costosa;
- los criterios [9.2](../9-2_methode-apprentissage/) y [9.3](../9-3_quantite-entrainement/): la continuación, una vez establecida la necesidad.

{{% /tab %}}
{{< /tabs >}}
