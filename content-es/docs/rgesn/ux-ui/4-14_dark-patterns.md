---
weight: 1400
title: "4.14 - Ausencia de procedimientos manipuladores (dark patterns)"
description: "Criterio 4.14 del RGESN: por qué los dark patterns tienen un coste ambiental, cómo detectarlos (recorridos laberínticos, casillas premarcadas, falsa urgencia) y corregirlos, en relación con el artículo 25 del DSA."
icon: "psychology_alt"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Evita el servicio digital recurrir a procedimientos manipuladores en su interfaz de usuario?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.14/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.14 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no incluye una IHM |
| **Perfiles implicados** | Diseñador UX/UI, Desarrollador, Responsable de marketing |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.14/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Prevenir el uso de dark patterns o procedimientos manipuladores en la interfaz de usuario para garantizar que los usuarios controlan sus usos digitales. Los dark patterns son elementos de diseño implantados deliberadamente para engañar o manipular a los usuarios y para influir en su comportamiento. Desde la entrada en vigor del paquete legislativo sobre los servicios digitales (el DSA o «{{< lang en >}}Digital Services Act{{< /lang >}}», [Reglamento 2022/2065](https://eur-lex.europa.eu/legal-content/ES/TXT/HTML/?uri=CELEX:32022R2065)) en 2022, está prohibido que los prestadores de plataformas en línea diseñen o exploten interfaces en línea engañosas o destinadas a manipular al destinatario del servicio. En la línea de estas obligaciones legales, el objetivo de este criterio es evitar que se recurra en la interfaz de usuario a elementos manipuladores que puedan generar un exceso de usos en línea, responsables de costes ambientales adicionales.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Se trata de prevenir la implantación de dark patterns en el diseño de la interfaz de usuario. Si el servicio está en fase de uso, examinar su interfaz de usuario para identificar y eliminar el uso de dark patterns. Algunos ejemplos de prácticas de dark patterns que hay que evitar:

- Implantación de recorridos de navegación «laberínticos» que complican a los usuarios la realización de determinadas acciones (cancelar una suscripción, darse de baja) o dificultan el acceso a informaciones sobre el aviso legal o la huella ambiental del servicio, por ejemplo;
- Presentación de publicidad encubierta o de ventanas emergentes publicitarias al salir (exit pop-up) sin selección o elección del usuario;
- Definición de una opción preseleccionada para el usuario, a menudo en forma de casilla premarcada, con el fin de incitarlo a aceptar algo que quizá no habría elegido deliberadamente;
- Presentación de una cuenta atrás para una oferta especial que, cada vez que llega a cero, vuelve a empezar, creando una falsa urgencia.

La guía de la asociación [Designers Éthiques](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/1-introduction) también puede ayudar a detectar y corregir los posibles elementos engañosos de la interfaz de usuario.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

No incluir dark patterns en el diseño del servicio y realizar una evaluación periódica de la interfaz de usuario para detectar y prevenir su presencia. Esta evaluación debe tener en cuenta los trabajos de la Comisión Europea (incluidas las directrices publicadas en aplicación del artículo 25 del Reglamento 2022/2065).

El criterio se valida si la interfaz de usuario no contiene dark patterns.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Una tabla de auditoría** para la «evaluación periódica» que piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle), a partir de los cuatro ejemplos del RGESN:

| Práctica citada por el RGESN | Cómo detectarla | Corrección |
|---|---|---|
| Recorrido «laberíntico» (cancelación de la suscripción, aviso legal, huella ambiental) | Contar las pantallas y los clics necesarios para darse de baja, y compararlos con los del registro | Un enlace directo en el área personal y en cada correo electrónico; no más etapas que en el registro |
| Publicidad encubierta, exit pop-up | Recorrer el servicio y hacer ademán de salir de la página; comprobar que se señala cada contenido patrocinado | Suprimir las exit pop-up; etiquetar con claridad la publicidad |
| Casilla premarcada | Buscar las casillas marcadas por defecto en el código de los formularios (véase más abajo) | Nada premarcado para un consentimiento o una opción de pago |
| Falsa urgencia (cuenta atrás que vuelve a empezar) | Recargar la página o abrirla en navegación privada: ¿vuelve a empezar de cero la cuenta atrás? | Un plazo real, calculado en el servidor, o ninguna cuenta atrás |

**2. Detectar las casillas premarcadas en el código**, por ejemplo en las plantillas HTML:

```bash
grep -rn 'type="checkbox"' templates/ | grep 'checked'
```

Hay que examinar cada resultado. Una casilla premarcada que refleja una preferencia ya guardada por el usuario es legítima. Una casilla premarcada para un consentimiento que el usuario nunca ha dado no lo es:

```html
<!-- Evitar: consentimiento preseleccionado -->
<label>
  <input type="checkbox" name="ofertas-socios" checked>
  Recibir las ofertas de nuestros socios
</label>

<!-- Preferir: el propio usuario elige, conociendo la frecuencia -->
<label>
  <input type="checkbox" name="ofertas-socios">
  Recibir las ofertas de nuestros socios (un correo al mes como máximo)
</label>
```

**3. Presentar las opciones en igualdad de condiciones**, para respetar el primer ejemplo del [artículo 25 del DSA](#sources-cadre-reglementaire-dsa) («dar más protagonismo a determinadas opciones»):

```html
<p>¿Desea recibir nuestro boletín mensual?</p>
<button type="button" class="boton-secundario">No, gracias</button>
<button type="button" class="boton-secundario">Sí, suscribirme</button>
```

Los dos botones tienen el mismo estilo y etiquetas neutras. Se evita un botón «Sí» destacado frente a un pequeño enlace gris, y las etiquetas culpabilizadoras del tipo «No, prefiero perderme las gangas».

**4. Documentar en la declaración** la tabla utilizada, la fecha de la evaluación y su frecuencia. Por ejemplo: «Evaluación del 13 de diciembre de 2026 con una tabla de las cuatro prácticas que cita el RGESN y la matriz de captología de Designers Éthiques: ninguna casilla premarcada, baja en 2 clics, igual que el registro. Próxima evaluación en cada rediseño y al menos una vez al año.»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

El criterio 4.14 tiene una correspondencia directa en la [recomendación n.º 10 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=10) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Valor: diseñe un servicio digital ético, en línea con sus valores». Su criterio [«¿Evita el servicio los dark patterns?»](https://gr491.isit-europe.org/en/crit.php?id=10-uxui-some-services-are-designed-to-create-some-3d95d3) está clasificado como **imprescindible**, con prioridad **High**. Sus pruebas nombran prácticas precisas, varias de ellas ausentes de los ejemplos del RGESN:

- «¿Puede prohibirse la "Force Continuity" (perpetuación de la suscripción) en los servicios ofrecidos?»
- «¿Se excluye el principio de "Friend spam"?»
- «¿Está desactivado por defecto el autoplay continuo de los vídeos (Binge watching)?»

Las precisiones del criterio establecen el vínculo con el ecodiseño: «Algunos servicios están pensados para crear una cierta forma de dependencia de ellos. El usuario no debe verse sometido ni expuesto a ciertas mecánicas de sobreconsumo digital.»

En la misma recomendación, el criterio [«¿En qué medida controla el servicio la atención del usuario?»](https://gr491.isit-europe.org/en/crit.php?id=10-uxui-the--users-attention-is-an-asset-08e7f2) propone un método preventivo: «En las sesiones de ideación, ¿se ha contemplado el peor escenario para los usuarios?». Se trata de preguntarse, desde el diseño, cómo podría volverse una funcionalidad en contra del usuario.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Responsable de marketing

El propio RGESN remite a la guía de Designers Éthiques [**«Diseñar sin dark patterns»**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/1-introduction) (en francés), publicada con licencia CC-BY. Define un dark pattern como un «elemento de diseño cuyo objetivo es empujar al usuario a hacer cosas que no habría hecho forzosamente en un principio».

Su introducción dedica una parte al **reto ecológico**: «La reducción del impacto digital pasará inevitablemente por una forma de sobriedad digital. En la que se cuestionarán necesariamente los usos publicitarios y la recogida de datos.» Lo ilustra con un recorrido de reserva de tren limitado a lo esencial, en el que el usuario no ve «ni publicidad de hoteles o coches, ni opciones adicionales de seguros no solicitados».

Varias secciones coinciden directamente con los ejemplos del RGESN:

- [**6.9 Formularios**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/6-concevoir/6-9-formulaires): «Es esencial evitar preseleccionar opciones.» La guía matiza con un caso particular, la declaración de la renta. En ella, las opciones se preseleccionan para «completar las informaciones conocidas de antemano», y el usuario puede modificarlas todas. Rellenar de antemano lo que ya se sabe no es, por tanto, manipulador. Premarcar un consentimiento sí lo es.
- [**6.10 Suscripción**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/6-concevoir/6-10-abonnement): «no empujar a la suscripción; facilitar la salida de la suscripción; avisar en caso de un próximo cobro». Es la respuesta al recorrido «laberíntico» de cancelación que cita el RGESN.

Para la evaluación periódica que pide el medio de prueba, la guía propone, en su parte [**7. Evaluar y mejorar**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/7-evaluer-et-ameliorer), utilizar la [**matriz de captología**](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (en francés) de Designers Éthiques (véase también la página [Herramientas > Diseñador UX](../../../outils/par-metier/ux-designer/)). Esta tabla de preguntas permite obtener «la nota global del servicio y los elementos que hay que mejorar».

{{% /tab %}}

{{% tab tabName="Marco normativo: DSA" id="Cadre réglementaire : DSA" %}}

Perfiles implicados: Responsable de marketing, Diseñador UX/UI

El RGESN se apoya en el [artículo 25 del Digital Services Act](https://eur-lex.europa.eu/legal-content/ES/TXT/HTML/?uri=CELEX:32022R2065) (Reglamento 2022/2065), «Diseño y organización de interfaces en línea», cuyo primer apartado dispone: «Los prestadores de plataformas en línea no diseñarán, organizarán ni gestionarán sus interfaces en línea de manera que engañen o manipulen a los destinatarios del servicio o de manera que distorsionen u obstaculicen sustancialmente de otro modo la capacidad de los destinatarios de su servicio de tomar decisiones libres e informadas.»

Su tercer apartado prevé que la Comisión «podrá publicar directrices» sobre tres prácticas en particular:

- «dar más protagonismo a determinadas opciones al pedir al destinatario del servicio que tome una decisión»;
- «solicitar reiteradamente que el destinatario del servicio elija una opción cuando ya se haya hecho esa elección, especialmente a través de la presentación de ventanas emergentes que interfieran en la experiencia del usuario»;
- «hacer que el procedimiento para poner fin a un servicio sea más difícil que suscribirse a él».

Dos límites del artículo 25 explican el interés del criterio del RGESN:

- **Su ámbito**: solo se refiere a los «prestadores de plataformas en línea». Un sitio institucional, un servicio público en línea o una aplicación profesional no están sujetos a él. El RGESN extiende la misma exigencia a cualquier servicio digital.
- **Sus exclusiones**: su segundo apartado excluye las prácticas ya cubiertas por la Directiva sobre las prácticas comerciales desleales (2005/29/CE) y por el RGPD. Estos textos se siguen aplicando, pero por otra vía.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Diseñador UX/UI, Responsable de marketing

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tienen una ficha dedicada, [**«{{< lang en >}}Avoid being manipulative or deceptive{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-being-manipulative-or-deceptive). Su primer criterio de éxito, «{{< lang en >}}Deceptive design patterns{{< /lang >}}», pide: «{{< lang en >}}Avoid deceptive design patterns that pressure or mislead users. This includes practices such as bait and switch, hidden fees, or fake scarcity.{{< /lang >}}»

La ficha extiende el tema a tres ámbitos que el RGESN no incluye en este criterio:

- **{{< lang en >}}Advertisements{{< /lang >}}**: «{{< lang en >}}Clearly label advertisements and sponsored content. Deliver advertising in a lightweight and minimally disruptive way{{< /lang >}}». Coincide con el ejemplo de la «publicidad encubierta» del RGESN, con una exigencia de ligereza adicional.
- **{{< lang en >}}Analytics and tracking{{< /lang >}}**: «{{< lang en >}}Remove unnecessary analytics and tracking, and respect user consent over tracking analytics.{{< /lang >}}»
- **Search Engine Optimization**: no crear contenido de baja calidad o duplicado «{{< lang en >}}only to influence search rankings{{< /lang >}}».

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«Validado»**: «No se ha detectado ningún procedimiento manipulador de tipo dark pattern.» La justificación da el resultado, pero ni el método ni la tabla utilizados. Sin embargo, el medio de prueba pide una evaluación «periódica» que tenga en cuenta los trabajos de la Comisión Europea. Precisar la tabla de auditoría (la de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre), o la matriz de captología de Designers Éthiques) haría que la evaluación fuera reproducible en la próxima revisión.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-03-06%20-%20D%C3%A9claration%20%C3%A9coconception%20DiaLog%20-%20D%C3%A9tail.pdf) (beta.gouv.fr) también marca este criterio como **«Validado»** en la tabla detallada de su auditoría (evaluación del 17 de febrero de 2025), sin comentarlo en su declaración pública. [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo valida con la misma brevedad que FACE: «No hay procedimientos manipuladores en el sitio.»

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo validan (evaluación del 28 de mayo de 2024), señalando ellos mismos un punto que hay que vigilar: «En ciertos periodos del año, podemos ser más insistentes en la transmisión de informaciones importantes para la asociación, como las campañas de donativos.» Una petición de donativos no es un dark pattern en sí misma. Lo es si vuelve a aparecer después de haberse rechazado, una de las tres prácticas que nombra el [artículo 25 del DSA](#sources-cadre-reglementaire-dsa): «solicitar reiteradamente que el destinatario del servicio elija una opción cuando ya se haya hecho esa elección».

A mayor escala, la Comisión Europea y las autoridades nacionales de protección de los consumidores publicaron el 30 de enero de 2023 los resultados de una [operación de control de 399 tiendas en línea](https://ec.europa.eu/commission/presscorner/detail/es/ip_23_418): **148** contenían al menos un dark pattern. El control se centraba en tres prácticas: **42** sitios utilizaban falsas cuentas atrás, **54** orientaban a los consumidores hacia determinadas opciones mediante la presentación visual o la formulación, y **70** ocultaban informaciones importantes o las hacían menos visibles. Las falsas cuentas atrás son precisamente el cuarto ejemplo del RGESN: la práctica está lo bastante extendida como para justificar un control explícito, incluso en un servicio que no tiene nada de tienda en línea.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

El criterio 4.14 es el más general de los criterios del RGESN sobre la captación de la atención. Varios otros criterios tratan formas particulares de ella:

- el [criterio 4.1](../4-1_lecture-automatique/) (reproducción automática), que el GR491 clasifica explícitamente entre los dark patterns («{{< lang en >}}Binge watching{{< /lang >}}»);
- el [criterio 4.2](../4-2_defilement-infini/) (desplazamiento infinito);
- el [criterio 4.3](../4-3_parcours-navigation/) (recorridos de navegación). El objetivo del 4.3 es un recorrido optimizado; el recorrido «laberíntico» del 4.14 es su desviación deliberada;
- el [criterio 4.4](../4-4_activation-service-tiers/) (activación de los servicios de terceros), cuyo principio de consentimiento previo es justo lo contrario de la casilla premarcada;
- el [criterio 4.13](../4-13_notifications/) (notificaciones): una notificación diseñada para hacer volver al usuario, mediante una falsa urgencia por ejemplo, corresponde a los dos criterios a la vez.

Un servicio conforme con estos criterios particulares puede contener todavía dark patterns, como una casilla premarcada o una falsa cuenta atrás. Es lo que justifica un criterio general.

{{% /tab %}}
{{< /tabs >}}
