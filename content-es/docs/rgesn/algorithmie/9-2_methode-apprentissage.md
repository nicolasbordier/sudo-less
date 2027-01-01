---
weight: 200
title: "9.2 - Método de aprendizaje más sobrio"
description: "Criterio 9.2 del RGESN: empezar por el método de aprendizaje más simple, medir su precisión y su coste, y pasar a un modelo más complejo solo si la ganancia está demostrada."
icon: "scatter_plot"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-30"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital una fase de aprendizaje con un nivel de complejidad minimizado y proporcionado al uso efectivo del servicio?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Algoritmia |
| **Criterio** | 9.2 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no incluye una fase de entrenamiento |
| **Perfiles implicados** | Responsable del proyecto, Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Cuestionar la elección del método de aprendizaje para el servicio digital y elegir el método de entrenamiento más frugal, adecuado y proporcionado al uso del servicio.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Optar por la frugalidad dando preferencia a métodos simples, como una regresión o, en su defecto, redes neuronales simples, frente a tecnologías de aprendizaje profundo (deep learning) que consumen más recursos de cálculo.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar el consumo energético y de recursos materiales del método de entrenamiento que utiliza el servicio digital: este último debe haberse probado o estar reconocido como de bajo consumo de energía y de recursos.

Si el servicio no se basa en métodos de regresión u otros métodos poco costosos ({{< lang en >}}low-complex, low-cost{{< /lang >}}), justificar en la declaración de ecodiseño del servicio la necesidad de métodos de mayor consumo con una referencia a un estado de la técnica que precise la necesidad de métodos más complejos para el caso de uso previsto.

El criterio se valida si la elección del método de aprendizaje es la alternativa más sobria disponible según el estado de la técnica y las características del servicio, y si estas elecciones están documentadas en la declaración de ecodiseño asociada y pueden ser auditadas por un tercero.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Data Scientist, Arquitecto de software

**1. Establecer una referencia simple**: regresión logística o lineal, Naive Bayes, árbol de decisión. Se entrena en unos segundos en un ordenador corriente.

**2. Comparar con el nivel de satisfacción** fijado en el [criterio 9.1](../9-1_necessite-entrainement/). Si la referencia lo alcanza, detenerse.

**3. Aumentar la complejidad por niveles**: bosque de árboles, red pequeña y después aprendizaje profundo. En cada nivel, medir la precisión ganada y la energía gastada, con CodeCarbon, por ejemplo ([criterio 9.3](../9-3_quantite-entrainement/)).

**4. Conservar la tabla de los ensayos**, como la de la pestaña [«Una prueba: método simple o red neuronal»](#complement-un-test-simple-ou-reseau-de-neurones): método, precisión, duración, energía. Hace que la elección pueda «ser auditada por un tercero», como exige el medio de prueba.

**5. Documentar** en la declaración de ecodiseño: el método elegido, las alternativas probadas y la referencia del estado de la técnica si el método es complejo.

{{% /tab %}}

{{% tab tabName="Una prueba: método simple o red neuronal" id="Un test : simple ou réseau de neurones" %}}

Perfiles implicados: Data Scientist

Prueba realizada el 16 de diciembre de 2026 con scikit-learn 1.10.0, en el conjunto de datos público **20 Newsgroups**, sin los encabezados, firmas y citas de los mensajes. Se trata de clasificar mensajes en 20 temas: 11 314 textos de entrenamiento y 7532 de prueba, representados por los 39 423 términos presentes en al menos dos textos (TF-IDF). La precisión es la parte de los mensajes de prueba bien clasificados. La energía es la estimación de CodeCarbon 3.3.3, a partir de la carga de un procesador AMD Ryzen 7 7735HS.

| Método | Precisión | Entrenamiento | Energía estimada |
|---|---:|---:|---:|
| Naive Bayes (ComplementNB) | **71,4 %** | menos de 0,1 s | menos de 0,001 Wh |
| Regresión logística | 67,5 % | 10 s | 0,2 Wh |
| Red neuronal (una capa oculta de 256, parada temprana) | 71,0 % | 140 s | 1,4 Wh |

**El método más simple es aquí el más preciso.** La red neuronal requiere más de mil veces más tiempo que Naive Bayes, para una precisión ligeramente inferior, y siete veces más energía que la regresión logística. Esta última, más costosa que Naive Bayes, es la menos precisa de las tres: solo la medición permite ordenar los métodos.

El resultado depende del conjunto de datos: con imágenes o textos largos y ambiguos, una red puede dar mejores resultados. Es precisamente lo que debe mostrar la medición, antes de elegir.

El script de la prueba, para repetirla o adaptarla a otros datos:

```python
import time
from codecarbon import OfflineEmissionsTracker
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import ComplementNB
from sklearn.neural_network import MLPClassifier

quitar = ("headers", "footers", "quotes")    # encabezados, firmas, citas
entren = fetch_20newsgroups(subset="train", remove=quitar)
test = fetch_20newsgroups(subset="test", remove=quitar)
tfidf = TfidfVectorizer(min_df=2)            # términos presentes en al menos dos textos
X, X_test = tfidf.fit_transform(entren.data), tfidf.transform(test.data)

for modelo in (ComplementNB(), LogisticRegression(max_iter=1000),
               MLPClassifier(hidden_layer_sizes=(256,), early_stopping=True, random_state=0)):
    medicion = OfflineEmissionsTracker(country_iso_code="FRA", output_methods=[], log_level="warning")
    medicion.start()
    inicio = time.perf_counter()
    modelo.fit(X, entren.target)
    duracion = time.perf_counter() - inicio
    medicion.stop()
    print(type(modelo).__name__, f"{modelo.score(X_test, test.target):.1%}", f"{duracion:.1f} s",
          f"{medicion.final_emissions_data.energy_consumed * 1000:.3f} Wh")
```

La duración y la energía varían de una ejecución y de una máquina a otra; las precisiones, en cambio, se obtienen de forma idéntica.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Perfiles implicados: Data Scientist, Arquitecto de software

La [AFNOR Spec 2314](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) trata el 9.2 desde el punto de vista de la **eficiencia** del sistema: a igual necesidad, el modelo que menos consume.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Perfiles implicados: Data Scientist, Responsable del proyecto

El [RIA](https://ria.greenit.fr/) del Collectif GreenIT (en francés), en su ficha [0002 «No utilizar IA generativa si es posible responder a la necesidad con un algoritmo más ligero»](https://ria.greenit.fr/fr/fiches/RIA_0002-envisager-un-algorithme-plus-leger), constata que unas reglas de gestión clásicas u otros métodos de aprendizaje automático suelen ser más eficaces. Se apoya en el estudio de Luccioni et al. que presenta la pestaña [«El estado de la técnica»](#sources-letat-de-lart). Su principio de validación: ninguna funcionalidad de IA generativa sin búsqueda de una alternativa técnica.

{{% /tab %}}

{{% tab tabName="El estado de la técnica" id="L'état de l'art" %}}

Perfiles implicados: Data Scientist

El medio de prueba pide justificar todo método complejo con «un estado de la técnica». Un estudio responde a la pregunta en el caso de los grandes modelos.

En [**«{{< lang en >}}Power Hungry Processing: Watts Driving the Cost of AI Deployment?{{< /lang >}}»**](https://arxiv.org/abs/2311.16863) (FAccT 2024), Alexandra Sasha Luccioni, Yacine Jernite y Emma Strubell midieron la energía de 1000 inferencias en numerosas tareas. Su conclusión: las arquitecturas generativas polivalentes son «{{< lang en >}}orders of magnitude more expensive than task-specific systems{{< /lang >}}», «{{< lang en >}}even when controlling for the number of model parameters{{< /lang >}}».

Para clasificar textos, extraer informaciones o detectar un tema, un modelo especializado es, por tanto, la referencia de partida. Un gran modelo generativo, entrenado o ajustado para una tarea simple, debe demostrar qué aporta de más.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Data Scientist, Arquitecto de software

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026), en la ficha [**«{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), piden «{{< lang en >}}Prioritize approaches that minimize negative environmental impacts{{< /lang >}}».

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

Ninguno de los servicios analizados entrena un modelo: el criterio no se aplica. compar:IA solo publica la puntuación de la familia, sin detalle por criterio. La prueba de la pestaña [«Una prueba: método simple o red neuronal»](#complement-un-test-simple-ou-reseau-de-neurones) muestra el enfoque que se espera de un servicio que entrenara uno.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Data Scientist

- el [criterio 9.1](../9-1_necessite-entrainement/) (necesidad de un entrenamiento): el nivel de satisfacción que delimita la elección;
- el [criterio 9.3](../9-3_quantite-entrainement/) (cantidad de entrenamiento): medir el consumo de cada ensayo;
- el [criterio 9.7](../9-7_strategie-inference/) (estrategia de inferencia): un modelo simple también cuesta menos en cada utilización.

{{% /tab %}}
{{< /tabs >}}
