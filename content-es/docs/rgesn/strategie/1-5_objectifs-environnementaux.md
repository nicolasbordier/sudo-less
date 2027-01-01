---
weight: 500
title: "1.5 - Objetivos ambientales"
description: "Criterio 1.5 del RGESN: cómo evaluar la huella ambiental de un servicio digital y fijarse objetivos de reducción cifrados y seguidos a lo largo del tiempo."
icon: "target"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## ¿Se ha fijado el servicio digital objetivos de reducción o de limitación de sus propios impactos ambientales?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.5 |
| **Fase** | Exploración |
| **Prioridad** | Prioritario |
| **Dificultad** | Alta |
| **Aplicabilidad** | Aplicable a todos los servicios |
| **Perfiles implicados** | Responsable de RSE/sostenibilidad digital, Responsable del proyecto |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.5/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Conocer y reducir la huella ambiental del servicio digital. Esto implica tener una visión global de las consecuencias del servicio digital, en **cada fase** (inicio, uso, fin) e integrando los impactos ambientales de los **equipos utilizados**, tanto en la **producción** como en **el uso de este servicio digital**.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Definir los indicadores ambientales que se van a seguir, si es posible tras un diagnóstico basado en una metodología de **análisis del ciclo de vida** (ACV) multicriterio, con el fin de identificar los indicadores que permitan documentar la mayor parte de la huella ambiental del servicio o de la organización (consultar las [metodologías](https://eplca.jrc.ec.europa.eu/EnvironmentalFootprint.html) «{{< lang en >}}Product Environmental Footprint{{< /lang >}}» y «{{< lang en >}}Organisation Environmental Footprint{{< /lang >}}» de la Comisión Europea, o las normas [ISO 14040](https://www.iso.org/standard/37456.html) e [ISO 14044](https://www.iso.org/standard/38498.html)). Los indicadores de impacto ambiental que deben considerarse prioritariamente –en función de los datos disponibles– son el consumo de energía primaria, las emisiones de gases de efecto invernadero (GEI), el consumo de agua azul (es decir, el consumo directo de aguas superficiales o subterráneas) y el agotamiento de los recursos abióticos (al menos metales y minerales). El alcance del análisis del ciclo de vida puede ampliarse, por ejemplo, teniendo en cuenta los medios de producción: impactos ambientales de los equipos de diseño, servicios en línea utilizados (entorno de pruebas, de control de calidad (QA)...), desplazamientos de los equipos, etc.

Fijar los objetivos de reducción de la huella ambiental del servicio digital (a corto, medio o largo plazo) en relación con el número de usuarios previsto.

Los indicadores seguidos deben referirse prioritariamente a:

- el consumo de energía primaria
- las emisiones de GEI
- el consumo de agua azul
- el agotamiento de los recursos abióticos.

Según el contexto, conviene precisar si se trata de indicadores en valor absoluto (kg CO2e) o relativo (kg CO2e / usuario).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Se han identificado **indicadores** para documentar la huella ambiental del servicio digital. Si la disponibilidad de los datos lo permite, estos indicadores deberán basarse en la metodología ACV. Al revisar el documento, las siguientes preguntas requieren una atención especial:

- ¿Cuáles son los indicadores definidos? Como mínimo, deberán integrarse los indicadores prioritarios mencionados en la parte de puesta en práctica.
- ¿Cómo se siguen estos indicadores?
- ¿Están publicados/abiertos y, en caso afirmativo, dónde?
- ¿Es accesible públicamente la metodología de evaluación de los indicadores seguidos?

¿Cuál es el ritmo de evaluación? Además, se fijan **objetivos de reducción de los impactos ambientales** para el servicio en el marco de los indicadores ambientales seguidos. Estos se refieren al menos al consumo de energía primaria, las emisiones de GEI y el consumo de agua y de recursos abióticos (metal/mineral). Estos objetivos pueden inscribirse en una trayectoria fijada a nivel del sistema o de la organización. Para algunos retos ambientales, como el clima, las trayectorias deberían estar alineadas con el Acuerdo de París (basándose, por ejemplo, en los marcos de la iniciativa Science Based Targets (SBTi) o en la recomendación ITU-T L.1470).

El **criterio se valida** si la huella ambiental del servicio se ha **evaluado** –con una metodología reconocida, si es posible un ACV (multicriterio) que evalúe los impactos del servicio en todo su ciclo de vida– y si el servicio **se ha fijado objetivos** de reducción de impacto. Estos elementos deben ser objeto de un **seguimiento periódico** y constar en un documento público y auditable, por ejemplo la **declaración de ecodiseño** del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable del proyecto

**1. Elegir la unidad y el alcance.** Cada indicador se sigue en valor absoluto (al año) y en valor relativo (por usuario o por visita), como precisa la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio. El alcance cubre la fabricación y el uso del alojamiento, de la red y de los dispositivos.

**2. Estimar el alojamiento** con la [API de Boavizta](https://api.boavizta.org/), que calcula mediante análisis del ciclo de vida tres de los cuatro indicadores prioritarios. Para una instancia de Scaleway situada en Francia, utilizada al 30 %, durante un año (8760 horas):

```sh
curl -s -X POST 'https://api.boavizta.org/v1/cloud/instance?verbose=false&duration=8760&criteria=gwp&criteria=pe&criteria=adpe' \
  -H 'Content-Type: application/json' \
  -d '{"provider": "scaleway", "instance_type": "pop2-2c-8g", "usage": {"usage_location": "FRA", "time_workload": 30}}'
```

| Indicador | Fabricación | Uso |
|---|---:|---:|
| Emisiones de GEI (`gwp`) | 3,4 kg CO2e | 2,8 kg CO2e |
| Energía primaria (`pe`) | 44 MJ | 690 MJ |
| Recursos minerales y metálicos (`adpe`) | 9,8 × 10⁻⁵ kg Sb eq. | 3 × 10⁻⁶ kg Sb eq. |

Probado el 1 de noviembre de 2026 (API versión 2.5.0). La API cuenta la electricidad francesa a 98 gCO2e/kWh, un valor de 2021. El uso se recalcula aquí con 46 g, el valor de 2025 de la Base Empreinte de la ADEME para la combinación media consumida, incluidas las fases previas ([recogido por Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone), en francés): la instancia consume 61 kWh al año (campo `avg_power` con `verbose=true`). Para una instancia en la nube, la API ignora el factor indicado en `usage.elec_factors`; para un servidor o un dispositivo, basta con `"elec_factors": {"gwp": 0.0461}`. El agua no está cubierta: el indicador `wu` no se calcula para el uso, y su valor de fabricación, obtenido de datos genéricos, es negativo. La calculadora de Scaleway, citada en la pestaña [«Infraestructura / Arquitectura»](../1-4_revue-ecoconception/#complement-infrastructure-architecture) del criterio 1.4, sí da el agua.

**3. Completar con los dispositivos y la red.** La API cubre también los dispositivos (`/v1/terminal/laptop`, `/v1/terminal/smartphone`…), con los datos genéricos de la Base IMPACTS de la ADEME, pero sin la energía primaria de fabricación. No cubre la red: el [estudio ADEME-Arcep](https://www.arcep.fr/uploads/tx_gspublication/etude-numerique-environnement-ademe-arcep-volet02-synthese_janv2022.pdf) de 2022 (en francés) da su consumo por GB. Las [reglas de categoría de producto (RCP) de un servicio digital](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) de la ADEME (en francés, versión 2, junio de 2026) fijan, por orden de prioridad, las reglas para atribuir al servicio una parte de su huella. Para un dispositivo, un criterio físico (almacenamiento, potencia de cálculo) prevalece sobre el tiempo de uso en relación con su vida útil. Para la red, la regla de primer rango añade al volumen de datos transportados una parte fija, atribuida según el tiempo de uso del servicio en relación con el de la suscripción; el volumen por sí solo no es más que una regla simplificada. Las RCP imponen también la combinación eléctrica media del país, como el valor de 46 g de la etapa 2, y no cuentan las garantías de origen (pestaña [«RCP de la ADEME»](../../hebergement/8-5_electricite-renouvelable/#sources-rcp-de-lademe) del criterio 8.5).

**4. Fijar una trayectoria cifrada.** Para cada indicador: el valor de partida y su fecha, el objetivo, el plazo y el método. Alinearse con la ITU-T L.1470, es decir, −45 % entre 2020 y 2030 (pestaña [«SBTi & ITU-T L.1470»](#sources-sbti-itu-t-l1470)), equivale a una reducción de alrededor del 6 % al año:

```
reducción anual = 1 − (1 − 0,45)^(1/10) ≈ 5,8 %
```

Los presupuestos técnicos del [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) sirven entonces de hitos, comprobados en cada puesta en producción, entre dos evaluaciones completas.

**5. Documentar** en la declaración de ecodiseño: los valores, la trayectoria y el método, con la herramienta, su versión y las hipótesis (vida útil, tasa de uso, localización). El medio de prueba plantea la pregunta: «¿Es accesible públicamente la metodología de evaluación de los indicadores seguidos?»

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable del proyecto

Cuando no se contempla un ACV como primera opción, la guía de Designers Éthiques propone dos alternativas:

1. **Evaluar** la huella ambiental con una herramienta de medición (véase el [criterio 1.4](../1-4_revue-ecoconception/)).
2. **Fijar un ecopresupuesto** basado en indicadores técnicos, más sencillos de medir que los indicadores ambientales: peso de la página, número de peticiones por página, tiempo de carga, velocidad de red mínima de funcionamiento, versión mínima del sistema operativo o [Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals).

Para un sitio web, la herramienta [PerformanceBudget](https://www.performancebudget.io/) ayuda a fijar estos valores. Para leer con detalle: el capítulo sobre cómo establecer un presupuesto ambiental de la página [«Evaluar y medir»](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/3-assessing-and-measuring).

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable del proyecto

El criterio 1.5 del RGESN se hace eco de la [recomendación n.º 3](https://gr491.isit-europe.org/en/?famille=strategy&num_reco=3) del [GR491](https://gr491.isit-europe.org/en/) (INR): «Determinar y planificar la capacidad de seguir y capitalizar los componentes de tecnología digital responsable de los proyectos». Pregunta, entre otras cosas:

- **Identificación**: ¿están identificados y se siguen los indicadores para medir la eficacia del proceso?
- **Herramientas**: ¿están identificadas las herramientas para medir esta eficacia y se comunican a los equipos?
- **Cobertura**: ¿cubren los indicadores la medición, la evaluación, la gestión, la mejora y el control del nivel de madurez?
- **Horizonte temporal**: ¿está definida la vida útil del proyecto? (un dato necesario para acotar un análisis del ciclo de vida o una trayectoria de reducción)

{{% /tab %}}

{{% tab tabName="SBTi & ITU-T L.1470" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital

Para alinear los objetivos de reducción con una trayectoria climática reconocida en lugar de con un porcentaje arbitrario, merece la pena detallar dos marcos complementarios, ya citados en la ficha RGESN de este criterio:

- La [Science Based Targets initiative (SBTi)](https://sciencebasedtargets.org/) traduce las conclusiones del IPCC en objetivos medibles adaptados a cada sector, sobre la base del GHG Protocol. Una organización presenta su trayectoria de reducción (alcances 1, 2 y 3), que expertos de la SBTi evalúan según criterios científicos estrictos, para comprobar su compatibilidad con una limitación del calentamiento a 1,5 °C.
- La recomendación [ITU-T L.1470](https://www.itu.int/rec/T-REC-L.1470), desarrollada con GeSI, la GSMA y la propia SBTi, adapta este enfoque **específicamente al sector de las TIC**, con trayectorias para los operadores de redes móviles, de redes fijas y de centros de datos: fija un objetivo sectorial de **reducción del 45 % de las emisiones de GEI entre 2020 y 2030** ([UIT, 2020](https://www.itu.int/es/mediacentre/Pages/PR04-2020-ICT-industry-to-reduce-greenhouse-gas-emissions-by-45-percent-by-2030.aspx)). Son los primeros objetivos sectoriales específicos de las TIC validados por la SBTi. La versión vigente data de enero de 2020.

Estos dos marcos son pertinentes sobre todo a escala de una organización o de un gran programa; para un único servicio, sirven más de **punto de referencia** (un servicio digital aislado difícilmente puede obtener una validación individual de la SBTi) que de objetivo directamente aplicable.

Además, solo se refieren al clima. Los demás indicadores prioritarios merecen sus propios objetivos. Según el [análisis del ciclo de vida del sector digital europeo de GreenIT.fr (PDF, 2021)](https://www.greenit.fr/wp-content/uploads/2021/12/EU-Study-LCA-7-DEC-EN.pdf), con datos de 2019, lo digital ocupa el 40,7 % de la parte de los límites planetarios que corresponde a la UE para el clima, y el 39,3 % para los recursos minerales y metálicos. Estos recursos se consumen sobre todo en la fabricación de los dispositivos: un objetivo limitado al clima corre el riesgo de trasladar el impacto a ellos.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable del proyecto

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C reparten este criterio en tres recomendaciones:

- [**«{{< lang en >}}Calculate the environmental impact{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#calculate-the-environmental-impact): realizar un análisis del ciclo de vida por unidad funcional, comparar el impacto del servicio con el de alternativas comparables y contar el impacto de las herramientas y los servicios de terceros utilizados;
- [**«{{< lang en >}}Define clear organizational sustainability goals and metrics{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#define-clear-organizational-sustainability-goals-and-metrics): publicar objetivos medibles e informar de los avances;
- [**«{{< lang en >}}Define performance, environmental, and human budgets{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#define-performance-environmental-and-human-budgets): presupuestos que cubran todo el ciclo de vida, de la creación a la retirada, una medición de partida y avances demostrados («{{< lang en >}}Require that improvement claims are supported by evidence{{< /lang >}}»).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

En la práctica, las declaraciones de ecodiseño publicadas por los servicios públicos digitales franceses recurren más a menudo a **presupuestos técnicos indirectos** (opción 2 de la pestaña [«Designers Éthiques»](#sources-designers-ethiques)) que a un ACV multicriterio completo:

- El [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) fija un presupuesto técnico preciso, con el criterio marcado como «Validado»: no más de 3 segundos de carga de una página (medido en un Samsung Galaxy S10, wifi), no más de 750 KB de datos transferidos en la primera carga y no más de 30 peticiones por página. En el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/), añade umbrales de regresión más amplios (1 MB, 50 peticiones) para detectar una deriva antes de que sea crítica.
- [Alt Impact](https://altimpact.fr/ecoconception-du-site/) (sitio de la ADEME) combina un presupuesto técnico con herramientas de medición concretas y objetivos cifrados: [Fruggr](https://www.fruggr.io/en/) (Digital4Better), evaluado al final de cada sprint con un objetivo de 80/100, Lighthouse (Google), con un objetivo del 90 % en cada página, y un presupuesto de 5 MB / 50 peticiones como máximo por página: un ejemplo poco frecuente que documenta a la vez la herramienta de medición utilizada y su frecuencia de evaluación (en cada sprint, no solo en el lanzamiento).
- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr) marca el criterio como **«No validado»**: estimó su huella con GreenIT-Analysis, sin objetivo de reducción. En cambio, fija un **presupuesto por pantalla** en el criterio 6.1 (900 KB y 40 peticiones como máximo) y un **objetivo de puntuación RGESN**: del 71 % en marzo de 2025 al 80 % en junio de 2026. Estos objetivos de medios no sustituyen un objetivo de reducción de los propios impactos.
- [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (polo ministerial de Ecología) sigue la misma lógica de presupuesto técnico (2 MB de transferencia de red comprimida por página, 120 peticiones y 5 nombres de dominio como máximo) y publica una página dedicada a la evolución de su impacto ecológico a lo largo del tiempo, pero sin ningún objetivo cifrado de reducción publicado.

Este contraste ilustra un límite práctico del criterio 1.5: seguir un **presupuesto técnico a lo largo del tiempo** es hoy más habitual y accesible que publicar una trayectoria alineada con indicadores de ACV (SBTi, ITU-T L.1470). Sin embargo, los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) piden objetivos de reducción que abarquen al menos la energía primaria, las emisiones de GEI, el agua y los recursos abióticos. Un presupuesto técnico sirve de hito entre dos evaluaciones, como en la etapa 4 de la [«Puesta en práctica»](#complement-mise-en-oeuvre), sin sustituir estos objetivos.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable del proyecto

- el [criterio 1.1](../1-1_evaluation-utilite/) (evaluación de la utilidad): la situación de partida de los objetivos;
- el [criterio 1.4](../1-4_revue-ecoconception/) (revisión de ecodiseño): el seguimiento de los objetivos a lo largo del tiempo;
- el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/) (peso y peticiones por pantalla): un objetivo cifrado, comprobable en cada pantalla;
- el [criterio 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (proveedores): los objetivos del servicio se extienden a los proveedores.

{{% /tab %}}
{{< /tabs >}}
