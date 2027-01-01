---
weight: 350
title: "Revisión de diseño del sitio"
description: "Revisión de diseño de sudo-less.dev: el árbol de consecuencias de cada funcionalidad, según el nivel 1 del método Empreinte Projet de la ADEME (criterio 2.6 del RGESN), la comparación de su arquitectura con las demás opciones posibles (criterio 3.1) y el protocolo de las pruebas de sus recorridos con usuarios (criterio 4.3)."
icon: "rate_review"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

Esta página es la revisión de diseño de **sudo-less.dev** que pide el criterio [2.6](../../rgesn/specifications/2-6_revue-conception-code/) del RGESN. Para cada funcionalidad, describe las consecuencias ambientales del sitio con respecto a un escenario sin él y la decisión tomada. Sigue el nivel 1, cualitativo, del método [Empreinte Projet](https://base-empreinte.ademe.fr/empreinte-projet) (en francés) de la ADEME. Compara después la arquitectura y los componentes del sitio con las demás opciones posibles, como pide el criterio [3.1](../../rgesn/architecture/3-1_architecture-composants/), y describe por último cómo se prueban sus recorridos con usuarios (criterio [4.3](../../rgesn/ux-ui/4-3_parcours-navigation/)).

*Esta página se ha traducido del francés. Los pesos indicados son los de las páginas en francés.*

| | |
|---|---|
| **Fecha** | 31 de octubre de 2026; comparación de la arquitectura y protocolo de las pruebas con usuarios, el 1 de noviembre de 2026; página de inicio y modo oscuro revisados, versión Markdown de las fichas añadida el 31 de diciembre de 2026 |
| **Realizada por** | La persona que mantiene el sitio |
| **Próxima revisión** | Con cada funcionalidad nueva y, a más tardar, en octubre de 2027 |

El árbol se presenta en forma de listas y no de diagrama: un diagrama exigiría una biblioteca JavaScript más.

---

## Escenario de referencia {id="scénario-de-référence"}

Sin sudo-less, un equipo que aplica el RGESN parte del PDF del marco (131 páginas, 4,18 MB) o de sus páginas criterio por criterio. Después busca por su cuenta, sitio por sitio, los marcos complementarios (GR491, RWEB, W3C…), las herramientas y ejemplos reales.

---

## Árbol de consecuencias {id="arbre-des-conséquences"}

### 1. Fichas del RGESN {id="1-fiches-rgesn"}

- **Consecuencias directas**
  - Cada ficha transfiere unos 100 KB (HTML, CSS, JavaScript y fuente de iconos), servidos por una CDN, sin cálculo en un servidor.
  - Cada publicación vuelve a compilar el sitio en GitHub Actions.
- **Consecuencias indirectas**
  - (+) Los equipos aplican el RGESN con puestas en práctica probadas y ejemplos reales, lo que puede reducir la huella de sus propios servicios. Es la razón de ser del sitio, pero esta ganancia no se mide.
  - (+) Para cada criterio, una ficha reúne lo que dicen varios marcos: el lector no tiene que buscarlos uno por uno.
  - (−) Las mediciones publicadas obligan a cargar varias veces los sitios estudiados en navegadores automatizados, en el momento de la redacción.
  - (−) Posible efecto rebote: una ficha puede llevar a multiplicar las auditorías y las herramientas de medición, que también consumen.
- **Decisión**: mantener. Cada ficha se lee en 10 minutos como máximo, y cada medición se hace una vez, se fecha y después se cita en lugar de repetirse.

### 2. Búsqueda {id="2-recherche"}

- **Consecuencias directas**
  - Al empezar a escribir se descargan la biblioteca de búsqueda, FlexSearch, y el índice: 425 KB comprimidos; después todo ocurre en el navegador, sin peticiones al servidor.
  - Abrir la búsqueda no descarga nada: su peso se anuncia antes de empezar a escribir.
- **Consecuencias indirectas**
  - (+) Encontrar directamente la ficha adecuada evita abrir varias.
  - (−) Para una sola búsqueda, el índice pesa más de cuatro veces lo que una página.
- **Decisión**: mantener, con la biblioteca y el índice cargados solo al empezar a escribir y su peso anunciado en cuanto se abre la búsqueda, algo que se hace desde el 31 de octubre de 2026.

### 3. Páginas de síntesis: Primeros pasos, Herramientas, Casos prácticos, Otros marcos de referencia {id="3-pages-de-synthèse--bien-débuter-outils-retours-dexpérience-autres-référentiels"}

- **Consecuencias directas**
  - Unos 100 KB por página, como una ficha.
- **Consecuencias indirectas**
  - (+) Orientan hacia las fichas útiles según el perfil o la fase del proyecto.
  - (−) La página Herramientas presenta herramientas de medición, cuyo uso repetido también tiene un coste.
- **Decisión**: mantener.

### 4. «Redactar mi declaración» y la declaración del sitio {id="4--rédiger-ma-déclaration--et-la-déclaration-du-site"}

- **Consecuencias directas**
  - Dos páginas de texto.
- **Consecuencias indirectas**
  - (+) Animan a publicar una declaración, incluidos los criterios no validados.
  - (−) Una declaración puede servir más de escaparate que de proceso. El sitio limita este riesgo citando declaraciones reales, con sus criterios no validados.
- **Decisión**: mantener.

### 5. Página de inicio {id="5-page-daccueil"}

- **Consecuencias directas**
  - La ilustración pesaba 45 KB, con 1600 píxeles de ancho para los 522 que se mostraban en un ordenador.
  - El distintivo Ecoindex se cargaba desde un servicio de terceros sin IPv6, al que transmitía la dirección IP de cada visitante.
  - Las nueve tarjetas de presentación describían el sitio sin llevar a la sección Primeros pasos.
- **Consecuencia indirecta**
  - (+) Una página que orienta desde la llegada puede evitar la carga de páginas intermedias. Esta mejora no se ha medido.
- **Decisión**: aligerar, en dos etapas.
  - El 31 de octubre de 2026, el distintivo se sustituye por un simple enlace al resultado, y la ilustración se ofrece en cuatro anchuras.
  - El 31 de diciembre de 2026, se retira la ilustración. Enlaces directos a los perfiles, las fases del proyecto y las temáticas sustituyen a las tarjetas. La página pasa de 47 a 30 KB. Dos tonos de azul noche sustituyen a la parte superior negra y al cuerpo blanco, que contrastaban demasiado. Un ejemplo de ficha, sin imagen, ocupa el lugar de la ilustración. La tarea 1 de las [pruebas con usuarios](#tests-utilisateurs) dirá si orienta mejor.

### 6. Modo oscuro {id="6-mode-sombre"}

- **Consecuencias directas**
  - Un pequeño script en cada página de la documentación. El modo elegido con el botón del encabezado se guarda en el navegador del visitante y no se transmite.
- **Consecuencias indirectas**
  - (+) En una pantalla OLED, un fondo oscuro consume menos energía. En una pantalla LCD, cuya retroiluminación permanece encendida, la mejora es casi nula.
  - (−) Un texto claro sobre fondo oscuro puede cansar a algunos lectores, sobre todo si es largo.
- **Decisión**: mantener, y mostrarlo por defecto desde el 31 de diciembre de 2026.
  - Es una elección gráfica: la página de inicio es oscura, y abrir una ficha en modo claro creaba un fuerte contraste de una página a otra. No se contabiliza ningún ahorro de energía.
  - El botón del encabezado muestra la documentación en modo claro. La impresión se hace siempre en modo claro, para ahorrar tinta y mantener el texto legible.

### 7. Alojamiento y publicación {id="7-hébergement-et-publication"}

- **Consecuencias directas**
  - Sitio estático alojado en OVHcloud desde el 1 de enero de 2027, en un plan mutualizado, después de GitHub Pages; compilación en GitHub Actions en cada publicación.
- **Consecuencias indirectas**
  - (+) A diferencia de un CMS, ningún servidor de aplicaciones ni ninguna base de datos funciona de forma permanente.
  - (+) El proveedor de alojamiento publica indicadores ambientales por centro de datos, y la duración de la caché se puede ajustar: 1 año para los estilos y los scripts, 1 hora para las páginas.
  - (−) Todavía no se conoce el centro de datos que aloja el sitio.
- **Decisión**: mantener OVHcloud, y volver a evaluar los criterios de alojamiento cuando se conozca ese centro de datos (acción 4 del [plan de avance](../declaration-ecoconception/#plan-davancement)).

### 8. Versión Markdown de las fichas e índice para los agentes de IA {id="8-version-markdown-des-fiches-et-index-pour-les-agents-ia"}

- **Consecuencias directas**
  - 312 archivos Markdown y 4 índices JSON, es decir, 4,9 MB añadidos a un sitio compilado de 45 MB. Las páginas solo ganan una línea en su cabecera.
  - Una ficha en Markdown pesa unos 6 KB comprimidos y el índice 7 KB, frente a 73 KB para la página de una ficha en la primera visita.
- **Consecuencias indirectas**
  - (+) Un agente de IA que parte del índice lee solo las fichas útiles, y se apoya en un texto fechado cuyas fuentes están citadas.
  - (−) Posible efecto rebote: preguntar a una IA puede sustituir la lectura de una ficha, con cálculos adicionales. Este efecto no se mide.
  - (−) Una IA puede deformar una ficha. La página [Contribuir](../contribuer/#agents-ia) pide conservar la dirección de la ficha en sus respuestas.
- **Decisión**: añadir el 31 de diciembre de 2026, en forma de archivos estáticos.
  - Un servidor MCP, que conecta un agente de IA con datos, o una búsqueda alojada mantendría un servidor en marcha de forma permanente. Las empresas pueden conectar estos archivos a sus propias herramientas.
  - En la próxima revisión, la exportación se retirará si nadie indica que la utiliza.

---

## Comparación de la arquitectura {id="comparaison-darchitecture"}

Escrita el 1 de noviembre de 2026, después de la puesta en línea del sitio en julio de 2026: confronta las decisiones ya tomadas con las demás opciones posibles. Cada opción se juzga por lo que se ejecuta en cada consulta, en el servidor y en el navegador, y después por lo que exigen la publicación y el mantenimiento.

### Tipo de sitio {id="type-de-site"}

| Opción | En cada consulta | Publicación y mantenimiento | Decisión |
|---|---|---|---|
| **Sitio estático generado con Hugo** | El servidor devuelve archivos ya compilados, sin cálculo. El navegador solo ejecuta 24 KB de JavaScript: pestañas, menú y modo oscuro. | Una compilación por publicación: 0,8 s para Hugo en el equipo de la persona que mantiene el sitio. Hugo es un único ejecutable; Go sirve para obtener el tema. | Elegida. |
| Otro generador estático sin framework en el cliente: Jekyll, Eleventy, MkDocs | Idéntico. | Solo cambia la compilación, que con Hugo ya tarda menos de un segundo. | Equivalente: ninguna ganancia al cambiar. |
| Generador estático que hidrata un framework JavaScript: Docusaurus (React), VitePress (Vue) | Las páginas se compilan de antemano, pero el navegador descarga y ejecuta el framework para hacerlas interactivas. | Node.js y paquetes npm que hay que instalar en cada compilación. | Descartada: el framework haría más pesada cada página, sin aportar nada a una documentación. |
| CMS dinámico: WordPress, Drupal | El servidor ejecuta PHP y consulta la base de datos para cada página ausente de la caché. | Un servidor de aplicaciones y una base de datos funcionan de forma permanente; actualizaciones de seguridad del CMS y de sus extensiones. | Descartada. |
| Plataforma alojada: GitBook, Notion, wiki | Una aplicación JavaScript del editor, cuyo peso y cuyos scripts de terceros no se pueden ajustar (criterios 1.6, 2.10 y 6.1). | Ninguna compilación, pero el contenido y su presentación dependen del editor. | Descartada. |

### Componentes {id="composants"}

| Componente | Opciones comparadas | Elección y motivo |
|---|---|---|
| Tema Lotus Docs 0.3.0, con Bootstrap 5.3: maquetación, menú, pestañas | Tema escrito a medida; otro tema de documentación para Hugo | Se mantiene, aligerado en la compilación (criterio [2.9](../../rgesn/specifications/2-9_composants-interface/)): CSS reducido a las reglas utilizadas, 15 KB comprimidos en una ficha; 19 KB de JavaScript de Bootstrap para cinco componentes. Un tema a medida sería más ligero, pero la persona que mantiene el sitio tendría que ocuparse de él en solitario. Su última versión es de abril de 2026: véase [Mantenimiento y fin de vida](../declaration-ecoconception/#maintenance-et-fin-de-vie). |
| Búsqueda FlexSearch, incluida en el tema | Servicio de terceros, como Algolia DocSearch; [Pagefind](https://pagefind.app/); sin búsqueda | Se mantiene, cargada al empezar a escribir: 425 KB con el índice. Un servicio de terceros recibiría cada consulta (criterio 1.6). Pagefind divide su índice y solo descarga los fragmentos útiles para la consulta; su sitio anuncia unos 100 KB para la mayoría de los sitios. Podría, por tanto, reducir este peso: se medirá en la próxima revisión. |
| Fuente de iconos Material Symbols | Iconos SVG integrados en cada página | Se mantiene, reducida a los iconos utilizados: 12,7 KB, guardados en caché por el navegador. Unos SVG integrados añadirían elementos al DOM de cada página, el punto del sitio más cercano a su presupuesto. |
| Fuentes del texto | Fuente web | Fuentes del sistema: no se descarga ninguna fuente de texto. |
| Alojamiento mutualizado de OVHcloud; compilación en GitHub Actions | GitHub Pages, con la CDN Fastly, utilizado hasta el 1 de enero de 2027; servidor alojado por la persona que mantiene el sitio | Se elige OVHcloud por sus indicadores publicados por centro de datos y por su duración de caché ajustable. La elección de los proveedores queda por justificar (criterios [2.8](../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) y [2.10](../../rgesn/specifications/2-10_services-tiers/) no validados, acción 4 del [plan de avance](../declaration-ecoconception/#plan-davancement)). |
| Controles en la compilación: Dart Sass, scripts Python, Chromium para comprobar el presupuesto de cada página | No comprobar el presupuesto | Se mantienen. La comprobación del presupuesto es la etapa más larga de la publicación, 143 s de 193 de media: reducirla es el objetivo fijado por publicación en la página [Huella ambiental](../empreinte-environnementale/#objectifs). Desde el 26 de diciembre de 2026, varios Chrome se reparten las páginas, y cada página se mide ya con un solo tamaño de pantalla. |

El sitio no se basa en ningún componente especialmente voraz en energía: ni aprendizaje automático, ni cadena de bloques, ni realidad virtual o aumentada.

**Límite.** Solo se ha medido el propio sitio. Las demás opciones se comparan según su funcionamiento: no se han construido para medirlas.

---

## Pruebas con usuarios {id="tests-utilisateurs"}

Las [estadísticas de visitas](../declaration-ecoconception/#statistiques-de-visite) muestran las páginas vistas, no los recorridos. Estos se prueban, por tanto, con participantes en las formaciones que imparte la persona que mantiene el sitio, que forman parte del público objetivo: estas pruebas proporcionan las estadísticas de uso. Los indicadores técnicos de los recorridos son los del [presupuesto por página](../empreinte-environnementale/#budget-par-page), comprobado en cada publicación.

### Protocolo {id="protocole"}

- **Cuándo**: durante una formación, en unos 15 minutos. Una campaña reúne al menos a cinco participantes, a ser posible de perfiles diferentes. Se realiza al menos una vez al año, antes de la revisión de octubre.
- **Condiciones**: en el equipo del participante, partiendo de la página de inicio, sin ayuda. El participante dice en voz alta lo que busca.
- **Registro**, para cada tarea: resultado (sin ayuda, con ayuda o fracaso), tiempo, camino seguido (menú, búsqueda, enlace) y punto de bloqueo. Solo se anota el perfil profesional del participante, no su nombre.
- **Umbral de acción**: si al menos dos de cada cinco participantes fracasan en una tarea o necesitan ayuda para completarla, se corrige antes de la campaña siguiente, que comprueba la corrección.

| Tarea | Necesidad probada | Recorrido esperado |
|---|---|---|
| 1. «Es desarrollador frontend y empieza en el ecodiseño: ¿por dónde empezar?» | Saber por dónde empezar | [Primeros pasos](../../getting-started/), por perfil |
| 2. «Encuentre cómo activar HTTP/2 en un servidor Nginx.» | Saber cómo ponerlo en práctica | Ficha [3.3](../../rgesn/architecture/3-3_evolution-protocoles/), pestaña «Activar HTTP/2 y HTTP/3», mediante la búsqueda o el menú |
| 3. «Encuentre cómo bloquear, en la integración continua, una versión cuyas páginas superan un peso determinado.» | Automatizar la medición | Ficha [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/#complement-mise-en-oeuvre) o [1.4](../../rgesn/strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre), pestaña «Puesta en práctica» |
| 4. «Para evaluar la utilidad de un servicio, encuentre qué añade el GR491 al RGESN.» | Visión de conjunto de los marcos | Ficha [1.1](../../rgesn/strategie/1-1_evaluation-utilite/), pestaña «INR - GR491» |

**Evaluación al final de la formación.** La evaluación que se realiza para la certificación Qualiopi plantea dos preguntas sobre el sitio: «¿Ha encontrado lo que buscaba en sudo-less? (sí, en parte, no)» y «¿Qué ha echado en falta?». Cuando la formación prevé una evaluación posterior, también pregunta: «¿Ha utilizado sudo-less en un proyecto desde la formación? ¿Qué ficha?».

### Resultados {id="résultats"}

La primera campaña tendrá lugar en la próxima formación. Sus resultados y las correcciones decididas se publicarán aquí.
