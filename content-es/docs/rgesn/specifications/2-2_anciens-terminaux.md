---
weight: 200
title: "2.2 - Modelos antiguos de dispositivos"
description: "Criterio 2.2 del RGESN: por qué y cómo garantizar que un servicio digital se pueda utilizar en equipos antiguos (de 7 a 10 años), para limitar su renovación prematura."
icon: "history"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Se puede utilizar el servicio digital en modelos antiguos de dispositivos?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.2 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Según el [estudio ADEME-Arcep](https://www.arcep.fr/la-regulation/grands-dossiers-thematiques-transverses/lempreinte-environnementale-du-numerique/etude-ademe-arcep-empreinte-environnemental-numerique-2020-2030-2050.html), los dispositivos representan **entre el 65 y el 92 % de la huella ambiental de lo digital** según el indicador considerado, en particular su fabricación. **Prolongar la vida útil** de estos últimos es, por tanto, una palanca esencial para reducir los impactos ambientales de lo digital.

El servicio digital debe **limitar su contribución a la obsolescencia** de los dispositivos funcionando en equipos **lo más antiguos posible**.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Para cada funcionalidad, asegurarse de que el servicio digital es **compatible con equipos antiguos**. Por ejemplo, este criterio puede añadirse a las pruebas o al control de calidad (QA, Quality Assurance).

Algunas precisiones sobre el criterio:

- Se trata de la compatibilidad con un **hardware** y no con un sistema operativo ni con cualquier otro software que haga funcionar el servicio digital (por ejemplo, un navegador). No se trata aquí, por tanto, de hacer que el servicio digital sea compatible con software o sistemas operativos cuyas **actualizaciones de seguridad** no se hayan realizado.
- Definición de «**utilizable**» aquí: se acepta un modo degradado, pero **sin pérdida de funcionalidades imprescindibles o críticas** ni de contenido del servicio.
- Si el servicio digital es una **aplicación nativa**: el servicio digital debe poder utilizarse en los equipos comercializados hace **siete años o más**, con la última versión del sistema operativo que ofrece ese equipo.
- Si el servicio digital funciona en un **navegador web**: el servicio digital debe poder utilizarse en los equipos dotados de un microprocesador comercializado hace **diez años o más**.
- Para los **demás servicios digitales**, su uso debe estar garantizado en equipos o periféricos comercializados hace **siete años o más**.
- Se recomienda un periodo de compatibilidad **más largo**. En ese caso, hay que precisar el objetivo, por ejemplo en la declaración de ecodiseño.
- Este criterio no excluye el uso de funcionalidades recientes que permitan reducir los impactos ambientales durante el uso, siempre que el servicio siga disponible en las versiones antiguas (principio de **mejora progresiva**).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Controlar la aplicación según la naturaleza del servicio, comprobando los siguientes puntos:

- Si el servicio digital es una **aplicación nativa**: conviene probar las funcionalidades críticas del servicio digital en un equipo antiguo (por ejemplo, un smartphone, una tableta o un televisor conectado), es decir, comercializado hace **siete años o más**, con la última versión del sistema operativo que ofrece ese equipo.
- Si el servicio digital funciona en un **navegador web**: las funcionalidades críticas deben funcionar en un ordenador portátil –u otro dispositivo, siempre que sea coherente con los dispositivos que utiliza mayoritariamente el público objetivo del servicio definido según el criterio 1.2– equipado con un microprocesador comercializado hace **diez años o más**.
- Para los **demás servicios digitales**: probar las funcionalidades críticas del servicio en un dispositivo (ejemplo: equipos conectados) comercializado hace **siete años o más**.

En la **declaración de ecodiseño** del servicio deben indicarse las **características de hardware y software** del equipo antiguo que permite hacer funcionar el servicio.

Tener en cuenta el momento en que se realiza la evaluación y no la fecha de puesta en línea del servicio.

El criterio se **valida** si el servicio se puede utilizar en las condiciones mencionadas.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Responsable de TI

**1. Calcular el umbral en la fecha de la prueba**, y no en la fecha de puesta en línea. El medio de prueba pide un equipo comercializado hace al menos 10 años para un servicio web, y 7 años para una aplicación nativa u otro servicio. Para una prueba en diciembre de 2026, hace falta, por tanto, un procesador lanzado en diciembre de 2016 o antes, o un smartphone lanzado en diciembre de 2019 o antes, con la última versión del sistema operativo que recibe. Un equipo que alcanza el umbral un año lo alcanza también los siguientes: basta con conseguirlo una vez (véase [«Herramientas de prueba»](#complement-outils-de-test)).

**2. Identificar el procesador** de un equipo candidato:

```sh
# Linux
grep -m1 'model name' /proc/cpuinfo
# Windows (PowerShell)
Get-CimInstance Win32_Processor | Select-Object Name
```

La fecha de lanzamiento figura en la ficha del fabricante. Los procesadores Intel Core de 6.ª generación («Skylake»), por ejemplo, salieron en 2015: un portátil equipado con uno de ellos sirve para cualquier prueba realizada a partir de 2026.

**3. Escribir el escenario de las funcionalidades críticas**, con el resultado esperado de cada una. «Utilizable» admite un modo degradado, pero sin pérdida de funcionalidades críticas ni de contenido: anotar para cada etapa si se completa y en cuánto tiempo. Para un servicio web, estas dos líneas, pegadas en la consola tras la carga de una página, dan su duración:

```js
const n = performance.getEntriesByType('navigation')[0];
console.log(`page interactive : ${Math.round(n.domInteractive)} ms, chargement complet : ${Math.round(n.loadEventEnd)} ms`);
```

Ejecutar el mismo escenario en un equipo reciente da la diferencia que hay que comentar en la declaración. Si una etapa falla, la pestaña **Rendimiento** de las herramientas de desarrollo muestra los scripts que ocupan el procesador: aligerarlos beneficia a todos los dispositivos.

**4. Mantener una salvaguarda entre dos pruebas.** La ralentización del procesador que simulan las herramientas de desarrollo no sustituye el hardware real, pero señala una regresión: Lighthouse simula por defecto un procesador 4 veces más lento para sus mediciones móviles, y su integración continua hace fallar una versión que supere el presupuesto del [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/).

**5. Documentar** en la declaración de ecodiseño, como pide el medio de prueba: el modelo del equipo, el procesador y su año de lanzamiento, la memoria, el sistema y el navegador con sus versiones, la fecha de la prueba y el resultado de cada funcionalidad crítica. Por ejemplo, para un servicio ficticio: «Probado el 12 de diciembre de 2026 en un portátil de 2016: Intel Core i5-6200U (2015), 8 GB de RAM, Ubuntu 24.04 y Firefox 158. Los cinco recorridos críticos se completan; el mapa se muestra en 6 s, frente a 2 s en un equipo reciente.»

{{% /tab %}}

{{% tab tabName="Herramientas de prueba" id="Outils de test" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Para probar realmente en un equipo antiguo en lugar de fiarse de una emulación:

- La red [Ordi3.0](https://www.ordi3-0.fr/) (en francés, 302 estructuras certificadas de reutilización informática en 2025) es una fuente concreta en Francia para conseguir un equipo antiguo a bajo coste, en el espíritu de la página [Fin de vida](../../../outils/par-phase-projet/fin-de-vie/). En otros países, recurrir a las entidades locales de reacondicionamiento.
- [BrowserStack](https://www.browserstack.com/) (de pago) da acceso remoto a un catálogo de dispositivos y versiones de sistemas operativos reales, útil cuando no hay ningún aparato antiguo disponible en la organización, en lugar de un emulador, que no reproduce fielmente los límites reales de un microprocesador antiguo.

**Cuestión de método**, según la ficha [RWEB 0058](https://rweb.greenit.fr/es/fiches/RWEB_0058-garantizar-la-compatibilidad-con-los-dispositivos-y-software-mas-antiguos-del-parque): las estadísticas de tráfico no bastan para justificar el abandono de un aparato o un navegador antiguo, a causa del **sesgo del superviviente**: los usuarios que ya no consiguen acceder al servicio por su configuración no aparecen, por definición, en estas estadísticas. Sigue siendo necesaria una investigación sobre el terreno para conocer los equipos que utiliza realmente el público objetivo del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de TI, Desarrollador

El criterio 2.2 coincide directamente con la [recomendación n.º 4 de la familia Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Reducir los efectos de obsolescencia», que también cita el [criterio 1.9](../../strategie/1-9_technologies-standard/): ¿está definido el rango de retrocompatibilidad previsto? ¿Existe una versión más ligera del servicio para los equipos antiguos o las conexiones limitadas? ¿Seguirán siendo compatibles los equipos más antiguos, y dentro de qué límites?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Desarrollador, Responsable de TI

El capítulo [«Probar, evaluar y mantener»](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) de la guía de Designers Éthiques cita explícitamente este criterio: probar el servicio en dispositivos antiguos permite validar el criterio 2.2; probarlo en versiones antiguas de navegadores y sistemas operativos valida el [criterio 2.4](../2-4_anciennes-versions-os/).

La guía cita una cifra de 2021: el **37 % de los franceses** cambió de smartphone porque el antiguo ya no funcionaba correctamente o porque su sistema operativo no estaba actualizado.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Desarrollador, Responsable de TI

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tratan este criterio en [**«{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support). Piden evitar la obsolescencia programada («{{< lang en >}}Avoid planned obsolescence{{< /lang >}}») y probar en condiciones variadas, entre ellas los dispositivos antiguos o poco potentes («{{< lang en >}}older or low-performance devices{{< /lang >}}»).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) escribe: «El servicio digital es un producto web. Se ha probado con éxito en un **ordenador portátil de 10 años** con un sistema **Linux Debian**.» La prueba alcanza el umbral de 10 años del criterio, pero la declaración no da ni el procesador, ni la memoria, ni la versión del navegador, que pide el medio de prueba. Estas características solo figuran en su línea 2.1, como perfil mínimo (véanse los [«Casos prácticos»](../2-1_profils-materiels/#plus-loin-retours-dexperience) del criterio 2.1).

La [declaración de ecodiseño de Alt Impact](https://altimpact.fr/ecoconception-du-site/) (sitio de la ADEME, auditoría de Conserto, RGESN v1) se dirige a «cualquier equipo móvil de 2014 (año N-10) o posterior». La auditoría comprueba esta compatibilidad en configuraciones reales a través de BrowserStack, entre ellas una Galaxy Tab S7 y un Galaxy A11 lanzados en 2020, y después en un dispositivo poco potente: una **Raspberry Pi 3 (2016) con RPiOS y Chromium 90** (pantalla de 1024×768). El sitio sigue siendo utilizable, incluida su calculadora de huella de CO2, con solo una ralentización en la carga. Sin embargo, ninguno de los dispositivos probados es de 2014: el objetivo anunciado no se ha comprobado. Sus pruebas con navegadores antiguos figuran en el [criterio 2.4](../2-4_anciennes-versions-os/#plus-loin-retours-dexperience).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) publican vídeos de sus pruebas: un **Samsung J3 de 2017 con Android 7**, un **Samsung Galaxy S5 con Android 6.0.1**, y Windows XP, 7 y 10. La prueba con Windows XP se ejecuta en un emulador UTM en un Mac M1, limitado a **512 MB de RAM y una CPU a 1 GHz**: como recuerda la pestaña [«Herramientas de prueba»](#complement-outils-de-test), un emulador no reproduce los límites reales de un procesador antiguo. La declaración no concluye que haya un éxito total y describe la degradación observada: «el servicio está operativo en dispositivos antiguos, pero la comodidad de uso se degrada: los emojis no se interpretan y la accesibilidad empeora porque el texto no se adapta perfectamente en navegadores antiguos.»

El [análisis del ciclo de vida de la mensajería Treebal](https://gauthierroussilhe.com/book/treebal/) (Eric Fourboul y Gauthier Roussilhe para Treebal, estudio realizado de noviembre de 2021 a marzo de 2022) cuantifica esta palanca en un servicio real. Los smartphones representan el 83 % de la huella de carbono de un mensaje enviado, sobre todo por su fabricación. Conservar el teléfono 4 años en lugar de 3 reduce esta huella en torno a un 20 %, y 6 años en lugar de 3, en torno a un 40 %. Para los recursos minerales y metálicos, la ganancia a 6 años es del 31 %. Estos resultados se basan en una hipótesis: el estudio atribuye al servicio una parte de la fabricación del teléfono proporcional al tiempo que se pasa en él (3 horas al día). Para que el servicio siga siendo utilizable en aparatos antiguos, Treebal incorpora en particular sus propios certificados raíz (véase el [criterio 2.4](../2-4_anciennes-versions-os/)).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de TI, Desarrollador

- el [criterio 2.1](../2-1_profils-materiels/) (perfiles de equipos): los dispositivos antiguos que hay que tener en cuenta;
- el [criterio 2.4](../2-4_anciennes-versions-os/) (versiones antiguas de sistemas operativos y navegadores): un dispositivo antiguo suele tener un sistema antiguo;
- el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): una pantalla ligera sigue siendo utilizable en un dispositivo modesto;
- el [criterio 6.5](../../frontend/6-5_chargement-ressources/) (carga de los recursos útiles únicamente): menos código que ejecutar en un procesador lento;
- el [criterio 3.4](../../architecture/3-4_mises-a-jour-correctives/) (actualizaciones correctivas de los equipos): las actualizaciones que prolongan la vida del dispositivo.

{{% /tab %}}
{{< /tabs >}}
