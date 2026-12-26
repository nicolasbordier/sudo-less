---
weight: 400
title: "Diseñador UX: criterios del RGESN"
linkTitle: "Diseñador UX"
description: "El papel y las acciones concretas de un diseñador UX en un enfoque de ecodiseño digital."
icon: "palette"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Gran parte de los impactos ambientales de un servicio digital se decide antes de la primera línea de código: en el momento en que el diseñador UX cuestiona la necesidad, delimita el alcance funcional y toma las primeras decisiones de interfaz. Es la etapa en la que menos cuesta simplificar.

Los criterios están clasificados por familia del RGESN. Empiece por los criterios **prioritarios**: son los que más pesan en la [puntuación de avance](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [1.1](../../../rgesn/strategie/1-1_evaluation-utilite/): Evaluación de la utilidad | Prioritario | Cuestionar la utilidad real del servicio y de cada funcionalidad antes de diseñar una solución. |
| [1.2](../../../rgesn/strategie/1-2_cibles-utilisatrices/): Público objetivo | Prioritario | Definir el público objetivo, sus necesidades reales y los equipos que utiliza realmente. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/): Dispositivos de visualización | Prioritario | Diseñar mobile first, con una interfaz adaptable en lugar de una versión por dispositivo. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/): Componentes de interfaz listos para usar | Moderado | Elegir o diseñar un sistema de diseño ligero, y utilizar solo los componentes necesarios. |

## 4. UX/UI

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Desactivación de la reproducción automática | Prioritario | Desactivar la reproducción automática de los vídeos, sonidos y animaciones. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Ausencia de desplazamiento infinito | Prioritario | Sustituir el desplazamiento infinito por una paginación o un botón «ver más». |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/): Optimización del recorrido de navegación | Recomendado | Acortar el recorrido de cada funcionalidad principal, según pruebas con usuarios. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/): Decisión del usuario sobre la activación de un servicio de terceros | Recomendado | Cargar un servicio de terceros (vídeo, mapa, red social…) solo después de una acción del usuario. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/): Contenido de vídeo, audio y animado que aporta información | Recomendado | Conservar solo los vídeos, sonidos y animaciones que aportan información. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/): Elección del formato más sobrio | Moderado | Elegir el formato más sobrio que responda a la necesidad: texto en lugar de imagen, imagen en lugar de vídeo. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/): Información sobre el formato de entrada esperado | Moderado | Indicar el formato de entrada esperado, y comprobar el formulario en el navegador antes de enviarlo. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Información sobre los pesos y formatos de archivo esperados | Moderado | Indicar el peso y los formatos de archivo aceptados antes de la transferencia, y comprobarlos en el navegador. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/): Información sobre las funcionalidades de gran impacto ambiental | Recomendado | Señalar al usuario, antes del uso, las funcionalidades de gran impacto ambiental. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Limitación de las notificaciones | Prioritario | Limitar las notificaciones a lo necesario, y permitir que el usuario las desactive. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/): Ausencia de procedimientos manipuladores (dark patterns) | Recomendado | Suprimir los procedimientos manipuladores que empujan a consumir más: reproducción encadenada, recordatorios insistentes, falsas cuentas atrás. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/): Medio de control de los usos y modo sobrio | Recomendado | Ofrecer al usuario un medio para seguir y reducir sus usos, por ejemplo, un modo sobrio. |

## 6. Frontend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Peso máximo y límite de peticiones por pantalla | Recomendado | Fijar desde la maqueta un presupuesto de peso y de peticiones por pantalla. |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): Dimensiones de las imágenes adaptadas a la visualización | Recomendado | Prever las dimensiones de visualización de las imágenes, para que se produzcan con el tamaño correcto. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Carga de los recursos útiles únicamente | Recomendado | Diseñar pantallas que muestren solo lo útil, y el resto bajo demanda. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Uso de los sensores limitado a la necesidad del servicio | Moderado | Pedir el acceso a los sensores solo en el momento en que la funcionalidad los necesita. |

---

Véase la página [Diseñador UX: herramientas](../../../outils/par-metier/ux-designer/) para conocer las herramientas concretas que ayudan a tomar estas decisiones desde la fase de diseño.
