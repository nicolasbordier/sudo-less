---
weight: 900
title: "4.9 - Limitación de las peticiones al servidor durante la introducción de datos"
description: "Criterio 4.9 del RGESN: por qué y cómo limitar las peticiones enviadas al servidor mientras el usuario escribe, regulando el autocompletado (3 caracteres, 500 ms, activación a elección del usuario)."
icon: "keyboard"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## ¿Limita el servicio digital las peticiones al servidor mientras el usuario introduce datos?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.9/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.9 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no incluye una IHM |
| **Perfiles implicados** | Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.9/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Una parte de la huella energética de los servicios digitales está vinculada al volumen de los datos intercambiados en las redes. El objetivo es, por tanto, reducir el volumen de datos del servicio evitando realizar peticiones cliente/servidor innecesarias (por ejemplo, en un formulario, en una sugerencia de resultados, etc.). En la mayoría de los casos, esta reducción podrá hacerse sin degradar la experiencia de usuario.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Para reducir los intercambios entre servidores y usuarios, es importante que los servicios digitales reduzcan las llamadas a API, scripts, bibliotecas o fuentes tipográficas de terceros.

Se aconseja limitar el autocompletado en línea. Estos mecanismos de autocompletado o de sugerencia, que buscan completar automáticamente o sugerir opciones, necesitan muchas peticiones al servidor. Si se implanta un mecanismo de este tipo porque está justificado desde el punto de vista del usuario, se recomienda esperar, por ejemplo, a tener tres caracteres y 500 ms después de cada pulsación antes de lanzar una petición de red. Como alternativa, es posible dejar que el usuario elija activar el autocompletado si lo desea (opt in) mediante un elemento de configuración.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar el criterio, asegurarse de que el servicio no ofrece autocompletado; en caso contrario, comprobar que el autocompletado está justificado desde el punto de vista del usuario y controlar periódicamente que espera un plazo de al menos 500 ms antes de activarse y al menos 3 caracteres introducidos. La interfaz de usuario permite desactivar el autocompletado.

El número de peticiones HTTP entre cliente y servidor debe controlarse y seguirse a lo largo del tiempo.

Asimismo, examinar periódicamente que no haya peticiones idénticas y redundantes.

Comprobar que las peticiones externas que se realizan al llamar al sitio (vaciando la caché o utilizando una extensión adecuada) son efectivamente las necesarias para la ejecución del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

**1. Decidir, campo por campo, si hacen falta sugerencias.** Por ejemplo, para un servicio ficticio:

| Campo | Valores posibles | Elección |
|---|---|---|
| País | unos 200, estables | `<datalist>` entregada con la página |
| Municipio (Francia) | unos 35 000 | autocompletado del servidor, desactivado por defecto |
| Búsqueda en los artículos | texto libre | ninguna sugerencia, búsqueda al validar |

`<datalist>` no hace ninguna petición mientras se escribe (véase la pestaña [RWEB](#sources-rweb-greenit)). Firefox para Android no muestra sus sugerencias, pero el campo sigue siendo utilizable con texto libre.

**2. Si sigue siendo necesario un autocompletado del servidor, regularlo** como piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle):

```html
<label for="busqueda">Buscar un municipio</label>
<input id="busqueda" type="search">
<label>
  <input id="sugerencias-activas" type="checkbox">
  Mostrar sugerencias mientras se escribe
</label>
```

```js
const MIN_CARACTERES = 3;
const ESPERA_MS = 500;

const campo = document.querySelector('#busqueda');
const optIn = document.querySelector('#sugerencias-activas');
const cache = new Map();
let temporizador;
let controlador;

campo.addEventListener('input', () => {
  clearTimeout(temporizador);
  controlador?.abort(); // una respuesta al texto anterior ya no debe mostrarse
  const texto = campo.value.trim().toLowerCase();
  if (!optIn.checked || texto.length < MIN_CARACTERES) return;

  temporizador = setTimeout(async () => {
    if (cache.has(texto)) return mostrar(cache.get(texto));

    controlador = new AbortController();
    try {
      const respuesta = await fetch(
        `/api/municipios?q=${encodeURIComponent(texto)}&limit=5`,
        { signal: controlador.signal }
      );
      const resultados = await respuesta.json();
      cache.set(texto, resultados);
      mostrar(resultados); // visualización propia de su interfaz
    } catch (error) {
      if (error.name !== 'AbortError') throw error;
    }
  }, ESPERA_MS);
});
```

- **Casilla `#sugerencias-activas`**: el autocompletado está desactivado por defecto y se activa a elección del usuario, el «{{< lang en >}}opt in{{< /lang >}}» de la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN. Responde también al medio de prueba: «La interfaz de usuario permite desactivar el autocompletado.»
- **`MIN_CARACTERES = 3`**: ninguna petición mientras el texto tenga menos de tres caracteres.
- **`clearTimeout` + `setTimeout(…, ESPERA_MS)`**: la técnica llamada *debounce*. Cada pulsación anula el temporizador anterior, de modo que la petición solo sale **500 ms después de la última pulsación**, los «500 ms después de cada pulsación» del RGESN. Un usuario que escribe «montpellier» de una vez solo genera una petición, en lugar de nueve con el único umbral de tres caracteres (una por pulsación a partir de la tercera).
- **`cache`**: un texto ya consultado (por ejemplo, tras borrar un carácter) se sirve desde la memoria, lo que responde al medio de prueba «examinar periódicamente que no haya peticiones idénticas y redundantes».
- **`AbortController`**: con cada pulsación, el navegador abandona la petición que sigue sin respuesta: sus sugerencias, ya obsoletas, no se muestran. El servidor puede haber empezado a procesarla: es el *debounce* el que reduce la carga en el servidor.
- **`limit=5`**: la limitación del número de resultados que recomienda RWEB, y la instrucción del [W3C](#sources-w3c-web-sustainability-guidelines) de transferir solo los datos necesarios.

**3. Controlar con las herramientas de desarrollo**:

- pestaña **Red**, filtro **Fetch/XHR**: escribir una palabra y contar las peticiones. Debe haber una por cada pausa al escribir, y ninguna por debajo de tres caracteres;
- casilla **Inhabilitar caché** marcada y recarga: es el método «vaciando la caché» del RGESN para enumerar las peticiones externas. En Chrome, el filtro `-domain:mi-servicio.example` solo deja ver las peticiones a terceros.

**4. Documentar en la declaración** los campos con sugerencias y sus ajustes. Por ejemplo: «Autocompletado de los municipios desactivado por defecto, a partir de 3 caracteres y 500 ms después de la última pulsación, 5 resultados como máximo. Escribir "montpellier" de una vez genera una petición. Lista de los países en `<datalist>`, sin peticiones.»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador

El criterio 4.9 coincide con la [recomendación n.º 7 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=7) del [GR491](https://gr491.isit-europe.org/en/) (INR), «"{{< lang en >}}Barebone Iteration{{< /lang >}}": iterar la solución hasta el minimalismo "aceptable" para sus usuarios», por su [criterio dedicado a los motores de búsqueda internos](https://gr491.isit-europe.org/en/crit.php?id=7-uxui-internat-search-engines-usage-in-the-service-835c00): «¿Se han estudiado y tratado las búsquedas más frecuentes para que se guarden en caché o se muestren al usuario sin envíos de peticiones ni clics innecesarios?»

El GR491 aborda el tema desde un ángulo complementario al del RGESN: en lugar de regular *el momento* en que sale la petición (umbral de caracteres, plazo), propone **evitar la propia petición** analizando antes las búsquedas más frecuentes, para servirlas desde una caché. Sus pruebas preguntan, en particular, si «¿se elabora una lista de las consultas más formuladas?» y si existen «soluciones que acompañen al usuario a precisar su búsqueda para limitar el número de peticiones enviadas al servidor». Las precisiones del criterio resumen la cuestión: un motor de búsqueda interno es una ventaja en sobriedad (acorta la navegación), siempre que se logre «reducir los intercambios entre su servicio y los servidores remotos para no anular el beneficio obtenido».

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene una correspondencia directa y etiquetada explícitamente «RGESN 4.9»: la ficha [**RWEB 0014: «Preferir la entrada asistida al autocompletado»**](https://rweb.greenit.fr/es/fiches/RWEB_0014-preferir-la-entrada-asistida-al-autocompletado), con una nota de **3/5** en la escala de impacto ambiental. Parte de la misma constatación que el RGESN: «Con cada carácter introducido, se envía una petición al servidor para recuperar los resultados adecuados.» Y propone una alternativa: la **entrada asistida**, «que consiste en guiar al usuario con un conjunto de informaciones e indicios gestionados localmente, lo que reduce los intercambios con el servidor».

Si el autocompletado sigue siendo necesario, la ficha enumera las mismas palancas que el RGESN (plazo de unas décimas de segundo, número mínimo de caracteres), añade una tercera, la **limitación del número de resultados mostrados**, y propone, para las listas pequeñas, suprimir por completo las idas y vueltas con el elemento HTML nativo `<datalist>`:

```html
<label for="ice-cream-choice">Choose a flavor:</label>
<input list="ice-cream-flavors" id="ice-cream-choice" name="ice-cream-choice" />

<datalist id="ice-cream-flavors">
  <option value="Chocolate"></option>
  <option value="Coconut"></option>
  <option value="Mint"></option>
  <option value="Strawberry"></option>
  <option value="Vanilla"></option>
</datalist>
```

Las sugerencias se entregan una sola vez con la página y el propio navegador las filtra después mientras se escribe, sin ninguna petición. Principio de validación que adopta RWEB: el número de campos con autocompletado debe ser inferior o igual al **20 %**.

La ficha [**RWEB 0047: «Limitar el número de solicitudes HTTP»**](https://rweb.greenit.fr/es/fiches/RWEB_0047-limitar-el-numero-de-solicitudes-http), etiquetada «RGESN 6.1 y 4.9», cubre el otro aspecto del medio de prueba (seguir a lo largo del tiempo el número de peticiones HTTP), con un umbral que el RGESN no da: **40 peticiones HTTP como máximo** por página.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador

El recurso de Designers Éthiques [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), que también cita el [criterio 4.7](../4-7_choix-sobre-format/), dedica al criterio 4.9 tres líneas de la sección **Formularios**, en la fase de **prototipado**:

- «Limitar las peticiones al servidor mientras el usuario introduce datos: evitar el autocompletado, los resultados sugeridos…»
- «Si su implantación está justificada, esperar a tener 3 caracteres y 500 ms después de cada pulsación antes de lanzar una petición de red.»
- «Permitir activar y desactivar el autocompletado.»

El RGESN cita como perfiles implicados al desarrollador y al arquitecto de software; Designers Éthiques confía este criterio en primer lugar al **diseñador**, en el momento del prototipo. Es ahí donde se decide si habrá autocompletado y si se activará por defecto o se ofrecerá como opción; el plazo y el umbral son después meros parámetros.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) no mencionan el autocompletado como tal, pero la ficha [**«{{< lang en >}}Use sustainable JavaScript and APIs{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis) plantea su principio general, en su criterio de éxito «{{< lang en >}}API requests{{< /lang >}}»:

- «{{< lang en >}}Only call client-side or server-side APIs when needed.{{< /lang >}}»
- «{{< lang en >}}Ensure only data required for the task is included in requests and responses.{{< /lang >}}»

La primera frase corresponde al núcleo del criterio 4.9 (no consultar al servidor con cada pulsación). La segunda añade una dimensión que el RGESN no detalla: reducir también el **contenido** de cada respuesta; en un autocompletado, devolver solo los pocos campos que se muestran en la lista de sugerencias (una etiqueta, un identificador) en lugar del objeto completo de cada resultado, y solo los primeros resultados.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«Validado»**: «El servicio no ofrece autocompletado.» Es el primer caso de validación que prevé el medio de prueba: sin sugerencias, no hay ni plazo ni umbral que comprobar. [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo valida de la misma forma: «El formulario de búsqueda no integra autocompletado.»

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) ofrece un autocompletado y marca también el criterio como **«Validado»**: «Las peticiones se limitan al introducir datos, en particular iniciando el autocompletado a los 3 caracteres, con una excepción a los 2 caracteres para las carreteras nacionales y departamentales.» Un identificador de carretera como «N7» solo tiene dos caracteres: un umbral de tres impediría encontrarlo. La [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN solo da el umbral de tres como ejemplo, pero el medio de prueba pide «al menos 3 caracteres introducidos»: la excepción debe justificarse, y es lo que hace DiaLog. En cambio, la declaración no dice nada del plazo ni de la desactivación del autocompletado, que también pide el medio de prueba.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como **«No validado»** (evaluación del 28 de mayo de 2024), y prevén «limitar el número de llamadas de la barra de búsqueda esperando a que se introduzcan los 3 primeros caracteres». El umbral por sí solo no basta: sin plazo, cada pulsación siguiente seguiría generando una petición.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

- el [criterio 4.4](../4-4_activation-service-tiers/) (activación de los servicios de terceros): la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del 4.9 pide también reducir las llamadas a scripts de terceros, cuyo momento de carga regula el 4.4;
- el [criterio 4.8](../4-8_polices-caracteres/) (fuentes tipográficas): fija umbrales para las fuentes, una de las llamadas a terceros que cita el 4.9;
- el [criterio 4.10](../4-10_format-saisie/) (formato de entrada esperado): el 4.9 trata las peticiones **mientras** se escribe y el 4.10, las del **envío**;
- el [criterio 4.5](../4-5_composants-natifs/) (componentes nativos): `<datalist>` sustituye a una biblioteca de autocompletado.

{{% /tab %}}
{{< /tabs >}}
