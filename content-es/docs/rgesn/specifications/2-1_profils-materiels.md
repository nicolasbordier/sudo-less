---
weight: 100
title: "2.1 - Perfiles de equipos"
description: "Criterio 2.1 del RGESN: por qué y cómo definir los perfiles de equipos admitidos por un servicio digital, dando preferencia a la compatibilidad con los equipos antiguos."
icon: "devices"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Ha definido el servicio digital la lista de perfiles de equipos que los usuarios podrán emplear para acceder a él?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.1 |
| **Fase** | Exploración |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable de TI, Responsable de RSE/sostenibilidad digital, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.1/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Un servicio digital que solo aproveche **recursos técnicos de última generación** puede llevar a los usuarios a **renovar sus equipos** para acceder a él (**obsolescencia del hardware**). Así, algunos usos pueden verse limitados por los dispositivos de los usuarios. Para permitir una elección más amplia de equipos, incluso antiguos, y limitar la renovación del hardware, es importante **conocer los perfiles de equipos** que los usuarios podrán emplear, hoy y mañana: velocidad mínima de la conexión a internet, tamaño de pantalla, velocidad del microprocesador, número de GB de memoria RAM, pantalla táctil o no, smartphone, tableta, ordenador portátil, ordenador de sobremesa, etc.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

**Definir el perfil de los equipos admitidos**, garantizando la compatibilidad con equipos **lo más antiguos posible**, para evitar cualquier obsolescencia del hardware.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se **valida** si el perfil de los equipos admitidos por el servicio se establece de forma que se dé **preferencia a equipos lo más antiguos posible** y si el perfil mínimo de hardware se **muestra en la declaración de ecodiseño** del servicio.

Si algunas funcionalidades requieren una versión más reciente, **indicar las versiones mínimas** con y sin compatibilidad con estas funcionalidades.

Conviene también indicar los **posibles cambios futuros** en la configuración mínima de hardware.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de TI, Desarrollador

**1. Inventariar los equipos reales del público objetivo** definido en el [criterio 1.2](../../strategie/1-2_cibles-utilisatrices/). La fuente depende del servicio:

- **servicio interno**: el inventario del parque que mantiene el departamento de TI, con GLPI por ejemplo ([criterio 2.7](../2-7_maintenance-decommissionnement/#complement-cartographie-des-dependances)), da el modelo exacto del equipo más antiguo;
- **servicio existente abierto al público**: los informes de la herramienta de analítica web de los últimos doce meses (tipo y modelo de dispositivo, sistema, navegador, resolución), teniendo en cuenta el sesgo del superviviente descrito en la pestaña [«Herramientas de prueba» del criterio 2.2](../2-2_anciens-terminaux/#complement-outils-de-test);
- **nuevo servicio**: las entrevistas del criterio 1.2 y, en Francia, el [Baromètre du numérique](#sources-arcep-barometre-du-numerique).

**2. Elegir el dispositivo de referencia**: el más antiguo que el servicio se compromete a hacer funcionar, y no la máquina del equipo de desarrollo. Anotar su año de lanzamiento y deducir después el resto del perfil. En el iPhone, Safari se actualiza con iOS: la última versión de iOS que recibe un modelo fija también la versión de su navegador.

**3. Escribir el perfil**, para cada una de las dimensiones que cita el objetivo del criterio. Por ejemplo, para un servicio ficticio:

| Dimensión | Perfil mínimo | De dónde sale el valor |
|---|---|---|
| Tipo de dispositivo | smartphone, tableta, ordenador; pantalla táctil o ratón | público objetivo del criterio 1.2 |
| Antigüedad | dispositivos lanzados en 2017 o después | inventario de la etapa 1 |
| Sistema y navegador | Android 8, iOS 15, Windows 10, y sus navegadores | [criterio 2.4](../2-4_anciennes-versions-os/) |
| Procesador y memoria | los del dispositivo de referencia, por ejemplo 2 GB de RAM | ficha técnica del dispositivo |
| Pantalla | 320 px CSS de ancho, la anchura del [criterio RGAA 10.11](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.11) (norma francesa de accesibilidad) | [criterio 2.5](../2-5_terminaux-affichage/) |
| Conexión | velocidad y latencia mínimas | [criterio 2.3](../2-3_connexion-bas-debit/) |

**4. Conseguir el dispositivo de referencia** para las pruebas del [criterio 2.2](../2-2_anciens-terminaux/), cuya pestaña [«Herramientas de prueba»](../2-2_anciens-terminaux/#complement-outils-de-test) indica dónde encontrar un equipo reutilizado.

**5. Documentar** en la declaración de ecodiseño, como pide el medio de prueba:

- el perfil mínimo;
- las funcionalidades que exigen más, con su versión mínima, por ejemplo «la videoconferencia requiere Android 10»;
- los cambios previstos: en qué fecha cambiará el perfil mínimo y cómo se avisará a los usuarios.

Revisar este perfil en cada revisión del [criterio 1.4](../../strategie/1-4_revue-ecoconception/), en lugar de dejar que suba con las actualizaciones de las dependencias.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de TI, Responsable de RSE/sostenibilidad digital

El criterio 2.1 del RGESN coincide con la [recomendación n.º 5 de la familia Especificaciones](https://gr491.isit-europe.org/en/?famille=specifications&num_reco=5) del [GR491](https://gr491.isit-europe.org/en/) (INR): «Preparar el seguimiento del ciclo de vida del proyecto y de los indicadores de rendimiento / beneficio de la tecnología digital responsable». Lleva las preguntas más allá de la definición inicial del perfil de hardware:

- **Estado de la situación**: ¿se evalúan los equipos actuales de los usuarios?
- **Impacto de las actualizaciones**: ¿se evalúa la gestión de los impactos de las actualizaciones de software en la obsolescencia de los equipos?
- **Vida útil prevista**: ¿tiene el producto una vida útil determinada como objetivo?

{{% /tab %}}

{{% tab tabName="ARCEP - Baromètre du numérique" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Desarrollador

Para basar el perfil en el parque real y no en los últimos modelos, el [Baromètre du numérique](https://www.arcep.fr/cartes-et-donnees/nos-publications-chiffrees/barometre-du-numerique/le-barometre-du-numerique-edition-2026.html) (en francés; Arcep, Arcom, CGE y ANCT, encuesta del CRÉDOC a 4145 personas, edición de febrero de 2026) da el equipamiento de la población francesa en 2025:

- el 91 % de los mayores de 12 años tiene un smartphone, pero los mayores de 70 años siguen siendo los menos equipados (73 %), al igual que los jubilados (79 %);
- el 20 % de la población ha comprado un smartphone de segunda mano o reacondicionado, una tasa estable desde 2022;
- el 38 % ha hecho reparar al menos un equipo digital en los últimos tres años.

Un perfil basado en el hardware del equipo de proyecto excluye en primer lugar estos dispositivos de segunda mano, reparados o conservados mucho tiempo. En otros países, buscar la encuesta equivalente.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de TI, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) piden, en [**«{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), documentar los dispositivos, sistemas y navegadores admitidos, con sus rangos de versiones («{{< lang en >}}Document supported devices, operating systems, and browsers, including version ranges{{< /lang >}}»), y revisar esta lista con cada nueva versión. Es el perfil mínimo que el criterio 2.1 pide mostrar en la declaración de ecodiseño.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) publica un perfil completo. Su producto, «destinado a profesionales en situación ofimática estándar», requiere un procesador de 2 núcleos a 2 GHz, 4 GB de memoria RAM y una pantalla de 1200 × 800, y la declaración precisa que «la visualización no está adaptada a los smartphones». Da también las versiones mínimas de navegadores, Firefox 109, Chromium 110 y Safari 14.1, probadas «ya sea en directo, ya sea mediante emulación/virtualización». Sin embargo, este perfil contradice la línea 2.5 de la misma declaración: a 1200 × 800, el componente «Notes» se sale de la ventana y solo se muestra correctamente a partir de unos 1760 píxeles (véanse los [«Casos prácticos»](../2-5_terminaux-affichage/#plus-loin-retours-dexperience) del criterio 2.5). Un perfil mínimo solo vale si se ha probado.

[SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (polo ministerial de Ecología), también una aplicación web, publica un perfil móvil: «**Dispositivo móvil Android 6.0 o superior (dispositivos móviles de 2015 o posteriores)**» y «**Dispositivo móvil iOS 10.3 o superior (dispositivos de 2012 o posteriores)**». Dar a la vez la versión del sistema y el año de los dispositivos permite elegir el dispositivo de prueba del [criterio 2.2](../2-2_anciens-terminaux/).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de TI, Desarrollador

- el [criterio 1.2](../../strategie/1-2_cibles-utilisatrices/) (público objetivo): los perfiles de equipos se deducen del público objetivo;
- el [criterio 2.2](../2-2_anciens-terminaux/) (dispositivos antiguos): el perfil más antiguo fija lo que hay que probar;
- el [criterio 2.3](../2-3_connexion-bas-debit/) (conexión de baja velocidad): el perfil de conexión, junto al perfil de equipo;
- el [criterio 2.4](../2-4_anciennes-versions-os/) (versiones antiguas de sistemas operativos y navegadores): las versiones de software de estos equipos;
- el [criterio 2.5](../2-5_terminaux-affichage/) (dispositivos de visualización): los tamaños de pantalla de estos equipos.

{{% /tab %}}
{{< /tabs >}}
