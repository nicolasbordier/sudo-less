---
weight: 300
title: "Desarrollador móvil: criterios del RGESN"
linkTitle: "Desarrollador móvil"
description: "El papel y las acciones concretas de un desarrollador móvil en un enfoque de ecodiseño digital."
icon: "smartphone"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El desarrollador móvil es directamente responsable de la vida útil de los smartphones y tabletas a los que se dirige el servicio: compatibilidad con las versiones antiguas de los sistemas operativos, gestión de la batería y modo sin conexión para que la aplicación no quede inutilizable con una conexión degradada.

Los criterios están clasificados por familia del RGESN. Empiece por los criterios **prioritarios**: son los que más pesan en la [puntuación de avance](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Tecnologías estándar e interoperables | Prioritario | Evaluar una PWA (más ligera y retrocompatible) antes de elegir una aplicación nativa. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/): API abiertas para el hardware | Recomendado | Documentar y abrir las API del hardware controlado, para permitir su reutilización más allá del fin de vida del servicio. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [2.1](../../../rgesn/specifications/2-1_profils-materiels/): Perfiles de equipos | Prioritario | Definir con el equipo los perfiles de smartphones y de tabletas compatibles, tan antiguos como sea posible, y desarrollar para ellos. |
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/): Modelos antiguos de dispositivos | Prioritario | Probar las funcionalidades críticas de una aplicación nativa en un equipo real comercializado hace 7 años o más, con la última versión del sistema operativo que recibe. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Conexión de baja velocidad o sin conexión | Recomendado | Prever un modo sin conexión (almacenamiento local, cola de sincronización) en las funcionalidades que lo permitan. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/): Versiones antiguas de sistemas operativos y navegadores | Prioritario | Mantener la compatibilidad con versiones de sistemas operativos móviles de hace 5 años. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Revisión de diseño y de código | Recomendado | Añadir el impacto ambiental a los criterios de revisión de código: tamaño de la aplicación, peticiones, batería. |

## 3. Arquitectura {id="3-architecture"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Actualizaciones correctivas de los equipos | Prioritario | Publicar correcciones de seguridad durante toda la vida útil anunciada de los dispositivos compatibles. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Disociación de las actualizaciones correctivas y evolutivas | Moderado | Entregar las correcciones por separado de las evoluciones, para no imponer una versión más pesada. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Actualizaciones incrementales | Moderado | Distribuir actualizaciones incrementales en lugar de la aplicación entera. |

## 4. UX/UI

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Desactivación de la reproducción automática | Prioritario | Desactivar la reproducción automática de los vídeos, sonidos y animaciones. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Ausencia de desplazamiento infinito | Prioritario | Sustituir el desplazamiento infinito por una paginación o un botón «ver más». |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Componentes funcionales nativos | Moderado | Utilizar los componentes nativos del sistema en lugar de bibliotecas de interfaz añadidas. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Limitación de las notificaciones | Prioritario | Limitar las notificaciones push a lo necesario, y permitir que el usuario las desactive. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/): Medio de control de los usos y modo sobrio | Recomendado | Ofrecer al usuario un medio para seguir y reducir sus usos, por ejemplo, un modo sobrio. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Formato de archivo adaptado a cada imagen | Recomendado | Elegir el formato de cada imagen: vectorial para los iconos, AVIF o WebP para las fotos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Nivel de compresión adaptado a cada imagen | Recomendado | Ajustar la compresión de cada imagen según su contenido y su contexto de visualización. |

## 6. Frontend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Peso máximo y límite de peticiones por pantalla | Recomendado | Fijar un presupuesto de peso y de peticiones por pantalla, y medirlo en cada versión. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Almacenamiento en caché en el lado del usuario | Recomendado | Guardar en caché las respuestas y las imágenes en la aplicación. |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): Dimensiones de las imágenes adaptadas a la visualización | Recomendado | Descargar imágenes con las dimensiones de la pantalla del dispositivo. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Carga de los recursos útiles únicamente | Recomendado | Cargar solo los datos y recursos de la pantalla que se muestra. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Uso de los sensores limitado a la necesidad del servicio | Moderado | Utilizar el GPS, la cámara o el acelerómetro solo en el momento y con la frecuencia necesarios. |

---

Véase la página [Desarrollador móvil: herramientas](../../../outils/par-metier/dev-mobile/) para conocer las herramientas concretas que permiten medir y comprobar cada uno de estos puntos.
