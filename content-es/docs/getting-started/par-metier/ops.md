---
weight: 600
title: "Ops: criterios del RGESN"
linkTitle: "Ops"
description: "El papel y las acciones concretas de un perfil de operaciones (Ops) en un enfoque de ecodiseño digital."
icon: "monitoring"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El perfil de operaciones (Ops) supervisa el servicio una vez en producción: es la única fase en la que se observa el consumo real en lugar de una estimación, y en la que un dimensionamiento excesivo u obsoleto puede corregirse sin esperar a la siguiente versión.

Los criterios están clasificados por familia del RGESN. Empiece por los criterios **prioritarios**: son los que más pesan en la [puntuación de avance](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Revisión de ecodiseño | Prioritario | Implantar una revisión periódica en lugar de una auditoría puntual aislada, con un seguimiento de indicadores a lo largo del tiempo. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/): Mantenimiento y retirada del servicio | Prioritario | Mantener el inventario de los componentes y de los entornos, y retirar lo que ya no sirve. |

## 3. Arquitectura {id="3-architecture"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Arquitectura elástica y adaptación de los recursos | Recomendado | Ajustar los recursos a la carga real: escalado automático, apagado fuera de las horas de uso. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/): Evolución técnica de los protocolos | Moderado | Mantener los protocolos actualizados en el servidor: TLS 1.3, HTTP/2 o HTTP/3, IPv6. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/): Optimización de los entornos de desarrollo, preproducción y prueba | Moderado | Dimensionar los entornos de desarrollo, de preproducción y de prueba según la necesidad, y apagarlos cuando no se utilizan. |

## 6. Frontend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Almacenamiento en caché en el lado del usuario | Recomendado | Configurar las cabeceras de caché del servidor o de la CDN. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Compresión de los recursos transferidos | Moderado | Activar la compresión gzip o Brotli en el servidor. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Recursos estáticos en un mismo dominio | Moderado | Servir los recursos estáticos desde el dominio del servicio en lugar de desde varios dominios de terceros. |

## 7. Backend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Caché de servidor para los datos más utilizados | Recomendado | Implantar la caché de servidor (proxy inverso, caché de la aplicación) de los datos más solicitados. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Periodos de conservación de los datos | Recomendado | Aplicar los periodos de conservación, también a los registros y a las copias de seguridad. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/): Mecanismo de consenso sobrio | Prioritario | Para una cadena de bloques, explotar nodos con un mecanismo de consenso sobrio (prueba de participación o de autoridad), no con la prueba de trabajo. |

## 8. Alojamiento {id="8-hébergement"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/): Proveedor de alojamiento comprometido con la reducción de su huella | Prioritario | Elegir un proveedor de alojamiento que publique sus indicadores ambientales y se comprometa a reducirlos. |
| [8.2](../../../rgesn/hebergement/8-2_gestion-equipements/): Gestión sostenible de los equipos del proveedor de alojamiento | Prioritario | Comprobar que el proveedor de alojamiento tiene una política de gestión sostenible de sus equipos: vida útil, reutilización, fin de vida. |
| [8.3](../../../rgesn/hebergement/8-3_pue/): PUE del alojamiento | Prioritario | Elegir un alojamiento cuyo PUE real sea inferior a 1,5. |
| [8.4](../../../rgesn/hebergement/8-4_wue/): WUE del alojamiento | Recomendado | Elegir un alojamiento que siga y reduzca su consumo de agua (WUE, objetivo de 0,4 L/kWh). |
| [8.5](../../../rgesn/hebergement/8-5_electricite-renouvelable/): Electricidad de origen renovable | Recomendado | Comprobar que la electricidad del proveedor de alojamiento está documentada y es mayoritariamente renovable, con sus justificantes. |
| [8.6](../../../rgesn/hebergement/8-6_localisation/): Localización del alojamiento | Recomendado | Alojar el servicio en un país cuya electricidad emita menos de 100 g CO2e/kWh, coherente con la localización de sus usuarios. |
| [8.7](../../../rgesn/hebergement/8-7_chaleur-fatale/): Tratamiento del calor que producen los servidores | Recomendado | Preferir un proveedor de alojamiento que recupere el calor de sus servidores, o cuyo PUE real sea inferior a 1,3. |
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/): Datos calientes y fríos alojados por separado | Moderado | Por encima de 10 TB, separar los datos corrientes de los archivos y copias de seguridad, en un almacenamiento en frío. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/): Duplicación de los datos según la necesidad | Recomendado | Duplicar los datos solo según un nivel de servicio (SLA) ajustado a la necesidad. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Cálculos y transferencias asíncronos en el momento adecuado | Recomendado | Aplazar los cálculos y transferencias asíncronos a las horas en las que la electricidad tiene menos emisiones de carbono y las redes están menos cargadas. |

---

Véase la página [Ops: herramientas](../../../outils/par-metier/ops/) para conocer las herramientas concretas que permiten medir y comprobar cada uno de estos puntos.
