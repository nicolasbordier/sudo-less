---
weight: 1000
title: "2.10 - Impactos ambientales de los servicios de terceros"
description: "Criterio 2.10 del RGESN: por qué y cómo tener en cuenta los impactos ambientales de los servicios de terceros (analítica, vídeo, redes sociales, captcha…) al seleccionarlos."
icon: "hub"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## ¿Ha tenido en cuenta el servicio digital los impactos ambientales de los servicios de terceros utilizados al seleccionarlos?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.10/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.10 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital no se basa en servicios de terceros |
| **Perfiles implicados** | Responsable de alianzas, Arquitecto de software, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.10/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Los servicios de terceros son servicios ofrecidos por proveedores externos (desarrolladores, organismos o empresas) que aportan funcionalidades listas para usar (por ejemplo, analítica web, reproductor de vídeo, muro de noticias de redes sociales, mecanismo de captcha…) y evitan así tener que desarrollarlas internamente. El objetivo es, por tanto, reducir los impactos ambientales de los servicios de terceros, es decir, los que no proceden de un desarrollo interno.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

En la mayoría de los casos, una medición con herramientas analíticas de pruebas A/B permite conocer los impactos ambientales de un servicio de terceros para ayudar a tomar una decisión sobre el factor ambiental. Las mediciones que aporta el servicio de terceros deben tenerse también en cuenta para realizar evaluaciones o comparativas que validen la elección efectuada.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Controlar la aplicación. Más en concreto, podrá comprobarse si los servicios de terceros en los que se basa el servicio digital validan los siguientes criterios:

- Para todos los servicios de terceros proporcionados, validación de los criterios 1.4 y 1.5;
- De forma complementaria:
  - Si el servicio de terceros analizado es un vídeo, validación de los criterios 4.4, 4.11, 4.12, 4.15, 5.3, 5.4 y 5.5;
  - Si el servicio de terceros analizado es una red social, validación de los criterios 4.1, 4.6, 4.9, 4.12, 4.13 y 4.15;
  - Si el servicio de terceros analizado es un generador de imágenes, validación de los criterios 4.6, 4.11, 4.12, 4.13 y 4.15.

Los servicios de terceros utilizados deben enumerarse en la declaración de ecodiseño, indicando su avance respecto a estos criterios (si son aplicables).

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de software, Responsable de alianzas

**1. Enumerar los servicios de terceros que se cargan realmente.** En la pestaña **Red** de las herramientas de desarrollo de Chrome, el filtro `-domain:example.com -domain:*.example.com` oculta las peticiones del propio sitio: la barra de estado da entonces el número de peticiones y el peso transferido solo de los servicios de terceros. Repetirlo en cada modelo de página, y después tras aceptar las cookies, porque algunos servicios solo se cargan en ese momento. Request Map Generator (pestaña [«Herramientas de medición»](#complement-outils-de-mesure)) muestra además las llamadas en cascada.

**2. Medir cada servicio con y sin él**, la comparación que sugiere la puesta en práctica. En Chrome, el panel **Request conditions** («{{< lang en >}}Network request blocking{{< /lang >}}» antes de Chrome 144) de las herramientas de desarrollo bloquea un dominio sin tocar el código; en una prueba con Playwright, `page.route(/youtube\.com/, route => route.abort())` hace lo mismo. La diferencia de peso, de peticiones y de tiempo de procesador entre las dos mediciones da el coste del servicio.

**3. Comprobar los criterios que enumera el medio de prueba**, según el tipo de servicio, y anotar el estado de cada uno. La mayoría de los proveedores no publican ninguna declaración de ecodiseño: escribirlo tal cual y basar la decisión en el coste medido. Por ejemplo, para un servicio ficticio:

| Servicio de terceros | Función | Coste medido | Criterios exigidos | Decisión |
|---|---|---|---|---|
| Reproductor de vídeo integrado | tutoriales | 1,3 MB antes de cualquier reproducción | 1.4, 1.5, 4.4, 4.11, 4.12, 4.15, 5.3 a 5.5: no publicados | fachada, reproductor cargado al hacer clic |
| Muro de una red social | noticias | 600 KB, 40 peticiones | 1.4, 1.5, 4.1, 4.6, 4.9, 4.12, 4.13, 4.15: no publicados | sustituido por un enlace |

**4. Buscar la alternativa más ligera** antes de comparar dos proveedores: un simple enlace, una fachada que solo cargue el servicio con la interacción ([«Alternativas ligeras»](#complement-alternatives-legeres)), o nada en absoluto.

**5. Documentar** en la declaración de ecodiseño la lista de los servicios de terceros y su avance respecto a los criterios, como pide el medio de prueba, incluso cuando el proveedor no publique nada.

{{% /tab %}}

{{% tab tabName="Alternativas ligeras" id="Alternatives légères" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

Para las familias de servicios de terceros más habituales existen alternativas más sobrias y, a menudo, más respetuosas con la privacidad:

- **Analítica web**: el script de seguimiento de [Matomo](https://matomo.org/) 5 pesa 22 KB transferidos en gzip, frente a los 4 KB del de [Umami](https://umami.is/) y los 1,3 KB del de [Plausible](https://plausible.io/) (mediciones del 12 de diciembre de 2026). Los tres son de código abierto y se pueden alojar en un servidor propio, y pueden funcionar sin aviso de consentimiento según las reglas francesas: Plausible y Umami no instalan cookies, y Matomo puede configurarse sin cookies o según la exención de la CNIL (véase la [«Puesta en práctica»](../../strategie/1-6_collecte-donnees/#complement-mise-en-oeuvre) del criterio 1.6).
- **Vídeo**: [lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed) (Paul Irish) solo muestra una miniatura en la que se puede hacer clic y no carga el reproductor de YouTube hasta ese clic. Su script y su hoja de estilos pesan juntos menos de 6 KB en gzip, más la imagen de la miniatura. El coste del reproductor completo se mide como en la etapa 2 de la [«Puesta en práctica»](#complement-mise-en-oeuvre).
- **Captcha**: lo más ligero es prescindir de él. Un campo trampa («honeypot»), oculto tanto a las personas como a los lectores de pantalla pero que los robots rellenan, no carga nada. Si sigue siendo necesario un captcha, [Cloudflare Turnstile](https://www.cloudflare.com/products/turnstile/) y [hCaptcha](https://www.hcaptcha.com/) no dependen de Google, a diferencia de reCAPTCHA; medir su peso de la misma forma antes de elegir.

{{% /tab %}}

{{% tab tabName="Herramientas de medición" id="Outils de mesure" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

Para objetivar el peso real de los servicios de terceros ya instalados en lugar de descubrirlo a posteriori, [Request Map Generator](https://requestmap.webperf.tools/) (Simon Hearne, basado en la API de WebPageTest) genera un mapa interactivo de todas las peticiones que desencadena una página, distinguiendo los dominios internos de los de terceros y las peticiones que estos últimos desencadenan a su vez en cascada, lo que resulta útil para visualizar de forma concreta la amplitud de los servicios de terceros antes de decidir si se mantienen a la luz de los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle).

En una aplicación Android, los servicios de terceros son bibliotecas incorporadas en la propia aplicación: analítica, publicidad, informes de fallos. La plataforma [εxodus](https://reports.exodus-privacy.eu.org/es/) de la asociación Exodus Privacy enumera los rastreadores y los permisos de las aplicaciones publicadas en Google Play. Su herramienta [exodus-standalone](https://github.com/Exodus-Privacy/exodus-standalone) hace el mismo análisis en un archivo APK, en unos segundos, y se integra en la cadena de entrega: su código de salida es el número de rastreadores detectados, lo que hace fallar la construcción en cuanto aparece un rastreador. La opción `-i` permite ignorar aquellos cuya presencia ha aceptado el equipo. OCTO da un [ejemplo de integración en GitLab](https://blog.octo.com/detectez-les-pisteurs-sur-android-avec-exodus-standalone) (en francés). El análisis es estático: detecta el código de un rastreador, sin saber si se ejecuta. Exodus Privacy no analiza las aplicaciones iOS, protegidas por el cifrado de Apple.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

El criterio 2.10 coincide con uno de los criterios de la [recomendación n.º 5 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=5) del [GR491](https://gr491.isit-europe.org/en/) (INR), «"{{< lang en >}}Less is More{{< /lang >}}": céntrese en las funcionalidades esenciales y simplifique su interfaz»: «¿Se evita utilizar los servicios de terceros (muros de redes sociales, social wall, carruseles, Google Maps, etc.) por comodidad para suplir la falta de recursos de producción de contenidos?»

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene una correspondencia directa con este criterio: la ficha [**RWEB 0059: «Reemplazar los botones oficiales para compartir redes sociales»**](https://rweb.greenit.fr/es/fiches/RWEB_0059-reemplazar-los-botones-oficiales-para-compartir-redes-sociales) constata que los plugins oficiales de Facebook, X o Pinterest son bibliotecas de JavaScript pesadas de descargar y generan numerosas peticiones, y recomienda sustituirlos por un enlace directo a la página para compartir. Lo más sencillo sigue siendo un enlace HTML, sin JavaScript:

```html
<a href="https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fexample.com%2Fpagina">Compartir esta página en Facebook</a>
```

La propia ficha precisa que esta buena práctica «no se limita a las redes sociales»: el mismo principio (enlace directo en lugar de widget incorporado) se aplica a los demás servicios de terceros de la pestaña [«Alternativas ligeras»](#complement-alternatives-legeres).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

El capítulo [«7.5 Plugins y widgets (servicios de terceros)»](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party) de la guía de Designers Éthiques cita explícitamente los criterios **2.10 y 4.4** del RGESN. Recomienda limitar el uso de widgets y plugins (iconos de redes sociales, Google Maps, vídeos incrustados…) y da un ejemplo con cifras muy ilustrativo: el plugin de Google Maps pesa por sí solo alrededor de 1 MB, que hay que comparar con el valor real que aporta al usuario.

La guía plantea tres preguntas, directamente trasladables a una lista de control: ¿Necesitan todos los usuarios este mapa? ¿Justifica su valor añadido su peso? ¿No bastaría un simple enlace para los usuarios realmente interesados? Como alternativa a Google Maps, la guía sugiere un enlace a [OpenStreetMap](https://www.openstreetmap.org/) en lugar de un plugin integrado (cita también Qwant Maps, cerrado en junio de 2024).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tienen una recomendación que coincide con el criterio 2.10 casi punto por punto, [**«{{< lang en >}}Address unsustainable practices in your supply chain as if they were your own{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own): revisar los contenidos y servicios de terceros (plugins, widgets, feeds, mapas, carruseles, scripts de seguimiento) desde el diseño, utilizar los menos posibles dando preferencia a las opciones más ligeras, y exigir a los proveedores externos los mismos estándares de conformidad, seguridad y retención de datos que al código interno.

La recomendación añade dos puntos concretos que coinciden con las demás pestañas de esta ficha: cargar el contenido de terceros solo en el momento en que el usuario interactúa con él (y no al cargar la página), y dar preferencia a alternativas sencillas, como un enlace a un formulario, en lugar de incorporar un widget completo.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No aplicable»**: «El servicio digital se apoya en el servicio de terceros interno Chorus (mediante API), para: procesos por lotes, comprobaciones diversas. A día de hoy no existe ningún estudio de impacto ambiental sobre este servicio de terceros. No obstante, este servicio no es público y proporciona información que solo él posee.»

Sin embargo, el criterio solo es no aplicable si el servicio no se basa en ningún servicio de terceros. Chorus, el sistema de información financiera del Estado francés, es obligatorio y no tiene alternativa, pero sigue siendo un servicio de terceros: el medio de prueba pide enumerarlo con su avance respecto a los criterios 1.4 y 1.5. Un «No validado» que lo explicara habría sido más justo que una no aplicabilidad.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (sitio de la ADEME, auditoría de Conserto) marca este criterio como **«No validado»** y nombra los dos servicios de terceros en cuestión: «Hay que cuestionar la integración de dos servicios de terceros con impacto: Google Tag Manager, Calculadora de impacto impactco2.fr.» La auditoría cuantifica el segundo: la calculadora «no está optimizada (66 peticiones en la carga + 2 MB de datos) y aumenta considerablemente el impacto ambiental de la página», y concluye que «hay que revisar las modalidades de integración de este servicio». Un solo widget mal integrado afecta así a dos criterios, el 2.10 y el [2.9](../2-9_composants-interface/).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como «Validado» en su evaluación del 21 de septiembre de 2026. Enumeran cada servicio de terceros con lo que cuesta al mostrar una página: Ikoula para el alojamiento, Cloudflare para la distribución y Wysistat para la analítica web, «el único script de terceros que se carga en el navegador». Mailchimp, Brevo, Stripe y HelloAsso se llaman desde su servidor, «y, por tanto, no añaden ninguna petición al navegador del lector». El sitio no incorpora «ni plataforma publicitaria, ni botón de red social, ni gestor de etiquetas». En cambio, la declaración no precisa el avance de estos servicios respecto a los criterios 1.4 y 1.5, que pide el medio de prueba.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

- el [criterio 4.4](../../ux-ui/4-4_activation-service-tiers/) (activación de un servicio de terceros): cargar un servicio de terceros solo a petición del usuario;
- el [criterio 2.8](../2-8_fournisseurs-impacts-environnementaux/) (proveedores): la misma exigencia, planteada en los contratos;
- el [criterio 2.9](../2-9_composants-interface/) (componentes de interfaz): la evaluación de los componentes listos para usar;
- el [criterio 1.6](../../strategie/1-6_collecte-donnees/) (recogida de datos): la analítica web, el servicio de terceros más habitual.

{{% /tab %}}
{{< /tabs >}}
