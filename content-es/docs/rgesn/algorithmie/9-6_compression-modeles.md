---
weight: 600
title: "9.6 - Compresión de los modelos"
description: "Criterio 9.6 del RGESN: reducir el tamaño de los modelos mediante cuantización, destilación o poda, medir la calidad antes y después e indicar las ganancias obtenidas en la declaración de ecodiseño."
icon: "unfold_less"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-31"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital técnicas de compresión para los modelos utilizados en la fase de entrenamiento?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Algoritmia |
| **Criterio** | 9.6 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no incluye una fase de entrenamiento |
| **Perfiles implicados** | Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.6/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Comprimir los modelos de inteligencia artificial (reducción de la complejidad de los modelos) para reducir el impacto ambiental.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Comprimir los modelos mediante los siguientes métodos:

- Sparsification;
- Pruning;
- Unificación;
- Local scaling (para limitar el impacto de la cuantización);
- Batch norm folding (reducir la redundancia de ciertos parámetros);
- Cuantización;
- Destilación;
- ...

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el servicio digital justifica la aplicación de métodos de compresión de modelos, indicando las ganancias obtenidas en la declaración de ecodiseño del servicio digital.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

La compresión se hace durante el entrenamiento o después de él, pero es sobre todo la **inferencia** la que se beneficia: un modelo más pequeño requiere menos memoria, menos cálculo y, a menudo, menos tarjetas gráficas en cada utilización ([criterio 9.7](../9-7_strategie-inference/)).

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Data Scientist

**1. Medir la referencia** antes de cualquier compresión: calidad en el conjunto de prueba, tamaño del modelo, tiempo de respuesta, memoria ocupada.

**2. Probar primero la cuantización después del entrenamiento**, la más simple: 8 bits y después 4 bits. Las principales herramientas de despliegue la ofrecen (PyTorch, ONNX Runtime, llama.cpp, vLLM).

**3. Medir la calidad en cada etapa**, en el mismo conjunto de prueba, y detenerse cuando baje del nivel de satisfacción del [criterio 9.1](../9-1_necessite-entrainement/).

**4. Si el modelo sigue siendo demasiado grande**, contemplar la destilación hacia un modelo más pequeño, o la poda. Requieren un entrenamiento adicional, que hay que medir como en el [criterio 9.3](../9-3_quantite-entrainement/).

**5. Documentar las ganancias**, como exige el medio de prueba: método, tamaño antes y después, calidad antes y después y, si es posible, energía por inferencia.

{{% /tab %}}

{{% tab tabName="Los métodos" id="Les méthodes" %}}

Perfiles implicados: Data Scientist, Arquitecto de software

Los principales métodos que cita el RGESN:

| Método | Principio |
|---|---|
| Cuantización | Almacenar y calcular los parámetros con menos bits: 8 o 4 en lugar de 16 o 32 |
| Destilación | Entrenar un modelo pequeño «alumno» para que reproduzca las respuestas de un modelo grande «maestro» |
| Poda (*pruning*) | Retirar las conexiones o las neuronas que contribuyen poco al resultado |
| Dispersión (*sparsification*) | Forzar a cero una gran parte de los parámetros, para calcular solo los demás |
| *Batch norm folding* | Fusionar las capas de normalización en las capas vecinas, una vez terminado el entrenamiento |

El RGESN cita también el *local scaling*, que sirve para limitar la pérdida de precisión debida a la cuantización. El RIA del Collectif GreenIT recoge tres de los métodos de la tabla (pestaña [«RIA (GreenIT)»](#sources-ria-greenit)).

**Un ejemplo publicado: la destilación.** Los autores de [DistilBERT](https://arxiv.org/abs/1910.01108) redujeron el tamaño de BERT «{{< lang en >}}by 40%{{< /lang >}}», conservando «{{< lang en >}}97% of its language understanding capabilities{{< /lang >}}» y siendo «{{< lang en >}}60% faster{{< /lang >}}».

{{% /tab %}}

{{% tab tabName="Lo que cambia la cuantización" id="Ce que la quantification change" %}}

Perfiles implicados: Data Scientist, Responsable de RSE/sostenibilidad digital

**En un modelo pequeño, probado.** El 16 de diciembre de 2026, los parámetros de la regresión logística del [criterio 9.2](../9-2_methode-apprentissage/) (788 460 coeficientes) se almacenaron con menos bits: en números de coma flotante más cortos y después en enteros, con una escala por tema para recuperar el orden de magnitud de los valores originales:

| Formato de los parámetros | Peso del modelo | Precisión de la clasificación |
|---|---:|---:|
| Números de coma flotante, 64 bits | 6,31 MB | 67,49 % |
| Números de coma flotante, 32 bits | 3,15 MB | 67,49 % |
| Números de coma flotante, 16 bits | 1,58 MB | 67,49 % |
| Enteros, 8 bits | 0,79 MB | 67,46 % |
| Enteros, 4 bits | 0,39 MB | 64,92 % |

Con 16 bits, el modelo pesa cuatro veces menos, sin pérdida de precisión. En enteros de 8 bits, pesa ocho veces menos, a cambio de 0,03 puntos de precisión. Con 4 bits, pierde 2,6 puntos: es el nivel de satisfacción del [criterio 9.1](../9-1_necessite-entrainement/) el que dice si hay que detenerse antes.

**En un gran modelo de lenguaje, estimado.** Según el método [EcoLogits](https://ecologits.ai/latest/) (versión 0.12.0), el número de tarjetas gráficas necesarias depende de la memoria que ocupa el modelo. Para un modelo de 70 000 millones de parámetros y una respuesta de 400 tokens:

| Cuantización | Memoria del modelo | Tarjetas de 80 GB | Energía estimada por respuesta |
|---|---:|---:|---:|
| 16 bits | 168 GB | 4 | 0,26 Wh |
| 8 bits | 84 GB | 2 | 0,13 Wh |
| 4 bits | 42 GB | 1 | 0,07 Wh |

La estimación solo tiene en cuenta el número de tarjetas: no dice nada de la calidad de las respuestas, que puede bajar con 4 bits. Es esta pérdida la que hay que medir.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Perfiles implicados: Data Scientist, Arquitecto de software

El [RIA](https://ria.greenit.fr/) del Collectif GreenIT (en francés), en su ficha [0021 «Comprimir los modelos»](https://ria.greenit.fr/fr/fiches/RIA_0021-compresser-les-modeles), recoge tres de los métodos que cita el RGESN: la destilación, la poda y la cuantización. Su principio de validación: ningún modelo utilizado sin haber evaluado el interés de una compresión.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Data Scientist, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) empiezan la ficha [**«{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies) con el uso de datos y modelos «{{< lang en >}}suitably sized{{< /lang >}}», de un tamaño adaptado. Su criterio de éxito «{{< lang en >}}Environmental responsibilities{{< /lang >}}» pide «{{< lang en >}}Optimize models and deployment processes for efficiency{{< /lang >}}»: la compresión es un medio directo para ello.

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

Ninguno de los servicios analizados entrena un modelo. **compar:IA** utiliza modelos entrenados por otros, y no elige su compresión. Su [declaración de ecodiseño](https://arene.comparia.beta.gouv.fr/eco-design) cita, en cambio, «la presentación de modelos de tamaños y características diferentes». Comparar un modelo pequeño con uno grande, con una misma pregunta, permite al usuario juzgar si la diferencia de tamaño se nota en la respuesta.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Data Scientist

- el [criterio 9.7](../9-7_strategie-inference/) (estrategia de inferencia): es ahí donde la compresión produce sus ganancias;
- el [criterio 9.2](../9-2_methode-apprentissage/) (método de aprendizaje): un modelo más simple no necesita comprimirse;
- el [criterio 9.3](../9-3_quantite-entrainement/) (cantidad de entrenamiento): la destilación y la poda añaden un entrenamiento.

{{% /tab %}}
{{< /tabs >}}
