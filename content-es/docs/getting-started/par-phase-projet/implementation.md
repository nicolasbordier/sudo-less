---
weight: 300
title: "Implementación: criterios del RGESN"
linkTitle: "Implementación"
description: "Los criterios del RGESN que hay que aplicar en la fase de implementación de un proyecto digital."
icon: "code_blocks"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El RGESN no vincula ningún criterio a la fase de **implementación**, salvo los criterios 1.3, 1.4 y 1.8, que valen para todas las fases: clasifica casi todos los demás en la fase de diseño, donde se deciden. Sin embargo, muchos se aplican y se comprueban a medida que avanza el desarrollo. Esta página los agrupa, con lo que hay que hacer en esta etapa; la fase oficial de cada criterio sigue indicada en su ficha.

## 1. Estrategia {id="1-stratégie"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/): Referente de ecodiseño | Responsable del proyecto, Responsable de RSE/sostenibilidad digital | Asegurarse de que el referente de ecodiseño sigue participando en las decisiones de implementación, no solo en la definición inicial. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Revisión de ecodiseño | Responsable de RSE/sostenibilidad digital, Responsable de TI, Desarrollador | Integrar la reducción del impacto ambiental como criterio de revisión de código, de forma continua. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/): Esfuerzos de código abierto | Responsable del proyecto, Responsable de desarrollo, Responsable jurídico | Publicar el código a medida que avanza el desarrollo en lugar de una sola vez al final. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/): Modelos antiguos de dispositivos | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador | Probar las funcionalidades críticas en un dispositivo antiguo antes de cada versión importante. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Conexión de baja velocidad o sin conexión | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador | Probar cada versión en 3G y a 512 kbit/s, con la limitación de velocidad del navegador o del emulador. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/): Versiones antiguas de sistemas operativos y navegadores | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador | Hacer respetar el rango de navegadores y de sistemas operativos previsto en la integración continua (por ejemplo, con Browserslist). |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Revisión de diseño y de código | Arquitecto de software, Desarrollador, Responsable de RSE/sostenibilidad digital | Hacer del impacto ambiental un criterio de cada revisión de código. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/): Componentes de interfaz listos para usar | Diseñador, Desarrollador, Responsable de TI | Importar solo los componentes utilizados, y retirar el CSS y el JavaScript no utilizados. |

## 4. UX/UI

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Desactivación de la reproducción automática | Desarrollador, Diseñador UX/UI, Responsable de calidad | Desactivar la reproducción automática de los vídeos, sonidos y animaciones. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Ausencia de desplazamiento infinito | Desarrollador, Diseñador, Diseñador UX/UI | Sustituir el desplazamiento infinito por una paginación o un botón «ver más». |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/): Decisión del usuario sobre la activación de un servicio de terceros | Desarrollador, Responsable de calidad, Responsable de protección de datos | Sustituir las integraciones de terceros (vídeo, mapa, red social) por una fachada, que se carga al hacer clic. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Componentes funcionales nativos | Desarrollador, Arquitecto de software | Preferir los componentes nativos del navegador, del sistema o del lenguaje a las bibliotecas añadidas. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/): Limitación de las fuentes tipográficas descargadas | Desarrollador, Arquitecto de software | Limitar el número de fuentes descargadas, o utilizar las fuentes del sistema. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/): Limitación de las peticiones al servidor durante la introducción de datos | Desarrollador, Arquitecto de software | Retrasar las peticiones de autocompletado (tiempo de espera, número mínimo de caracteres) y guardar sus respuestas en caché. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/): Información sobre el formato de entrada esperado | Diseñador UX/UI, Desarrollador | Validar los formularios en el navegador (atributos HTML) antes del envío. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Información sobre los pesos y formatos de archivo esperados | Diseñador UX/UI, Desarrollador, Arquitecto de software | Comprobar el peso y el formato de los archivos en el navegador antes de la transferencia. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Limitación de las notificaciones | Diseñador UX/UI, Desarrollador | Limitar las notificaciones a lo necesario, y permitir que el usuario las desactive. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Formato de archivo adaptado a cada imagen | Desarrollador, Arquitecto de software | Convertir cada imagen al formato adecuado, preferiblemente de forma automática al publicar. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Nivel de compresión adaptado a cada imagen | Desarrollador, Arquitecto de software | Ajustar la compresión de cada imagen, y automatizarla en la cadena de publicación. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): Definición de vídeo adaptada al contenido y al dispositivo | Desarrollador, Arquitecto de software, Responsable del proyecto | Producir cada vídeo en las definiciones útiles, sin ir más allá de lo que pide el contenido. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/): Modo de compresión de los vídeos eficiente y adaptado | Desarrollador, Arquitecto de software | Codificar los vídeos con tasa de bits variable y un códec eficiente (AV1, VP9 o HEVC), con H.264 como alternativa. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/): Compresión adaptada de los contenidos de audio | Desarrollador, Responsable de TI | Comprimir los contenidos de audio según su naturaleza: voz o música. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/): Formato de archivo adaptado a cada documento | Desarrollador, Responsable de TI | Comprimir los documentos en origen, sin perder su accesibilidad. |

## 6. Frontend

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Peso máximo y límite de peticiones por pantalla | Desarrollador, Diseñador UX/UI, Responsable de producto | Comprobar el presupuesto de peso y de peticiones de cada pantalla en la integración continua. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Almacenamiento en caché en el lado del usuario | Administrador de sistemas, Desarrollador, Arquitecto de software | Configurar el almacenamiento en caché de los recursos: cabeceras Cache-Control, nombres de archivo versionados. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Compresión de los recursos transferidos | Desarrollador, Administrador de sistemas, Arquitecto de software | Comprobar que los recursos de texto se sirven comprimidos (gzip, Brotli). |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): Dimensiones de las imágenes adaptadas a la visualización | Desarrollador, Diseñador UX/UI | Servir las imágenes con las dimensiones con las que se muestran, con los atributos srcset y sizes. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Carga de los recursos útiles únicamente | Desarrollador, Diseñador UX/UI | Cargar bajo demanda las imágenes, scripts y contenidos que están fuera de la pantalla o que son propios de una interacción. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Uso de los sensores limitado a la necesidad del servicio | Desarrollador, Diseñador UX/UI | Utilizar los sensores (geolocalización, cámara, acelerómetro…) solo en el momento y con la frecuencia que necesita el servicio. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Recursos estáticos en un mismo dominio | Administrador de sistemas, Desarrollador, Arquitecto de software | Alojar fuentes, scripts y estilos en el dominio del servicio en lugar de en CDN de terceros. |

## 7. Backend

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Caché de servidor para los datos más utilizados | Administrador de sistemas, Desarrollador, Arquitecto de software | Guardar en la caché del servidor los datos más solicitados. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Información sobre un procesamiento en curso | Desarrollador, Responsable de producto | Mostrar el estado de los procesamientos largos, para que el usuario no repita su solicitud. |

## 9. Algoritmia {id="9-algorithmie"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Limitar la cantidad de entrenamiento | Responsable del proyecto, Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Limitar la cantidad de entrenamiento, partiendo si es posible de un modelo preentrenado. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Datos de aprendizaje limitados a lo necesario | Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital, Responsable de protección de datos, Desarrollador | Limitar los datos de entrenamiento a lo estrictamente necesario. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/): Compresión de los modelos | Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Comprimir los modelos: cuantización, poda, destilación. |

---

Véase la página [Implementación: herramientas](../../../outils/par-phase-projet/implementation/) para conocer las herramientas concretas ya documentadas en esta etapa (medición del impacto de forma continua, presupuestos de rendimiento en la integración continua).
