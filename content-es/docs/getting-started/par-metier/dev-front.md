---
weight: 100
title: "Desarrollador frontend: criterios del RGESN"
linkTitle: "Desarrollador frontend"
description: "El papel y las acciones concretas de un desarrollador frontend en un enfoque de ecodiseño digital."
icon: "code"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El desarrollador frontend traduce en código las decisiones de diseño: es en este nivel donde se juegan la mayoría de los criterios de compatibilidad (dispositivos antiguos, versiones antiguas de navegadores, conexiones degradadas) y el peso real que se envía al dispositivo del usuario.

Los criterios están clasificados por familia del RGESN. Empiece por los criterios **prioritarios**: son los que más pesan en la [puntuación de avance](../../../declaration/#onglets-0-calculer-le-score-davancement).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Revisión de ecodiseño | Prioritario | Integrar la reducción del impacto ambiental como criterio de revisión de código, igual que la calidad o la seguridad. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Tecnologías estándar e interoperables | Prioritario | Preferir tecnologías web estándar e interoperables a soluciones propietarias o específicas de un entorno cerrado. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [2.1](../../../rgesn/specifications/2-1_profils-materiels/): Perfiles de equipos | Prioritario | Desarrollar para los perfiles de equipos definidos para el servicio, tan antiguos como sea posible, sin exigir los recursos de la última generación. |
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/): Modelos antiguos de dispositivos | Prioritario | Probar las funcionalidades críticas en un dispositivo equipado con un procesador comercializado hace 10 años o más. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Conexión de baja velocidad o sin conexión | Recomendado | Reducir el peso transferido y el número de peticiones; probar con una velocidad limitada a 512 kbit/s y en 3G. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/): Versiones antiguas de sistemas operativos y navegadores | Prioritario | Declarar un rango de compatibilidad explícito (Browserslist) y hacerlo respetar en la integración continua. |
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/): Dispositivos de visualización | Prioritario | Implementar un diseño adaptable mobile first en lugar de duplicar la interfaz para cada dispositivo. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Revisión de diseño y de código | Recomendado | Añadir el impacto ambiental a los criterios de revisión de código: peso añadido, peticiones, dependencias. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/): Componentes de interfaz listos para usar | Moderado | Importar solo los componentes utilizados de la biblioteca de interfaz, y retirar el CSS y el JavaScript no utilizados. |

## 4. UX/UI

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Desactivación de la reproducción automática | Prioritario | Desactivar la reproducción automática de los vídeos, sonidos y animaciones. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Ausencia de desplazamiento infinito | Prioritario | Sustituir el desplazamiento infinito por una paginación o un botón «ver más». |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/): Optimización del recorrido de navegación | Recomendado | Implementar recorridos cortos para las funcionalidades principales, y retirar el código de las funcionalidades que las estadísticas muestran sin uso. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/): Decisión del usuario sobre la activación de un servicio de terceros | Recomendado | Sustituir las integraciones de terceros (vídeo, mapa, red social) por una fachada, que se carga al hacer clic. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Componentes funcionales nativos | Moderado | Preferir los componentes nativos del navegador, del sistema o del lenguaje a las bibliotecas añadidas. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/): Contenido de vídeo, audio y animado que aporta información | Recomendado | No integrar vídeos, sonidos ni animaciones puramente decorativos. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/): Elección del formato más sobrio | Moderado | Ofrecer el formato más ligero que responda a la necesidad: texto en lugar de imagen, imagen en lugar de vídeo. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/): Limitación de las fuentes tipográficas descargadas | Moderado | Limitar el número de fuentes descargadas, o utilizar las fuentes del sistema. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/): Limitación de las peticiones al servidor durante la introducción de datos | Moderado | Retrasar las peticiones de autocompletado (tiempo de espera, número mínimo de caracteres) y guardar sus respuestas en caché. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/): Información sobre el formato de entrada esperado | Moderado | Indicar el formato esperado y validar el formulario en el navegador (atributos HTML) antes del envío. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Información sobre los pesos y formatos de archivo esperados | Moderado | Mostrar el peso y los formatos aceptados, y comprobar el archivo en el navegador antes de la transferencia. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/): Información sobre las funcionalidades de gran impacto ambiental | Recomendado | Señalar al usuario, antes del uso, las funcionalidades de gran impacto ambiental. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Limitación de las notificaciones | Prioritario | Limitar las notificaciones a lo necesario, y permitir que el usuario las desactive. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/): Ausencia de procedimientos manipuladores (dark patterns) | Recomendado | No implementar procedimientos manipuladores (reproducción encadenada, falsas cuentas atrás, baja oculta), y señalar los que se soliciten. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/): Medio de control de los usos y modo sobrio | Recomendado | Ofrecer al usuario un medio para seguir y reducir sus usos, por ejemplo, un modo sobrio. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Formato de archivo adaptado a cada imagen | Recomendado | Elegir para cada imagen el formato adecuado: SVG para las ilustraciones vectoriales, AVIF o WebP para las fotos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Nivel de compresión adaptado a cada imagen | Recomendado | Ajustar la compresión de cada imagen según su contenido y su contexto de visualización. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): Definición de vídeo adaptada al contenido y al dispositivo | Prioritario | Ofrecer cada vídeo en varias definiciones, y dejar que el reproductor elija según la pantalla y la conexión. |
| [5.5](../../../rgesn/contenus/5-5_ecoute-seule/): Modo «solo audio» para los vídeos | Prioritario | Ofrecer en el reproductor un modo «solo audio» que descargue únicamente la pista de sonido. |

## 6. Frontend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Peso máximo y límite de peticiones por pantalla | Recomendado | Fijar un presupuesto de peso y de peticiones por pantalla, y comprobarlo en la integración continua. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Almacenamiento en caché en el lado del usuario | Recomendado | Configurar el almacenamiento en caché de los recursos: cabeceras Cache-Control, nombres de archivo versionados. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Compresión de los recursos transferidos | Moderado | Comprobar que los recursos de texto se sirven comprimidos (gzip, Brotli). |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): Dimensiones de las imágenes adaptadas a la visualización | Recomendado | Servir las imágenes con las dimensiones con las que se muestran, con los atributos srcset y sizes. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Carga de los recursos útiles únicamente | Recomendado | Cargar bajo demanda las imágenes, scripts y contenidos que están fuera de la pantalla o que son propios de una interacción. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Uso de los sensores limitado a la necesidad del servicio | Moderado | Utilizar los sensores (geolocalización, cámara, acelerómetro…) solo en el momento y con la frecuencia que necesita el servicio. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Recursos estáticos en un mismo dominio | Moderado | Alojar fuentes, scripts y estilos en el dominio del servicio en lugar de en CDN de terceros. |

## 7. Backend

| Criterio | Prioridad | Qué hay que hacer |
|---|---|---|
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Información sobre un procesamiento en curso | Moderado | Mostrar el estado de un procesamiento en curso, para que el usuario no repita su solicitud. |

---

Véase la página [Desarrollador frontend: herramientas](../../../outils/par-metier/dev-front/) para conocer las herramientas concretas que permiten medir y comprobar cada uno de estos puntos.
