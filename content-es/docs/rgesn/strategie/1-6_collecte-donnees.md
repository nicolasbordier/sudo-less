---
weight: 600
title: "1.6 - Recogida de datos"
description: "Criterio 1.6 del RGESN: cómo recopilar, almacenar y conservar los datos de un servicio digital de forma responsable y razonada, más allá de las obligaciones del RGPD."
icon: "database"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Recopila el servicio digital los datos de forma responsable y razonada?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.6 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Data Scientist, Responsable jurídico |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.6/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Esta práctica busca fomentar una recogida de datos responsable y razonada, como complemento de las obligaciones legales de minimización previstas por el Reglamento General de Protección de Datos (RGPD) en lo que respecta a los datos personales.

Como subraya el informe de la CNIL «[{{< lang fr >}}Données, Empreinte et Libertés{{< /lang >}}](https://www.cnil.fr/sites/cnil/files/2023-07/cnil_cahier_ip9_0.pdf)» (2023, en francés), algunos imperativos de respeto de la privacidad y los objetivos de ecodiseño coinciden.

Se tratará, por tanto, de **reducir la cantidad de datos recopilados**, tratados y almacenados por el servicio, incluidos los **datos no personales y los metadatos**, para optimizar el uso de los recursos informáticos. Para limitar la elaboración de perfiles de los usuarios, que consume recursos, el criterio busca también **restringir la recogida y el tratamiento de metadatos con fines de rastreo**.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Definir claramente los **datos necesarios** para el funcionamiento del servicio, en coherencia con el **público objetivo** y sus **expectativas**, tal como se definen en el criterio 1.2 del presente marco. Si un **dato no contribuye** directamente a mejorar la experiencia de usuario o al funcionamiento del servicio, es preferible plantearse **no recopilarlo**. Deberá **evitarse** la **recogida de metadatos** con el fin de elaborar perfiles de los usuarios.

Para cada tipo de dato considerado esencial para el funcionamiento del servicio y las necesidades de los usuarios, **definir las condiciones de recogida**, que deberán respetar expresamente las disposiciones del **RGPD** en lo que respecta a los datos personales. Para los **datos no personales**, también deberá **minimizarse** el **periodo de conservación**, con el fin de evitar su almacenamiento excesivo.

Sistematizar la entrega de una información completa, el derecho de oposición y/o la solicitud de consentimiento explícito del usuario para todos los datos recopilados, incluidos los datos no personales.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar el **tipo** y la **cantidad de datos** recopilados, tratados y almacenados por el servicio.

En lo que respecta a los datos personales, con independencia de las cuestiones de ecodiseño, la minimización de su recogida es un imperativo del RGPD y el responsable del tratamiento debe cumplirla estrictamente.

De forma más amplia, para todos los datos recopilados (incluidos los no personales), **justificar en la declaración de ecodiseño** del servicio la necesidad de esta recogida en relación con el público objetivo del servicio (criterio 1.2), la limitación de su tratamiento y del periodo de conservación, y documentar en su caso las herramientas de obtención del consentimiento. En lo que respecta a los datos personales, se podrá remitir al registro de actividades de tratamiento previsto por el RGPD.

No recopilar metadatos que sirvan para elaborar perfiles del usuario, salvo si esta recogida es esencial para las necesidades y el público objetivo del servicio (criterio 1.2) o para su funcionamiento, y si el usuario ha dado su consentimiento explícito e informado y puede desactivar esta recogida en cualquier momento. En su caso, estos elementos deberán documentarse en la declaración de ecodiseño del servicio digital.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Data Scientist, Responsable jurídico

**1. Mantener el inventario de los datos recopilados**, versionado con el código: una línea por dato, personal o no, incluidos los metadatos.

| Dato | Finalidad | Periodo |
|---|---|---|
| Dirección de correo electrónico | Boletín informativo, con consentimiento | Hasta la baja |
| Registros de acceso (IP, URL, fecha) | Seguridad | De 6 meses a 1 año ([CNIL](https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation)) |
| Analítica web | Estadísticas de visitas | 13 meses para el rastreador, 25 meses como máximo para los datos ([CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience)) |

Un dato sin línea no tiene por qué recopilarse. Los periodos, que son los que recomienda la autoridad francesa de protección de datos, se aplican con los mecanismos del [criterio 7.2](../../backend/7-2_durees-conservation/).

**2. Reducir la granularidad desde el formulario**, como sugiere la CNIL (pestaña [«CNIL»](#sources-cnil)): el año de nacimiento en lugar de la fecha completa.

```html
<label for="anio">Año de nacimiento</label>
<input id="anio" name="anio_naissance" type="number" inputmode="numeric" autocomplete="bday-year">
```

**3. Una sola herramienta de analítica web** (ficha RWEB 0111 de la pestaña [«RWEB (GreenIT)»](#sources-rweb-greenit)), si es posible sin cookies. Con Matomo, una línea colocada antes de `trackPageView` desactiva las cookies ([Matomo](https://matomo.org/faq/general/faq_157/)):

```js
var _paq = window._paq = window._paq || [];
_paq.push(['disableCookies']);
_paq.push(['trackPageView']);
```

Con una cookie, la herramienta puede quedar exenta de consentimiento si respeta las condiciones de la [CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience) (página del 4 de julio de 2025, en francés): finalidad limitada a la medición de audiencia, por cuenta exclusiva del editor, datos estadísticos anónimos, sin seguimiento de un sitio a otro. En los demás países, consultar a la autoridad de protección de datos.

**4. Comprobar lo que el servicio deposita en el dispositivo**, sin aceptar nada en el banner, en una ventana de navegación privada. Tras la carga, pegar en la consola:

```js
({
  cookies: document.cookie ? document.cookie.split('; ').map((c) => c.split('=')[0]) : [],
  localStorage: Object.keys(localStorage),
  sessionStorage: Object.keys(sessionStorage),
  indexedDB: (await indexedDB.databases()).map((b) => b.name),
})
```

Las cookies `HttpOnly` no aparecen: la pestaña **Aplicación** de Chromium o **Almacenamiento** de Firefox las muestra todas. Los dominios de terceros contactados se obtienen con el script del [criterio 6.7](../../frontend/6-7_domaine-unique/).

Probado el 30 de octubre de 2026 en Chromium 155, antes de cualquier elección en los banners:

- **DiaLog** no deposita nada;
- **Les e-novateurs** depositan una cookie de idioma y la de Wysistat, su analítica web;
- **el Museo de Arte de Nantes** deposita, además de la de su banner, tres cookies de Piano Analytics válidas durante 13 meses, entre ellas un identificador de navegador. Una de ellas registra el modo «essential», el que [Piano](https://docs.piano.io/en/compliance/consent-management) prevé para una medición exenta de consentimiento;
- **SPOTE** deposita una cookie `SRV` en su dominio y en `audience-sites.din.developpement-durable.gouv.fr`.

**5. Documentar** en la declaración de ecodiseño: el inventario, o una remisión al registro de actividades de tratamiento para los datos personales, como permite el medio de prueba; la herramienta de analítica web y su configuración; las cookies depositadas sin consentimiento y su justificación.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Data Scientist

Tres fichas del [catálogo RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) dan reglas de validación concretas y cifradas para este criterio:

- [RWEB 0111 — «Limitar las herramientas de análisis y los datos recopilados»](https://rweb.greenit.fr/es/fiches/RWEB_0111-limitar-las-herramientas-de-analisis-y-los-datos-recopilados) *(impacto 4/5, prioridad 4/5)*: no utilizar más de **una sola herramienta de analítica**. La ficha ilustra un antipatrón frecuente: Google Analytics, Matomo y ContentSquare que coexisten en un mismo servicio, para satisfacer «las costumbres de cada miembro del equipo» de marketing, cada una añadiendo peticiones, archivos JavaScript y cookies.
- [RWEB 0023 — «Reducir el volumen de datos almacenados a lo estrictamente necesario»](https://rweb.greenit.fr/es/fiches/RWEB_0023-reducir-el-volumen-de-datos-almacenados-a-lo-estrictamente-necesario) *(impacto 4/5, prioridad 5/5)*: almacenar solo lo indispensable o legalmente exigido, mediante un archivado en frío tras un primer periodo de acceso y después una eliminación al final del plazo de conservación, y una eliminación periódica de los duplicados y registros obsoletos. Su plazo de «18 meses» no tiene valor general: el RGPD no fija ninguna duración, que se deduce de la finalidad del tratamiento (véase el [criterio 5.8](../../contenus/5-8_archivage-suppression/)). Criterio de validación: los datos almacenados sin utilidad para el servicio deben reducirse a cero.
- [RWEB 0062 — «Optimizar el tamaño de las cookies»](https://rweb.greenit.fr/es/fiches/RWEB_0062-optimizar-el-tamano-de-las-cookies): almacenar en las cookies solo los datos estrictamente necesarios para el funcionamiento (un identificador de sesión, por ejemplo), no objetos de negocio completos.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Data Scientist, Responsable jurídico

El criterio 1.6 del RGESN se hace eco de la [recomendación n.º 1 de la familia Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1) del [GR491](https://gr491.isit-europe.org/en/) (INR): «Reducir el impacto de los datos, de su almacenamiento y de su acceso». Lleva las preguntas más allá del volumen almacenado, en particular:

- **Utilidad real**: ¿son realmente necesarios los conjuntos de datos recopilados?
- **Datos sensibles**: ¿son indispensables los datos sensibles recopilados?
- **Ciclo de vida**: ¿tienen los datos una fecha de eliminación prevista? ¿Se eliminan efectivamente los datos obsoletos?
- **Gestión diferenciada**: ¿se gestionan de manera distinta los datos «activos» e «inactivos» (p. ej., caché en memoria de los datos activos, archivado en frío de los inactivos)?
- **Replicación**: ¿se dimensiona la replicación de las bases de datos según la sensibilidad y la necesidad real de disponibilidad, y no por defecto?

{{% /tab %}}

{{% tab tabName="CNIL" %}}

Perfiles implicados: Responsable jurídico

El [Cahier IP n.º 9 «{{< lang fr >}}Données, empreinte et libertés{{< /lang >}}»](https://linc.cnil.fr/cahier-ip9-donnees-empreinte-et-libertes) (LINC - CNIL, 2023, en francés), ya citado en la ficha RGESN de este criterio, documenta en detalle dónde coinciden —y dónde **se oponen**— la protección de datos y la sobriedad digital:

- **Convergencias**: la minimización de los datos, la limitación del periodo de conservación y la limitación de las finalidades (ya impuestas por el RGPD) coinciden directamente con los objetivos de sobriedad digital: es una forma de «higiene digital» común a ambos retos.
- **Tensiones**: por el contrario, algunas obligaciones de protección de datos **aumentan** la huella ambiental de los tratamientos; el recurso a la criptografía para proteger los datos personales es el ejemplo mejor documentado en el cuaderno. La protección de datos y el ecodiseño no siempre van, por tanto, en la misma dirección, y puede ser necesario un arbitraje explícito.

La guía práctica de la CNIL [{{< lang fr >}}Minimiser les données collectées{{< /lang >}}](https://www.cnil.fr/fr/minimiser-les-donnees-collectees) (en francés) completa este marco con preguntas operativas directamente aplicables a este criterio: ¿es necesario este dato para *todas* las categorías de usuarios o solo para algunas? ¿Se puede reducir su granularidad (p. ej., año de nacimiento en lugar de fecha completa) sin perjudicar la funcionalidad? ¿Existe un sistema de eliminación automática al final del periodo de conservación?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable jurídico, Data Scientist

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C tratan este criterio en [**«{{< lang en >}}Promote responsible data practices{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices): recopilar y conservar un dato personal solo para una finalidad definida, y no más tiempo del necesario («{{< lang en >}}for a defined purpose and for no longer than necessary{{< /lang >}}»). La recomendación pide también que la eliminación y la retirada del consentimiento se apliquen en todas partes, incluidas las copias de seguridad y las cachés, y que los contenidos y datos caducados se archiven o se eliminen según un calendario publicado.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

A diferencia de los demás criterios de la familia Estrategia, las declaraciones de ecodiseño consultadas detallan poco su política de recogida. [DiaLog](https://dialog.beta.gouv.fr/ecoconception) y [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) validan el criterio en dos frases: sin «recogida de metadatos con fines publicitarios», y datos personales tratados según el RGPD. Ninguna habla del número de herramientas de medición ni del periodo de conservación de los datos. Este silencio documental es en sí mismo un indicio: en la práctica, la minimización de los datos sigue estando mejor documentada desde el ángulo del RGPD (registro de tratamientos, evaluación de impacto) que desde el del ecodiseño.

La [declaración de ecodiseño del Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, según la v2 del RGESN) es una excepción: criterio marcado como «En curso de validación», con una autocrítica explícita en lugar de una declaración de conformidad total: «La recogida de datos personales se realiza respetando el RGPD. […] La integración de Youtube requiere la recogida de datos adicionales que están sujetos al consentimiento de los usuarios. En esta perspectiva, debería cuestionarse el uso de Youtube.» El servicio identifica, pues, su propio punto débil en lugar de silenciarlo: un ejemplo poco común de transparencia sobre un compromiso no resuelto.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como «Validado» en su declaración actualizada el 21 de septiembre de 2026. Su analítica web utiliza Wysistat, «en las condiciones de exención de consentimiento fijadas por la CNIL»: estadísticas anónimas, sin seguimiento de un sitio a otro. La dirección de correo electrónico solo se recopila con consentimiento, para el boletín, y las cuentas de los lectores se limitan a lo «estrictamente necesario», sin contraseña almacenada gracias a una conexión mediante un enlace de un solo uso.

El antipatrón de la ficha RWEB 0111, descrito en la pestaña [«RWEB (GreenIT)»](#sources-rweb-greenit), justifica por sí solo comprobar este criterio en cualquier revisión de ecodiseño ([criterio 1.4](../1-4_revue-ecoconception/)).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Data Scientist, Responsable jurídico

- el [criterio 7.2](../../backend/7-2_durees-conservation/) (periodos de conservación): un dato recopilado debe tener también una fecha de fin;
- el [criterio 5.8](../../contenus/5-8_archivage-suppression/) (archivo y supresión de los contenidos): la misma lógica para los contenidos publicados;
- el [criterio 1.7](../1-7_niveau-chiffrement/) (nivel de cifrado): menos datos sensibles, menos datos que proteger;
- el [criterio 6.6](../../frontend/6-6_capteurs-terminaux/) (sensores de los dispositivos): un dato de sensor es una recogida como cualquier otra;
- el [criterio 9.4](../../algorithmie/9-4_donnees-apprentissage/) (datos de aprendizaje): la misma minimización para el entrenamiento de los modelos.

{{% /tab %}}
{{< /tabs >}}
