---
weight: 500
title: "Arquitecto: criterios del RGESN"
linkTitle: "Arquitecto"
description: "El papel y las acciones concretas de un arquitecto de software en un enfoque de ecodiseño digital."
icon: "account_tree"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El arquitecto establece los fundamentos técnicos (elección de los componentes, dimensionamiento, apertura de las interfaces) que condicionan todas las decisiones posteriores del equipo de desarrollo: corregirlos después sale mucho más caro que definirlos correctamente desde el principio.

Los criterios están clasificados por familia del RGESN. Empiece por los criterios **prioritarios**: son los que más pesan en la [puntuación de avance](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Tecnologías estándar e interoperables | Prioritario | Elegir tecnologías estándar e interoperables en lugar de soluciones propietarias o cerradas. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/): API abiertas para el hardware | Recomendado | Diseñar API documentadas y abiertas para todo hardware que controle el servicio. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Revisión de diseño y de código | Recomendado | Incluir la reducción de los impactos de cada funcionalidad entre los objetivos de las revisiones de diseño. |
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/): Mantenimiento y retirada del servicio | Prioritario | Prever desde el diseño el mantenimiento y la retirada del servicio: inventario, revisión periódica, eliminación de lo que ya no sirve. |
| [2.10](../../../rgesn/specifications/2-10_services-tiers/): Impactos ambientales de los servicios de terceros | Prioritario | Evaluar el impacto de los servicios de terceros (vídeo, mapa, analítica web…) antes de integrarlos, y comprobar su enfoque (criterios 1.4 y 1.5). |

## 3. Arquitectura {id="3-architecture"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/): Arquitectura, recursos y componentes ecodiseñados | Prioritario | Elegir los frameworks y componentes comparando su huella, y documentar esta elección en la declaración. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Arquitectura elástica y adaptación de los recursos | Recomendado | Adaptar automáticamente los recursos a la carga real: escalado, apagado fuera de las horas de uso. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/): Evolución técnica de los protocolos | Moderado | Admitir los protocolos recientes (HTTPS con TLS 1.3, HTTP/2 o HTTP/3, IPv6) y poder cambiarlos sin rehacer el servicio. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Actualizaciones correctivas de los equipos | Prioritario | Garantizar actualizaciones correctivas durante toda la vida útil prevista de los equipos y del software vinculados al servicio. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Disociación de las actualizaciones correctivas y evolutivas | Moderado | Entregar las correcciones por separado de las evoluciones, para que un usuario pueda proteger su dispositivo sin sobrecargarlo. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Actualizaciones incrementales | Moderado | Distribuir actualizaciones incrementales en lugar de sustituir todo el código en cada versión. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/): Optimización de los entornos de desarrollo, preproducción y prueba | Moderado | Dimensionar los entornos de desarrollo, de preproducción y de prueba según la necesidad, y apagarlos cuando no se utilizan. |

## 4. UX/UI

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Componentes funcionales nativos | Moderado | Preferir los componentes nativos del navegador, del sistema o del lenguaje a las bibliotecas añadidas. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/): Limitación de las fuentes tipográficas descargadas | Moderado | Limitar las fuentes descargadas a dos familias y cuatro variantes como máximo, o utilizar solo las fuentes del sistema. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/): Limitación de las peticiones al servidor durante la introducción de datos | Moderado | Diseñar la introducción de datos para limitar las peticiones al servidor: autocompletado restringido, controles en el navegador cuando sea posible. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Información sobre los pesos y formatos de archivo esperados | Moderado | Prever la comprobación del peso y del formato de los archivos en el navegador, antes de la transferencia, además del límite en el servidor. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/): Información sobre las funcionalidades de gran impacto ambiental | Recomendado | Identificar las funcionalidades de gran impacto (exportación, vídeo de alta calidad, procesamiento largo) y prever la información al usuario antes del uso. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Formato de archivo adaptado a cada imagen | Recomendado | Prever una cadena de publicación que convierta cada imagen al formato adecuado (SVG, AVIF o WebP). |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Nivel de compresión adaptado a cada imagen | Recomendado | Prever en la cadena de publicación una compresión de cada imagen adaptada a su contenido. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): Definición de vídeo adaptada al contenido y al dispositivo | Prioritario | Prever varias definiciones para cada vídeo, una definición por defecto de calidad estándar y un modo sobrio. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/): Modo de compresión de los vídeos eficiente y adaptado | Prioritario | Elegir una cadena de codificación de vídeo con tasa de bits variable y un códec eficiente (AV1, VP9 o HEVC), con H.264 como alternativa. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivo y supresión de los contenidos obsoletos | Recomendado | Definir una estrategia de archivo y de supresión de los contenidos obsoletos, automática o manual. |

## 6. Frontend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Almacenamiento en caché en el lado del usuario | Recomendado | Diseñar la estrategia de caché (navegador, CDN) de todos los recursos que controla el servicio. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Compresión de los recursos transferidos | Moderado | Prever la compresión de los recursos de texto (gzip, Brotli) y la minificación de los scripts en la cadena de entrega. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Recursos estáticos en un mismo dominio | Moderado | Servir los recursos estáticos desde el dominio del servicio en lugar de desde varios dominios de terceros. |

## 7. Backend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Caché de servidor para los datos más utilizados | Recomendado | Guardar en la caché del servidor los datos más solicitados. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Periodos de conservación de los datos | Recomendado | Fijar un periodo de conservación para cada tipo de datos, y después suprimirlos o archivarlos. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/): Mecanismo de consenso sobrio | Prioritario | Elegir, para una cadena de bloques, un mecanismo de consenso sobrio en lugar de la prueba de trabajo. |

## 8. Alojamiento {id="8-hébergement"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/): Datos calientes y fríos alojados por separado | Moderado | Por encima de 10 TB, separar los datos corrientes de los archivos y copias de seguridad, en un almacenamiento en frío. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/): Duplicación de los datos según la necesidad | Recomendado | Duplicar los datos solo según un nivel de servicio (SLA) ajustado a la necesidad. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Cálculos y transferencias asíncronos en el momento adecuado | Recomendado | Aplazar los cálculos y transferencias asíncronos a las horas en las que la electricidad tiene menos emisiones de carbono y las redes están menos cargadas. |

## 9. Algoritmia {id="9-algorithmie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/): Método de aprendizaje más sobrio | Prioritario | Elegir el método de aprendizaje menos complejo que sea suficiente para el uso real. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Limitar la cantidad de entrenamiento | Prioritario | Limitar la cantidad de entrenamiento, partiendo si es posible de un modelo preentrenado. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Datos de aprendizaje limitados a lo necesario | Prioritario | Reutilizar los datos existentes antes de cualquier nueva recogida, y dimensionar el almacenamiento de los datos de entrenamiento a lo estrictamente necesario. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/): Compresión de los modelos | Recomendado | Comprimir los modelos: cuantización, poda, destilación. |

---

Véase la página [Arquitecto: herramientas](../../../outils/par-metier/architecte/) para conocer las herramientas concretas que permiten medir y comprobar cada uno de estos puntos.
