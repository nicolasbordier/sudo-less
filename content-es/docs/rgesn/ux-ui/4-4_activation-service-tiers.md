---
weight: 400
title: "4.4 - Decisión del usuario sobre la activación de un servicio de terceros"
description: "Criterio 4.4 del RGESN: por qué y cómo dejar que el usuario decida si se activa un servicio de terceros, en lugar de cargarlo sistemáticamente por defecto."
icon: "cookie"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Permite el servicio digital que el usuario decida si se activa un servicio de terceros?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.4 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio no se basa en un servicio de terceros |
| **Perfiles implicados** | Desarrollador, Responsable de calidad, Responsable de protección de datos |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Limitar la carga de servicios de terceros no necesarios para el buen funcionamiento del servicio. Por ejemplo, sin activar las cookies, algunos reproductores de vídeo están desactivados y a la espera del consentimiento para ver el vídeo.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Cuando no sean críticos para las funcionalidades esenciales del servicio, cargar únicamente a petición explícita del usuario los servicios de terceros en los que se apoya el servicio digital.

Si el servicio de terceros necesita tratar datos personales, este criterio es la continuación de una de las obligaciones del RGPD sobre la petición de consentimiento antes de un posible tratamiento de datos personales, también en el marco de la prestación de un servicio de terceros.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si la activación de los servicios de terceros integrados en el servicio digital está condicionada al consentimiento claro y explícito del usuario, desde el punto de vista de la protección de datos cuando proceda, junto con una información específica sobre el posible coste ambiental.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Responsable de protección de datos

**1. Inventariar los servicios de terceros** que se cargan al abrir cada modelo de página: en la pestaña **Red** de las herramientas de desarrollo, con la caché desactivada, ordenar por la columna **Dominio** y anotar todo lo que no proceda del propio servicio. Después, calificar cada servicio, por ejemplo para un servicio ficticio:

| Servicio de terceros | Carga | ¿Indispensable? | Datos personales | Decisión |
|---|---|---|---|---|
| Pago en línea | en la etapa de pago | sí | sí | sin cambios |
| Vídeo de YouTube | al abrir la página | no | sí | fachada y consentimiento |
| Mapa interactivo | al abrir la página | no | dirección IP | fachada |
| Analítica web de terceros | al abrir la página | no | sí | consentimiento |

Un servicio indispensable para el funcionamiento puede cargarse sin preguntar: la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN solo se refiere a los servicios no críticos.

**2. Esperar el consentimiento** para los servicios que tratan datos personales. El gestor de consentimiento de código abierto [tarteaucitron.js](https://tarteaucitron.io/en/) bloquea por defecto los servicios de terceros que conoce (YouTube, Google Analytics, Facebook Pixel…) mientras el usuario no los haya aceptado. Los botones «Aceptar todo» y «Rechazar todo» deben tener la misma importancia ([criterio 4.14](../4-14_dark-patterns/)).

**3. Cargar bajo demanda con una fachada** en el caso de los servicios costosos de cargar, como un reproductor de vídeo o un mapa: una imagen en la que se puede hacer clic sustituye al servicio de terceros, que solo se carga con ese clic. Es el ejemplo del [«Objetivo»](#rgesn-objectif) del RGESN y la técnica que presenta el [criterio 2.10](../../specifications/2-10_services-tiers/) con [lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed).

**4. Informar del coste ambiental**, como exigen los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) además del consentimiento. Medir en la pestaña **Red** lo que el servicio de terceros transfiere con el clic, e indicarlo en la fachada:

```html
<lite-youtube videoid="VIDEO_ID" playlabel="Reproducir el vídeo: Visita de la exposición"></lite-youtube>
<p>
  La reproducción carga el reproductor de YouTube desde los servidores de Google:
  unos N MB antes del propio vídeo (dato de la pestaña Red).
</p>
```

Un aviso de consentimiento no cumple esta exigencia: informa sobre los datos personales, no sobre el peso ni sobre los servidores a los que se recurre.

**5. Documentar en la declaración** cada servicio de terceros, su modo de activación y la información mostrada. Por ejemplo: «Los vídeos de YouTube y el mapa solo se cargan al hacer clic, tras una información sobre su peso. El pago, indispensable, se carga en la última etapa del pedido.»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Responsable de protección de datos

El criterio 4.4 coincide con la [recomendación n.º 6 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=6) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Permitir que los usuarios reduzcan sus impactos», por su criterio [«¿Puede el usuario controlar la activación de soluciones de terceros?»](https://gr491.isit-europe.org/en/crit.php?id=6-uxui-third-party-solutions-may-provide-value-to-afc105), con prioridad **High**. Su prueba retoma palabra por palabra la pregunta del RGESN: «¿Permite el servicio digital que el usuario decida si se activa un servicio de terceros?»

Sus precisiones dan una razón que no es ambiental: un servicio de terceros puede «vincular al usuario con prácticas que no comparte». De ahí la regla: «La decisión de utilizar los servicios de terceros debe ser transparente y corresponder al usuario.»

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador, Responsable de protección de datos

El capítulo [«7.5 Plugins y widgets (servicios de terceros)»](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party) de la guía de Designers Éthiques cita **explícitamente el criterio 4.4**: «Dejar que el usuario decida si se activa un servicio de terceros permite validar el criterio 4.4» del RGESN. El capítulo, que también cita el [criterio 2.10](../../specifications/2-10_services-tiers/), plantea dos preguntas seguidas: ¿es necesario el servicio de terceros? Y si lo es, ¿debe cargarse para todos los visitantes o solo para los que lo piden?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Responsable de calidad

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren este criterio en la ficha [**«{{< lang en >}}Address unsustainable practices in your supply chain as if they were your own{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own), que también cita el [criterio 2.10](../../specifications/2-10_services-tiers/). Más allá de la elección del servicio de terceros, recomienda cargar el contenido de terceros **solo en el momento en que el usuario interactúa con él**, y no al cargar la página: es el mecanismo que pide el criterio 4.4.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No aplicable»**: «El servicio de terceros Chorus es necesario para el funcionamiento del producto con fines de comprobaciones reglamentarias.» Este estado no corresponde a la aplicabilidad del criterio, «N/A si el servicio no se basa en un servicio de terceros»: FACE se basa justamente en Chorus. Como Chorus es indispensable, puede cargarse sin preguntar; el criterio podía estar, por tanto, **«Validado»**, siempre que ningún otro servicio de terceros se cargara por defecto.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como **«Validado»** (evaluación del 21 de septiembre de 2026). Sin embargo, su herramienta de analítica, Wysistat, se carga por defecto: según la justificación, el usuario solo puede impedirlo con una «extensión de bloqueo» o un modo de navegación «que rechace los scripts de terceros». El criterio pide lo contrario: una activación «condicionada al consentimiento claro y explícito del usuario». En cambio, la suscripción al boletín solo llama a Mailchimp al enviar el formulario.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) también lo marca como **«Validado»**, con la «posibilidad de desactivar la transferencia de datos mediante Matomo». Una desactivación a posteriori no es una activación decidida por el usuario, y la declaración no menciona ninguna información sobre el coste ambiental.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«En curso de validación»**. Su sitio utiliza tarteaucitron.js, y los servicios de terceros esperan el consentimiento, con una excepción que señala la propia declaración: YouTube, «lo que resulta bastante sorprendente». Hay una segunda: la configuración del sitio carga la herramienta de analítica Piano Analytics antes de cualquier elección del usuario, en un modo restringido llamado «esencial» (observación del 13 de diciembre de 2026). Este modo busca acogerse a la exención de consentimiento de la CNIL, pero el criterio 4.4 pide que el usuario decida si se activa cualquier servicio de terceros no esencial para el funcionamiento.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Responsable de protección de datos

- el [criterio 2.10](../../specifications/2-10_services-tiers/) (impactos ambientales de los servicios de terceros): el 2.10 trata de la **elección** del servicio de terceros y el 4.4, del **momento** de su activación. Un servicio de terceros puede ser el más sobrio de su categoría y, sin embargo, cargarse para todos los visitantes;
- el [criterio 4.1](../4-1_lecture-automatique/) (reproducción automática): un reproductor de vídeo de terceros que se carga al hacer clic no puede empezar solo;
- el [criterio 4.3](../4-3_parcours-navigation/) (recorrido de navegación): la herramienta de analítica que pide debe ser respetuosa con la privacidad;
- el [criterio 4.14](../4-14_dark-patterns/) (procedimientos manipuladores): un aviso de consentimiento que destaca «Aceptar todo» es uno de ellos.

{{% /tab %}}
{{< /tabs >}}
