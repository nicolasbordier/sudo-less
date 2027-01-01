---
weight: 500
title: "4.5 - Componentes funcionales nativos"
description: "Criterio 4.5 del RGESN: por qué y cómo dar preferencia a los componentes funcionales nativos del sistema operativo, del navegador o del lenguaje, en lugar de componentes desarrollados por encima de ellos."
icon: "layers_clear"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital mayoritariamente componentes funcionales nativos del sistema operativo, del navegador o del lenguaje utilizado?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.5 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Desarrollador, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.5/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Los componentes funcionales son, por ejemplo, componentes de interfaz (menú, botón, formulario…). Por lo general, los componentes nativos de un sistema necesitan pocos recursos para funcionar, a diferencia de los componentes desarrollados por encima de él. Desde esta perspectiva, puede ser preferible fomentar el uso de componentes nativos de un sistema en lugar de recurrir a componentes desarrollados por encima de él.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Dar preferencia al uso de los componentes funcionales nativos del sistema operativo, del navegador o del lenguaje utilizado para responder a la necesidad.

Como complemento, es preferible cargar los recursos y los componentes solo cuando se utilizan efectivamente.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el servicio favorece el uso de componentes funcionales nativos cuando es posible.

Además, en caso de recurrir a componentes no nativos, conviene evaluar la necesidad de utilizarlos (limitaciones técnicas, por ejemplo) y, en su caso, documentar en la declaración de ecodiseño las razones para utilizarlos. Deberá hacerse un seguimiento periódico de su uso, comprobando el contenido de los recursos cargados y su utilización efectiva.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

**1. Inventariar los componentes no nativos**: las dependencias de interfaz del proyecto (`package.json`) y, después, página por página, el código que se ejecuta realmente. El panel **Coverage** de Chrome (menú ⋮ > {{< lang en >}}More tools > Coverage{{< /lang >}}) indica, para cada archivo JavaScript y CSS, la parte cargada pero no utilizada. Es el seguimiento de la «utilización efectiva» que piden los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle).

**2. Sustituir lo que tiene un equivalente nativo.** La columna Baseline indica si el elemento funciona en todos los navegadores habituales («ampliamente disponible») o solo en los más recientes («recién disponible»):

| Necesidad | Componente no nativo habitual | Equivalente nativo | Baseline |
|---|---|---|---|
| Ventana modal | biblioteca de modales | [`<dialog>`](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/dialog) | ampliamente disponible |
| Acordeón | componente de acordeón JS | [`<details>`](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/details) / `<summary>` | ampliamente disponible |
| Menú desplegable, información emergente | biblioteca de popups | atributo [`popover`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover) | recién disponible (enero de 2025) |
| Barra de progreso | componente JS animado | [`<progress>`](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/progress) | ampliamente disponible |
| Selector de fecha | datepicker JS | `<input type="date">` | ampliamente disponible |
| Validación de formularios | biblioteca de validación | `required`, `pattern`, `min`, `max` | ampliamente disponible |
| Sugerencias al escribir | biblioteca de autocompletado | [`<datalist>`](https://developer.mozilla.org/es/docs/Web/HTML/Reference/Elements/datalist) | limitada: no en Firefox para Android |

En el caso de `<datalist>`, comprobar que las sugerencias son solo una ayuda: un usuario de Firefox para Android debe poder escribir sin ellas.

**3. Preferir los Web Components a un framework** cuando se necesite un componente reutilizable y ningún elemento nativo sea adecuado. Los [Web Components](https://developer.mozilla.org/es/docs/Web/API/Web_components) (elementos personalizados, Shadow DOM, `<template>`) están ampliamente disponibles, al igual que el Shadow DOM declarativo desde agosto de 2026, que permite un primer renderizado sin JavaScript.

**4. Cargar los componentes restantes bajo demanda**, como pide la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del RGESN. Por ejemplo, un editor de texto enriquecido solo se carga con el primer clic:

```js
boton.addEventListener('click', async () => {
  const { abrirEditor } = await import('./editor-enriquecido.js');
  abrirEditor();
}, { once: true });
```

**5. Documentar en la declaración** cada componente no nativo y su razón, como exige el medio de prueba. Por ejemplo, para un servicio ficticio: «Editor de texto enriquecido: ningún equivalente nativo para dar formato; se carga al abrir el editor. Sugerencias de dirección: como Firefox para Android no admite `<datalist>`, un script de 3 KB las sustituye. Panel Coverage comprobado en cada versión principal.»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

El criterio 4.5 coincide con la [recomendación n.º 3 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Utilizar los entornos y las herramientas que permiten limitar los impactos», que también cita el [criterio 2.9](../../specifications/2-9_composants-interface/). Su pregunta resume el criterio: «¿Podría implementarse la funcionalidad esperada con las capacidades nativas del navegador?»

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Perfiles implicados: Desarrollador

El tema se trata de forma más matizada que en el RGESN en la [guía de ecodiseño redactada por Gauthier Roussilhe y su equipo](https://gauthierroussilhe.com/book/ademe/JS.html) para la [ADEME](https://www.ademe.fr/), en el marco del acompañamiento de la startup de Estado «Territoires en Transitions» (2020-2022). Sobre la elección de una biblioteca de JavaScript, la guía relativiza la oposición tajante entre nativo y framework: «La manipulación del DOM es una operación costosa, ya sea en Vanilla JavaScript (sin framework) o con la ayuda de un framework»; el vanilla JS suele seguir teniendo mejor rendimiento, pero la elección de un framework no debería reducirse a este único criterio de rendimiento bruto.

Su recomendación práctica coincide con los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle): cuando se utiliza una biblioteca, importar solo los módulos necesarios, si ella lo permite.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Arquitecto de software

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren este criterio con dos recomendaciones complementarias:

- [**«{{< lang en >}}Use the most efficient solution for your service{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-most-efficient-solution-for-your-service): «{{< lang en >}}Favor native components and file systems over WYSIWYG editors, visual page builders, or heavy frameworks. Be mindful of the performance, maintenance, security, and environmental impact of third-party solutions.{{< /lang >}}» La misma ficha recomienda entregar contenido estático en lugar de dinámico cuando sea posible.
- [**«{{< lang en >}}Use dependencies sparingly and maintain them{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-dependencies-sparingly-and-maintain-them): «{{< lang en >}}Limit the use of external libraries and frameworks to what is necessary, as this reduces the amount of code that must be downloaded and parsed by the browser. […] Prioritize plain code where possible.{{< /lang >}}»

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«Validado»**: «No se ha detectado ningún uso de componentes no nativos en este servicio digital web.» La justificación no dice cómo se hizo la detección ni con qué frecuencia se repetirá, aunque el medio de prueba pide un seguimiento periódico.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) lo marca como **«Validado»**: la interfaz se apoya en el sistema de diseño del Estado francés (DSFR), y «el uso de componentes no nativos se justifica cuando el DSFR no proporciona el componente necesario». El principio está planteado, pero la lista de estos componentes y sus razones, que el medio de prueba pide documentar, no figura en la declaración.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo validan invocando «los estándares de la web» (evaluación del 28 de mayo de 2024). El sitio está construido con Next.js, un framework de React: falta un inventario de sus componentes no nativos. La justificación añade la ausencia de «fuentes tipográficas personalizadas», que el propio sitio contradice (véase el [criterio 4.8](../4-8_polices-caracteres/#plus-loin-retours-dexperience)).

[Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo valida, ya que sus componentes son «mayoritariamente los de la base de WordPress». Sin embargo, su página de inicio carga las bibliotecas Swiper (carruseles) y GSAP (animaciones) (observación del 13 de diciembre de 2026), dos componentes no nativos cuyas razones no da la declaración.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador

- el [criterio 2.9](../../specifications/2-9_composants-interface/) (componentes de interfaz listos para usar): el 2.9 compara los componentes no nativos entre sí; el 4.5 pregunta primero si basta un componente nativo. Un sistema de diseño puede ser el más sobrio de su categoría y, sin embargo, sustituir elementos que el HTML nativo ya cubre;
- el [criterio 6.5](../../frontend/6-5_chargement-ressources/) (carga de los recursos útiles únicamente): cargar un componente no nativo solo cuando se usa;
- el [criterio 4.9](../4-9_requetes-saisie-utilisateur/) (peticiones durante la introducción de datos): `<datalist>` ofrece sugerencias sin petición al servidor.

{{% /tab %}}
{{< /tabs >}}
