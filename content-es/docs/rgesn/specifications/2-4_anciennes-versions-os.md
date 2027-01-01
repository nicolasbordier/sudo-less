---
weight: 400
title: "2.4 - Versiones antiguas de sistemas operativos y navegadores"
description: "Criterio 2.4 del RGESN: por qué y cómo garantizar que un servicio digital se pueda utilizar en versiones antiguas de sistemas operativos (5 años) y de navegadores web (2 años)."
icon: "update"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Se puede utilizar el servicio digital en versiones antiguas de sistemas operativos y de navegadores web?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.4 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no se basa en un sistema operativo ni en un navegador web |
| **Perfiles implicados** | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El objetivo es permitir que se utilicen **sistemas operativos o navegadores web antiguos**, para prolongar su vida útil. Como los sistemas operativos y los navegadores están a veces vinculados a un dispositivo, esta práctica puede **permitir en parte reducir la contribución del servicio digital a su obsolescencia**.

Este criterio tiene en cuenta las **disposiciones europeas** destinadas a garantizar la disponibilidad de actualizaciones correctivas para los sistemas operativos durante cinco años.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Si el servicio digital es una **aplicación nativa**, debe admitir las últimas versiones de los sistemas operativos con soporte y poder utilizarse en las **versiones antiguas** de estos sistemas operativos (sin contar las actualizaciones correctivas), hasta **cinco años**, teniendo en cuenta la primera fecha de disponibilidad en versión estable.

Si el servicio digital funciona en un **navegador web**, debe admitir las últimas versiones de los navegadores web (sin contar las actualizaciones correctivas) y poder utilizarse en las versiones antiguas de los principales navegadores web, hasta **dos años**, teniendo en cuenta la primera fecha de disponibilidad en versión estable.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Controlar la aplicación según la naturaleza del servicio, comprobando los siguientes puntos:

- Si el servicio digital es una **aplicación nativa**: probar las funcionalidades críticas del servicio digital en los sistemas operativos admitidos de cinco años de antigüedad, teniendo en cuenta la primera fecha de disponibilidad en versión estable.
- Si el servicio digital funciona en un **navegador web**: asegurarse de que las funcionalidades críticas funcionan en los principales navegadores web en una versión de al menos dos años de antigüedad, teniendo en cuenta la primera fecha de disponibilidad en versión estable.

La **declaración de ecodiseño** del servicio digital debería especificar:

- Si el servicio digital es una **aplicación nativa**: las versiones mínimas de los sistemas operativos admitidos.
- Si el servicio digital funciona en un **navegador web**: enumerar los requisitos de software y las versiones mínimas de los navegadores web compatibles y su año de lanzamiento. Es pertinente añadir la causa de la incompatibilidad de la versión anterior, si es posible diagnosticarla.

Si algunas funcionalidades requieren una versión más reciente, indicar las versiones mínimas con y sin compatibilidad con estas funcionalidades.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Responsable de TI

**1. Calcular las versiones mínimas en la fecha de la prueba.** El criterio cuenta desde la primera versión estable: dos años para los navegadores, cinco años para los sistemas de una aplicación nativa. Los datos de compatibilidad de MDN dan las fechas de lanzamiento de los navegadores, en unas decenas de KB por navegador (en macOS, sustituir `date -d '2 years ago'` por `date -v-2y`):

```sh
D=$(date -d '2 years ago' +%F)
for b in chrome edge firefox safari safari_ios chrome_android; do
  curl -s "https://cdn.jsdelivr.net/gh/mdn/browser-compat-data/browsers/$b.json" \
  | jq -r --arg d "$D" '.browsers[] | .name + " " + ([.releases | to_entries[]
      | select(.value.release_date <= $d)] | max_by(.value.release_date)
      | .key + " (" + .value.release_date + ")")'
done
```

El 12 de diciembre de 2026, da Chrome y Edge 131, Firefox 133 y Safari 18.2 (macOS e iOS), lanzados en noviembre y diciembre de 2024. Para una aplicación nativa, la API de endoflife.date, utilizada en el [criterio 3.4](../../architecture/3-4_mises-a-jour-correctives/#complement-mise-en-oeuvre), da los sistemas lanzados hace al menos cinco años: en la misma fecha, Android 12 (octubre de 2021) e iOS 15 (septiembre de 2021).

**2. Inscribir estas versiones en la configuración del proyecto**, para que las apliquen las herramientas de construcción y de verificación (véase [«Herramientas de prueba»](#complement-outils-de-test)):

- **web**: un archivo `.browserslistrc`. La consulta `baseline widely available` de Browserslist selecciona las versiones que gestionan todas las funcionalidades Baseline «{{< lang en >}}Widely available{{< /lang >}}», interoperables desde hace al menos 30 meses en los principales navegadores. Comprobar que las versiones seleccionadas se remontan al menos hasta las de la etapa 1;
- **Android**: `minSdk = 31` (Android 12) en `build.gradle.kts`. Google Play impone cada año un `targetSdk` reciente, pero es `minSdk` el que fija la versión más antigua en la que se puede instalar;
- **iOS**: el objetivo de despliegue, `IPHONEOS_DEPLOYMENT_TARGET = 15.0`.

**3. Probar las funcionalidades críticas en estas versiones.** Chrome for Testing publica las versiones antiguas de Chrome: `npx @puppeteer/browsers install chrome@131` instala una junto al navegador habitual. Mozilla conserva todas las versiones de Firefox en [ftp.mozilla.org](https://ftp.mozilla.org/pub/firefox/releases/). Para Safari, hace falta un aparato de Apple que se haya quedado en la versión adecuada, o un servicio como BrowserStack.

**4. Utilizar las funcionalidades recientes sin excluir las versiones antiguas**, mediante mejora progresiva: `@supports` en CSS, comprobación de la API antes de llamarla en JavaScript (`if ('share' in navigator)`). La funcionalidad reciente es un extra, no una condición de acceso.

**5. Documentar** en la declaración de ecodiseño, como pide el medio de prueba: las versiones mínimas y su año de lanzamiento, y la causa de la incompatibilidad de la versión anterior cuando se conozca. Los mensajes de eslint-plugin-compat y de doiuse nombran la funcionalidad en cuestión. Por ejemplo, para un servicio ficticio: «Funciona con Chrome y Edge 131, Firefox 133 y Safari 18.2 (finales de 2024) y las versiones siguientes. Las transiciones animadas entre pantallas utilizan la API View Transitions, que Firefox admite desde su versión 144 (octubre de 2025); con una versión anterior, la pantalla cambia sin animación.»

{{% /tab %}}

{{% tab tabName="Herramientas de prueba" id="Outils de test" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Para definir y comprobar un rango de compatibilidad de software en lugar de descubrirlo a posteriori:

- [Browserslist](https://browsersl.ist/) (código abierto) declara, en un único archivo compartido por Autoprefixer, Babel, ESLint o PostCSS, el rango de navegadores admitidos, por ejemplo la consulta `baseline widely available` de la etapa 2 de la [«Puesta en práctica»](#complement-mise-en-oeuvre). Las herramientas de construcción aplican entonces los prefijos CSS y los polyfills necesarios para ese rango, y el sitio browsersl.ist muestra las versiones que selecciona una consulta.
- [eslint-plugin-compat](https://github.com/amilajack/eslint-plugin-compat) y [doiuse](https://github.com/anandthakker/doiuse) (plugin de PostCSS), de código abierto, leen esta configuración y hacen fallar el lint en cuanto una API de JavaScript o una propiedad CSS no es compatible con el rango declarado, sin necesidad de un navegador real.
- [BrowserStack](https://www.browserstack.com/) (de pago) da acceso a versiones antiguas reales de navegadores y sistemas, para comprobar a mano las funcionalidades críticas en las versiones límite.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de TI, Desarrollador

El criterio 2.4 coincide con la [recomendación n.º 4 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Reducir los efectos de obsolescencia», que también cita el [criterio 2.2](../2-2_anciens-terminaux/) para el hardware: ¿está definido el rango de retrocompatibilidad previsto? Aplicada aquí a las versiones de software y no al hardware, la pregunta pasa a ser: ¿hasta qué antigüedad de navegador o de sistema operativo se garantiza el funcionamiento del servicio, y está documentado ese límite?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador, Responsable de TI

El capítulo [«Probar, evaluar y mantener»](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) de la guía de Designers Éthiques menciona explícitamente este criterio, como continuación directa del [criterio 2.2](../2-2_anciens-terminaux/): «para el criterio 2.4 convendrá también probar en versiones antiguas de navegadores y sistemas operativos». El mismo esfuerzo de prueba en hardware antiguo (2.2) debe completarse, pues, con una prueba en **versiones de software antiguas**, ya que las dos dimensiones (hardware y software) pueden divergir: un dispositivo antiguo puede ejecutar un navegador actualizado, y viceversa.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) piden, en [**«{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), mantener la compatibilidad «{{< lang en >}}for as long as reasonably possible{{< /lang >}}», mientras los componentes todavía utilizados cumplan las exigencias de seguridad y de explotación. Piden también indicar si una actualización es importante, con riesgo de degradar el rendimiento, o si solo corrige defectos o fallos de seguridad («{{< lang en >}}smaller updates that fix issues or improve security{{< /lang >}}»).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) enumera sus versiones mínimas y su fecha de lanzamiento: «El servicio digital, en forma de aplicación web, se muestra correctamente en los siguientes navegadores: Firefox 109.0 (enero de 2023) o superior, Chrome/Chromium/Edge 110.0 (enero de 2023) o superior (TODO por comprobar), Safari 14.1 (abril de 2021) o superior, es decir, en ordenadores Apple de 2012 o posteriores.» La nota «TODO por comprobar» estaba justificada: según los datos de MDN, Chrome 110 y Edge 110 salieron el 7 y el 9 de febrero de 2023. Como los criterios se evaluaron el 17 de enero de 2025, solo Firefox 109, lanzado el 17 de enero de 2023, tiene exactamente los dos años exigidos; Chrome y Edge 110 tienen algo menos. La mención de Safari vincula la versión del navegador con la edad del dispositivo (unos Mac de 2012), como el [criterio 2.2](../2-2_anciens-terminaux/).

La [declaración de ecodiseño de «Les entreprises s'engagent»](https://lesentreprises-sengagent.gouv.fr/eco-conception) (última actualización el 25 de noviembre de 2022) va más allá del mínimo exigido por este criterio: «El servicio admite todas las versiones de navegadores que tienen menos de **5 años** y que cubren más del 0,2 % de la cuota de mercado en Francia», es decir, dos veces y media la retrocompatibilidad mínima de dos años que pide el RGESN. Esta declaración sigue la versión 1 del marco (2022).

El [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, según la v2 del RGESN) marca este criterio como «Validado» y remite a una lista de navegadores publicada en su aviso legal: Google Chrome 63+, Internet Explorer 9+, Microsoft Edge 16+, Mozilla Firefox 52+, Firefox Quantum ESR 60+, Safari 11+. Estas versiones datan de 2011 a 2018, y Microsoft ya no mantiene Internet Explorer desde junio de 2022: una lista así debe decir cuándo y cómo se ha probado, puesto que el medio de prueba pide comprobar las funcionalidades críticas.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (sitio de la ADEME, auditoría de Conserto) formula su política como una regla y no como una lista fija, «compatibilidad con los navegadores de los años N a N-3», validada con [BrowserStack](https://www.browserstack.com/) en configuraciones reales, hasta un caso extremo: **Windows XP con Chrome 49 u Opera 36**, considerado compatible con ordenadores de 15 años o más. No obstante, la auditoría señala un límite: la calculadora de huella de carbono integrada muestra una debilidad de rendimiento con una CPU limitada, lo que ilustra que una amplia compatibilidad con los navegadores no garantiza por sí sola un buen rendimiento de todos los componentes de la página.

El [análisis del ciclo de vida de la mensajería Treebal](https://gauthierroussilhe.com/book/treebal/CONCLUSION.html) (Eric Fourboul y Gauthier Roussilhe para Treebal, 2021-2022) describe una causa de incompatibilidad menos visible. Un sistema que ya no recibe actualizaciones conserva la misma lista de certificados raíz. Cuando uno de ellos caduca, las conexiones HTTPS fallan, aunque la propia aplicación todavía funcionaría. Por eso, Treebal incorpora en su aplicación móvil los certificados raíz que necesita. El estudio recomienda mantener este tipo de prácticas, junto con la retrocompatibilidad y las soluciones alternativas. El [criterio 2.2](../2-2_anciens-terminaux/) da la ganancia que cuantifica para la vida útil de los smartphones.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de TI, Desarrollador

- el [criterio 2.2](../2-2_anciens-terminaux/) (dispositivos antiguos): los dos criterios se prueban juntos;
- el [criterio 1.9](../../strategie/1-9_technologies-standard/) (tecnologías estándar): las versiones antiguas siguen admitiendo los estándares;
- el [criterio 5.1](../../contenus/5-1_format-images/) (formato de las imágenes): un formato reciente requiere una solución alternativa;
- el [criterio 3.4](../../architecture/3-4_mises-a-jour-correctives/) (actualizaciones correctivas de los equipos): el periodo durante el cual un sistema sigue recibiendo parches.

{{% /tab %}}
{{< /tabs >}}
