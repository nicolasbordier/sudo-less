---
weight: 200
title: "Desarrollador backend: criterios del RGESN"
linkTitle: "Desarrollador backend"
description: "El papel y las acciones concretas de un desarrollador backend en un enfoque de ecodiseño digital."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El desarrollador backend toma las decisiones que determinan el volumen de datos intercambiados y almacenados, el dimensionamiento de los recursos de servidor y el nivel de cifrado aplicado: decisiones que cuesta revertir una vez que el servicio está en producción.

Los criterios están clasificados por familia del RGESN. Empiece por los criterios **prioritarios**: son los que más pesan en la [puntuación de avance](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Revisión de ecodiseño | Prioritario | Integrar la reducción del impacto ambiental como criterio de revisión de código. |
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/): Recogida de datos | Recomendado | Recoger solo los datos estrictamente necesarios para el funcionamiento del servicio. |
| [1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/): Nivel de cifrado | Moderado | Dimensionar el cifrado (tamaño de claves, algoritmos) al nivel de seguridad adecuado, ni insuficiente ni excesivo. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Tecnologías estándar e interoperables | Prioritario | Preferir tecnologías estándar e interoperables a las soluciones propietarias o cerradas. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Conexión de baja velocidad o sin conexión | Recomendado | Limitar los flujos intercambiados (compresión, paginación, caché) en lugar de trasladar todo el esfuerzo al frontend. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Revisión de diseño y de código | Recomendado | Añadir el impacto ambiental a los criterios de revisión de código: consultas a la base de datos, volumen de datos, llamadas externas. |

## 3. Arquitectura {id="3-architecture"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/): Arquitectura, recursos y componentes ecodiseñados | Prioritario | Comparar los frameworks y componentes de servidor según su consumo, y documentar la elección. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Arquitectura elástica y adaptación de los recursos | Recomendado | Diseñar servicios que se adapten a la carga: escalado automático, suspensión fuera de las horas de uso. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/): Evolución técnica de los protocolos | Moderado | Admitir los protocolos recientes (HTTPS con TLS 1.3, HTTP/2 o HTTP/3, IPv6) y poder cambiarlos sin rehacer el servicio. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [5.4](../../../rgesn/contenus/5-4_compression-videos/): Modo de compresión de los vídeos eficiente y adaptado | Prioritario | Codificar los vídeos con tasa de bits variable y un códec eficiente (AV1, VP9 o HEVC), con H.264 como alternativa. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/): Compresión adaptada de los contenidos de audio | Moderado | Codificar los contenidos de audio con un códec y una tasa de bits adecuados: voz o música. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/): Formato de archivo adaptado a cada documento | Moderado | Generar los documentos en un formato adecuado y comprimido, sin perder su accesibilidad. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivo y supresión de los contenidos obsoletos | Recomendado | Automatizar el archivo y la supresión de los contenidos obsoletos. |

## 6. Frontend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Almacenamiento en caché en el lado del usuario | Recomendado | Enviar cabeceras de caché adaptadas a cada tipo de recurso. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Compresión de los recursos transferidos | Moderado | Activar la compresión de las respuestas de texto (gzip, Brotli). |

## 7. Backend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Caché de servidor para los datos más utilizados | Recomendado | Guardar en la caché del servidor los datos más solicitados. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Periodos de conservación de los datos | Recomendado | Implementar los periodos de conservación: supresión o archivo automáticos una vez superado el plazo. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Información sobre un procesamiento en curso | Moderado | Exponer el estado de los procesamientos largos, para que la interfaz informe al usuario en lugar de repetir la solicitud. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/): Mecanismo de consenso sobrio | Prioritario | Elegir, para una cadena de bloques, un mecanismo de consenso sobrio en lugar de la prueba de trabajo. |

## 8. Alojamiento {id="8-hébergement"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/): Datos calientes y fríos alojados por separado | Moderado | Por encima de 10 TB, separar los datos corrientes de los archivos y copias de seguridad, en un almacenamiento en frío. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Cálculos y transferencias asíncronos en el momento adecuado | Recomendado | Planificar los procesamientos asíncronos en las horas en las que la electricidad tiene menos emisiones de carbono. |

## 9. Algoritmia {id="9-algorithmie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Datos de aprendizaje limitados a lo necesario | Prioritario | Limitar los datos de entrenamiento a lo estrictamente necesario. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Estrategia de inferencia sobria | Prioritario | Optimizar la inferencia: el modelo más pequeño que sea suficiente, caché de las respuestas. |

---

Véase la página [Desarrollador backend: herramientas](../../../outils/par-metier/dev-back/) para conocer las herramientas concretas que permiten medir y comprobar cada uno de estos puntos.
