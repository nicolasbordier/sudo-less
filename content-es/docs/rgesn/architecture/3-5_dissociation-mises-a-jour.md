---
weight: 500
title: "3.5 - Disociación de las actualizaciones correctivas y evolutivas"
description: "Criterio 3.5 del RGESN: por qué y cómo disociar las actualizaciones correctivas de las evolutivas, con un registro de cambios y una política de soporte a largo plazo."
icon: "manage_history"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Ofrece el servicio digital la posibilidad de instalar actualizaciones correctivas con independencia de las actualizaciones evolutivas de forma transparente?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Arquitectura |
| **Criterio** | 3.5 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no ofrece actualizaciones evolutivas (no esenciales) |
| **Perfiles implicados** | Arquitecto de software, Responsable del proyecto, Responsable de calidad |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.5/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Desde la ordenanza francesa n.º 2021-1247 del 29 de septiembre de 2021 relativa a la garantía legal de conformidad de los bienes, los contenidos digitales y los servicios digitales, el Código de Consumo francés prevé varias obligaciones sobre las actualizaciones de software, para garantizar la recepción de las actualizaciones necesarias para la conformidad de los bienes durante todo el periodo de garantía legal de conformidad (dos años o más), o durante toda la duración del contrato si el suministro del bien está garantizado más allá de dos años. Además, se definen varias obligaciones para los vendedores respecto a las actualizaciones no necesarias para la conformidad del bien, en cuanto a la información al consumidor y a la posibilidad de que este rechace y desinstale la actualización.

En continuidad con estas disposiciones, el objetivo de este criterio es, por tanto, limitar la contribución a la obsolescencia de los equipos permitiendo que el usuario opte únicamente por las actualizaciones necesarias para el buen funcionamiento, la seguridad y la conformidad del servicio o del aparato. Esta disociación puede evitar también que se añadan funcionalidades «de comodidad» que podrían ser inutilizables en su aparato o exigir recursos materiales o informáticos adicionales susceptibles de favorecer una obsolescencia rápida de los dispositivos.

Este criterio busca también promover las políticas de soporte a largo plazo («{{< lang en >}}long-term support{{< /lang >}}») y el funcionamiento del servicio digital en sistemas operativos de generaciones anteriores. Se tratará asimismo de aumentar la transparencia de la información sobre el tipo de actualizaciones instaladas y de prevenir los riesgos de **software inflado** (este término designa la asignación excesiva de recursos del sistema o de hardware a un servicio, en particular con la inclusión de nuevas versiones o de funcionalidades que no son indispensables).

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Este criterio es especialmente pertinente para un servicio digital de tipo API / componentes / biblioteca / framework / herramientas de código abierto, y más raramente para un servicio destinado a usuarios finales.

Es posible instalar de forma disociada las actualizaciones correctivas, o cualquier otra actualización esencial para la conformidad y la seguridad del servicio digital o del dispositivo del usuario, y las actualizaciones evolutivas que no son necesarias para la conformidad del bien.

Además, debe hacerse un seguimiento de la frecuencia de las actualizaciones evolutivas no necesarias. Si la naturaleza del servicio lo permite, conviene dejar la posibilidad de instalar las actualizaciones correctivas con independencia de las evolutivas, a petición del usuario.

De forma general, las actualizaciones evolutivas no deben impedir que el servicio digital funcione durante todo el periodo de mantenimiento de los sistemas operativos admitidos (siempre que no haya limitaciones técnicas o de seguridad). Debe garantizarse la transparencia de los cambios efectuados mediante la disponibilidad de un registro de cambios (o changelog). Además, debería fomentarse una estrategia óptima de gestión de versiones, por ejemplo ofreciendo versiones «{{< lang en >}}long-term support{{< /lang >}}».

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio:

- Indicar, en la descripción de las actualizaciones de una aplicación (changelog o registro de cambios), si se trata de una actualización de seguridad/mantenimiento («correctiva») o de una actualización evolutiva que añade funcionalidades.
- Asegurarse de que las actualizaciones evolutivas no esenciales para la conformidad del servicio no impiden que el servicio funcione durante todo el periodo de mantenimiento de los sistemas operativos admitidos.
- Garantizar, cuando sea posible, que las actualizaciones esenciales para la conformidad y la seguridad del servicio digital o del dispositivo del usuario se puedan instalar de forma disociada de las actualizaciones evolutivas no necesarias para la conformidad del bien.
- Si es posible, comprobar que existe una estrategia de gestión de las versiones del servicio destinada a optimizar las actualizaciones que hay que realizar, por ejemplo con versiones del servicio «{{< lang en >}}Long-term support{{< /lang >}}».

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de software, Responsable de calidad

**1. Clasificar cada modificación desde el commit.** La convención [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/) pone un prefijo a cada mensaje: `fix:` para una corrección, `feat:` para una funcionalidad, `BREAKING CHANGE` para una ruptura de compatibilidad. Estos prefijos corresponden a los niveles del [«{{< lang en >}}Semantic Versioning{{< /lang >}}»](#complement-semantic-versioning): `fix` da una versión PATCH y `feat`, una versión MINOR. Herramientas como [release-please](https://github.com/googleapis/release-please) o [semantic-release](https://github.com/semantic-release/semantic-release) deducen de ellos el número de versión y generan el [«Changelog»](#complement-changelog), con las correcciones y las novedades separadas: el primer punto del medio de prueba se cumple sin introducir nada a mano.

**2. Publicar los parches sin las evoluciones.** Mantener una rama de mantenimiento para la última versión menor y trasladar a ella cada corrección:

```sh
git switch maintenance/2.4
git cherry-pick 3f2c1ab
git tag v2.4.8
```

El usuario que se queda en la 2.4 recibe la corrección sin las funcionalidades de la 2.5. En cuanto a las dependencias, una restricción como `~2.4.0` (npm) solo acepta las versiones correctivas de la 2.4: es la instalación disociada que pide el criterio.

**3. Anunciar con antelación la retirada de una funcionalidad de la API**, para que los clientes no se vean obligados a seguir todas las evoluciones. Las cabeceras `Deprecation` ([RFC 9745](https://www.rfc-editor.org/rfc/rfc9745)) y `Sunset` ([RFC 8594](https://www.rfc-editor.org/rfc/rfc8594)) indican, en cada respuesta, a partir de cuándo está obsoleto un punto de acceso y en qué fecha desaparecerá:

```http
Deprecation: @1798761600
Sunset: Fri, 31 Dec 2027 23:59:59 GMT
Link: <https://example.com/docs/migration-v3>; rel="deprecation"
```

**4. Seguir la frecuencia de las evoluciones**, como pide la puesta en práctica. Con la convención de la etapa 1, basta un comando:

```sh
git log --since=2026-01-01 --format=%s | grep -oE '^(feat|fix)' | sort | uniq -c
```

Un fuerte aumento de los `feat` de un año a otro es una señal de software inflado que hay que examinar en la revisión de ecodiseño ([criterio 1.4](../../strategie/1-4_revue-ecoconception/)).

**5. Probar cada versión en la plataforma admitida más antigua**, ya que las evoluciones no deben impedir que el servicio funcione durante todo el periodo de mantenimiento de los sistemas admitidos: añadir esta versión a la matriz de la integración continua ([criterio 2.4](../../specifications/2-4_anciennes-versions-os/#complement-mise-en-oeuvre)).

**6. Documentar la política de versiones** en la declaración de ecodiseño y en la documentación del proyecto: las versiones que todavía reciben parches, hasta cuándo (véase [«Soporte a largo plazo (LTS)»](#complement-support-a-long-terme-lts)) y cómo recibir solo los parches. Por ejemplo, para un servicio ficticio:

| Versión | Estado | Parches hasta |
|---|---|---|
| 3.x | actual | salida de la 4.0 |
| 2.4 | mantenimiento | 31/12/2027 |
| 2.3 y anteriores | fin de vida | — |

{{% /tab %}}

{{% tab tabName="Semantic Versioning" %}}

Perfiles implicados: Arquitecto de software, Responsable de calidad

Para las API, bibliotecas y frameworks a los que se dirige en prioridad el criterio, la convención de numeración de referencia es el [Semantic Versioning](https://semver.org/lang/es/) (SemVer), `MAJOR.MINOR.PATCH`, que siguen npm y la mayoría de los gestores de paquetes:

- **PATCH** (p. ej., 2.1.3 → 2.1.4): corrección de errores retrocompatible, sin nuevas funcionalidades; es la «actualización correctiva» del criterio.
- **MINOR** (p. ej., 2.1.4 → 2.2.0): adición de una funcionalidad retrocompatible, una «actualización evolutiva» que no rompe nada de lo existente.
- **MAJOR** (p. ej., 2.2.0 → 3.0.0): cambio no retrocompatible.

El usuario, o su gestor de dependencias, distingue así una actualización correctiva de una evolutiva **solo por el número de versión**: es lo que hace posible la instalación disociada.

{{% /tab %}}

{{% tab tabName="Changelog" %}}

Perfiles implicados: Arquitecto de software, Responsable del proyecto

El criterio pide explícitamente un «registro de cambios (changelog)». [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) es la convención más adoptada para estructurar este documento: cada versión enumera en él sus cambios en categorías fijas (`Agregado`, `Cambiado`, `Obsoleto`, `Eliminado`, `Corregido`, `Seguridad`); las categorías `Corregido`/`Seguridad` corresponden directamente a las actualizaciones correctivas del criterio, y las demás, a las evolutivas.

El usuario ve así, para cada versión, si solo contiene correcciones y puede instalarse sin cambios de comportamiento.

{{% /tab %}}

{{% tab tabName="Soporte a largo plazo (LTS)" id="Support à long terme (LTS)" %}}

Perfiles implicados: Arquitecto de software, Responsable de calidad

El criterio fomenta las versiones «{{< lang en >}}long-term support{{< /lang >}}», una política que varía mucho de un lenguaje a otro:

| Lenguaje / Runtime | Política de soporte | Detalle |
|---|---|---|
| [Node.js](https://nodejs.org/en/about/previous-releases) | LTS explícito | Hasta Node.js 26, una versión principal cada 6 meses, una de cada dos de las cuales pasa a ser **LTS**: ya no recibe funcionalidades, solo parches de seguridad y de errores, durante **30 meses**. A partir de Node.js 27 (abril de 2027), el proyecto [solo publica una versión principal al año](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule), que pasa a ser LTS en octubre: Node.js 27 recibirá parches hasta abril de 2030. En ambos casos, un objetivo estable en el que recibir solo actualizaciones correctivas. |
| [Java](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) | LTS explícito | Una versión LTS cada 2 años (8, 11, 17, 21, 25…) con un soporte por niveles: 5 años de parches (Premier Support), 3 años adicionales (Extended Support) y después un soporte ilimitado pero sin parches (Sustaining Support). |
| [Python](https://devguide.python.org/versions/) | Soporte equivalente, sin el nombre «LTS» | Cada versión tiene un ciclo de 5 años normalizado por el [PEP 602](https://peps.python.org/pep-0602/): 2 años de correcciones de errores y después 3 años adicionales solo de correcciones de seguridad. |
| [Rust](https://github.com/rust-lang/rfcs/pull/2483) | Sin LTS | Una versión estable cada 6 semanas, y solo la última tiene soporte. Se debatió una RFC que proponía un canal LTS, pero nunca se adoptó. Las *editions* (2015, 2018, 2021, 2024) no son un soporte a lo largo del tiempo: evitan romper la compatibilidad, sin recibir parches propios. |
| [Go](https://go.dev/doc/devel/release) | Sin LTS | Tienen soporte **las dos últimas versiones principales** (una cada 6 meses, es decir, alrededor de 1 año de soporte por versión), con parches menores (1.26.1, 1.26.2…). El equipo de Go fomenta la actualización continua en lugar de una versión fija. |

Lo mismo ocurre con los sistemas operativos:

| Sistema operativo | Política de soporte | Detalle |
|---|---|---|
| [Ubuntu](https://ubuntu.com/about/release-cycle) | LTS explícito | Una versión LTS cada dos años, con **5 años de actualizaciones de seguridad** (ampliable a 10 años con Ubuntu Pro), frente a solo 9 meses para una versión estándar. |
| [Debian](https://www.debian.org/releases/) | LTS explícito, por niveles | Una versión estable cada ~2 años: **3 años** de soporte por el equipo de seguridad, después **2 años** de LTS por un equipo distinto, y una **Extended LTS** comercial ([Freexian](https://www.freexian.com/lts/extended/)) hasta 10 años en total. |
| [RHEL](https://access.redhat.com/support/policy/updates/errata) | El LTS más largo del mercado | **10 años** de parches (Full Support y después Maintenance Support). Desde RHEL 9, las extensiones de pago Extended Life Cycle Premium y Long-Life los prolongan hasta **14 años** en algunas versiones menores. |
| [Windows](https://learn.microsoft.com/en-us/windows/whats-new/ltsc/overview) | Dos canales distintos | El canal para el gran público recibe una actualización de funcionalidades al año, con soporte de 2 a 3 años. El canal **LTSC**, reservado a los sistemas especializados (equipos médicos, cajas registradoras), no recibe ninguna y garantiza **5 años** de parches (10 años en la versión IoT). |
| macOS | Sin política LTS publicada | **Ningún compromiso de duración**: una versión principal al año y, en la práctica, parches de seguridad para las dos anteriores, es decir, unos 3 años (seguimiento en [endoflife.date](https://endoflife.date/macos)). |

Una política «LTS» no tiene nada de universal: comprobarla para el lenguaje, el framework y el sistema realmente utilizados, en lugar de suponerla por analogía con Node.js o Ubuntu.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de software, Responsable de calidad

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) coinciden con este criterio en la ficha [**«{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), criterio de éxito «{{< lang en >}}Maintaining compatibility{{< /lang >}}»:

- «{{< lang en >}}Clearly explain whether updates are major changes that may affect performance or smaller updates that fix issues or improve security{{< /lang >}}»: es el primer punto de los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle), el registro de cambios que separa correcciones y evoluciones;
- «{{< lang en >}}Maintain compatibility for as long as reasonably possible{{< /lang >}}»: es el segundo punto, unas evoluciones que no impiden que el servicio funcione durante el periodo de mantenimiento de los sistemas admitidos.

Las WSG no piden ni la instalación disociada de los parches ni versiones con soporte largo.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No aplicable»**, sin más justificación. Sin embargo, la casilla «Aplicabilidad» solo prevé esta exclusión para un servicio que no ofrece actualizaciones evolutivas, y la declaración no dice que FACE ya no las reciba. La [«Puesta en práctica»](#rgesn-mise-en-oeuvre) solo indica que el criterio afecta «más raramente» a un servicio destinado a los usuarios finales. Para un servicio web, la instalación disociada apenas tiene sentido, ya que el navegador siempre carga la última versión. En cambio, el primer punto de los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) sigue siendo aplicable: un registro de cambios que indique, para cada versión, si se trata de una corrección o de una evolución.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software, Responsable de calidad

- el [criterio 3.4](../3-4_mises-a-jour-correctives/) (actualizaciones correctivas de los equipos): el periodo durante el cual se proporcionan los parches;
- el [criterio 3.6](../3-6_mises-a-jour-incrementielles/) (actualizaciones incrementales): unas actualizaciones que solo transfieren lo que cambia;
- el [criterio 2.4](../../specifications/2-4_anciennes-versions-os/) (versiones antiguas de sistemas operativos y navegadores): un parche separado se puede seguir instalando en una versión antigua.

{{% /tab %}}
{{< /tabs >}}
