---
weight: 500
title: "2.5 - Dispositivos de visualización"
description: "Criterio 2.5 del RGESN: por qué y cómo adaptar un servicio digital a distintos tipos de dispositivos de visualización (responsive design), para limitar la renovación de los equipos."
icon: "responsive_layout"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Se adapta el servicio digital a distintos tipos de dispositivos de visualización?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.5 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no ofrece una interfaz de usuario en pantalla |
| **Perfiles implicados** | Desarrollador, Responsable de TI, Diseñador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.5/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El servicio digital debería contribuir a **limitar la compra de nuevos dispositivos** funcionando en equipos con **dimensiones de pantalla variadas**, incluidas las más pequeñas (smartphones antiguos, por ejemplo). La posibilidad de que un servicio digital se adapte a las pantallas de baja definición puede contribuir a luchar contra la **obsolescencia de los equipos inducida por el software**.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Solo cuando sea aplicable, hacer que la interfaz del servicio digital sea **adaptable al tamaño de la pantalla sin pérdida de usabilidad** («{{< lang en >}}responsive design{{< /lang >}}»).

Con el objetivo de evitar la multiplicación de dispositivos para acceder a distintos servicios, se recomienda que los servicios digitales sean **adaptativos** y capaces de mostrarse perfectamente tanto en la pequeña pantalla de un móvil como en la gran pantalla de un PC. Es mejor evitar **duplicar el servicio digital** con una versión específica para cada dispositivo. También es preferible que los menús se puedan **utilizar tanto en modo táctil como con un teclado**.

Cuando sea pertinente, desarrollar primero el diseño de la versión móvil (**mobile first**) puede permitir la adopción de una interfaz más sobria.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Probar las funcionalidades críticas del servicio digital en distintos tamaños de visualización (ordenador de sobremesa, tableta y móvil):

- El servicio debe adaptar su modo de visualización de forma dinámica según el tamaño de la pantalla («{{< lang en >}}responsive web design{{< /lang >}}»).
- Comprobar que los distintos componentes de tipo menú sean accesibles mediante cualquier tipo de interfaz, táctil o no, con o sin ratón.
- Asegurarse de que el servicio se muestra completo en un área de visualización de **1200 píxeles de ancho** (lo que corresponde a la definición de las pantallas de ordenador estándar de 17 pulgadas en formato 5/4 con 80 píxeles ocupados por una barra de inicio).
- Para las interfaces que no permiten desplazarse de arriba abajo, comprobar que el servicio se muestra completo en un área de visualización de **720 píxeles de alto** (lo que corresponde a la definición de las pantallas de ordenador de 800 píxeles de alto, con 80 píxeles ocupados por una barra de inicio).

El criterio se **valida** si se cumplen las condiciones mencionadas. Las pruebas realizadas deben documentarse en la **declaración de ecodiseño**.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador

**1. Enumerar los tamaños que hay que probar**, según el medio de prueba y los dispositivos del [criterio 2.1](../2-1_profils-materiels/#complement-mise-en-oeuvre):

| Ancho × alto | Qué representa | Qué se comprueba |
|---|---|---|
| 320 × 568 px | smartphone pequeño, anchura del [criterio RGAA 10.11](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.11) (norma francesa de accesibilidad) | sin desplazamiento horizontal, menús utilizables con el dedo |
| 768 × 1024 px | tableta en vertical | diseño intermedio |
| 1200 × 720 px | umbral del medio de prueba (pantalla de 17 pulgadas, descontada la barra de inicio) | visualización completa, sin desplazamiento vertical en una interfaz que no lo prevé |

**2. Automatizar el control del desbordamiento** con Playwright, citado en la pestaña [«Herramientas de prueba»](#complement-outils-de-test). Esta prueba, con `baseURL` definido en la configuración, falla si la página se desplaza horizontalmente en alguno de los tamaños:

```js
// tests/visualizacion.spec.js
const { test, expect } = require('@playwright/test');

for (const [largeur, hauteur] of [[320, 568], [768, 1024], [1200, 720]]) {
  test(`visualización a ${largeur} px`, async ({ page }) => {
    await page.setViewportSize({ width: largeur, height: hauteur });
    await page.goto('/');
    const deborde = await page.evaluate(() =>
      document.documentElement.scrollWidth > document.documentElement.clientWidth);
    expect(deborde).toBe(false);
  });
}
```

La condición se comprobó el 12 de diciembre de 2026 en Chromium 158 en tres páginas públicas (DiaLog, code.gouv.fr y service-public.gouv.fr): ninguna se desborda ni a 320 ni a 1200 px. Un `overflow-x: hidden` aplicado a `body` oculta el desbordamiento sin corregirlo: la prueba se supera aunque haya contenido cortado. Por eso sigue siendo útil una captura de pantalla en cada tamaño.

**3. Comprobar los menús con el teclado y con el dedo**, como pide también el medio de prueba. Con el teclado: llegar a cada entrada con `Tab`, abrir con `Intro`, cerrar con `Esc`. Con el dedo: Playwright simula una pantalla táctil con `test.use({ hasTouch: true })` y `locator.tap()`. Un submenú que solo se abre al pasar el ratón no funciona ni con el dedo ni con el teclado.

**4. Para una interfaz sin desplazamiento** (panel de control, aplicación a pantalla completa), comprobar a 1200 × 720 px que los controles esenciales siguen visibles, por ejemplo con `await expect(page.getByRole('button', { name: 'Validar' })).toBeInViewport()`.

**5. Documentar** en la declaración de ecodiseño los tamaños probados, los navegadores y dispositivos reales utilizados y el resultado de cada prueba, como exige el medio de prueba.

{{% /tab %}}

{{% tab tabName="Patrones UX" id="Patterns UX" %}}

Perfiles implicados: Diseñador, Desarrollador

Algunos patrones de navegación probados permiten diseñar en «{{< lang en >}}mobile first{{< /lang >}}» sin duplicar la interfaz por dispositivo:

- **[Priority+](https://bradfrost.com/blog/post/revisiting-the-priority-pattern/)** (Brad Frost): mostrar solo los enlaces de navegación prioritarios y agrupar el resto tras un botón «Más»; el número de enlaces visibles aumenta automáticamente con el espacio disponible, sin duplicar nunca el menú por tamaño de pantalla. Ejemplo real: la navegación por secciones del sitio de The Guardian.
- **Tab bar / navigation hub** en lugar de **menú hamburguesa** siempre que sea posible: según un [estudio del Nielsen Norman Group](https://www.nngroup.com/articles/hamburger-menus/) (2016), ocultar la navegación tras un icono reduce la facilidad para descubrirla en más de un 20 % respecto a una navegación visible o parcialmente visible, un coste que hay que sopesar frente al espacio ganado en pantalla, en especial en los dispositivos pequeños a los que se refiere este criterio.
- **Zonas táctiles bien dimensionadas**: en la web, al menos 24 × 24 px CSS para cualquier elemento en el que se pueda hacer clic, según el [criterio 2.5.8 de las WCAG 2.2](https://www.w3.org/TR/WCAG22/#target-size-minimum) (nivel AA); en las aplicaciones nativas, 44 × 44 puntos en iOS ([Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines)) y 48 × 48 dp en Android ([recomendaciones de accesibilidad de Android](https://developer.android.com/guide/topics/ui/accessibility/apps#large-controls)). Es un requisito previo directo de la exigencia del criterio de que los menús «se puedan utilizar tanto en modo táctil como con un teclado».

{{% /tab %}}

{{% tab tabName="Técnicas de frontend" id="Techniques Front" %}}

Perfiles implicados: Desarrollador

En la implementación, cuatro técnicas permiten construir un sitio realmente adaptativo en lugar de acumular correcciones por dispositivo:

- **Media queries en mobile first** (`min-width`): escribir primero el CSS básico para la pantalla pequeña y sobrescribirlo después progresivamente para las pantallas más grandes, en lugar de lo contrario (`max-width` partiendo del escritorio). Así, la pantalla pequeña solo aplica las reglas básicas, sin reglas pensadas para el escritorio que haya que anular. En cambio, la hoja de estilos se descarga entera, sea cual sea el tamaño de la pantalla: las media queries no aligeran la transferencia.
- **Unidades relativas y diseños flexibles** (`%`, `rem`, `clamp()`, Flexbox, CSS Grid) en lugar de dimensiones fijas en píxeles: el contenido se reorganiza de forma nativa según el espacio disponible, sin duplicar las reglas en cada nuevo nivel de anchura.
- **[Imágenes responsive](https://developer.mozilla.org/es/docs/Web/HTML/Guides/Responsive_images)** (`srcset`, `sizes`, `<picture>`): servir una imagen dimensionada para la pantalla real del usuario en lugar de una única imagen pesada para todos los dispositivos, un ahorro de ancho de banda que coincide directamente con la sobriedad que persigue el [criterio 2.3](../2-3_connexion-bas-debit/).
- La etiqueta **[`meta viewport`](https://developer.mozilla.org/en-US/docs/Web/HTML/Viewport_meta_tag)** (`<meta name="viewport" content="width=device-width, initial-scale=1">`) sigue siendo un requisito técnico: sin ella, un navegador móvil muestra por defecto una página pensada para escritorio reducida a escala, lo que deja sin efecto las media queries.

Las **[container queries](https://developer.mozilla.org/es/docs/Web/CSS/Guides/Containment/Container_queries)** adaptan un componente al tamaño de su contenedor y no al de la pantalla, lo que sirve para un componente reutilizado en contextos distintos (barra lateral, ancho completo). Todos los navegadores principales las admiten desde febrero de 2023 (Firefox 110), es decir, todas las versiones que exige el [criterio 2.4](../2-4_anciennes-versions-os/).

{{% /tab %}}

{{% tab tabName="Herramientas de prueba" id="Outils de test" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Para comprobar de forma concreta los umbrales del criterio (1200 px de ancho, 720 px de alto):

- El **modo responsive de las DevTools** (Chrome, Firefox, Edge; gratuito) permite simular cualquier tamaño de pantalla en local, incluidos los umbrales exactos del criterio.
- Para **automatizar esta prueba en CI/CD**, la prueba con [Playwright](https://playwright.dev/) de la etapa 2 de la [«Puesta en práctica»](#complement-mise-en-oeuvre) se ejecuta en cada pull request.
- [BrowserStack](https://www.browserstack.com/) (de pago) completa estas pruebas automatizadas con una comprobación manual en dispositivos reales (táctil, resoluciones reales de smartphones antiguos).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador, Desarrollador

El capítulo [«Diseñar en mobile first»](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/5-mobile-first-design) de la guía de Designers Éthiques cita explícitamente este criterio: «Diseñar un servicio **responsive**, es decir, que se adapte a distintos tipos de dispositivos de visualización, permite validar el criterio 2.5».

Diseñar primero para móvil y no para escritorio obliga al equipo a centrarse en lo esencial desde el diseño, lo que reduce a la vez las funcionalidades superfluas y la huella ambiental, en lugar de añadir a posteriori una adaptación móvil a una interfaz pensada para escritorio.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Diseñador, Responsable de TI

El criterio 2.5 coincide en parte con la [recomendación n.º 3 de la familia UX-UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=3) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Hacer que el servicio digital esté disponible y sea accesible para el mayor número posible de usuarios»: ¿se ha definido una estrategia de compatibilidad con los dispositivos? ¿Se precisan en las personas las versiones previstas (aparatos, sistemas operativos, navegadores)?

Esta recomendación amplía la cuestión más allá del responsive design, al vincularla con la inclusividad general del acceso al servicio.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Diseñador, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren este criterio en [**«{{< lang en >}}Ensure layouts work for different devices and requirements{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-layouts-work-for-different-devices-and-requirements). El criterio de éxito «Device-adaptable» pide una visualización que funcione «{{< lang en >}}across devices and screen sizes such as phones, tablets, laptops, desktops, TVs, and emerging platforms{{< /lang >}}». «{{< lang en >}}Progressive enhancement{{< /lang >}}» pide partir de una base en HTML, sin depender del estilo ni de la interacción para las funciones esenciales, lo que coincide con el [criterio 2.4](../2-4_anciennes-versions-os/).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) ilustra un caso de **no conformidad documentada**, y no un éxito: «El servicio digital web ofrece una visualización que adapta las dimensiones de los componentes sin ser realmente responsive [...] En una configuración de 1200 x 800, el componente "Notes" en amarillo se sale de la ventana horizontalmente [...] El componente "Notes" solo se muestra correctamente a partir de unos 1760 píxeles, es decir, en una configuración de tipo 1080p o superior.»

La propia FACE marca este criterio como «No validado», precisamente en el umbral de 1200 píxeles del medio de prueba. Adaptar las dimensiones de los componentes no basta si un componente aislado sigue estando diseñado para una anchura muy superior.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como «Validado», con una captura de pantalla para cada una de las cuatro pantallas probadas en Firefox: pantalla de televisión LG M2362DP de 23 pulgadas, iPhone SE (320×568), iPad con iOS 14.7 (1080×810) y MacBook Pro M1 de 13 pulgadas. Sin embargo, ninguna corresponde al área de 1200 px de ancho que comprueba el medio de prueba. En «Posibles mejoras», la declaración señala también «problemas de accesibilidad con los botones del menú» en las tabletas en formato vertical. Este defecto afecta justamente a lo que comprueba el medio de prueba, unos menús utilizables con cualquier tipo de interfaz: mientras no se corrija, impide el estado «Validado».

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Diseñador

- el [criterio 2.2](../2-2_anciens-terminaux/) (dispositivos antiguos): las pantallas pequeñas son a menudo las de los dispositivos antiguos;
- el [criterio 6.4](../../frontend/6-4_dimensions-images/) (dimensiones de las imágenes): imágenes del tamaño de cada pantalla;
- el [criterio 5.2](../../contenus/5-2_compression-images/) (compresión de las imágenes): el peso de estas imágenes;
- el [criterio 5.3](../../contenus/5-3_definition-videos/) (definición de los vídeos): una definición adaptada al tamaño de la pantalla.

{{% /tab %}}
{{< /tabs >}}
