---
weight: 500
title: "9.5 - Frecuencia de reentrenamiento de los modelos"
description: "Criterio 9.5 del RGESN: activar un reentrenamiento con una señal medida (descenso de la calidad, deriva de los datos, comentarios de los usuarios, obligación legal) en lugar de con un calendario fijo, y documentar estas condiciones."
icon: "event_repeat"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## ¿Optimiza el servicio digital la frecuencia de actualización y de reentrenamiento de los modelos en función de sus necesidades y de su público objetivo?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Algoritmia |
| **Criterio** | 9.5 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no incluye una fase de entrenamiento |
| **Perfiles implicados** | Responsable del proyecto, Data Scientist, Responsable de marketing de producto |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.5/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Se trata de cuestionar la frecuencia de las actualizaciones y de los reentrenamientos de los modelos subyacentes al servicio digital en función de las necesidades reales del servicio (en términos de calidad y de verificabilidad) y de las necesidades del público objetivo. Cada actualización o nuevo entrenamiento consume recursos y genera emisiones de gases de efecto invernadero.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Establecer desde el diseño del servicio los parámetros que activan un reentrenamiento del modelo. Estos parámetros deberán tener en cuenta las necesidades reales del servicio y de los usuarios, en particular en términos de calidad, de fiabilidad y de verificabilidad. Analizar los datos de utilización del servicio digital para ajustar de forma continua las necesidades en términos de actualización de los modelos. Tener en cuenta los comentarios de los usuarios, las evoluciones tecnológicas y los cambios en el entorno competitivo para determinar la frecuencia óptima de las actualizaciones y del reentrenamiento. Minimizar en la medida de lo posible el reentrenamiento de los modelos algorítmicos del servicio.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Fijar las condiciones que activan el reentrenamiento o la actualización de los modelos algorítmicos del servicio basándose en las necesidades reales de los usuarios o en eventuales obligaciones legales. Minimizar la frecuencia de estas operaciones en un enfoque de sobriedad. Documentar estos alcances y las elecciones realizadas en la declaración de ecodiseño del servicio, justificando que se han tenido en cuenta los principios de ecodiseño.

El criterio se valida si se demuestra que la frecuencia de reentrenamiento es proporcional a las necesidades del servicio y del público objetivo y se minimiza, en la medida de lo posible, gracias al seguimiento de indicadores (de rendimiento, de satisfacción y de consumo de recursos).

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Data Scientist, Responsable del proyecto

**1. Crear una muestra de control**: unos cientos de entradas recientes, anotadas, que se renuevan periódicamente. Es la que muestra si el modelo se degrada.

**2. Escribir las condiciones de activación**, siguiendo el modelo de la tabla de la pestaña [«Activar con una señal»](#complement-declencher-sur-un-signal), con sus umbrales, antes de la puesta en producción.

**3. Seguir las tres familias de indicadores** que cita el medio de prueba: rendimiento (precisión en la muestra), satisfacción (comentarios, correcciones) y consumo (energía de cada entrenamiento, medida por ejemplo con [CodeCarbon](https://github.com/mlco2/codecarbon) como en el [criterio 9.3](../9-3_quantite-entrainement/)).

**4. Preferir un ajuste a un reentrenamiento completo** cuando se activa una señal: el modelo aprende los datos nuevos, con una muestra de los antiguos para no olvidar lo que sabía. En el caso de una red neuronal preentrenada, [LoRA](https://arxiv.org/abs/2106.09685), disponible en la biblioteca [PEFT](https://github.com/huggingface/peft) de Hugging Face, solo entrena una pequeña parte de los parámetros: para GPT-3, sus autores indican 10 000 veces menos parámetros entrenables y 3 veces menos memoria de GPU que un ajuste completo.

**5. Planificar el entrenamiento en el momento adecuado**, cuando la electricidad emite poco carbono ([criterio 8.10](../../hebergement/8-10_decalage-asynchrone/)).

**6. Documentar** en la declaración de ecodiseño: las condiciones de activación, los umbrales, y la fecha y el motivo de los últimos reentrenamientos.

{{% /tab %}}

{{% tab tabName="Activar con una señal" id="Déclencher sur un signal" %}}

Perfiles implicados: Data Scientist, Responsable de marketing de producto

Un reentrenamiento «todos los meses» se activa incluso cuando el modelo todavía funciona. El RGESN pide, por el contrario, unas **condiciones de activación** fijadas desde el diseño. Un ejemplo, para adaptar:

| Señal | Medición | Umbral de activación |
|---|---|---|
| Descenso de la calidad | Precisión en una muestra reciente, anotada cada mes | Por debajo del nivel de satisfacción del [criterio 9.1](../9-1_necessite-entrainement/) |
| Deriva de los datos | Parte de las entradas que el modelo no conoce: nuevos términos, nuevas categorías | Por encima de una parte fijada en el diseño, el 10 %, por ejemplo |
| Comentarios de los usuarios | Avisos de errores, tasa de corrección manual | Aumento duradero durante varias semanas |
| Obligación legal | Nueva normativa, datos que deben retirarse | En cuanto se aplique |

Una **evolución tecnológica**, como un nuevo modelo publicado, solo es una señal si aporta una mejora medida en una de estas líneas. La pestaña [«RIA (GreenIT)»](#sources-ria-greenit) propone otros activadores.

**El responsable de marketing de producto** tiene aquí un papel, porque la presión competitiva empuja a actualizar con más frecuencia. El RGESN la cita entre los elementos que hay que considerar, pero pide minimizar la frecuencia: una nueva versión debe aportar una mejora que el usuario perciba.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Perfiles implicados: Data Scientist, Responsable de marketing de producto

El [RIA](https://ria.greenit.fr/) del Collectif GreenIT (en francés) propone activadores similares en su ficha [0019 «Definir criterios estrictos que justifiquen un reentrenamiento»](https://ria.greenit.fr/fr/fiches/RIA_0019-definir-des-criteres-stricts-justifiant-un-reentrainement): datos de mucha mejor calidad, comentarios de los usuarios, nuevos públicos o nuevas funcionalidades. Su principio de validación: ningún entrenamiento sin haber evaluado su retorno de la inversión. Vincula esta ficha al criterio 9.3, pero corresponde al 9.5.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable del proyecto, Data Scientist

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) plantean una regla similar para los datos, en la ficha [**«{{< lang en >}}Define the frequency of data refreshes{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#define-the-frequency-of-data-refreshes): fijar el ritmo de actualización «{{< lang en >}}based on user needs, accuracy requirements, and resource efficiency{{< /lang >}}». El 9.5 aplica la misma lógica a los modelos.

En la ficha [**«{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), el criterio «{{< lang en >}}Environmental responsibilities{{< /lang >}}» pide medir los impactos «{{< lang en >}}throughout their lifecycle{{< /lang >}}»: cada reentrenamiento forma parte de él.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 16 de diciembre de 2026.

| Sitio | Declaración |
|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No aplicable |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | No aplicable |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No aplicable |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) | Familia «Aprendizaje automático» al 100 % (autodiagnóstico de diciembre de 2025) |

Ninguno de los servicios analizados entrena ni reentrena un modelo. **compar:IA** plantea la misma pregunta para la lista de los modelos que propone: su [declaración de ecodiseño](https://arene.comparia.beta.gouv.fr/eco-design) cita «la selección y el seguimiento de los modelos propuestos» entre sus acciones.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Data Scientist

- el [criterio 9.3](../9-3_quantite-entrainement/) (cantidad de entrenamiento): cada reentrenamiento se mide como el primero;
- el [criterio 9.4](../9-4_donnees-apprentissage/) (datos de aprendizaje): un ajuste solo necesita los datos nuevos o corregidos, y una muestra de los antiguos;
- el [criterio 8.10](../../hebergement/8-10_decalage-asynchrone/) (procesamientos diferidos): un reentrenamiento puede esperar casi siempre unas horas.

{{% /tab %}}
{{< /tabs >}}
