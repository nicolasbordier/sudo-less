---
weight: 1300
title: "4.13 - Limitación de las notificaciones"
description: "Criterio 4.13 del RGESN: por qué y cómo limitar las notificaciones (push, correo electrónico, SMS, ventanas emergentes), evitar que se multipliquen en varios canales y permitir que el usuario las desactive fácilmente."
icon: "notifications_off"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## ¿Limita el servicio digital el uso de notificaciones y deja al usuario la posibilidad de desactivarlas?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.13/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.13 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no incluye una IHM |
| **Perfiles implicados** | Diseñador UX/UI, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.13/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Muchas aplicaciones están configuradas por defecto para enviar notificaciones al usuario en su dispositivo. Se trata de incitaciones al uso del servicio y del dispositivo asociado (en su caso). El objetivo es, por tanto, reducir el uso de recursos informáticos evitando atraer innecesariamente la atención del usuario o consumir innecesariamente recursos informáticos.

Conviene, por tanto, minimizar el número de notificaciones, reflexionar sobre su inclusión por defecto en el diseño del servicio digital y dar al usuario la posibilidad de desactivarlas.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Las notificaciones previstas por el servicio digital responden al interés del usuario en cuanto a sus necesidades. Las notificaciones evitan también multiplicarse en distintos canales redundantes (SMS, correo electrónico, notificación de aplicación, notificación de interfaz, ventana emergente integrada, etc.).

Se trata, por tanto, de ofrecer una configuración por defecto que limite las notificaciones.

El usuario puede desactivar las notificaciones o elegir la frecuencia con la que las recibe.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Seguir la frecuencia y la cantidad de las notificaciones, fijándose objetivos cuantificados al respecto.

Documentar en la declaración de ecodiseño las decisiones tomadas para reducir las notificaciones al mínimo estricto.

El criterio se valida si el servicio digital:

- No ofrece notificaciones u ofrece por defecto un número limitado de notificaciones (debería aspirarse a un umbral inferior a cinco al día);
- Da al usuario la posibilidad de desactivar y reducir, a través de su interfaz, las notificaciones que ofrece el servicio de forma sencilla y rápida (por ejemplo, un botón directamente visible en la interfaz de usuario). Las posibilidades de supresión o reducción de las notificaciones deben destacarse en el servicio digital.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Una página de preferencias por tipo de notificación**, con un solo canal activado por defecto para lo que es útil, y todo lo opcional desactivado:

```html
<form id="preferencias-notificaciones">
  <fieldset>
    <legend>Respuesta a una de sus solicitudes</legend>
    <label><input type="checkbox" name="solicitud-correo" checked> Por correo electrónico</label>
    <label><input type="checkbox" name="solicitud-navegador"> En el navegador</label>
  </fieldset>

  <fieldset>
    <legend>Novedades del servicio</legend>
    <label><input type="radio" name="novedades" value="nunca" checked> Nunca</label>
    <label><input type="radio" name="novedades" value="mensual"> Un resumen al mes</label>
  </fieldset>

  <button type="submit">Guardar mis preferencias</button>
</form>
```

- **Un solo canal por defecto** para cada tipo: el correo electrónico para la respuesta a una solicitud, no el correo electrónico **y** el navegador. Es la multiplicación «en distintos canales redundantes» que el RGESN pide evitar.
- **Opcional = desactivado**: las novedades del servicio están en «Nunca» por defecto, conforme a la regla de opt-in del [W3C](#sources-w3c-web-sustainability-guidelines).
- **Un resumen en lugar de un goteo**: ofrecer una frecuencia (inmediata, diaria, mensual) responde al «elegir la frecuencia con la que las recibe» del RGESN, y agrupa varias notificaciones en un solo envío.

**2. Pedir la autorización del navegador solo en el momento en que el usuario la elige**:

```js
const casillaNavegador = document.querySelector('[name="solicitud-navegador"]');

casillaNavegador.addEventListener('change', async () => {
  if (!casillaNavegador.checked) return;
  const permiso = await Notification.requestPermission();
  if (permiso !== 'granted') casillaNavegador.checked = false;
});
```

La solicitud solo aparece si el propio usuario marca la casilla, nunca al cargar la página. Si el usuario deniega la autorización, la casilla se desmarca: la interfaz sigue siendo coherente con lo que el navegador autoriza realmente.

**3. Hacer visible la desactivación**, como piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) («un botón directamente visible en la interfaz de usuario»): un enlace «Gestionar mis notificaciones» en el encabezado de la cuenta, y **en cada correo electrónico enviado**, que lleve directamente a esta página.

**4. Medir**, para seguir el objetivo cuantificado que pide el medio de prueba. Si se registra cada envío, basta una consulta para detectar los usuarios que superan el umbral:

```sql
SELECT usuario_id, DATE(enviada_el) AS dia, COUNT(*) AS num_notificaciones
FROM notificaciones_enviadas
GROUP BY usuario_id, DATE(enviada_el)
HAVING COUNT(*) >= 5;
```

**5. Documentar en la declaración** los tipos de notificación, sus canales y su ajuste por defecto, con el resultado de la medición. Por ejemplo: «Dos tipos de notificación: respuesta a una solicitud (correo electrónico, activada por defecto) y novedades (desactivadas por defecto). Página "Gestionar mis notificaciones" accesible desde el encabezado y cada correo electrónico. Ningún usuario recibió 5 notificaciones o más en un mismo día en noviembre de 2026.»

{{% /tab %}}

{{% tab tabName="Permisos de las plataformas" id="Permissions des plateformes" %}}

Perfiles implicados: Desarrollador

Los propios sistemas operativos y navegadores han endurecido el acceso a las notificaciones. Aplican ahora por defecto una parte de lo que pide el criterio:

- **Android**: desde Android 13 (API 33), las notificaciones de una aplicación recién instalada están **desactivadas por defecto**; la aplicación debe solicitar el permiso `POST_NOTIFICATIONS` y esperar el acuerdo del usuario ([documentación de Android](https://developer.android.com/develop/ui/compose/notifications/notification-permission)). Google recomienda activar esta solicitud a partir de una acción del usuario, por ejemplo cuando toca un botón con una campana de alerta, y en el contexto adecuado, para que quede claro de forma explícita para qué sirven las notificaciones.
- **Web**: la [documentación de MDN sobre `Notification.requestPermission()`](https://developer.mozilla.org/es/docs/Web/API/Notification/requestPermission_static) precisa que pedir la autorización en respuesta a un gesto del usuario no es solo una buena práctica: Firefox bloquea las solicitudes no activadas por un gesto del usuario desde su versión 72.

Estas salvaguardas solo cubren una parte del criterio. Regulan la **autorización** inicial, pero no el **número** de notificaciones enviadas una vez concedida la autorización. Y no se aplican ni a los correos electrónicos, ni a los SMS, ni a las notificaciones de interfaz. El umbral «inferior a cinco al día» y la posibilidad de ajustar la frecuencia siguen siendo responsabilidad del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El criterio 4.13 tiene una correspondencia directa en la [recomendación n.º 4 de la familia Contenidos](https://gr491.isit-europe.org/en/?famille=contents&num_reco=4) del [GR491](https://gr491.isit-europe.org/en/) (INR), que también cita el [criterio 4.10](../4-10_format-saisie/), por su [criterio dedicado a las notificaciones](https://gr491.isit-europe.org/en/crit.php?id=4-contents-the-notification-methods-can-use-resource-consuming-technologies-3801a5): «¿Son necesarias las notificaciones a los usuarios y puede desactivarlas el usuario?»

Sus dos pruebas coinciden con el RGESN, y la segunda le añade una vía propia:

- «¿Puede elegir el usuario los mecanismos de notificación y su frecuencia para evitar recibirlo todo por defecto?»
- «¿Se ofrece la suscripción a un canal RSS como alternativa a las notificaciones espontáneas de tipo push?»

El canal RSS invierte la lógica de la notificación. Ya no es el servicio el que reclama la atención del usuario: es el usuario quien va a buscar la información cuando lo decide, con el lector que prefiera. Las precisiones del criterio reúnen los dos retos del RGESN: reducir las notificaciones es útil «para reducir los consumos de energía, así como el desvío de la atención de los usuarios».

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) no tiene una ficha etiquetada «RGESN 4.13», pero dos fichas tratan de los correos electrónicos, uno de los canales que cita el criterio. Ambas están marcadas como «NA» en la correspondencia con el RGESN:

- [**RWEB 0103: «Limitar los correos electrónicos pesados y redundantes»**](https://rweb.greenit.fr/es/fiches/RWEB_0103-limitar-los-correos-electronicos-pesados-y-redundantes) recuerda que los correos electrónicos se almacenan en el proveedor de mensajería, y también en local en las cuentas IMAP y POP3. Recomienda «definir la frecuencia de envío según lo estrictamente necesario o a elección del usuario» y, para la gestión de clientes, «reducir a un solo envío para los pedidos por internet» en lugar de un correo por etapa (pedido, pago, expedición, entrega, factura…). Principio de validación: **ningún** correo electrónico enviado «sin que el usuario tenga un control completo sobre la frecuencia y el contenido».
- [**RWEB 0102: «Limitar el tamaño de los correos electrónicos enviados»**](https://rweb.greenit.fr/es/fiches/RWEB_0102-limitar-el-tamano-de-los-correos-electronicos-enviados) trata del peso de cada notificación enviada por correo electrónico. Según la ficha, un correo de confirmación en HTML pesa de media 26 KB, frente a 4 KB en texto plano.

El principio de validación de la ficha 0103 es más estricto que el RGESN: se aplica a **cada** correo electrónico enviado, mientras que el RGESN se conforma con un número limitado por defecto y una posibilidad de desactivación.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 4.13 en su sección [**7.8 Interacciones**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-8-interactions), bajo el título «Repensar las notificaciones»: «Entre mantener informado y reclamar la atención de forma continua, la frontera puede ser tenue. Una vez más, el ecodiseño y la ética van de la mano.» Propone varias vías:

- «Reflexionar sobre los distintos formatos de las notificaciones según su grado de urgencia.»
- «Permitir personalizar de quién, cuándo y cómo se reciben las notificaciones.»
- «Evitar los correos de confirmación innecesarios (p. ej.: baja de un boletín).»
- «Sustituir un aviso emergente de confirmación por un cambio de estado. Por ejemplo, un aviso que indica que se ha creado correctamente un nuevo elemento puede sustituirse simplemente por un estado de foco en el nuevo elemento.»

La última vía muestra que el criterio no solo se refiere a las notificaciones push o a los correos electrónicos. El RGESN cita también las notificaciones de interfaz y las ventanas emergentes integradas entre los canales que no hay que multiplicar. Un mensaje de confirmación mostrado en la interfaz puede sustituirse a menudo por el estado visible del propio resultado.

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) retoma el umbral numérico del criterio: «Fijarse cantidades y frecuencias máximas de notificaciones (p. ej.: 5 al día como máximo) y seguirlas.»

Su [matriz de captología](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (en francés, documento de trabajo, versión 0.1) dedica una decena de preguntas a las notificaciones: ¿el usuario las ha pedido, aceptado o sufrido?, ¿puede elegir sus categorías?, ¿están formuladas para hacer clic? El total se convierte en una puntuación de A a G, que permite comparar dos versiones de un servicio.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tienen una ficha dedicada, [**«{{< lang en >}}Avoid unwanted notifications{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-unwanted-notifications), con dos criterios de éxito:

- **{{< lang en >}}Need for notification{{< /lang >}}**: «{{< lang en >}}Only send notifications that match user preferences or that the user has explicitly requested. Avoid unnecessary emails, (SMS) messages, and push notifications. Give users clear control over each notification type.{{< /lang >}}»
- **{{< lang en >}}Notification settings{{< /lang >}}**: «{{< lang en >}}Let users manage their notification and messaging settings easily. Make unsubscribe, logout, and account closure options visible and accessible. Turn off optional notifications by default and enable them only after user opt-in.{{< /lang >}}»

La última frase es más precisa que el RGESN. Mientras que el RGESN pide «una configuración por defecto que limite las notificaciones», el W3C fija la regla: toda notificación **opcional** está desactivada por defecto y solo se activa tras un consentimiento explícito del usuario (opt-in). El W3C pide también un control **por tipo de notificación**, no solo un interruptor global.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**. Es el único criterio «Prioritario» no validado de su familia UX/UI. La justificación muestra lo que falta: «Las notificaciones están presentes en la aplicación, de forma no intrusiva (sin notificaciones del navegador), y por correo electrónico. Las notificaciones por correo electrónico no se pueden desactivar.»

Sin embargo, el servicio ya limita sus notificaciones: nada en el navegador, y notificaciones discretas en la aplicación. Lo que falta es la segunda condición del criterio, la posibilidad de desactivar o reducir. Si algunos correos electrónicos son necesarios para la tramitación de una solicitud de subvención, la solución no es forzosamente permitir desactivarlos uno por uno. Ofrecer agruparlos en un resumen diario o semanal también responde al criterio («elegir la frecuencia con la que las recibe»).

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca este criterio como **«Validado»**: «El servicio no utiliza ningún mecanismo de notificación. Simplemente un correo electrónico para la activación de la cuenta.» Un correo de activación es puntual, lo activa el usuario y es necesario para utilizar el servicio: forma parte de las notificaciones que «responden al interés del usuario» y que el criterio admite. [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) también lo valida: «Sin notificaciones.»

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo marcan como **«No aplicable»**: «No tenemos ningún sistema de notificación» (evaluación del 28 de mayo de 2024). Sin embargo, el criterio solo es «N/A» para un servicio sin interfaz: sin notificaciones, está **«Validado»**, como en el caso de DiaLog. Además, el sitio ofrece un boletín por correo electrónico, uno de los canales que cita el RGESN: la declaración podría haber indicado su frecuencia y la forma de darse de baja.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

- el [criterio 4.1](../4-1_lecture-automatique/) (reproducción automática) y el [criterio 4.2](../4-2_defilement-infini/) (desplazamiento infinito): junto con el 4.13, tratan las «estrategias de captación de la atención» a las que se refiere el artículo 25 de la ley francesa de 15 de noviembre de 2021 (ley REEN), que dio origen al RGESN. Los tres mecanismos prolongan o relanzan el uso del servicio sin que el usuario lo haya decidido;
- el [criterio 4.14](../4-14_dark-patterns/) (procedimientos manipuladores): una notificación diseñada para hacer volver al usuario, mediante una falsa urgencia o un contador de mensajes no leídos inflado, corresponde a los dos criterios.

{{% /tab %}}
{{< /tabs >}}
