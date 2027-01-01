---
weight: 300
title: "Declaración de ecodiseño"
description: "Declaración de ecodiseño de sudo-less.dev según el RGESN 2024: puntuación de avance, resultado de cada criterio y plan de avance."
icon: "fact_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

Esta página es la declaración de ecodiseño del propio **sudo-less.dev**, redactada según el [RGESN](../../rgesn/). ¿Busca más bien cómo redactar la suya? Consulte la [guía completa](../../declaration/) (contenido obligatorio, modelos oficiales, fórmula de cálculo de la puntuación).

*Esta página se ha traducido del francés. Las mediciones anteriores a diciembre de 2026 solo abarcan las páginas en francés.*

| | |
|---|---|
| **Servicio evaluado** | sudo-less.dev, publicado en la dirección [https://sudo-less.dev](https://sudo-less.dev/) |
| **Fecha de redacción** | 31 de octubre de 2026 |
| **Última actualización** | 1 de enero de 2027 |
| **Marco aplicado** | RGESN, versión de 2024 |
| **Método** | Autoevaluación de la persona que mantiene el sitio, con mediciones en Chromium 155 y 159 y una evaluación de la huella con la API de Boavizta |
| **Contacto de ecodiseño** | La persona que mantiene el sitio, mediante las [issues del repositorio de GitHub](https://github.com/nicolasbordier/sudo-less/issues) |

---

## Puntuación de avance {id="score-davancement"}

| Puntuación actual | Puntuación anterior | Puntuación prevista (octubre de 2028) |
|---|---|---|
| **76 %** | Ninguna, primera declaración | 80 % |

**42 criterios validados de 54 aplicables**; 24 criterios no se aplican al sitio. La puntuación pondera cada criterio según su prioridad:

| Prioridad | Ponderación | Criterios aplicables | Criterios validados |
|---|---:|---:|---:|
| Prioritario | 1,5 | 20 | 14 |
| Recomendado | 1,25 | 24 | 18 |
| Moderado | 1 | 10 | 10 |

Puntuación = (14 × 1,5 + 18 × 1,25 + 10 × 1) / (20 × 1,5 + 24 × 1,25 + 10 × 1) = 53,5 / 70 = **76 %**.

Era del 77 % hasta el 31 de diciembre de 2026. Desde que se retiró la ilustración de la página de inicio, el sitio ya no muestra ninguna imagen de mapa de bits: los criterios 5.1 y 5.2, que estaban validados, ya no se aplican y, por tanto, ya no cuentan en la puntuación.

El 1 de enero de 2027, el sitio pasó de GitHub Pages a OVHcloud. La puntuación todavía no lo tiene en cuenta: los criterios 2.8 y 8.1 a 8.7 se volverán a evaluar cuando se conozca el centro de datos que aloja el sitio.

Esta puntuación mide el avance en el marco, no el impacto ambiental del sitio. La puntuación prevista supone que se realicen las acciones 1 a 3 del plan de avance; no cuenta los criterios de alojamiento, que quedan por volver a evaluar.

---

## Utilidad del servicio {id="utilité-du-service"}

Los equipos que empiezan en el ecodiseño no saben por dónde comenzar. Los marcos (RGESN, GR491, RWEB, W3C…) se solapan, cada uno con su estructura y su vocabulario, y describen el resultado esperado más a menudo que la manera de obtenerlo. sudo-less parte del RGESN y reúne, para cada criterio, lo que dicen de él los demás marcos, con ejemplos de puesta en práctica para copiar y adaptar. Esta necesidad se ha recogido entre el público objetivo (véase [Público objetivo y necesidades](#publics-visés-et-besoins)).

**Objetivos de Desarrollo Sostenible.** El sitio transmite los conocimientos necesarios para el desarrollo sostenible, lo que persiguen tres metas de los [ODS](https://www.un.org/sustainabledevelopment/es/objetivos-de-desarrollo-sostenible/):

- **4.7**: asegurar que todos los alumnos adquieran los conocimientos teóricos y prácticos necesarios para promover el desarrollo sostenible;
- **12.8**: asegurar que las personas de todo el mundo tengan la información y los conocimientos pertinentes para el desarrollo sostenible;
- **13.3**: mejorar la educación, la sensibilización y la capacidad humana e institucional respecto de la mitigación del cambio climático.

**Soluciones existentes**, recogidas en la página [Otros marcos de referencia](../../autres-referentiels/):

| Solución | Límite para esta necesidad |
|---|---|
| El RGESN solo, en línea o en PDF (131 páginas) | Describe el resultado esperado y el medio para controlarlo, rara vez la configuración que lo obtiene. |
| Los demás marcos, uno por uno: GR491, RWEB, Web Sustainability Guidelines, guía de Designers Éthiques… | Algunos indican su correspondencia con el RGESN (RWEB, RIA, REIPRO), pero ninguno de los recogidos reúne, criterio por criterio, lo que dicen los demás. |
| Las formaciones y el acompañamiento | Responden a las preguntas en directo, pero solo llegan a sus participantes, y únicamente mientras dura la sesión. Las preguntas de puesta en práctica suelen surgir después, en el proyecto. |
| Los libros y las guías impresas | Quedan fijados en su fecha de edición, mientras que los marcos, las herramientas y las versiones de los servidores evolucionan. |

**Respuestas a las preguntas del medio de prueba del criterio 1.1:**

1. **¿Es necesario recurrir a lo digital?** Sí. El público objetivo diseña servicios digitales, y lo que busca se copia: configuraciones, comandos, enlaces a las fuentes y a las herramientas. Una página web se corrige con cada nueva versión de un marco o de una herramienta, y sigue siendo gratuita para todos.
2. **¿Existen otras soluciones no digitales?** La formación y los libros (tabla anterior). El sitio no sustituye a la formación: la prolonga, cuando las preguntas de puesta en práctica surgen en el proyecto.
3. **¿Cuáles son las necesidades reales que justifican la creación del servicio?** Encontrar las buenas prácticas pertinentes entre marcos que se solapan, saber ponerlas en práctica y automatizar la medición. Véase [Público objetivo y necesidades](#publics-visés-et-besoins).
4. **¿Justifica el valor añadido del servicio los recursos movilizados?** Los recursos se conocen: entre 1,6 y 1,8 g CO2e por lectura de una ficha, entre 16 y 18 kg CO2e al año para una hipótesis de 10 000 lecturas, y el tiempo de la persona que mantiene el sitio. El valor añadido no se mide: se valora en cada revisión anual, a partir de las [estadísticas de visitas](#statistiques-de-visite), los comentarios de los participantes en las formaciones, las issues y los casos prácticos propuestos. Si el sitio deja de utilizarse, su [fin de vida](#maintenance-et-fin-de-vie) está previsto.
5. **¿Se crea más valor del que se destruye?** Probablemente, sin poder demostrarlo: la ganancia depende de lo que los equipos apliquen después en sus propios servicios, algo que no se sigue. Las consecuencias negativas, incluidos los efectos rebote, se describen en el [árbol de consecuencias](../revue-conception/#arbre-des-conséquences).
6. **Para cada funcionalidad, ¿es realmente necesaria?** La [revisión de diseño](../revue-conception/) examina ocho funcionalidades. Todas se mantienen; la página de inicio se ha aligerado, y la búsqueda solo se carga al empezar a escribir.
7. **¿Qué ocurriría si no existiera?** Los equipos partirían del PDF del RGESN, buscarían por su cuenta los marcos complementarios, sitio por sitio, y encontrarían solos la configuración, a menudo por ensayo y error. Es el [escenario de referencia](../revue-conception/#scénario-de-référence) de la revisión de diseño.

---

## Público objetivo y necesidades {id="publics-visés-et-besoins"}

**Recogida.** La persona que mantiene el sitio forma y acompaña a equipos en el ecodiseño de servicios digitales desde 2020: unos 1000 participantes, en organizaciones de todos los tamaños, desde el grupo multinacional hasta la pyme, y de sectores variados: seguros, banca, energía, transporte, lujo, televisión, industria aeroespacial, consultoras tecnológicas, agencias web. Estas formaciones cuentan con la certificación Qualiopi: cada una empieza por la recogida de las expectativas de cada participante, y los intercambios durante la sesión hacen aflorar las preguntas que quedan sin respuesta.

**Público objetivo:**

- **primario**: los equipos que empiezan en el ecodiseño, es decir, responsables de proyecto, diseñadores UX, desarrolladores frontend, backend y móvil, ops y arquitectos. Constituyen la mayor parte de los participantes en las formaciones. La sección [Primeros pasos](../../getting-started/) los orienta por perfil;
- **secundario**: los responsables de RSE o de sostenibilidad digital, que dirigen el proceso, los formadores y consultores, que pueden reutilizar el contenido con licencia CC BY-SA, y los equipos que crean un agente de IA para el ecodiseño, a partir de la [versión Markdown de las fichas](../contribuer/#agents-ia). Este último público es una hipótesis de la persona que mantiene el sitio, que debe comprobarse durante las formaciones.

**Necesidades expresadas y decisiones del sitio:**

| Pregunta recurrente en las formaciones | Respuesta del sitio |
|---|---|
| ¿Dónde encontrar las buenas prácticas más pertinentes, cuando numerosos marcos se solapan? | El RGESN sirve de hilo conductor: cada ficha reúne lo que dicen los demás marcos sobre el mismo criterio, y la página [Otros marcos de referencia](../../autres-referentiels/) los presenta por ámbito. La sección Primeros pasos indica por dónde empezar, por perfil y por fase del proyecto. |
| ¿Cómo ponerlas en práctica? Los marcos describen el resultado esperado, por ejemplo peticiones en HTTP/2 como mínimo, rara vez la configuración que lo obtiene. | Unas pestañas de puesta en práctica técnica, para copiar y adaptar: por ejemplo, «Activar HTTP/2 y HTTP/3» para Nginx y Apache, en la ficha [3.3](../../rgesn/architecture/3-3_evolution-protocoles/). Los [casos prácticos](../../retours-experience/) muestran lo que han hecho servicios reales. |
| ¿Cómo automatizar la medición de la huella y bloquear una versión que supera un umbral? | Las fichas [1.4](../../rgesn/strategie/1-4_revue-ecoconception/) y [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/) automatizan las auditorías y bloquean una versión que supera el presupuesto, con Lighthouse CI en GitHub Actions. La ficha [1.5](../../rgesn/strategie/1-5_objectifs-environnementaux/) evalúa la huella, y la página [Herramientas](../../outils/) recoge las herramientas por perfil y por fase. |

**Límites.** Las necesidades las ha recogido durante las formaciones la persona que mantiene el sitio, y no en entrevistas específicas. Los participantes son personas a las que su organización ya ha implicado en el proceso: las que nunca han recibido formación están menos representadas. Las necesidades se reexaminan en cada revisión anual, en octubre, a partir de las preguntas planteadas en las formaciones, de las issues del repositorio y de las [estadísticas de visitas](#statistiques-de-visite).

---

## Estadísticas de visitas {id="statistiques-de-visite"}

Desde el 1 de enero de 2027, la persona que mantiene el sitio sigue su frecuentación con las estadísticas incluidas en el alojamiento, OVHcloud Web Statistics. Se obtienen de los registros del servidor: no se añade ningún script, ninguna cookie ni ninguna petición a las páginas. OVHcloud [anonimiza y agrega estos datos](https://docs.ovhcloud.com/es/guides/web-cloud/web-hosting/hosting-technical-specificities), y no localiza las visitas con más precisión que la región.

Solo se anotan cuatro indicadores, porque cada uno puede cambiar una decisión:

| Pregunta | Indicador | Decisión que depende de él |
|---|---|---|
| ¿Se utiliza el sitio? | Número de páginas vistas | Continuar con el sitio o preparar su [fin de vida](#maintenance-et-fin-de-vie); sustituir la hipótesis de 10 000 lecturas al año |
| ¿En qué idiomas se lee? | Páginas vistas por idioma, según su dirección (`/en/`, `/es/`, `/de/`) | Mantener, mejorar o retirar una traducción |
| ¿Qué contenidos sirven? | Páginas más vistas, páginas no encontradas | Revisar primero las fichas más leídas; corregir los enlaces rotos |
| ¿De dónde vienen las visitas? | Países y regiones | Comprobar que los idiomas ofrecidos corresponden a los lectores |

**Reglas de uso.** Los indicadores se anotan una vez al trimestre y se examinan en la revisión anual de octubre. Solo se anotan totales, sin seguimiento individual. Los registros en bruto, que contienen las direcciones IP, solo sirven para la seguridad y el diagnóstico de averías. Un indicador que no haya orientado ninguna decisión en un año deja de anotarse.

**Límites.** Una página vista no siempre se lee. Una página que se vuelve a ver desde la caché del navegador no se cuenta, mientras que algunos robots sí pueden contarse.

---

## Recorridos críticos y unidades funcionales evaluados {id="chemins-critiques-et-unités-fonctionnelles-évalués"}

El 29 de diciembre de 2026 se probaron cuatro recorridos en Chromium 159, en francés, inglés, español y alemán, en tres pantallas: 1366 × 768, 1200 × 720 y 390 × 844 píxeles. Todos funcionan. El primero se volvió a probar el 31 de diciembre de 2026, con la nueva página de inicio.

1. Llegar a la página de inicio.
2. Abrir una ficha del RGESN desde el menú y pasar de una pestaña a otra.
3. Buscar un término, aquí «cache», y abrir un resultado.
4. Consultar las páginas de síntesis «Casos prácticos» y «Otros marcos de referencia».

Peso de las páginas en francés, con la caché desactivada y la página desplazada por completo, redondeado al KB superior. El sitio compilado se servía en local, comprimido con gzip; los archivos que envía OVHcloud pesan lo mismo, con una diferencia del 2 % como máximo. Las páginas correspondientes en inglés, español y alemán pesan lo mismo, con una diferencia de 1 KB como máximo.

| Página | Peticiones | Peso transferido |
|---|---:|---:|
| Inicio | 6 | 30 KB |
| Índice de la documentación | 7 | 62 KB |
| Ficha [6.5](../../rgesn/frontend/6-5_chargement-ressources/) | 7 | 74 KB |
| Casos prácticos | 7 | 72 KB |
| Otros marcos de referencia | 7 | 73 KB |

En una ficha, este peso se reparte en 21 KB de HTML, 15 KB de CSS, 24 KB de JavaScript (Bootstrap 19 KB, tema 5 KB) y 12,7 KB para la fuente de iconos. Al empezar a escribir en la búsqueda se descargan además la biblioteca FlexSearch y el índice de búsqueda: 420 KB comprimidos, unos 1,3 MB una vez descomprimidos (425 KB y 1,3 MB en francés).

---

## Huella ambiental y presupuesto por página {id="empreinte-environnementale-et-budget-par-page"}

Se detallan en la página [Huella ambiental del sitio](../empreinte-environnementale/), evaluada el 1 de noviembre de 2026 y actualizada el 29 de diciembre de 2026:

- **Huella**: leer una ficha emite entre 1,6 y 1,8 g CO2e, más del 95 % por la fabricación del dispositivo del lector; entre 16 y 18 kg CO2e al año para una hipótesis de 10 000 lecturas.
- **Objetivos**: 1,8 g CO2e como máximo por lectura hasta 2030; −50 % por publicación de aquí a octubre de 2027. El primero se elevó un 13 % el 26 de diciembre de 2026, porque las fichas se han alargado. La huella de una publicación apenas ha bajado ([detalle](../empreinte-environnementale/#objectifs)).
- **Presupuesto por página**, comprobado en cada publicación: 100 KB transferidos, 10 peticiones y 1500 elementos del DOM como máximo.

---

## Mantenimiento y fin de vida {id="maintenance-et-fin-de-vie"}

Inventario a 31 de octubre de 2026 de las funcionalidades, los componentes y los entornos del sitio; contenidos y scripts actualizados el 31 de diciembre de 2026, herramientas de compilación y alojamiento el 1 de enero de 2027. Se revisa cada año en octubre, con esta declaración; la compilación del sitio avisa si esta página lleva 12 meses sin actualizarse.

| Elemento | Estado de uso | Mantenimiento |
|---|---|---|
| Funcionalidades de la [revisión de diseño](../revue-conception/): fichas, búsqueda, páginas de síntesis, declaración, página de inicio, modo oscuro, versión Markdown de las fichas | Utilizadas, salvo la versión Markdown, demasiado reciente para saberlo. Su uso se estima en cada revisión a partir de las [estadísticas de visitas](#statistiques-de-visite), las pruebas con usuarios realizadas en las formaciones, las issues y los comentarios recibidos. | Una funcionalidad retirada pasa por la revisión de diseño; su código y sus archivos se eliminan. |
| Contenidos | 136 páginas en cada uno de los cuatro idiomas, 50 MB una vez compilado el sitio | Vida útil descrita en la página [Contribuir](../contribuer/#durée-de-vie-des-contenus). |
| Producción: OVHcloud, alojamiento web gratuito de 100 MB | Utilizado desde el 1 de enero de 2027. GitHub Pages ya solo sirve para redirigir la antigua dirección. | Véase la familia 8. Alojamiento. |
| Compilación: GitHub Actions | Utilizado en cada publicación | El archivo de despliegue caduca al cabo de 1 día, la caché tras 7 días sin uso, los registros tras 30 días. |
| Desarrollo: `hugo server` en el equipo de la persona que mantiene el sitio | Utilizado | Sin entorno de preproducción. |
| Herramientas de compilación: Hugo 0.171, Go, Dart Sass 1.108, Python y 9 scripts | Utilizadas | Versiones fijadas en la compilación, actualizadas en cada revisión. |
| Tema Lotus Docs 0.3.0 y Bootstrap 5.3 | Utilizados. La última versión del tema es de abril de 2026; emplea funciones que Hugo ha declarado obsoletas, y Bootstrap 5, reglas de Sass que Dart Sass 3 suprimirá. | En cada revisión, comprobar su compatibilidad con Hugo y Dart Sass. Si el tema deja de tener mantenimiento, fijarlo en el repositorio o sustituirlo. |

Retirados el 31 de octubre de 2026 por no utilizarse: el análisis de seguridad de GitLab (el repositorio solo está en GitHub), la instalación de Node.js en la compilación (ninguna dependencia de JavaScript), LibSass, sustituido por Dart Sass, que estaba instalado sin utilizarse, los mapas de origen del CSS publicados sin utilidad (1,7 MB) y el JavaScript de Bootstrap en la página de inicio, que no tiene pestañas. La ilustración de la página de inicio se retiró el 31 de diciembre de 2026.

**Fin de vida del servicio.** Si el sitio no recibe ninguna publicación durante 12 meses, si la persona que lo mantiene lo detiene o si se sustituye el RGESN:

1. un aviso indica en cada página que el sitio ya no tiene mantenimiento, y desde cuándo;
2. el repositorio de GitHub se archiva en modo de solo lectura y se deposita una copia en [Software Heritage](https://www.softwareheritage.org/);
3. el sitio se despublica 12 meses después.

El código (MIT) y el contenido (CC BY-SA 4.0) siguen siendo así reutilizables, incluso para retomar el proyecto. El sitio no guarda ningún dato personal y no tiene ningún equipo dedicado: no hay nada que reacondicionar.

---

## Resultados por criterio {id="résultats-par-critère"}

{{< tabs tabTotal="9">}}

{{% tab tabName="1. Estrategia" id="1. Stratégie" %}}

| Criterio | Estado | Justificación |
|---|---|---|
| [1.1](../../rgesn/strategie/1-1_evaluation-utilite/) Evaluación de la utilidad | Validado | Estudio de la utilidad en la sección [Utilidad del servicio](#utilité-du-service): ODS 4.7, 12.8 y 13.3, soluciones existentes, respuestas a las preguntas del medio de prueba. El árbol de consecuencias está en la [revisión de diseño](../revue-conception/). El beneficio del sitio para los servicios de sus lectores no se mide. |
| [1.2](../../rgesn/strategie/1-2_cibles-utilisatrices/) Público objetivo | Validado | Público primario y secundario, necesidades recogidas entre unos 1000 participantes en las formaciones de la persona que mantiene el sitio desde 2020, y decisiones del sitio que responden a ellas: sección [Público objetivo y necesidades](#publics-visés-et-besoins). Las necesidades no se han recogido en entrevistas específicas. |
| [1.3](../../rgesn/strategie/1-3_referent-ecoconception/) Referente de ecodiseño | Validado | Contacto: la persona que mantiene el sitio, mediante las issues del repositorio de GitHub. |
| [1.4](../../rgesn/strategie/1-4_revue-ecoconception/) Revisión de ecodiseño | No validado | Esta declaración es la primera autoevaluación. La siguiente se realizará con cada evolución importante del sitio y, a más tardar, en octubre de 2027. Faltan todavía auditorías de rendimiento periódicas; unas pruebas de carga no tendrían sentido para un sitio estático servido por un alojamiento mutualizado. |
| [1.5](../../rgesn/strategie/1-5_objectifs-environnementaux/) Objetivos ambientales | Validado | Huella evaluada con los cuatro indicadores prioritarios, por lectura de una ficha, por publicación y por año (entre 16 y 18 kg CO2e para 10 000 lecturas, una hipótesis), según el marco de la ADEME y con la API de Boavizta. Objetivos: 1,8 g CO2e como máximo por lectura hasta 2030 (límite elevado en diciembre de 2026), −50 % por publicación de aquí a octubre de 2027. Nueva evaluación cada año en octubre. Véase la página [Huella ambiental del sitio](../empreinte-environnementale/). El agua solo abarca la electricidad, a falta de datos abiertos sobre la fabricación de los dispositivos. |
| [1.6](../../rgesn/strategie/1-6_collecte-donnees/) Recogida de datos | Validado | El sitio no deposita ninguna cookie, no carga ningún script de analítica web y no tiene formularios ni cuentas. Como todo servidor web, el de OVHcloud registra las visitas: [dirección IP, página solicitada, navegador](https://docs.ovhcloud.com/es/guides/web-cloud/web-hosting/hosting-technical-specificities). La persona que mantiene el sitio solo utiliza las estadísticas anonimizadas que OVHcloud extrae de ellas: cuatro indicadores, anotados una vez al trimestre, cuyo uso se describe en la sección [Estadísticas de visitas](#statistiques-de-visite). |
| [1.7](../../rgesn/strategie/1-7_niveau-chiffrement/) Nivel de cifrado | No aplicable | Ningún cifrado más allá del HTTPS. |
| [1.8](../../rgesn/strategie/1-8_efforts-open-source/) Código abierto | Validado | Código con licencia MIT y contenido con licencia CC BY-SA 4.0, en un [repositorio público](https://github.com/nicolasbordier/sudo-less). El propio sitio se basa en software libre: Hugo, el tema Lotus Docs, Bootstrap y FlexSearch. |
| [1.9](../../rgesn/strategie/1-9_technologies-standard/) Tecnologías estándar | Validado | Sitio web estático en HTML, CSS y JavaScript estándar, con la misma interfaz en todos los dispositivos. |
| [1.10](../../rgesn/strategie/1-10_api-materiel/) API abiertas para el hardware | No aplicable | Ningún objeto conectado. |

{{% /tab %}}

{{% tab tabName="2. Especificaciones" id="2. Spécifications" %}}

| Criterio | Estado | Justificación |
|---|---|---|
| [2.1](../../rgesn/specifications/2-1_profils-materiels/) Perfiles de equipos | Validado | Perfil mínimo establecido mediante el análisis del código servido: cualquier dispositivo equipado con Chrome o Edge 88 (enero de 2021), Firefox 89 (junio de 2021) o Safari 15.4 (marzo de 2022), versiones que imponen la propiedad CSS `aspect-ratio` y, en Safari, `:focus-visible`, que muestra el elemento seleccionado con el teclado. La búsqueda funciona desde Chrome 85, Firefox 79 y Safari 14 (2020), debido al operador `??=`. En iPhone, Safari 15.4 está disponible desde el iPhone 6s (2015). No se prevé ninguna evolución. |
| [2.2](../../rgesn/specifications/2-2_anciens-terminaux/) Dispositivos antiguos | Validado | Probado el 31 de octubre de 2026 en un ordenador de sobremesa con un procesador Intel Core i5760 (2010), con Linux Mint 22.3 y Firefox 158: los recorridos esenciales funcionan. |
| [2.3](../../rgesn/specifications/2-3_connexion-bas-debit/) Conexión de baja velocidad | Validado | Medido el 29 de diciembre de 2026 en el sitio en línea, alojado entonces en GitHub Pages, en francés, con una velocidad limitada en Chromium. A 512 kbit/s (latencia de 100 ms), una ficha se muestra en 0,8 s y la búsqueda da sus resultados 7,3 s después de abrirse. A 400 kbit/s (latencia de 400 ms), 1,3 s y 9,5 s. Velocidad mínima probada: 400 kbit/s. |
| [2.4](../../rgesn/specifications/2-4_anciennes-versions-os/) Versiones antiguas de sistemas operativos y navegadores | Validado | Probado el 31 de octubre de 2026 en Chrome 120 (diciembre de 2023) y Firefox 115 ESR (julio de 2023), en versiones sin actualización automática: los recorridos esenciales funcionan. Safari aún no se ha probado. Las versiones mínimas del criterio 2.1 siguen siendo una estimación basada en el análisis del código. |
| [2.5](../../rgesn/specifications/2-5_terminaux-affichage/) Dispositivos de visualización | Validado | Probado el 29 de diciembre de 2026 en las 552 páginas del sitio, en francés, inglés, español y alemán, con 1200, 768 y 390 píxeles de ancho: ninguna página se desborda, ya que las tablas anchas se desplazan dentro de su propio marco. El menú lateral se abre con un botón y sus secciones son enlaces: se utiliza tanto con el teclado como con el ratón o el dedo. |
| [2.6](../../rgesn/specifications/2-6_revue-conception-code/) Revisión de diseño y de código | Validado | Revisión de diseño: el [árbol de consecuencias](../revue-conception/) de cada funcionalidad, según el nivel 1 del método Empreinte Projet de la ADEME (31 de octubre de 2026). Revisión de código: la persona que mantiene el sitio revisa cada commit, de código o de contenido, y cada contribución externa antes de integrarla, según los puntos descritos en la página [Contribuir](../contribuer/). |
| [2.7](../../rgesn/specifications/2-7_maintenance-decommissionnement/) Mantenimiento y retirada del servicio | Validado | Inventario y estrategia en la sección [Mantenimiento y fin de vida](#maintenance-et-fin-de-vie): revisión cada año en octubre, con un recordatorio automático; cinco elementos no utilizados retirados el 31 de octubre de 2026; al final de la vida útil, repositorio archivado y sitio despublicado 12 meses después. |
| [2.8](../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) Proveedores | No validado | Dos proveedores. OVHcloud (alojamiento y nombre de dominio) se eligió el 1 de enero de 2027, tras comparar varios proveedores de alojamiento según los criterios de la familia 8, elección que se confirmará cuando se conozca el centro de datos. GitHub (repositorio y compilación del sitio) se eligió sin un criterio ambiental documentado. |
| [2.9](../../rgesn/specifications/2-9_composants-interface/) Componentes de interfaz listos para usar | Validado | El tema Lotus Docs aporta Bootstrap 5, aligerado en la compilación del sitio. Desde el 31 de octubre de 2026, el CSS se reduce a las reglas que se aplican a las páginas: 15 KB comprimidos en una ficha, en lugar de 43 KB. El JavaScript de Bootstrap (19 KB) se limita a cinco componentes, de los que solo uno no se utiliza en ninguna página: el globo de ayuda (tooltip). La fuente de iconos se reduce a los iconos utilizados (12,7 KB), y el índice de búsqueda solo se descarga cuando se solicita. |
| [2.10](../../rgesn/specifications/2-10_services-tiers/) Servicios de terceros | No validado | Dos servicios de terceros: OVHcloud (alojamiento) y GitHub Actions (compilación del sitio). No se ha comprobado su avance en los criterios 1.4 y 1.5. |

{{% /tab %}}

{{% tab tabName="3. Arquitectura" id="3. Architecture" %}}

| Criterio | Estado | Justificación |
|---|---|---|
| [3.1](../../rgesn/architecture/3-1_architecture-composants/) Arquitectura y componentes | Validado | Sitio estático generado con Hugo: nada se ejecuta en un servidor durante la consulta, y el navegador solo ejecuta 24 KB de JavaScript. Esta elección se compara con otro generador estático, con un generador que hidrata un framework JavaScript, con un CMS y con una plataforma alojada, y cada componente (tema, búsqueda, iconos, alojamiento) con sus alternativas, en la [revisión de diseño](../revue-conception/#comparaison-darchitecture). Ningún componente voraz en energía. El criterio 2.9 está validado; el 2.10 no lo está, porque no se ha comprobado el avance de los servicios de terceros. |
| [3.2](../../rgesn/architecture/3-2_architecture-elastique/) Arquitectura elástica | Validado | No se reserva ningún recurso de servidor para el sitio: sus archivos estáticos se sirven desde el alojamiento web mutualizado de OVHcloud. |
| [3.3](../../rgesn/architecture/3-3_evolution-protocoles/) Evolución de los protocolos | Validado | El sitio responde en HTTPS (HTTP redirigido), con TLS 1.3, HTTP/2 e IPv6, unos protocolos adecuados para archivos estáticos. Desde el 31 de octubre de 2026, la página de inicio ya no carga el distintivo Ecoindex, que procedía de un servidor sin IPv6: ningún recurso procede ya de un servicio de terceros. |
| [3.4](../../rgesn/architecture/3-4_mises-a-jour-correctives/) Actualizaciones correctivas de los equipos | No aplicable | Ningún dispositivo vendido con el servicio. |
| [3.5](../../rgesn/architecture/3-5_dissociation-mises-a-jour/) Disociación de las actualizaciones | No aplicable | Sitio web, sin actualizaciones que instalar. |
| [3.6](../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) Actualizaciones incrementales | No aplicable | Sitio web, sin actualizaciones que instalar. |
| [3.7](../../rgesn/architecture/3-7_environnements-developpement-test/) Entornos de desarrollo | Validado | Desarrollo en local con `hugo server`, sin entorno de preproducción. GitHub Actions compila el sitio solo en cada publicación, en una máquina efímera. |

{{% /tab %}}

{{% tab tabName="4. UX/UI" %}}

| Criterio | Estado | Justificación |
|---|---|---|
| [4.1](../../rgesn/ux-ui/4-1_lecture-automatique/) Reproducción automática | Validado | Ninguna reproducción automática, ninguna animación de más de 4 segundos. |
| [4.2](../../rgesn/ux-ui/4-2_defilement-infini/) Desplazamiento infinito | Validado | Cada página se muestra completa; la búsqueda limita sus resultados a 10. |
| [4.3](../../rgesn/ux-ui/4-3_parcours-navigation/) Recorridos de navegación | No validado | Las estadísticas de visitas (criterio 1.6) muestran las páginas vistas, no los recorridos. Estos se probarán con participantes en las formaciones que imparte la persona que mantiene el sitio, según el [protocolo](../revue-conception/#tests-utilisateurs) de la revisión de diseño, y estas pruebas proporcionarán las estadísticas de uso. Los indicadores técnicos de los recorridos ya existen: presupuesto comprobado en cada publicación, tiempo de visualización con baja velocidad (criterio 2.3). El criterio se validará después de la primera campaña de pruebas. |
| [4.4](../../rgesn/ux-ui/4-4_activation-service-tiers/) Activación de los servicios de terceros | Validado | Ningún servicio de terceros se carga sin una acción del usuario: desde el 31 de octubre de 2026, el distintivo Ecoindex de la página de inicio se sustituye por un simple enlace al resultado. |
| [4.5](../../rgesn/ux-ui/4-5_composants-natifs/) Componentes nativos | Validado | Los enlaces, los botones, las listas, las tablas y los títulos son HTML nativo. Se basan en JavaScript la búsqueda (FlexSearch) y, con Bootstrap, las pestañas de las fichas, el panel de búsqueda, el menú de idiomas y el índice de la página en pantallas pequeñas. El atributo nativo `popover` podría sustituir a estos dos menús, pero los navegadores del perfil mínimo (criterio 2.1) no lo reconocen. |
| [4.6](../../rgesn/ux-ui/4-6_contenu-porteur-information/) Contenido que aporta información | Validado | Sin vídeos, sonidos ni animaciones decorativas. |
| [4.7](../../rgesn/ux-ui/4-7_choix-sobre-format/) Formato más sobrio | Validado | Contenido textual, sin vídeo, sonido ni animación. |
| [4.8](../../rgesn/ux-ui/4-8_polices-caracteres/) Fuentes tipográficas | Validado | Una sola fuente descargada, la de los iconos (12,7 KB). El texto utiliza las fuentes del sistema. |
| [4.9](../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) Peticiones durante la introducción de datos | Validado | La búsqueda se ejecuta en el navegador: ninguna petición al servidor mientras se escribe, y una sola descarga del índice por página. |
| [4.10](../../rgesn/ux-ui/4-10_format-saisie/) Formato de entrada | No aplicable | Ningún formulario enviado al servidor; el campo de búsqueda es local. |
| [4.11](../../rgesn/ux-ui/4-11_poids-formats-fichiers/) Pesos y formatos de archivo | No aplicable | Ningún envío ni descarga de archivos. |
| [4.12](../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) Funcionalidades de gran impacto | Validado | La funcionalidad más pesada, la búsqueda, anuncia su peso en cuanto se abre: «La búsqueda descarga el índice del sitio, 420 KB, al empezar a escribir.» (425 KB en francés). No se descarga nada antes. Este peso, unas seis veces el de una página, se vuelve a calcular en cada publicación. |
| [4.13](../../rgesn/ux-ui/4-13_notifications/) Notificaciones | Validado | Ninguna notificación. |
| [4.14](../../rgesn/ux-ui/4-14_dark-patterns/) Dark patterns | Validado | Interfaz revisada a la luz de los ejemplos del artículo 25 del DSA: sin cuentas atrás, casillas marcadas de antemano, avisos de consentimiento ni incitaciones a registrarse. |
| [4.15](../../rgesn/ux-ui/4-15_controle-usages/) Control de los usos y modo sobrio | Validado | **Información**: desde el 1 de noviembre de 2026, cada ficha muestra bajo su título la huella de su lectura, a razón de 0,23 g CO2e por minuto según el método de la página [Huella ambiental del sitio](../empreinte-environnementale/); cada página muestra en el pie su peso y su número de peticiones. **Modo sobrio por defecto**: el sitio no tiene un modo distinto, porque es sobrio para todos sus lectores. Sus parámetros: un presupuesto de 100 KB y 10 peticiones por página, comprobado en cada publicación; ningún vídeo; una búsqueda que solo se descarga al empezar a escribir, con su peso anunciado en cuanto se abre. **Ganancias**: una página consultada sin búsqueda evita 420 KB, es decir, como máximo 0,005 g CO2e, el 0,3 % de una lectura en la red móvil. Ningún modo reduciría de forma apreciable la huella de una lectura: más del 95 % procede de la fabricación del dispositivo, en proporción al tiempo de lectura, que la página [Contribuir](../contribuer/) limita a 10 minutos por ficha. El modo oscuro no se cuenta como modo sobrio: no reduce el peso de las páginas y solo ahorra energía de la pantalla en un smartphone OLED, entre un 39 y un 47 % con el brillo al máximo y entre un 3 y un 9 % con un brillo de entre el 30 y el 50 %, según un [estudio de la Universidad Purdue](https://www.purdue.edu/research/features/stories/dark-mode-may-not-save-your-phones-battery-life-as-much-as-you-think-but-there-are-a-few-silver-linings) (2021). |

{{% /tab %}}

{{% tab tabName="5. Contenidos" id="5. Contenus" %}}

| Criterio | Estado | Justificación |
|---|---|---|
| [5.1](../../rgesn/contenus/5-1_format-images/) Formato de las imágenes | No aplicable | Desde el 31 de diciembre de 2026, las páginas ya no muestran ninguna imagen de mapa de bits: los logotipos y las banderas están dibujados en SVG o en CSS, y los iconos provienen de una fuente. Quedan dos usos fuera de las páginas: el icono de la pestaña, en SVG con versiones PNG e ICO para los navegadores antiguos, y una imagen PNG para las vistas previas de enlaces en las redes sociales. |
| [5.2](../../rgesn/contenus/5-2_compression-images/) Compresión de las imágenes | No aplicable | Ninguna imagen de mapa de bits en las páginas (criterio 5.1). |
| [5.3](../../rgesn/contenus/5-3_definition-videos/) Definición de los vídeos | No aplicable | Ningún vídeo. |
| [5.4](../../rgesn/contenus/5-4_compression-videos/) Compresión de los vídeos | No aplicable | Ningún vídeo. |
| [5.5](../../rgesn/contenus/5-5_ecoute-seule/) Modo «solo audio» | No aplicable | Ningún vídeo. |
| [5.6](../../rgesn/contenus/5-6_compression-audio/) Compresión del audio | No aplicable | Ningún contenido de audio. |
| [5.7](../../rgesn/contenus/5-7_format-documents/) Formato de los documentos | No aplicable | Ningún documento para descargar. |
| [5.8](../../rgesn/contenus/5-8_archivage-suppression/) Archivo y supresión | Validado | Estrategia descrita en la página [Contribuir](../contribuer/#durée-de-vie-des-contenus): cada página se revisa a más tardar 12 meses después de su última actualización, y entonces se actualiza, se fusiona o se retira, y cada ficha sigue la versión vigente del RGESN. La compilación del sitio señala automáticamente las páginas que hay que revisar. Las páginas retiradas permanecen en el historial del repositorio. |

{{% /tab %}}

{{% tab tabName="6. Frontend" %}}

| Criterio | Estado | Justificación |
|---|---|---|
| [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/) Peso y peticiones por pantalla | Validado | Presupuesto por página, detallado en la página [Huella ambiental del sitio](../empreinte-environnementale/#budget-par-page): 100 KB transferidos, 10 peticiones y 1500 elementos como máximo, en la carga de la página, sin incluir la búsqueda. Todas las páginas lo respetan: 79 KB, 7 peticiones y 1179 elementos como máximo. Se comprueba en cada publicación: si una página lo supera, el sitio no se pone en línea. |
| [6.2](../../rgesn/frontend/6-2_cache-navigateur/) Caché del navegador | Validado | La duración de la caché se ajusta según el archivo: 1 año para los CSS, los JavaScript y el índice de búsqueda, cuyo nombre cambia con el contenido; 1 día para la fuente de iconos y los iconos del sitio; 1 hora para las páginas. Durante esa hora, volver a ver una ficha no requiere ninguna descarga. Pasado ese plazo, solo se descarga de nuevo la página, 24 KB como máximo: el alojamiento no envía su fecha de modificación, que permitiría volver a validarla. Los demás archivos se vuelven a validar sin descargarse (respuesta 304). |
| [6.3](../../rgesn/frontend/6-3_compression-ressources/) Compresión de los recursos | Validado | Todos los archivos de texto llegan comprimidos con gzip. El servidor de OVHcloud no ofrece Brotli. |
| [6.4](../../rgesn/frontend/6-4_dimensions-images/) Dimensiones de las imágenes | Validado | Todas las imágenes de las páginas son vectoriales: la primera de las tres categorías admitidas por el método de comprobación. No se pueden añadir imágenes desde el sitio. |
| [6.5](../../rgesn/frontend/6-5_chargement-ressources/) Recursos útiles | Validado | Desde el 31 de octubre de 2026, cada recurso cargado sirve en la página: la biblioteca de búsqueda y su índice solo se descargan al empezar a escribir, la página de inicio ya no carga el JavaScript de Bootstrap, el CSS se reduce a las reglas utilizadas y la fuente de iconos, a los iconos utilizados. Solo el módulo de globos de ayuda de Bootstrap sigue sin utilizarse, en un archivo que por lo demás sí se utiliza (criterio 2.9). |
| [6.6](../../rgesn/frontend/6-6_capteurs-terminaux/) Sensores | No aplicable | Ningún sensor. |
| [6.7](../../rgesn/frontend/6-7_domaine-unique/) Recursos estáticos en un mismo dominio | Validado | Todos los recursos del sitio proceden de su propio dominio, en HTTP/2. |

{{% /tab %}}

{{% tab tabName="7. Backend" %}}

| Criterio | Estado | Justificación |
|---|---|---|
| [7.1](../../rgesn/backend/7-1_cache-serveur/) Caché de servidor | Validado | Sitio estático: cada página se calcula una sola vez, en la compilación, y después se sirve tal cual. Por tanto, el servidor no tiene nada que recalcular, y cada publicación sustituye los archivos modificados. |
| [7.2](../../rgesn/backend/7-2_durees-conservation/) Periodos de conservación | Validado | El propio sitio no almacena ningún dato de los visitantes. OVHcloud conserva los registros de acceso (criterio 1.6) durante un plazo que la documentación consultada no indica. Los contenidos se revisan a más tardar 12 meses después de su última actualización (criterio 5.8). En GitHub, el archivo de cada despliegue caduca al cabo de 1 día, la caché de compilación tras 7 días sin uso, y los registros de compilación tras 30 días. El 31 de diciembre de 2026, el sitio compilado pesa 50 MB, de los que 5,0 MB corresponden a los índices de búsqueda de los cuatro idiomas y 4,9 MB a la versión Markdown de las fichas y su índice; este peso se anota en cada actualización de esta declaración. |
| [7.3](../../rgesn/backend/7-3_traitement-arriere-plan/) Información sobre un procesamiento en curso | Validado | Único procesamiento largo: la carga del índice de búsqueda. Se muestra el mensaje «Cargando el índice de búsqueda…», y escribir durante la carga no vuelve a iniciar la descarga. |
| [7.4](../../rgesn/backend/7-4_mecanisme-consensus/) Mecanismo de consenso | No aplicable | Ninguna blockchain. |

{{% /tab %}}

{{% tab tabName="8. Alojamiento" id="8. Hébergement" %}}

Desde el 1 de enero de 2027, el sitio está alojado en OVHcloud, en un plan web mutualizado gratuito de 100 MB, sin CDN. OVHcloud publica [indicadores por centro de datos](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf), pero la documentación de este plan no dice cuál aloja el sitio. Por tanto, los criterios 8.1 a 8.7 siguen sin validarse, a la espera de esta información.

| Criterio | Estado | Justificación |
|---|---|---|
| [8.1](../../rgesn/hebergement/8-1_demarche-hebergeur/) Compromiso del proveedor de alojamiento | No validado | OVHcloud publica sus indicadores ambientales y [participa en el Código de conducta europeo](https://corporate.ovhcloud.com/es-es/sustainability/environment/) sobre los centros de datos. Queda por comprobar en el caso del centro de datos del sitio. |
| [8.2](../../rgesn/hebergement/8-2_gestion-equipements/) Gestión de los equipos | No validado | OVHcloud [anuncia](https://corporate.ovhcloud.com/es-es/sustainability/environment/) que reutiliza componentes reacondicionados y que sus servidores duran 4,5 años de media y 9 años como máximo. Pendiente de volver a evaluar. |
| [8.3](../../rgesn/hebergement/8-3_pue/) PUE | No validado | PUE publicado para el ejercicio 2025: 1,30 en Roubaix, 1,21 en Gravelines, 1,19 en Estrasburgo. Centro de datos del sitio por confirmar. |
| [8.4](../../rgesn/hebergement/8-4_wue/) WUE | No validado | WUE publicado para el ejercicio 2025: 0,29 L/kWh en Roubaix, 0,20 en Gravelines, 0,39 en Estrasburgo. Centro de datos del sitio por confirmar. |
| [8.5](../../rgesn/hebergement/8-5_electricite-renouvelable/) Electricidad renovable | No validado | OVHcloud publica una tasa del 100 % de energía renovable para todos los centros de datos de su lista (ejercicio 2025). No se ha encontrado el origen de esta electricidad: contratos a largo plazo o garantías de origen. |
| [8.6](../../rgesn/hebergement/8-6_localisation/) Localización | No validado | La dirección IP del sitio es la [dirección francesa](https://docs.ovhcloud.com/es/guides/web-cloud/web-hosting/clusters-and-shared-hosting-ip) de su servidor mutualizado. OVHcloud la ofrece con fines de geolocalización: no demuestra la ubicación del servidor, que queda por confirmar. |
| [8.7](../../rgesn/hebergement/8-7_chaleur-fatale/) Calor residual | No validado | Pendiente de volver a evaluar con el centro de datos del sitio: sin recuperación del calor, el criterio exige un PUE inferior a 1,3. |
| [8.8](../../rgesn/hebergement/8-8_donnees-chaudes-froides/) Datos calientes y fríos | No aplicable | El sitio compilado pesa 50 MB, lejos del umbral de 10 TB. |
| [8.9](../../rgesn/hebergement/8-9_duplication-donnees/) Duplicación de los datos | No validado | Ningún nivel de servicio definido: la redundancia es la de OVHcloud. El sitio puede volver a compilarse en cualquier momento a partir de su repositorio. |
| [8.10](../../rgesn/hebergement/8-10_decalage-asynchrone/) Procesamientos diferidos | No aplicable | Ningún cálculo ni transferencia asíncronos. La compilación del sitio se inicia en cada publicación. |

{{% /tab %}}

{{% tab tabName="9. Algoritmia" id="9. Algorithmie" %}}

| Criterio | Estado | Justificación |
|---|---|---|
| [9.1](../../rgesn/algorithmie/9-1_necessite-entrainement/) Necesidad de un entrenamiento | Validado | Ningún aprendizaje automático: la búsqueda utiliza un índice de texto completo. |
| [9.2](../../rgesn/algorithmie/9-2_methode-apprentissage/) a [9.7](../../rgesn/algorithmie/9-7_strategie-inference/) | No aplicable | Ni entrenamiento ni inferencia de modelos. |

{{% /tab %}}

{{< /tabs >}}

---

## Plan de avance {id="plan-davancement"}

Las acciones se clasifican de la más sencilla a la más larga.

| Acción | Criterios |
|---|---|
| 1. Probar los recorridos en un Safari de más de dos años, para completar el criterio 2.4 | 2.4 |
| 2. Probar los recorridos con al menos cinco participantes en una formación, según el protocolo de la revisión de diseño | 4.3 |
| 3. Repetir esta evaluación con cada evolución importante y, a más tardar, en octubre de 2027 | 1.4 |
| 4. Preguntar a OVHcloud qué centro de datos aloja el sitio y cómo compra su electricidad renovable, y volver a evaluar los criterios correspondientes; definir el nivel de servicio del sitio | 2.8, 2.10, 8.1 a 8.9 |
