---
weight: 1500
title: "4.15 - Medio de control de los usos y modo sobrio"
description: "Criterio 4.15 del RGESN: informar al usuario sobre la huella ambiental de sus usos y ofrecerle un modo de visualización y de uso sobrio, documentado y medido."
icon: "tune"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Proporciona el servicio digital al usuario un medio de control sobre sus usos para seguir y reducir los impactos ambientales asociados?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.15/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Experiencia e interfaz de usuario (UX/UI) |
| **Criterio** | 4.15 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no incluye una IHM |
| **Perfiles implicados** | Diseñador UX/UI, Desarrollador, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.15/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El objetivo es limitar el impacto ambiental dando autonomía al usuario para limitar los impactos ambientales de sus usos.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

El servicio digital debería informar al usuario sobre su tiempo de utilización y sobre el impacto ambiental asociado al uso del servicio. Esta información, como cualquier alegación ambiental, deberá utilizar las normas y los estándares reconocidos de cuantificación y cálculo de impacto (por ejemplo, las «{{< lang en >}}Product Category Rules{{< /lang >}}», desarrolladas para los servicios digitales por la ADEME). El usuario debería tener también la posibilidad, por defecto o a petición suya, de elegir modos de visualización y de uso «sobrios», que permitan reducir los recursos utilizados y el consumo energético.

En lo que respecta a los servicios y contenidos de vídeo, se aconseja remitirse a la [recomendación del artículo 26 de la ley de 15 de noviembre de 2021 destinada a reducir la huella ambiental de la tecnología digital (ley REEN)](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (en francés), publicada por la Arcom, en colaboración con la Arcep y la ADEME, sobre la información a los consumidores por parte de los servicios de televisión, los servicios de comunicación audiovisual a petición y los servicios de plataformas de intercambio de vídeos en materia de consumo de energía y de equivalentes de emisiones de gases de efecto invernadero, sobre el consumo de datos vinculado a la utilización de estos servicios.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el servicio digital respeta las siguientes condiciones acumulativas:

- El servicio muestra en su interfaz una información destinada a los usuarios sobre la huella ambiental del uso del servicio.
- El servicio digital ofrece un modo de visualización y de uso sobrio, por defecto o cuya activación se deja a discreción del usuario, para disminuir la huella ambiental asociada a su uso. El usuario podrá acceder a una información que detalle los parámetros de este modo de «sobriedad energética» y las ganancias ambientales asociadas.
- Documentar las acciones implantadas en la declaración de ecodiseño, en particular la información ambiental que se facilita al usuario y la configuración del modo de «sobriedad energética», incluidas las ganancias ambientales asociadas.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Diseñador UX/UI

Los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) plantean tres condiciones acumulativas: una información sobre la huella del uso, un modo sobrio y su documentación.

**1. Elegir qué cambia el modo sobrio** y medir después el peso transferido de cada página principal en los dos modos (pestaña **Red**, caché inhabilitada). Por ejemplo, para un servicio ficticio:

| Elemento | Modo estándar | Modo sobrio |
|---|---|---|
| Vídeos | 720p | 360p |
| Imágenes de ilustración | mostradas | mostradas al hacer clic |
| Animaciones | activas | desactivadas |
| Página de inicio | 1,8 MB | 0,4 MB |

**2. Ofrecer un botón «Modo sobrio»**, accesible con un clic como recomienda la [Arcom](#sources-arcom-et-rcp-de-lademe). Su valor por defecto sigue las preferencias del navegador cuando existen:

```html
<button type="button" id="modo-sobrio" aria-pressed="false">Modo sobrio</button>
<a href="/modo-sobrio">Qué cambia el modo sobrio</a>

<video controls preload="none" poster="conferencia.jpg"
       data-src-sobrio="conferencia-360p.mp4"
       data-src-estandar="conferencia-720p.mp4"></video>
```

```js
const boton = document.querySelector('#modo-sobrio');
const preferenciaNavegador = navigator.connection?.saveData === true;

function aplicar(activo) {
  document.documentElement.classList.toggle('sobrio', activo);
  boton.setAttribute('aria-pressed', String(activo));
  for (const video of document.querySelectorAll('video[data-src-sobrio]')) {
    video.src = activo ? video.dataset.srcSobrio : video.dataset.srcEstandar;
  }
}

const eleccion = localStorage.getItem('modo-sobrio');
aplicar(eleccion === null ? preferenciaNavegador : eleccion === 'si');

boton.addEventListener('click', () => {
  const activo = !document.documentElement.classList.contains('sobrio');
  localStorage.setItem('modo-sobrio', activo ? 'si' : 'no');
  aplicar(activo);
});
```

```css
.sobrio *, .sobrio *::before, .sobrio *::after {
  animation: none !important;
  transition: none !important;
}
```

- **`aria-pressed`** anuncia el estado del interruptor a los lectores de pantalla.
- **`localStorage`** conserva la elección en el navegador, sin cuenta, sin cookies y sin peticiones.
- **`navigator.connection?.saveData`** activa el modo sobrio por defecto si el navegador transmite una preferencia de ahorro de datos (véase la pestaña [W3C](#sources-w3c-web-sustainability-guidelines)).
- **Vídeos**: con `preload="none"`, no se descarga nada antes de la reproducción, y el modo sobrio elige la fuente en 360p.

Ocultar una etiqueta `<img>` con una clase CSS no impide su descarga (véase el [criterio 6.5](../../frontend/6-5_chargement-ressources/)). Para mostrar las imágenes al hacer clic, la versión sobria debe producirse en el servidor, o las imágenes deben insertarse con JavaScript bajo demanda, como en el Low-tech Lab (véanse los [casos prácticos](#plus-loin-retours-dexperience)).

**3. Informar sobre la huella del uso**, en la página «Qué cambia el modo sobrio» que señala el enlace del botón: el peso de las páginas principales en los dos modos y, si se convierten en energía o en CO2, el método reconocido que se ha utilizado (véase la pestaña [«La Arcom y las RCP de la ADEME»](#sources-arcom-et-rcp-de-lademe)).

**4. Documentar en la declaración** la información facilitada, los ajustes del modo sobrio y las ganancias medidas, como exige el medio de prueba. Por ejemplo: «Modo sobrio que se activa con un clic en cada página, activado por defecto si el navegador pide el ahorro de datos: vídeos en 360p, imágenes y animaciones al hacer clic. Página de inicio: 1,8 MB en modo estándar, 0,4 MB en modo sobrio (medición del 13 de diciembre de 2026).»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

El criterio 4.15 corresponde a la [recomendación n.º 6 de la familia UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=6) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Permitir a los usuarios reducir sus impactos». Su [criterio principal](https://gr491.isit-europe.org/en/crit.php?id=6-uxui-users-equipement-is-increasingly-more-efficient-and-c6f928) aporta dos precisiones:

- «Desde la primera utilización, ¿se propone al usuario un modo de interfaz "degradado", sin conexión o de menor consumo energético del servicio mediante una fase de instalación y/u onboarding?» El modo sobrio puede ofrecerse, por tanto, desde la primera visita, en lugar de quedar escondido en los ajustes;
- «¿Tiene el usuario un acceso sencillo e identificado para gestionar la calidad de los elementos multimedia?»

Añade un argumento social: los servicios que explotan los dispositivos recientes acentúan «la brecha digital». Un modo sobrio beneficia también a quienes no pueden adquirirlos.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Diseñador UX/UI, Desarrollador

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) de Designers Éthiques da tres ejemplos de modo sobrio: «menor resolución de los vídeos, visualización de las imágenes al hacer clic, actualización más espaciada de la bandeja de entrada…». El último muestra que un modo sobrio puede reducir también los intercambios con el servidor, sin cambiar nada visible.

La sección [**7.10 Opciones por defecto**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-10-default-options) de su guía explica por qué importa el valor por defecto: son las opciones «más utilizadas y, por tanto, las que tienen más impacto». En Unsplash, la descarga rápida solo ofrece el tamaño original, cuando el tamaño «Small» es «unas 20 veces más ligero», para cerca de 100 millones de descargas al mes. Un modo sobrio activado por defecto tiene, por tanto, mucho más efecto que un modo que hay que activar uno mismo; el RGESN acepta los dos.

{{% /tab %}}

{{% tab tabName="La Arcom y las RCP de la ADEME" id="Arcom et RCP de l'ADEME" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Diseñador UX/UI

**La recomendación de la Arcom.** El RGESN remite a la [recomendación de la Arcom del 26 de julio de 2023](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (ley REEN, en francés). Destinada a los servicios de vídeo, describe un dispositivo transferible:

- una **sección dedicada** al impacto ambiental, «de fácil acceso», señalada al entrar en el servicio;
- una funcionalidad de **«sobriedad energética»** accesible «con uno o dos "clics"», que aplica «automáticamente el conjunto de los ajustes más respetuosos con el medio ambiente»;
- «la propuesta por defecto […] de una calidad de imagen sobria desde el punto de vista energético».

Da así unas referencias que el RGESN no cuantifica: **uno o dos clics**, y **todos** los ajustes sobrios a la vez.

**Las RCP de la ADEME.** Para mostrar una información ambiental, el RGESN pide un método reconocido, como las [reglas por categoría de producto (RCP) de un servicio digital](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) (en francés) de la ADEME (versión 2, junio de 2026). La pestaña «Equivalencias» del [criterio 4.12](../4-12_impacts-fonctionnalites/#complement-equivalences-sources-et-methodologie) muestra por qué una información sin un método reconocido puede inducir a error.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador

La ficha [**«{{< lang en >}}Use media queries that support sustainability goals{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-media-queries-that-support-sustainability-goals) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) propone respetar las preferencias **ya** expresadas en el sistema o el navegador. Su compatibilidad es muy desigual:

- **`prefers-reduced-motion`** es compatible con todos los navegadores. Es una preferencia de accesibilidad que suprime también animaciones costosas en cálculo;
- **`prefers-reduced-data`** no es compatible con ningún navegador, según [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-data), y la cabecera **`Save-Data`** sigue siendo [experimental](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Save-Data).

El servicio debe ofrecer, por tanto, su propio ajuste, cuyo valor por defecto pueden fijar estas preferencias.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca este criterio como **«No validado»** y lo argumenta: «Para este servicio, no tendría sentido añadir confusión y funcionalidades para estimar un impacto que sería menor en todos los casos. […] La interfaz está diseñada para ser sobria por defecto.» En un servicio ya ligero, un modo sobrio añade código para una ganancia pequeña. Lo que falta, sobre todo, es la información ambiental en la interfaz y la documentación de las ganancias de esta sobriedad por defecto.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) también lo marca como **«No validado»**: «El servicio digital no ofrece ningún seguimiento ni medio de control para reducir sus impactos ambientales.» [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) lo marca como **«En curso de validación»**: «Esta funcionalidad todavía no se ofrece.»

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo marcan como **«Validado»** (evaluación del 28 de mayo de 2024): un distintivo EcoIndex en el pie de página, una página de ecodiseño y una extensión de navegador que muestra este distintivo en cualquier sitio. El distintivo puntúa la página consultada y estima su huella: puede responder a la primera condición. Pero el medio de prueba plantea tres, acumulativas, y el sitio no ofrece un modo sobrio.

**Dos ejemplos de modo sobrio**, analizados el 20 de octubre de 2026, ilustran las dos opciones del criterio, sin ser declaraciones de conformidad con el RGESN:

- [Niji](https://www.niji.fr/en/) ofrece un **«Modo eco+»** que el usuario activa con un interruptor en la parte inferior de cada página, con un clic, como recomienda la Arcom. Las fotos se sustituyen por ilustraciones SVG y no se descargan. La elección se memoriza, y el interruptor se anuncia a los lectores de pantalla (`role="switch"`). El modo está desactivado por defecto: «No queremos imponer nada, sino simplemente plantear la cuestión de la utilidad» ([«Nuestro sitio está ecodiseñado»](https://www.niji.fr/en/we/our-site-is-eco-designed), en francés);
- el [Low-tech Lab](https://lowtechlab.org/en/news-blog) **oculta las imágenes por defecto** en su página de noticias, con un mensaje explicativo y un interruptor «Mostrar las imágenes». Las etiquetas `<img>` solo contienen una imagen transparente, y la dirección real está en `data-src`: las imágenes solo se descargan bajo demanda. No obstante, el ajuste no se memoriza.

Ninguno de los dos publica una ganancia cuantificada propia de su modo sobrio, aunque el medio de prueba la pide. Bastaría con medir el peso de las páginas en los dos modos.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Diseñador UX/UI

- el [criterio 4.12](../4-12_impacts-fonctionnalites/) (funcionalidades de gran impacto): el 4.12 informa **en el momento** de utilizar una funcionalidad costosa y el 4.15 da una información **global** y un ajuste **duradero** para todo el servicio;
- el [criterio 1.5](../../strategie/1-5_objectifs-environnementaux/) (objetivos ambientales): la información sobre la huella supone haber evaluado la del servicio;
- el [criterio 4.1](../4-1_lecture-automatique/) (reproducción automática), el [criterio 4.7](../4-7_choix-sobre-format/) (formato más sobrio) y el [criterio 4.8](../4-8_polices-caracteres/) (fuentes tipográficas): un modo sobrio puede desactivar la reproducción automática, dar preferencia a los formatos ligeros o prescindir de las fuentes descargadas. Un servicio que ya aplica estos criterios **por defecto** tiene menos que ganar con él: es el argumento de DiaLog.

{{% /tab %}}
{{< /tabs >}}
