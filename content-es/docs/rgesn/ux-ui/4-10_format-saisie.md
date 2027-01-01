---
weight: 1000
title: "4.10 - Información sobre el formato de entrada esperado"
description: "Criterio 4.10 del RGESN: por qué y cómo indicar el formato de entrada esperado y validar los formularios en el lado del cliente, para evitar los envíos con errores y las idas y vueltas innecesarias con el servidor."
icon: "fact_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## ¿Informa el servicio digital al usuario del formato de entrada esperado, evitando las peticiones innecesarias al servidor para el envío de un formulario?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.10/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.10 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no se basa en un formulario |
| **Perfiles implicados** | Diseñador UX/UI, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.10/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Limitar los intercambios cliente/servidor comprobando los datos introducidos en el dispositivo del usuario, lo que reduce los errores y los envíos de formularios incorrectos que necesitarían una vuelta al servidor para corregirse.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Los formatos de entrada esperados deberían definirse e indicarse de forma clara y explícita mientras el usuario introduce los datos, antes del envío del formulario (por ejemplo, en forma de textos de ayuda, de ejemplos o de formatos por defecto restringidos). En caso de error, deberían indicarse con precisión el campo afectado y la corrección que hay que hacer.

Conviene validar los datos introducidos y los formatos de datos obligatorios al enviar un formulario sin petición al servidor cuando sea posible. Esto puede hacerse utilizando funcionalidades de validación integradas en los lenguajes de programación web, como JavaScript. Atención: validar previamente los datos en el frontend no exime de la validación en el backend. Sigue siendo necesaria, por tanto, una validación adicional en el servidor para garantizar la integridad de los datos.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

La aplicación debe controlarse probando el recorrido de uso del servicio o realizando en el diseño una revisión de su código fuente, para examinar que las indicaciones del formato esperado se especifican correctamente en el dispositivo del usuario. Probar el servicio rellenando el formulario con datos incorrectos o ausentes y comprobando que se muestran mensajes de error adecuados para indicar los errores.

El criterio se valida si se informa al usuario de los formatos de entrada esperados antes del envío del formulario. Los datos introducidos y los formatos de datos obligatorios del servicio deberán validarse además primero en el lado del cliente antes del envío del formulario.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

**1. Inventariar los campos y su formato.** Para cada formulario, anotar el formato esperado, la forma de restringirlo y el mensaje de error. Por ejemplo, para un servicio ficticio:

| Campo | Formato esperado | Restricción | Mensaje de error |
|---|---|---|---|
| Código postal | 5 cifras | `pattern="[0-9]{5}"`, teclado numérico | «El código postal debe tener 5 cifras, por ejemplo, 28013.» |
| Correo electrónico | nombre@example.com | `type="email"` | «El correo electrónico debe tener el formato nombre@example.com.» |
| Fecha de la cita | día, mes, año | `type="date"` | — (calendario del navegador) |
| Tratamiento | 3 opciones | botones de opción | — (ningún error de formato posible) |

Una lista de opciones o un botón de opción suprime en origen los errores de formato: son los «formatos por defecto restringidos» de la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN.

**2. Anunciar el formato debajo de la etiqueta**, y no en un `placeholder`, que desaparece en cuanto se empieza a escribir (véanse [Designers Éthiques](#sources-designers-ethiques) y la pestaña [«Accesibilidad»](#complement-accessibilite-au-dela-de-lecoconception)). El atributo `aria-describedby` hace que los lectores de pantalla lean la ayuda y el error; `autocomplete` deja que el navegador rellene lo que ya conoce:

```html
<form id="registro" action="/registro" method="post" novalidate>
  <p>Todos los campos son obligatorios.</p>

  <label for="cp">Código postal</label>
  <p id="cp-ayuda">Formato esperado: 5 cifras, por ejemplo, 28013</p>
  <input id="cp" name="cp" type="text" inputmode="numeric"
         autocomplete="postal-code" required pattern="[0-9]{5}"
         aria-describedby="cp-ayuda cp-error"
         data-error="El código postal debe tener 5 cifras, por ejemplo, 28013.">
  <p id="cp-error"></p>

  <label for="correo">Correo electrónico</label>
  <p id="correo-ayuda">Formato esperado: nombre@example.com</p>
  <input id="correo" name="correo" type="email"
         autocomplete="email" required
         aria-describedby="correo-ayuda correo-error"
         data-error="El correo electrónico debe tener el formato nombre@example.com.">
  <p id="correo-error"></p>

  <button type="submit">Enviar</button>
</form>
```

**3. Validar en el navegador, en el momento del envío.** `novalidate` sustituye los globos de error nativos por mensajes persistentes debajo de cada campo, como pide el RGESN («el campo afectado y la corrección que hay que hacer»); `checkValidity()` aplica las reglas declaradas en el HTML, sin biblioteca:

```js
const formulario = document.querySelector('#registro');

formulario.addEventListener('submit', (evento) => {
  let primerCampoInvalido = null;

  for (const campo of formulario.querySelectorAll('input, select, textarea')) {
    const valido = campo.checkValidity();
    campo.setAttribute('aria-invalid', String(!valido));
    const zona = document.getElementById(`${campo.id}-error`);
    // mensaje del campo o, si no hay, el del navegador o el de setCustomValidity()
    const mensaje = valido ? '' : campo.dataset.error ?? campo.validationMessage;
    if (zona) zona.textContent = mensaje;
    if (!valido && !primerCampoInvalido) primerCampoInvalido = campo;
  }

  if (primerCampoInvalido) {
    evento.preventDefault(); // ninguna petición al servidor
    primerCampoInvalido.focus();
  }
});
```

Es `preventDefault()` el que suprime la ida y vuelta al servidor: mientras un campo no sea válido, el formulario no se envía.

**4. Mantener la validación del servidor, con las mismas reglas.** La del cliente se puede eludir, y la del servidor toma el relevo si no se carga el JavaScript. Un `pattern` más permisivo que el control del servidor volvería a crear las idas y vueltas que el criterio busca evitar.

**5. Controlar**, como proponen los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle): con la pestaña **Red** abierta, enviar el formulario con campos vacíos o mal rellenados. No debe aparecer ninguna petición, y cada campo con error debe mostrar su mensaje.

**6. Documentar en la declaración** los formularios comprobados. Por ejemplo: «Los 3 formularios del servicio indican el formato esperado debajo de cada campo y se validan en el navegador antes del envío. Comprobado en la pestaña Red el 13 de diciembre de 2026.»

{{% /tab %}}
{{% tab tabName="Accesibilidad: más allá del ecodiseño" id="Accessibilité : au-delà de l'écoconception" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El primer aspecto del criterio 4.10, informar al usuario del formato esperado, es también una **exigencia de accesibilidad** por derecho propio. El [criterio 11.10 del RGAA](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#11.10) (norma francesa de accesibilidad: «En cada formulario, ¿se utiliza de forma pertinente el control de los datos introducidos?») pide, en particular, en su prueba 11.10.5, que una indicación del tipo de datos o del formato obligatorio sea «visible en la etiqueta o el pasaje de texto asociado al campo antes de la validación del formulario». Se apoya en los criterios WCAG [3.3.1 «Identificación de errores»](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html) y [3.3.2 «Etiquetas o instrucciones»](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html). Un formulario conforme con el RGAA en este punto ya cumple la mitad del criterio del RGESN.

En cambio, el segundo aspecto, validar en el lado del cliente, requiere un matiz. El [GOV.UK Design System](https://design-system.service.gov.uk/patterns/validation/), sistema de diseño de la administración británica, recomienda desactivar la validación HTML5 nativa de los navegadores («{{< lang en >}}To turn off HTML5 validation, add 'novalidate' to your form tags{{< /lang >}}»), porque no se pueden controlar la apariencia ni el contenido de sus globos de error, y añadir una validación en el lado del cliente solo si lo justifica una necesidad del usuario, advirtiendo de que «{{< lang en >}}it's hard to tell the user about errors in a way that works reliably across different browsers and assistive technologies{{< /lang >}}» (es difícil informar al usuario de los errores de una forma que funcione de manera fiable en los distintos navegadores y tecnologías de asistencia). Desaconseja también validar un campo en cuanto el usuario lo abandona, para esperar a que haga clic en «continuar» o «enviar». Para una fecha que el usuario conoce, como su fecha de nacimiento, su [modelo «Fechas»](https://design-system.service.gov.uk/patterns/dates/) pide tres campos (día, mes, año) y reserva el calendario para las fechas próximas, como una cita.

Los dos enfoques no son incompatibles: es posible validar **en el lado del cliente, en el momento del envío**, mostrando mensajes de error propios, persistentes y asociados al campo, lo que evita a la vez la petición al servidor a la que se refiere el RGESN y los límites de los globos nativos que señala GOV.UK. Es el enfoque de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

El criterio 4.10 tiene una correspondencia directa en la [recomendación n.º 4 de la familia Contenidos](https://gr491.isit-europe.org/en/?famille=contents&num_reco=4) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Facilitar la percepción de los contenidos por parte del usuario», por su [criterio dedicado a los formularios](https://gr491.isit-europe.org/en/crit.php?id=4-contents-data-entry-in-forms-is-a-source-38a974): «¿Se controla la validez de los datos antes del envío del formulario?»

Sus dos pruebas coinciden casi exactamente con los dos aspectos del criterio del RGESN, informar y después controlar:

- «¿Tiene cada zona de entrada un rango de valores y un formato asociados?»
- «¿Se expresan con claridad los datos esperados en cada campo y se controlan lo antes posible después de que el usuario los introduzca?»

Las precisiones del criterio resumen su mecanismo ambiental: «Si los datos solo se controlan después del envío del formulario, el número de intercambios aumentará. El control del formato de los datos esperados antes del envío al servidor permite reducir las transferencias de datos y los tratamientos innecesarios.» El GR491 indica, de hecho, como medio de verificación la pestaña **Network** de las herramientas de desarrollo de Chrome, la misma que se utiliza en la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) no tiene una ficha etiquetada «RGESN 4.10». Sin embargo, la ficha [**RWEB 0014: «Preferir la entrada asistida al autocompletado»**](https://rweb.greenit.fr/es/fiches/RWEB_0014-preferir-la-entrada-asistida-al-autocompletado), que cita el [criterio 4.9](../4-9_requetes-saisie-utilisateur/), coincide con su primer aspecto: la «entrada asistida» consiste en «guiar al usuario con un conjunto de informaciones e indicios gestionados localmente, lo que reduce los intercambios con el servidor». Indicar el formato esperado debajo de cada campo es su forma más sencilla.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

La [Guía de ecodiseño de servicios digitales](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) de Designers Éthiques cita **explícitamente** el criterio 4.10 en su sección [**7.7 Formularios**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-7-forms): «Informar al usuario del formato de entrada esperado antes del envío del formulario permite validar el criterio 4.10». Explica su mecanismo desde el punto de vista del usuario: «Si el usuario no conoce de antemano el formato de entrada esperado, corre el riesgo de responder de forma incorrecta y de enviar el formulario varias veces, lo que genera peticiones superfluas.» Y recomienda:

- «indicar con claridad los campos obligatorios (y en la parte superior de la página para los lectores de pantalla)»;
- «dar un ejemplo de entrada en el campo o debajo de él (poner un ejemplo dentro del campo no es accesible porque desaparece al escribir)»;
- «restringir, cuando sea posible y pertinente, el formato de entrada (solo cifras, formato de la fecha, etc.)»;
- «mostrar mensajes de error explícitos en caso de error, y en el lugar del campo afectado»;
- «validar los datos sin petición al servidor en el frontend (requiere la ayuda de desarrolladores)».

La segunda recomendación aporta una precisión que el RGESN no da: el ejemplo de formato no debe colocarse en el atributo `placeholder` del campo, que desaparece en cuanto el usuario empieza a escribir, en el momento preciso en que lo necesita. La misma sección recuerda que, antes de optimizar un formulario, hay que preguntarse si es útil (véanse los [casos prácticos](#plus-loin-retours-dexperience)).

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), que también cita el [criterio 4.9](../4-9_requetes-saisie-utilisateur/), retoma el criterio en su sección **Formularios** de la fase de prototipado: «Informar al usuario del formato de entrada esperado antes de su validación e indicar los errores antes del envío del formulario.»

{{% /tab %}}

{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca este criterio como **«Validado»** y aplica la recomendación de Designers Éthiques: «Los campos van acompañados de una descripción con un ejemplo del formato esperado, debajo de la etiqueta cuando es necesario.» No todos los campos necesitan un texto de ayuda (un nombre, una ciudad); añadirlo en todos sobrecargaría el formulario.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) también lo valida, en los dos aspectos del criterio: «Los formularios se basan en listas de opciones, casillas, fechas y textos libres. Se precisan los formatos de fecha y las longitudes de texto. Se realiza una validación en el lado del cliente antes del envío de la petición.» Cada lista de opciones o casilla sustituye un campo libre y suprime en origen los errores de formato.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo validan para su único formulario, la suscripción al boletín, «cuyo formato se muestra y lo controla el navegador» (evaluación del 28 de mayo de 2024). Para un solo campo, basta la validación nativa del navegador.

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«Validado»**, aunque su justificación describe un caso de no aplicabilidad: «A día de hoy, los formularios solo están integrados en sitios de terceros.» El criterio es «N/A si el servicio digital no se basa en un formulario»; si estos sitios de terceros forman parte del recorrido, como la venta de entradas, hay que evaluar sus formularios.

Por último, la [guía de Designers Éthiques](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-7-forms) relata su propio caso: en su sitio, «el formulario de contacto de WordPress se ha sustituido por una simple dirección de correo electrónico». El número de correos no deseados recibidos «ha pasado de una decena al día a unos pocos por semana». Sin formulario, el criterio pasa a ser no aplicable.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

- el [criterio 4.9](../4-9_requetes-saisie-utilisateur/) (peticiones durante la introducción de datos): el 4.9 trata de las peticiones que se generan **mientras** se escribe y el 4.10, de las del **envío**. Un formulario sin autocompletado, pero validado solo por el servidor, cumple uno y no el otro;
- el [criterio 4.11](../4-11_poids-formats-fichiers/) (pesos y formatos de archivo esperados): la misma lógica para los archivos, en los que un error cuesta la transferencia del archivo entero;
- el [criterio 4.5](../4-5_composants-natifs/) (componentes nativos): la validación nativa del navegador en lugar de una biblioteca.

{{% /tab %}}
{{< /tabs >}}
