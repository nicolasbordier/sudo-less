---
weight: 550
title: "Data Scientist: criterios del RGESN"
linkTitle: "Data Scientist"
description: "El papel y las acciones concretas de un data scientist en un enfoque de ecodiseño digital."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El data scientist decide si hay que entrenar un modelo, con qué datos, con qué método y con qué frecuencia, y después qué modelo responde a los usuarios. El entrenamiento se ha considerado durante mucho tiempo la etapa que más consume; con la IA generativa, la parte de la inferencia aumenta, porque cada petición de un usuario recurre a ella, como recuerda el [criterio 9.7](../../../rgesn/algorithmie/9-7_strategie-inference/). La familia Algoritmia del RGESN pide justificar estas decisiones con mediciones.

Los criterios están clasificados por familia del RGESN. Empiece por los criterios **prioritarios**: son los que más pesan en la [puntuación de avance](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/): Recogida de datos | Recomendado | Recoger solo los datos estrictamente necesarios, también para entrenar un modelo. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivo y supresión de los contenidos obsoletos | Recomendado | Archivar o suprimir los conjuntos de datos y los modelos que han quedado obsoletos. |

## 8. Alojamiento {id="8-hébergement"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [8.6](../../../rgesn/hebergement/8-6_localisation/): Localización del alojamiento | Recomendado | Entrenar y ejecutar la inferencia en un país cuya electricidad tenga pocas emisiones de carbono. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Cálculos y transferencias asíncronos en el momento adecuado | Recomendado | Planificar los entrenamientos que pueden esperar en las horas en las que la electricidad tiene menos emisiones de carbono. |

## 9. Algoritmia {id="9-algorithmie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [9.1](../../../rgesn/algorithmie/9-1_necessite-entrainement/): Necesidad de una fase de entrenamiento | Prioritario | Comprobar que no basta una regla, una búsqueda clásica o un modelo existente, antes de entrenar. |
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/): Método de aprendizaje más sobrio | Prioritario | Establecer una referencia simple (regresión, Naive Bayes, árbol de decisión) y aumentar la complejidad solo si la precisión lo exige, con mediciones que lo demuestren. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Limitar la cantidad de entrenamiento | Prioritario | Partir de un modelo preentrenado, medir la energía de cada entrenamiento y detenerlo cuando la calidad ya no mejore. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Datos de aprendizaje limitados a lo necesario | Prioritario | Trazar la curva de aprendizaje con los datos disponibles antes de cualquier nueva recogida. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/): Frecuencia de reentrenamiento de los modelos | Prioritario | Fijar condiciones que activen el reentrenamiento (descenso de la calidad, deriva de los datos) en lugar de un calendario. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/): Compresión de los modelos | Recomendado | Probar la cuantización después del entrenamiento, con 8 bits y después con 4, midiendo la calidad en cada etapa. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Estrategia de inferencia sobria | Prioritario | Elegir el modelo más pequeño que sea suficiente, limitar la longitud de las respuestas y estimar la energía de cada respuesta. |

---

Véase la página [Data Scientist: herramientas](../../../outils/par-metier/data-scientist/) para conocer las herramientas concretas que permiten medir y comprobar cada uno de estos puntos.
