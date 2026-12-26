---
weight: 200
title: "Diseño: criterios del RGESN"
linkTitle: "Diseño"
description: "Los criterios del RGESN que hay que aplicar en la fase de diseño de un proyecto digital."
icon: "draw"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

El RGESN vincula 69 de sus 78 criterios a la fase de **diseño**: es en ella donde se deciden la arquitectura, la interfaz, los contenidos y el alojamiento. A continuación se agrupan por familia. Los criterios 1.3, 1.4 y 1.8 valen para todas las fases. Muchos se aplican después durante la [implementación](../implementation/) y se comprueban durante la [explotación](../run/).

## 1. Estrategia {id="1-stratégie"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/): Referente de ecodiseño | Responsable del proyecto, Responsable de RSE/sostenibilidad digital | Comprobar que el referente de ecodiseño participa en las decisiones técnicas de esta fase. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Revisión de ecodiseño | Responsable de RSE/sostenibilidad digital, Responsable de TI, Desarrollador | Integrar la reducción del impacto ambiental como criterio de revisión de diseño. |
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/): Recogida de datos | Data Scientist, Responsable jurídico | Recoger solo los datos estrictamente necesarios para el funcionamiento del servicio. |
| [1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/): Nivel de cifrado | Experto en seguridad informática, Responsable de protección de datos | Dimensionar el cifrado al nivel de seguridad adecuado, ni insuficiente ni excesivo. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/): Esfuerzos de código abierto | Responsable del proyecto, Responsable de desarrollo, Responsable jurídico | Elegir una licencia de código abierto adecuada antes de que el código esté escrito. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Tecnologías estándar e interoperables | Responsable de TI, Desarrollador | Preferir tecnologías estándar e interoperables a las soluciones propietarias o cerradas. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/): API abiertas para el hardware | Responsable de TI, Desarrollador, Arquitecto de sistemas | Diseñar API documentadas y abiertas para todo hardware que controle el servicio. |

## 2. Especificaciones {id="2-spécifications"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/): Modelos antiguos de dispositivos | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador | Probar las funcionalidades críticas en un dispositivo antiguo: un equipo de 7 años para una aplicación nativa, un dispositivo con un procesador de 10 años para un servicio web. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Conexión de baja velocidad o sin conexión | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador | Probar el servicio en 3G y a 512 kbit/s, y prever un modo sin conexión cuando sea posible. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/): Versiones antiguas de sistemas operativos y navegadores | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador | Hacer que los recorridos críticos funcionen en navegadores de hace 2 años y sistemas operativos de hace 5 años. |
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/): Dispositivos de visualización | Desarrollador, Responsable de TI, Diseñador | Implementar un diseño adaptable mobile first en lugar de duplicar la interfaz para cada dispositivo. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Revisión de diseño y de código | Arquitecto de software, Desarrollador, Responsable de RSE/sostenibilidad digital | Incluir la reducción de los impactos de cada funcionalidad entre los objetivos de las revisiones de diseño y de código. |
| [2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/): Proveedores e impactos ambientales | Responsable de alianzas, Responsable de RSE/sostenibilidad digital, Responsable del proyecto | Exigir a los proveedores un enfoque documentado de reducción de sus impactos, en las compras y en los contratos. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/): Componentes de interfaz listos para usar | Diseñador, Desarrollador, Responsable de TI | Evaluar el peso de las bibliotecas de componentes de interfaz, y cargar solo los elementos utilizados. |
| [2.10](../../../rgesn/specifications/2-10_services-tiers/): Impactos ambientales de los servicios de terceros | Responsable de alianzas, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Evaluar el impacto de los servicios de terceros (vídeo, mapa, analítica web…) antes de integrarlos, y comprobar su enfoque (criterios 1.4 y 1.5). |

## 3. Arquitectura {id="3-architecture"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/): Arquitectura, recursos y componentes ecodiseñados | Arquitecto de sistemas, Desarrollador, Responsable de RSE/sostenibilidad digital | Elegir los frameworks y componentes comparando su huella, y documentar esta elección en la declaración. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Arquitectura elástica y adaptación de los recursos | Arquitecto de sistemas, Desarrollador, Responsable de RSE/sostenibilidad digital | Adaptar automáticamente los recursos a la carga real: escalado, apagado fuera de las horas de uso. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/): Evolución técnica de los protocolos | Arquitecto de sistemas, Desarrollador, Responsable de RSE/sostenibilidad digital | Admitir los protocolos recientes (HTTPS con TLS 1.3, HTTP/2 o HTTP/3, IPv6) y poder cambiarlos sin rehacer el servicio. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Actualizaciones correctivas de los equipos | Responsable del proyecto, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Garantizar actualizaciones correctivas durante toda la vida útil prevista de los equipos y del software vinculados al servicio. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Disociación de las actualizaciones correctivas y evolutivas | Arquitecto de software, Responsable del proyecto, Responsable de calidad | Entregar las correcciones por separado de las evoluciones, para que un usuario pueda proteger su dispositivo sin sobrecargarlo. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Actualizaciones incrementales | Arquitecto de software, Responsable del proyecto, Responsable de calidad, Responsable de RSE/sostenibilidad digital | Distribuir actualizaciones incrementales en lugar de sustituir todo el código en cada versión. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/): Optimización de los entornos de desarrollo, preproducción y prueba | Arquitecto de sistemas, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Dimensionar los entornos de desarrollo, de preproducción y de prueba según la necesidad, y apagarlos cuando no se utilizan. |

## 4. UX/UI

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Desactivación de la reproducción automática | Desarrollador, Diseñador UX/UI, Responsable de calidad | Desactivar la reproducción automática de los vídeos, sonidos y animaciones. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Ausencia de desplazamiento infinito | Desarrollador, Diseñador, Diseñador UX/UI | Sustituir el desplazamiento infinito por una paginación o un botón «ver más». |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/): Optimización del recorrido de navegación | Desarrollador, Diseñador UX/UI, Responsable de calidad | Acortar el recorrido de cada funcionalidad principal, según pruebas con usuarios y estadísticas de uso. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/): Decisión del usuario sobre la activación de un servicio de terceros | Desarrollador, Responsable de calidad, Responsable de protección de datos | Cargar un servicio de terceros (vídeo, mapa, red social…) solo después de una acción del usuario. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Componentes funcionales nativos | Desarrollador, Arquitecto de software | Preferir los componentes nativos del navegador, del sistema o del lenguaje a las bibliotecas añadidas. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/): Contenido de vídeo, audio y animado que aporta información | Desarrollador, Diseñador | Conservar solo los vídeos, sonidos y animaciones que aportan información. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/): Elección del formato más sobrio | Desarrollador, Diseñador, Responsable de calidad | Elegir el formato más sobrio que responda a la necesidad: texto en lugar de imagen, imagen en lugar de vídeo. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/): Limitación de las fuentes tipográficas descargadas | Desarrollador, Arquitecto de software | Limitar el número de fuentes descargadas, o utilizar las fuentes del sistema. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/): Limitación de las peticiones al servidor durante la introducción de datos | Desarrollador, Arquitecto de software | Limitar las peticiones enviadas durante la introducción de datos (autocompletado, comprobación): tiempo de espera, número mínimo de caracteres. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/): Información sobre el formato de entrada esperado | Diseñador UX/UI, Desarrollador | Indicar el formato de entrada esperado, y comprobar el formulario en el navegador antes de enviarlo. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Información sobre los pesos y formatos de archivo esperados | Diseñador UX/UI, Desarrollador, Arquitecto de software | Indicar el peso y los formatos de archivo aceptados antes de la transferencia, y comprobarlos en el navegador. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/): Información sobre las funcionalidades de gran impacto ambiental | Diseñador UX/UI, Desarrollador, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Señalar al usuario, antes del uso, las funcionalidades de gran impacto ambiental. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Limitación de las notificaciones | Diseñador UX/UI, Desarrollador | Limitar las notificaciones a lo necesario, y permitir que el usuario las desactive. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/): Ausencia de procedimientos manipuladores (dark patterns) | Diseñador UX/UI, Desarrollador, Responsable de marketing | Suprimir los procedimientos manipuladores que empujan a consumir más: reproducción encadenada, recordatorios insistentes, falsas cuentas atrás. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/): Medio de control de los usos y modo sobrio | Diseñador UX/UI, Desarrollador, Responsable de RSE/sostenibilidad digital | Ofrecer al usuario un medio para seguir y reducir sus usos, por ejemplo, un modo sobrio. |

## 5. Contenidos {id="5-contenus"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Formato de archivo adaptado a cada imagen | Desarrollador, Arquitecto de software | Elegir para cada imagen el formato adecuado: SVG para las ilustraciones vectoriales, AVIF o WebP para las fotos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Nivel de compresión adaptado a cada imagen | Desarrollador, Arquitecto de software | Ajustar la compresión de cada imagen según su contenido y su contexto de visualización. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): Definición de vídeo adaptada al contenido y al dispositivo | Desarrollador, Arquitecto de software, Responsable del proyecto | Adaptar la definición de cada vídeo a su contenido y al dispositivo que lo reproduce. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/): Modo de compresión de los vídeos eficiente y adaptado | Desarrollador, Arquitecto de software | Codificar los vídeos con tasa de bits variable y un códec eficiente (AV1, VP9 o HEVC), con H.264 como alternativa. |
| [5.5](../../../rgesn/contenus/5-5_ecoute-seule/): Modo «solo audio» para los vídeos | Desarrollador, Responsable de TI | Ofrecer un modo «solo audio» que descargue únicamente la pista de sonido. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/): Compresión adaptada de los contenidos de audio | Desarrollador, Responsable de TI | Comprimir los contenidos de audio según su naturaleza: voz o música. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/): Formato de archivo adaptado a cada documento | Desarrollador, Responsable de TI | Elegir para cada documento el formato adecuado a su uso (HTML para la lectura en línea), y comprimirlo sin perder su accesibilidad. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivo y supresión de los contenidos obsoletos | Arquitecto de software, Data Scientist, Responsable de seguridad informática, Responsable jurídico | Definir una estrategia de archivo y de supresión de los contenidos obsoletos, automática o manual. |

## 6. Frontend

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Peso máximo y límite de peticiones por pantalla | Desarrollador, Diseñador UX/UI, Responsable de producto | Fijar un presupuesto de peso y de peticiones por pantalla, y comprobarlo en cada versión. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Almacenamiento en caché en el lado del usuario | Administrador de sistemas, Desarrollador, Arquitecto de software | Guardar en la caché del navegador todos los contenidos que controla el servicio. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Compresión de los recursos transferidos | Desarrollador, Administrador de sistemas, Arquitecto de software | Comprimir los recursos de texto transferidos (gzip, Brotli). |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): Dimensiones de las imágenes adaptadas a la visualización | Desarrollador, Diseñador UX/UI | Servir imágenes con las dimensiones con las que se muestran, con varios tamaños según la pantalla. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Carga de los recursos útiles únicamente | Desarrollador, Diseñador UX/UI | Cargar solo los recursos útiles para la funcionalidad que se muestra, y diferir los demás. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Uso de los sensores limitado a la necesidad del servicio | Desarrollador, Diseñador UX/UI | Utilizar los sensores (geolocalización, cámara, acelerómetro…) solo en el momento y con la frecuencia que necesita el servicio. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Recursos estáticos en un mismo dominio | Administrador de sistemas, Desarrollador, Arquitecto de software | Servir los recursos estáticos desde el dominio del servicio en lugar de desde varios dominios de terceros. |

## 7. Backend

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Caché de servidor para los datos más utilizados | Administrador de sistemas, Desarrollador, Arquitecto de software | Guardar en la caché del servidor los datos más solicitados. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Periodos de conservación de los datos | Administrador de sistemas, Desarrollador, Responsable de producto, Arquitecto de software | Fijar un periodo de conservación para cada tipo de datos, y después suprimirlos o archivarlos. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Información sobre un procesamiento en curso | Desarrollador, Responsable de producto | Informar al usuario de un procesamiento en curso en segundo plano, para evitar que lo repita. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/): Mecanismo de consenso sobrio | Desarrollador, Administrador de sistemas, Arquitecto de software | Elegir, para una cadena de bloques, un mecanismo de consenso sobrio en lugar de la prueba de trabajo. |

## 8. Alojamiento {id="8-hébergement"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/): Proveedor de alojamiento comprometido con la reducción de su huella | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras, Administrador de sistemas | Elegir un proveedor de alojamiento que publique sus indicadores ambientales y se comprometa a reducirlos. |
| [8.2](../../../rgesn/hebergement/8-2_gestion-equipements/): Gestión sostenible de los equipos del proveedor de alojamiento | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras | Comprobar que el proveedor de alojamiento tiene una política de gestión sostenible de sus equipos: vida útil, reutilización, fin de vida. |
| [8.3](../../../rgesn/hebergement/8-3_pue/): PUE del alojamiento | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras | Elegir un alojamiento cuyo PUE real sea inferior a 1,5. |
| [8.4](../../../rgesn/hebergement/8-4_wue/): WUE del alojamiento | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras | Elegir un alojamiento que siga y reduzca su consumo de agua (WUE, objetivo de 0,4 L/kWh). |
| [8.5](../../../rgesn/hebergement/8-5_electricite-renouvelable/): Electricidad de origen renovable | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras | Comprobar que la electricidad del proveedor de alojamiento está documentada y es mayoritariamente renovable, con sus justificantes. |
| [8.6](../../../rgesn/hebergement/8-6_localisation/): Localización del alojamiento | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de logística | Alojar el servicio en un país cuya electricidad emita menos de 100 g CO2e/kWh, coherente con la localización de sus usuarios. |
| [8.7](../../../rgesn/hebergement/8-7_chaleur-fatale/): Tratamiento del calor que producen los servidores | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital | Preferir un proveedor de alojamiento que recupere el calor de sus servidores, o cuyo PUE real sea inferior a 1,3. |
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/): Datos calientes y fríos alojados por separado | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Arquitecto de bases de datos | Por encima de 10 TB, separar los datos corrientes de los archivos y copias de seguridad, en un almacenamiento en frío. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/): Duplicación de los datos según la necesidad | Responsable de alojamiento, Ingeniero de almacenamiento de datos, Responsable de seguridad informática, Arquitecto/Ingeniero de sistemas | Duplicar los datos solo según un nivel de servicio (SLA) ajustado a la necesidad. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Cálculos y transferencias asíncronos en el momento adecuado | Responsable de programación, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Aplazar los cálculos y transferencias asíncronos a las horas en las que la electricidad tiene menos emisiones de carbono y las redes están menos cargadas. |

## 9. Algoritmia {id="9-algorithmie"}

| Criterio | Perfiles implicados | Qué hay que hacer |
|---|---|---|
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/): Método de aprendizaje más sobrio | Responsable del proyecto, Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Elegir el método de aprendizaje menos complejo que sea suficiente para el uso real. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Limitar la cantidad de entrenamiento | Responsable del proyecto, Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Limitar la cantidad de entrenamiento, partiendo si es posible de un modelo preentrenado. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Datos de aprendizaje limitados a lo necesario | Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital, Responsable de protección de datos, Desarrollador | Limitar los datos de entrenamiento a lo estrictamente necesario. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/): Frecuencia de reentrenamiento de los modelos | Responsable del proyecto, Data Scientist, Responsable de marketing de producto | Reentrenar los modelos con la frecuencia que justifique la necesidad, no por costumbre. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/): Compresión de los modelos | Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital | Comprimir los modelos: cuantización, poda, destilación. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Estrategia de inferencia sobria | Responsable del proyecto, Data Scientist, Desarrollador | Optimizar la inferencia: el modelo más pequeño que sea suficiente, caché de las respuestas. |

---

Véase la página [Diseño: herramientas](../../../outils/par-phase-projet/conception/) para conocer las herramientas concretas que pueden utilizarse en esta etapa.
