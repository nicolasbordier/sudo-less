---
weight: 300
title: "7.3 - Información sobre un procesamiento en curso"
description: "Criterio 7.3 del RGESN: bloquear el segundo envío de un formulario, mostrar un mensaje de estado accesible, procesar en segundo plano lo que es largo e ignorar los duplicados en el servidor."
icon: "hourglass_top"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## ¿Informa el servicio digital al usuario de un procesamiento en curso en segundo plano?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Backend |
| **Criterio** | 7.3 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no realiza procesamiento en segundo plano |
| **Perfiles implicados** | Desarrollador, Responsable de producto |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Evitar las peticiones simultáneas que provoca el usuario si no sabe que su acción se está teniendo en cuenta.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Hacer que no esté disponible la acción que genera el procesamiento (por ejemplo, un botón de envío de formulario) cuando la inicia el usuario y la petición está en curso de procesamiento. Convendrá también informar al usuario de que el procesamiento está en curso, precisando eventualmente una duración aproximada.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Realizar pruebas funcionales que permitan comprobar que, cuando una acción está en curso de procesamiento, el botón o el elemento que la activa está desactivado y que hay un indicador visual o un mensaje de espera para informar al usuario.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Responsable de producto

**1. Enumerar los procesamientos que llevan tiempo**, como pide el GR491: envío de formulario, exportación, importación, conversión de archivo. El registro de los tiempos de respuesta del [criterio 7.1](../7-1_cache-serveur/) los pone de manifiesto.

**2. Bloquear el formulario y anunciar la espera.** El script probado en la pestaña [«El doble clic»](#complement-le-double-clic):

```html
<form method="post" action="/solicitud" id="solicitud">
  …
  <button name="action" value="enviar">Enviar</button>
</form>
<p id="estado" role="status"></p>
```

```js
const form = document.querySelector('#solicitud');
const boton = form.querySelector('button');
const estado = document.querySelector('#estado');
const etiqueta = boton.textContent;

form.addEventListener('submit', (e) => {
  if (e.defaultPrevented) return; // datos rechazados por la validación: no bloquear
  if (form.dataset.envio) { e.preventDefault(); return; }
  form.dataset.envio = 'si';
  boton.setAttribute('aria-disabled', 'true');
  boton.textContent = 'Envío en curso…';
  estado.textContent = 'Envío en curso, espere, por favor.';
});

// Al volver atrás, la página regresa de la caché del navegador todavía bloqueada.
window.addEventListener('pageshow', (e) => {
  if (!e.persisted) return;
  delete form.dataset.envio;
  boton.removeAttribute('aria-disabled');
  boton.textContent = etiqueta;
  estado.textContent = '';
});
```

La zona `role="status"` existe, vacía, desde la carga de la página: un lector de pantalla anuncia el texto que se añade en ella. Un estilo `button[aria-disabled="true"]` hace visible el estado. Si un script valida los datos (criterio [4.10](../../ux-ui/4-10_format-saisie/#complement-mise-en-oeuvre)), debe colocarse antes de este: así, un envío rechazado no bloquea el formulario.

**3. Procesar en segundo plano lo que es largo.** Para una exportación o una importación de varios segundos, registrar la solicitud y responder de inmediato. El trabajo pasa después a una cola de tareas (Symfony Messenger, Celery, Sidekiq…). La página de espera da una duración aproximada, por ejemplo, «Generación en curso, unos 30 segundos». Para un procesamiento de varios minutos, un correo electrónico avisa al final, como propone RWEB 0007.

**4. Ignorar los duplicados en el servidor**, para los casos en los que no se ejecuta el script. El formulario lleva un token único, generado al mostrarse, en un campo oculto `token_envio`. Una restricción de unicidad impide el segundo registro:

```sql
CREATE UNIQUE INDEX solicitud_token_envio ON solicitud (token_envio);

INSERT INTO solicitud (token_envio, asunto) VALUES ($1, $2)
ON CONFLICT (token_envio) DO NOTHING;
```

Si la solicitud ya existe, el servidor devuelve la misma página de confirmación.

**5. Probar**, como pide el medio de prueba. En la pestaña **Red** de las herramientas de desarrollo, elegir una conexión lenta y hacer clic dos veces en el botón. Comprobar que solo sale una petición, que el botón no está disponible y que se muestra el mensaje. Volver después atrás y comprobar que el formulario se puede utilizar de nuevo.

**6. Documentar** en la declaración de ecodiseño. Por ejemplo: «Formularios bloqueados durante el envío, con un mensaje de estado. Exportaciones procesadas en segundo plano, con una duración estimada en pantalla. Duplicados descartados en el servidor.»

{{% /tab %}}

{{% tab tabName="El doble clic" id="Le double clic" %}}

Perfiles implicados: Desarrollador

Prueba del 30 de octubre de 2026 en Chromium 155, con un servidor local que responde en dos segundos: un doble clic en el botón de envío de un formulario `POST`, con un intervalo de 150 y después de 600 ms.

| Formulario | Peticiones procesadas por el servidor | Valor del botón enviado |
|---|---:|---|
| Sin script | **2** | Sí |
| `disabled` aplicado al botón en el evento `submit` | 1 | **No** |
| Bloqueo en JavaScript y `aria-disabled`, script de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre) | 1 | Sí |
| Envío con Turbo 7.3, que utiliza DiaLog | 1 | Sí |

**Sin script, el servidor procesa dos veces la solicitud.** Con el segundo clic, el navegador abandona la primera petición (`net::ERR_ABORTED`), pero el servidor ya la ha recibido. Crea dos registros o envía dos correos electrónicos.

**`disabled` hace perder el valor del botón.** El navegador construye los datos del formulario después del evento `submit`, y excluye de ellos los campos desactivados ([HTML](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#constructing-the-form-data-set)). El `name` y el `value` del botón desaparecen. Un servidor que los utiliza para distinguir «Guardar» de «Publicar» recibe una petición incompleta.

**La vuelta atrás restaura la página bloqueada.** Después del envío, el botón «Atrás» recupera la página de la caché del navegador con el botón todavía en «Envío en curso…». El script debe restablecerlo en el evento `pageshow`.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Responsable de producto

El criterio 7.3 retoma casi palabra por palabra un consejo de la [recomendación n.º 2 de la familia Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) del [GR491](https://gr491.isit-europe.org/en/) (INR): [«¿Se informa al usuario de un procesamiento en curso en segundo plano?»](https://gr491.isit-europe.org/en/crit.php?id=2-backend-some-processing-is-invisible-from-the-users-df0953). Sus precisiones dan la razón: ciertos procesamientos «pueden producir retrasos de respuesta que no se comprenden e incitar al usuario a repetir sus operaciones». Su prueba: «¿Se ha elaborado la lista de los procesamientos que no necesitan un resultado inmediato?»

El consejo vecino, [«¿Se ha evaluado la integración de un procesamiento asíncrono?»](https://gr491.isit-europe.org/en/crit.php?id=2-backend-deferred-processing-of-operations-allows-the-demands-a0e1c9), añade que un procesamiento diferido permite «diluir en un periodo de tiempo más largo las demandas de carga».

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Responsable de producto

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) no vincula ninguna ficha al 7.3. [**RWEB 0007: «Proponer tratamiento asíncrono cuando sea posible»**](https://rweb.greenit.fr/es/fiches/RWEB_0007-proponer-tratamiento-asincrono-cuando-sea-posible) trata el caso más largo: el usuario lanza el procesamiento y se le avisa al final, «mediante la recepción de un correo electrónico o de una notificación». Su principio de validación: **ningún** procesamiento síncrono de más de un minuto.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador, Responsable de producto

Designers Éthiques, en [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), sitúa el 7.3 entre las interacciones que hay que diseñar. Sin información, el usuario «corre el riesgo de volver a lanzar la acción y generar peticiones superfluas».

{{% /tab %}}

{{% tab tabName="Accesibilidad" id="Accessibilité" %}}

Perfiles implicados: Desarrollador, Responsable de producto

**El mensaje de espera debe anunciarse.** El criterio 7.5 del [RGAA](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/) (norma francesa de accesibilidad), que corresponde al criterio 4.1.3 de las WCAG (nivel AA), trata de los mensajes de estado. Un mensaje de resultado utiliza `role="status"` (prueba 7.5.1). Un mensaje que indica el avance de un proceso utiliza `role="log"`, `role="progressbar"` o `role="status"` (prueba 7.5.3). Sin este rol, un lector de pantalla no anuncia forzosamente el mensaje.

**Un botón desactivado también plantea un problema.** El [GOV.UK Design System](https://design-system.service.gov.uk/components/button/) lo escribe: «{{< lang en >}}Disabled buttons have poor contrast and can confuse some users, so avoid them if possible.{{< /lang >}}» El atributo `disabled` retira además el botón de la navegación con el teclado. Con `aria-disabled="true"`, el botón sigue siendo legible y accesible, pero es el script el que debe ignorar los clics.

GOV.UK propone `data-prevent-double-click="true"`, que ignora un segundo clic. Recuerda que solo funciona con JavaScript: también hay que «{{< lang en >}}think about the issue server-side{{< /lang >}}».

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron y el código fuente de DiaLog se consultó el 30 de octubre de 2026.

| Sitio | Declaración | Justificación |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Validado | «Se informa al usuario de un procesamiento en curso en segundo plano, por ejemplo al generar el documento de Word.» |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | No aplicable | «Sin procesamiento en segundo plano.» |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No aplicable | «el servicio digital no realiza ningún procesamiento en segundo plano activado por el usuario» |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Sin detallar | — |

**DiaLog** cubre el criterio de dos formas, según su [código fuente](https://github.com/MTES-MCT/dialog):

- sus formularios se envían con Turbo 7.3, que ninguna plantilla desactiva con `data-turbo="false"`. Turbo desactiva el botón durante el envío y muestra una barra de progreso al cabo de 500 ms. La prueba de la pestaña [«El doble clic»](#complement-le-double-clic) se hizo con esta versión;
- el enlace de exportación a Word muestra «Generación del documento en curso…» e ignora los clics siguientes hasta el final de la descarga. En caso de fallo, un mensaje lo indica.

El mensaje de la exportación sustituye el texto del enlace, sin una zona `role="status"`, que el criterio 7.5 del RGAA pide para un mensaje de progreso. Un lector de pantalla puede, por tanto, no anunciarlo.

**El Museo y FACE** declaran el criterio no aplicable. Sin embargo, el RGESN cita como ejemplo el botón de envío de un formulario: un servicio que tiene formularios se ve afectado en cuanto su procesamiento lleva tiempo. El Museo tiene al menos un motor de búsqueda. En una búsqueda, una petición duplicada cuesta poco; en un formulario que registra un dato o envía un correo electrónico, crea un duplicado.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Responsable de producto

- el [criterio 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (peticiones durante la introducción de datos): limitar las peticiones antes del envío, como el 7.3 las limita durante él;
- el [criterio 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (funcionalidades de gran impacto): informar antes de lanzar un procesamiento costoso, mientras que el 7.3 informa durante él;
- el [criterio 4.13](../../ux-ui/4-13_notifications/) (notificaciones): el correo electrónico de fin de procesamiento es una de ellas;
- el [criterio 7.1](../7-1_cache-serveur/) (caché de servidor): un resultado ya calculado no necesita página de espera;
- el [criterio 8.10](../../hebergement/8-10_decalage-asynchrone/) (procesamientos diferidos): una tarea en segundo plano puede esperar a la hora en que la electricidad tiene menos emisiones de carbono.

{{% /tab %}}
{{< /tabs >}}
