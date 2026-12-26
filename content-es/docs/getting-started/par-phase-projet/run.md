---
weight: 400
title: "Explotación: criterios del RGESN"
linkTitle: "Explotación"
description: "Los criterios del RGESN que hay que aplicar en la fase de explotación (run) de un proyecto digital."
icon: "play_circle"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El RGESN no vincula ningún criterio a la fase de **explotación** (run), salvo los criterios 1.3, 1.4 y 1.8, que valen para todas las fases. Sin embargo, una vez que el servicio está en producción, varios criterios decididos en la fase de diseño se comprueban a lo largo del tiempo: es la única fase en la que se observan los usos y el consumo reales, en lugar de una estimación.

## 1. Estrategia {id="1-stratégie"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/): Referente de ecodiseño | Responsable del proyecto, Responsable de RSE/sostenibilidad digital | Mantener un referente de ecodiseño durante toda la vida del servicio, no solo durante el proyecto. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Revisión de ecodiseño | Responsable de RSE/sostenibilidad digital, Responsable de TI, Desarrollador | Observar el consumo real del servicio en producción y corregir un dimensionamiento excesivo u obsoleto, en lugar de una auditoría puntual aislada. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/): Esfuerzos de código abierto | Responsable del proyecto, Responsable de desarrollo, Responsable jurídico | Publicar las evoluciones del código abierto y contribuir a los proyectos libres que utiliza el servicio. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/): Mantenimiento y retirada del servicio | Responsable de TI, Arquitecto de software | Revisar periódicamente el inventario de las funcionalidades y de los componentes, y retirar lo que ya no sirve. |

## 3. Arquitectura {id="3-architecture"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Arquitectura elástica y adaptación de los recursos | Arquitecto de sistemas, Desarrollador, Responsable de RSE/sostenibilidad digital | Observar la carga real y ajustar los recursos, también a la baja. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Actualizaciones correctivas de los equipos | Responsable del proyecto, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Publicar las correcciones de seguridad durante toda la vida útil anunciada. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Disociación de las actualizaciones correctivas y evolutivas | Arquitecto de software, Responsable del proyecto, Responsable de calidad | Entregar las correcciones por separado de las evoluciones. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Actualizaciones incrementales | Arquitecto de software, Responsable del proyecto, Responsable de calidad, Responsable de RSE/sostenibilidad digital | Distribuir las actualizaciones de forma incremental. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/): Optimización de los entornos de desarrollo, preproducción y prueba | Arquitecto de sistemas, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Apagar los entornos que no son de producción cuando no se utilizan. |

## 4. UX/UI

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/): Optimización del recorrido de navegación | Desarrollador, Diseñador UX/UI, Responsable de calidad | Observar los usos (pruebas con usuarios, estadísticas respetuosas con la vida privada) y acortar los recorridos. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivo y supresión de los contenidos obsoletos | Arquitecto de software, Data Scientist, Responsable de seguridad informática, Responsable jurídico | Archivar o suprimir periódicamente los contenidos obsoletos. |

## 6. Frontend

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Peso máximo y límite de peticiones por pantalla | Desarrollador, Diseñador UX/UI, Responsable de producto | Vigilar que los contenidos añadidos no hagan aumentar el peso de las pantallas. |

## 7. Backend

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Periodos de conservación de los datos | Administrador de sistemas, Desarrollador, Responsable de producto, Arquitecto de software | Aplicar los periodos de conservación: depuraciones automáticas, copias de seguridad incluidas. |

## 8. Alojamiento {id="8-hébergement"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/): Proveedor de alojamiento comprometido con la reducción de su huella | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras, Administrador de sistemas | Volver a evaluar cada año los indicadores que publica el proveedor de alojamiento (PUE, WUE, electricidad), que cambian de un ejercicio a otro. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/): Duplicación de los datos según la necesidad | Responsable de alojamiento, Ingeniero de almacenamiento de datos, Responsable de seguridad informática, Arquitecto/Ingeniero de sistemas | Comprobar que el número de copias y de copias de seguridad sigue ajustado al nivel de servicio. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Cálculos y transferencias asíncronos en el momento adecuado | Responsable de programación, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Planificar los procesamientos asíncronos en las horas en las que la electricidad tiene menos emisiones de carbono. |

## 9. Algoritmia {id="9-algorithmie"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/): Frecuencia de reentrenamiento de los modelos | Responsable del proyecto, Data Scientist, Responsable de marketing de producto | Reentrenar los modelos cuando los datos o las necesidades cambien de verdad, no en una fecha fija por costumbre. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Estrategia de inferencia sobria | Responsable del proyecto, Data Scientist, Desarrollador | Seguir el consumo de la inferencia, y guardar en caché las respuestas frecuentes. |

---

Véase la página [Explotación: herramientas](../../../outils/par-phase-projet/run/) para conocer las herramientas concretas de supervisión continua ya documentadas en este sitio (Kepler, Scaphandre, Cloud Carbon Footprint…).
