---
weight: 700
title: "Responsable del proyecto: criterios del RGESN"
linkTitle: "Responsable del proyecto"
description: "El papel y las acciones concretas de un responsable del proyecto en un enfoque de ecodiseño digital."
icon: "assignment_ind"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El responsable del proyecto toma las decisiones que comprometen todo el resto del enfoque: la propia utilidad del servicio, los objetivos ambientales fijados y los medios humanos dedicados al ecodiseño. Sin su compromiso desde el principio, los esfuerzos técnicos posteriores quedan aislados y son frágiles.

Los criterios están clasificados por familia del RGESN. Empiece por los criterios **prioritarios**: son los que más pesan en la [puntuación de avance](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [1.1](../../../rgesn/strategie/1-1_evaluation-utilite/): Evaluación de la utilidad | Prioritario | Cuestionar la utilidad real del servicio antes de iniciar su construcción y documentar este análisis. |
| [1.2](../../../rgesn/strategie/1-2_cibles-utilisatrices/): Público objetivo | Prioritario | Definir el público objetivo y sus necesidades reales, en coherencia con el alcance del servicio. |
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/): Referente de ecodiseño | Recomendado | Nombrar un referente de ecodiseño, con el tiempo y las atribuciones necesarias para actuar. |
| [1.5](../../../rgesn/strategie/1-5_objectifs-environnementaux/): Objetivos ambientales | Prioritario | Fijar objetivos cuantificados de reducción del impacto y seguir su avance a lo largo del tiempo. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/): Esfuerzos de código abierto | Recomendado | Decidir una política de apertura del código, incluidos los aspectos jurídicos (licencia). |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/): Proveedores e impactos ambientales | Prioritario | Incluir exigencias ambientales en las compras y en los contratos de los proveedores. |

## 3. Arquitectura {id="3-architecture"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Actualizaciones correctivas de los equipos | Prioritario | Comprometerse a una duración de las actualizaciones correctivas, alineada con la vida útil de los dispositivos previstos. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Disociación de las actualizaciones correctivas y evolutivas | Moderado | Exigir que las correcciones puedan instalarse sin las evoluciones. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Actualizaciones incrementales | Moderado | Distribuir actualizaciones incrementales en lugar de sustituir todo el código en cada versión. |

## 4. UX/UI

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/): Ausencia de procedimientos manipuladores (dark patterns) | Recomendado | Excluir los procedimientos manipuladores de los objetivos de marketing y de producto. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): Definición de vídeo adaptada al contenido y al dispositivo | Prioritario | Decidir la definición de los vídeos según su contenido, en lugar de la más alta por defecto. |

## 6. Frontend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Peso máximo y límite de peticiones por pantalla | Recomendado | Hacer del presupuesto de peso y de peticiones por pantalla una exigencia del producto. |

## 7. Backend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Periodos de conservación de los datos | Recomendado | Decidir los periodos de conservación de cada tipo de datos. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Información sobre un procesamiento en curso | Moderado | Exigir que se informe al usuario de un procesamiento en curso, con su duración estimada, para que no repita su solicitud. |

## 9. Algoritmia {id="9-algorithmie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [9.1](../../../rgesn/algorithmie/9-1_necessite-entrainement/): Necesidad de una fase de entrenamiento | Prioritario | Comprobar que un modelo de IA que haya que entrenar es realmente necesario antes de iniciar el proyecto. |
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/): Método de aprendizaje más sobrio | Prioritario | Optar por el método de aprendizaje menos complejo que sea suficiente para el uso. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Limitar la cantidad de entrenamiento | Prioritario | Limitar la cantidad de entrenamiento, partiendo si es posible de un modelo preentrenado. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/): Frecuencia de reentrenamiento de los modelos | Prioritario | Fijar la frecuencia de reentrenamiento según la necesidad real de los usuarios. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Estrategia de inferencia sobria | Prioritario | Elegir una estrategia de inferencia proporcionada al uso: el modelo más pequeño que sea suficiente, caché de las respuestas. |

---

Véase la página [Responsable del proyecto: herramientas](../../../outils/par-metier/porteur-de-projet/) para conocer los recursos y guías que ayudan a tomar estas decisiones.
