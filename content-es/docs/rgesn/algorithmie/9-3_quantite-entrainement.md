---
weight: 300
title: "9.3 - Limitar la cantidad de entrenamiento"
description: "Criterio 9.3 del RGESN: reutilizar un modelo preentrenado, ajustar solo lo necesario, medir la energía de cada entrenamiento frente a su precisión y entrenar allí donde la electricidad tiene pocas emisiones de carbono."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-06"
draft: false
toc: true
---

---

## ¿Ha implantado el servicio digital mecanismos para limitar la cantidad de entrenamiento necesaria para su funcionamiento?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Algoritmia |
| **Criterio** | 9.3 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital no incluye una fase de entrenamiento |
| **Perfiles implicados** | Responsable del proyecto, Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Limitar la fase de entrenamiento que utiliza el servicio digital eligiendo modelos ya existentes y preentrenados. Evitar el sobreentrenamiento controlando el consumo energético del mecanismo elegido.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Utilizar un modelo ya entrenado o, en su defecto, un fine-tuning de un modelo preentrenado.

Aplicar las herramientas que permitan producir métricas de consumo de recursos (CPU / GPU / TPU / energías, etc.) y correlacionarlas con métricas de calidad (precisión, etc.) a fin de limitar el consumo a lo estrictamente necesario.

Asegurarse de utilizar CPU, GPU o TPU eficientes, cuya localización geográfica sea coherente con las actividades en cuestión y que minimice la huella ambiental (en particular, en un país con la intensidad de carbono más baja posible).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Antes del diseño del servicio, elaborar un estado de la técnica de los modelos existentes que puedan asemejarse a la funcionalidad prevista. Utilizar un modelo preentrenado, si es necesario añadiendo componentes complementarios (fine-tuning). Si el servicio no utiliza un modelo preexistente (ya entrenado o preentrenado), justificar en la declaración de ecodiseño en qué se diferencia el caso de uso de lo que existe en el estado de la técnica.

Por otra parte, para validar el criterio, el servicio debería haber implantado el seguimiento de indicadores de consumo de recursos y de calidad de las funciones de la fase de aprendizaje para garantizar la optimización de la cantidad de entrenamiento subyacente al funcionamiento del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Data Scientist

**1. Estimar antes de empezar.** El [documento marco de EcoInfo](https://hal.science/hal-03853135) sobre los proyectos de IA (2022, en francés) da los elementos: orden de magnitud del número de parámetros, número de entrenamientos previstos en toda la vida del servicio y número de ejecuciones del modelo (basta una horquilla), horas de cálculo en procesador y en tarjeta gráfica, PUE y lugar del centro de datos. El cálculo es sencillo: la energía es la del procesador, la tarjeta gráfica y la memoria, multiplicada por el PUE; las emisiones son esta energía multiplicada por el factor de emisión de la electricidad, que depende del lugar y del momento. La calculadora [Green Algorithms](https://calculator.green-algorithms.org/) hace este cálculo en línea y le añade una parte de la fabricación del hardware, que CodeCarbon no contabiliza. El documento recuerda que la sobriedad de un servicio no depende de la eficiencia de un solo cálculo, sino de esta eficiencia multiplicada por el uso total: de ahí el interés de contabilizar también los reentrenamientos ([criterio 9.5](../9-5_frequence-reentrainement/)).

**2. Medir cada entrenamiento** y compararlo con su calidad. Con CodeCarbon:

```python
from codecarbon import OfflineEmissionsTracker

# output_methods=[]: sin archivo CSV
medicion = OfflineEmissionsTracker(country_iso_code="FRA", output_methods=[])
medicion.start()
modelo.fit(X_entrenamiento, y_entrenamiento)
emisiones = medicion.stop()                              # kgCO2eq
energia = medicion.final_emissions_data.energy_consumed  # kWh
precision = modelo.score(X_prueba, y_prueba)
```

Probado el 16 de diciembre de 2026 con CodeCarbon 3.3.3 (véase el [criterio 9.2](../9-2_methode-apprentissage/)), que sustituye el antiguo parámetro `save_to_file` por `output_methods`. Sin acceso de lectura a los contadores RAPL del procesador (`/sys/class/powercap`), CodeCarbon recurre a una estimación a partir de la carga del procesador, y lo indica en su registro, con el comando que da este acceso. Para una medición, hay que dárselo.

**3. Detener el entrenamiento cuando la calidad ya no mejora.** La mayoría de las bibliotecas lo permiten: `early_stopping=True` en scikit-learn, el callback `EarlyStopping` en Keras. El entrenamiento se interrumpe en cuanto la puntuación en un conjunto de validación deja de mejorar.

**4. Trazar la curva precisión-energía** de los ensayos sucesivos: a partir de cierto punto, cada punto de precisión cuesta mucha más energía que el anterior. El nivel de satisfacción del [criterio 9.1](../9-1_necessite-entrainement/) indica dónde detenerse.

**5. Elegir dónde y cuándo entrenar**: en un país cuya electricidad tenga pocas emisiones de carbono ([criterio 8.6](../../hebergement/8-6_localisation/)), en hardware reciente y bien ocupado, y en el momento en que la red emite menos carbono en el caso de los entrenamientos que pueden esperar ([criterio 8.10](../../hebergement/8-10_decalage-asynchrone/)).

**6. Documentar** en la declaración de ecodiseño: el modelo de partida, lo que se ha entrenado, la energía y la precisión obtenidas.

{{% /tab %}}

{{% tab tabName="Reutilizar en lugar de entrenar" id="Réutiliser plutôt qu'entraîner" %}}

Perfiles implicados: Data Scientist, Arquitecto de software

Del menos costoso al más costoso:

| Enfoque | Qué se entrena |
|---|---|
| Modelo preentrenado utilizado tal cual | Nada |
| Ajuste parcial (LoRA, últimas capas) | Una pequeña parte de los parámetros |
| Ajuste completo de un modelo preentrenado | Todos los parámetros, a partir de un punto de partida |
| Entrenamiento desde cero | Todos los parámetros, desde valores aleatorios |

**El estado de la técnica se consulta antes de diseñar**, como pide el medio de prueba: catálogos de modelos por tarea (el Hub de Hugging Face, por ejemplo), artículos y modelos publicados por la comunidad. La pestaña [«RIA (GreenIT)»](#sources-ria-greenit) cita otros catálogos.

**El ajuste parcial cambia el orden de magnitud.** Para GPT-3, los autores de [LoRA](https://arxiv.org/abs/2106.09685) indican que el método «{{< lang en >}}can reduce the number of trainable parameters by 10,000 times and the GPU memory requirement by 3 times{{< /lang >}}», con respecto a un ajuste completo.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Perfiles implicados: Data Scientist, Responsable de RSE/sostenibilidad digital

La [AFNOR Spec 2314](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) propone un método de evaluación de los impactos en todo el ciclo de vida del servicio de IA, entrenamiento incluido: es el marco de los indicadores que el 9.3 pide seguir.

Mistral AI la aplicó a su modelo Mistral Large 2, en un [análisis del ciclo de vida](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai/) publicado el 22 de julio de 2025. El estudio se realizó con Carbone 4 y el apoyo de la ADEME, y lo revisaron las consultoras Resilio y Hubblo. Cuantifica la huella de Mistral Large 2 en enero de 2025, «después de 18 meses de utilización»: 20,4 ktCO2eq, 281 000 m³ de agua consumida y 660 kg de equivalente de antimonio. Este total abarca todo el ciclo de vida del modelo en esa fecha, incluida la fabricación del hardware; el entrenamiento y la inferencia suman juntos el 85,5 % de las emisiones, sin que se publique la parte de cada uno. El editor considera esenciales tres indicadores: el impacto absoluto del entrenamiento, el impacto marginal de cada inferencia ([criterio 9.7](../9-7_strategie-inference/)) y la parte de la inferencia en el impacto de todo el ciclo de vida, que muestra si el entrenamiento está suficientemente amortizado.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Perfiles implicados: Data Scientist, Arquitecto de software

El [RIA](https://ria.greenit.fr/) del Collectif GreenIT (en francés) lo recoge en su ficha [0018 «Utilizar modelos ya entrenados»](https://ria.greenit.fr/fr/fiches/RIA_0018-utiliser-des-modeles-deja-entraines): ningún modelo desarrollado sin una búsqueda previa de un modelo ya entrenado que responda a la necesidad. Cita los catálogos de modelos de Kaggle, de Hugging Face y de TensorFlow.

Vincula también al 9.3 su ficha 0019, sobre los criterios que justifican un reentrenamiento, que corresponde más bien al [criterio 9.5](../9-5_frequence-reentrainement/).

{{% /tab %}}

{{% tab tabName="Lo que exige la ley" id="Ce que la loi impose" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

El [reglamento europeo de inteligencia artificial](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32024R1689) (Reglamento (UE) 2024/1689) impone, desde el 2 de agosto de 2025, a los proveedores de modelos de IA de uso general una documentación técnica que incluye «los recursos computacionales utilizados para entrenar el modelo» y «el consumo de energía conocido o estimado del modelo» (artículo 53 y anexo XI). Si se desconoce, «podrá hacerse una estimación del consumo de energía a partir de la información relativa a los recursos computacionales utilizados».

Esta documentación se facilita, previa solicitud, a la Oficina de IA y a las autoridades nacionales; no es pública. Los modelos publicados con una licencia libre, pesos incluidos, están exentos, salvo si presentan un riesgo sistémico. Un servicio que utiliza o ajusta un modelo existente no suele estar sujeto a esta obligación: según las [directrices de la Comisión Europea](https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-gpai-providers) (julio de 2025), quien ajusta un modelo solo se convierte en su proveedor si el ajuste moviliza más de un tercio del cálculo del entrenamiento inicial. Para los demás, el seguimiento que pide el 9.3 sigue siendo voluntario.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Data Scientist, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026), en la ficha [**«{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), piden «{{< lang en >}}Optimize models and deployment processes for efficiency{{< /lang >}}» y medir los impactos «{{< lang en >}}throughout their lifecycle{{< /lang >}}», incluidos los de terceros, con «{{< lang en >}}credible estimates{{< /lang >}}» a falta de datos directos.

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

**compar:IA** ilustra la primera línea de la tabla de la pestaña [«Reutilizar en lugar de entrenar»](#complement-reutiliser-plutot-quentrainer): no entrena ningún modelo y recurre a modelos existentes. Su [declaración de ecodiseño](https://arene.comparia.beta.gouv.fr/eco-design) reconoce un límite: el impacto del entrenamiento de estos modelos, que realizan sus editores, no puede medirse directamente.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Data Scientist

- el [criterio 9.2](../9-2_methode-apprentissage/) (método de aprendizaje): primero, el método más simple;
- el [criterio 9.4](../9-4_donnees-apprentissage/) (datos de aprendizaje): menos datos es también menos entrenamiento;
- el [criterio 9.5](../9-5_frequence-reentrainement/) (frecuencia de reentrenamiento): cada nuevo entrenamiento pasa por la misma medición;
- el [criterio 8.10](../../hebergement/8-10_decalage-asynchrone/) (procesamientos diferidos): un entrenamiento es un cálculo asíncrono.

{{% /tab %}}
{{< /tabs >}}
