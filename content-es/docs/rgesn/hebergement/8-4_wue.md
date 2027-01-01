---
weight: 400
title: "8.4 - WUE del alojamiento"
description: "Criterio 8.4 del RGESN: obtener el WUE real del centro que aloja el servicio, saber leerlo junto con el PUE y el tipo de refrigeración, y tener en cuenta el estrés hídrico local."
icon: "water_drop"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un alojamiento cuyo WUE (Water Usage Effectiveness) está minimizado?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.4 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no utiliza alojamiento |
| **Perfiles implicados** | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Conocer el WUE* del alojamiento, indicador que a menudo se tiene poco en cuenta, y reducir o limitar el consumo de agua necesario para la refrigeración de los servidores. Evitar el estrés hídrico (es decir, la escasez de agua potable). El estrés hídrico local puede tenerse también en cuenta: un WUE elevado en una zona sin estrés hídrico será menos problemático.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Seleccionar un proveedor de alojamiento que indique su WUE y la metodología utilizada para medirlo, basada en estándares reconocidos internacionalmente (por ejemplo, ISO/IEC 30134). Este indicador es un ratio entre la cantidad de agua consumida y la energía total utilizada por el centro de datos. Se mide en L/kWh. En los alojamientos en actividad desde hace más de dos años, el WUE deberá medirse, si es posible, según su valor llamado «real» y no «{{< lang en >}}by design{{< /lang >}}», sobre la base de una metodología que se refiera a normas y estándares reconocidos internacionalmente (por ejemplo, normas ISO).

Nota: Actualmente hay pocos o ningún dato abierto sobre el estrés hídrico local. Como ocurre con el PUE, mejorar este indicador puede degradar otros indicadores, sin que ello reduzca ni el impacto global ni el consumo de energía, de ahí el interés de seguir varios indicadores (consumo de energía, consumo de agua, política de gestión del hardware, etc.).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el proveedor de alojamiento del servicio digital demuestra que aplica un enfoque de minimización de su consumo de agua siguiendo los indicadores pertinentes, en particular su WUE. Puede fijarse como objetivo un WUE inferior o igual a 0,4 L/kWh (calcular en valor real si es posible y, si no, considerar el WUE {{< lang en >}}by design{{< /lang >}}, en particular en los centros de datos que llevan en actividad menos de dos años; el criterio debe, por tanto, volver a evaluarse pasado este plazo de dos años de actividad de las instalaciones).

La metodología de cálculo y el tipo de WUE calculado, real o {{< lang en >}}by design{{< /lang >}}, se precisan junto con el valor comunicado. Si es posible, hay que facilitar un enlace o justificante que incluya el WUE del alojamiento en la declaración de ecodiseño del servicio.

- El consumo de agua está todavía relativamente poco documentado en el momento de la redacción del presente marco. Convendrá, por tanto, tener en cuenta las especificidades técnicas y las posibles evoluciones reglamentarias en curso en la apreciación de este criterio, en particular en lo relativo al objetivo cuantificado del WUE.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de compras, Responsable de alojamiento

**1. Pedir el WUE real del centro** que aloja el servicio, con su método, su periodo, su denominador (energía informática o total) y el agua contabilizada, extraída o consumida (véase la pestaña [«Interpretar un WUE»](#complement-lire-un-wue)). Como en el caso del PUE, un centro de datos de 500 kW de potencia informática o más publica cada año sus datos, a más tardar el 15 de mayo (véase la pestaña «Lo que exige la ley» del [criterio 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**2. Preguntar el tipo de refrigeración** y el origen del agua: red de agua potable, pozo, agua de lluvia o agua industrial.

**3. Comparar con el objetivo de 0,4 L/kWh** y con la media francesa de 0,25 L/kWh IT, teniendo en cuenta el PUE del mismo centro ([criterio 8.3](../8-3_pue/)) y el estrés hídrico local.

**4. Documentar** en la declaración de ecodiseño: el valor, real o «{{< lang en >}}by design{{< /lang >}}», el método, el periodo y el enlace a la publicación del proveedor de alojamiento. Si no se hace un seguimiento del WUE, escribirlo, con la fecha en la que el proveedor de alojamiento prevé publicarlo.

{{% /tab %}}

{{% tab tabName="Interpretar un WUE" id="Lire un WUE" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de RSE/sostenibilidad digital

**El denominador es la energía informática.** El RGESN describe el WUE como un ratio con «la energía total utilizada por el centro de datos». La norma ISO/IEC 30134-9 lo define con la energía de los **equipos informáticos**, como el PUE: de hecho, OVHcloud [publica el suyo](https://corporate.ovhcloud.com/en/newsroom/press-kit/sustainability/) en «L/kWh IT». Para un mismo centro, el WUE es, por tanto, más alto con la norma, en la proporción del PUE.

**Agua extraída o agua consumida.** Un centro de datos extrae agua, vierte una parte y consume el resto, sobre todo por evaporación en la refrigeración. Según el [artículo de Hubblo sobre la huella hídrica de los centros de datos](https://hubblo.org/articles/data-center-water-consumption-assessment/) (27 de agosto de 2026), es el agua evaporada la que mide el consumo, y las condiciones del vertido siguen siendo poco conocidas. Un valor publicado puede referirse a una u otra: hay que preguntar a cuál.

**El WUE solo contabiliza el agua del centro.** La mayoría de los WUE publicados son WUE «de emplazamiento». Ignoran el agua consumida para producir la electricidad, que la norma ISO/IEC 30134-9 contabiliza en su nivel 3 (WUE «de fuente») y que a menudo es varias veces mayor, según Hubblo. Ignoran también el agua de la fabricación del edificio y de los equipos. En el análisis del ciclo de vida de un centro de datos de Data4 (véase el [criterio 8.1](../8-1_demarche-hebergeur/#complement-empreinte-complete)), el consumo directo pesa menos del 0,1 % del impacto en el recurso hídrico; la explotación (sobre todo la producción de electricidad), el 57 %, y la fabricación de los materiales y equipos, el 35 %.

**El WUE depende de la refrigeración.** Una refrigeración por evaporación (adiabática) consume agua a cambio de menos electricidad: mejora el PUE y empeora el WUE. Una refrigeración por aire seco o en circuito cerrado consume poca agua, pero más electricidad. Los dos indicadores se leen, por tanto, juntos. Las torres de refrigeración, muy utilizadas en Estados Unidos, son poco frecuentes en Francia, donde están sujetas al régimen de instalaciones clasificadas para la protección del medio ambiente (epígrafe 2921).

**Una referencia: 0,25 L/kWh IT en Francia.** El [primer informe técnico de la Comisión Europea](https://op.europa.eu/es/publication-detail/-/publication/83be4c3e-5c79-11f0-a9d0-01aa75ed71a1) (julio de 2025) analiza los datos declarados en 2024 en virtud de la Directiva relativa a la eficiencia energética por cerca de la mitad de los centros de datos franceses. Da para Francia un WUE medio de 0,25 L/kWh IT, ponderado por la energía, que solo contabiliza el agua del centro. La media varía con el tamaño: 0,04 de 100 a 500 kW, 0,43 de 500 kW a 1 MW, 0,34 por encima de 10 MW.

**El mismo proveedor de alojamiento puede tener centros muy diferentes.** Los [indicadores de 2025 de OVHcloud](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf) dan un WUE de grupo de 0,34 L/kWh, por debajo del objetivo del RGESN, pero de 0,18 (Erith, Reino Unido) a 1,31 L/kWh según los centros:

| Centro | WUE (L/kWh IT) |
|---|---:|
| Gravelines | 0,20 |
| Roubaix | 0,29 |
| Estrasburgo | 0,39 |
| Beauharnois (Canadá) | 0,86 |
| Hillsboro (Estados Unidos) | 1,31 |

**El lugar cuenta.** Un mismo WUE pesa más allí donde falta el agua. El RGESN señala que hay «pocos o ningún dato abierto» sobre el estrés hídrico local: el atlas Aqueduct del World Resources Institute da una estimación por cuenca hidrográfica, que conviene pedir al proveedor de alojamiento que confirme para su centro.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de RSE/sostenibilidad digital

La [recomendación n.º 1 de la familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=1) del [GR491](https://gr491.isit-europe.org/en/) (INR) examina el agua desde varios ángulos:

- [«¿Está disponible el WUE (Water Usage Effectivness)?»](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-the-total-water-consumed-by-the-data-80eb08), con prioridad **High** y un umbral de **1 L/kWh**, dos veces y media menos exigente que los 0,4 L/kWh del RGESN;
- [«¿Procede el agua utilizada de una fuente distinta de la red de agua potable?»](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-there-is-no-unnecessary-water-treatment-required-873ae8): refrigerar con agua potable es tratarla para nada;
- dos consejos sobre los acuíferos y la calidad del agua vertida.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de RSE/sostenibilidad digital

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula al 8.4 la ficha [**RWEB 0096: «Elegir un proveedor de alojamiento web "eco-responsable"»**](https://rweb.greenit.fr/es/fiches/RWEB_0096-elegir-un-proveedor-de-alojamiento-web-eco-responsable). Cuenta el WUE entre los indicadores de eficiencia del centro de datos, junto con el PUE y el CUE, pero no le fija ningún umbral.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) piden, en el criterio de éxito «{{< lang en >}}Provider selection{{< /lang >}}» de la ficha [**«{{< lang en >}}Use sustainable hosting{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), dar preferencia a los proveedores de alojamiento que publican su WUE. No fijan ningún umbral.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 13 de diciembre de 2026.

| Sitio | Declaración | WUE declarado |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No validado | «Desconocido» |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En curso de validación | «El WUE depende de los proveedores de centros de datos de Ecritel» |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No validado | «Hay estudios en curso para evaluar el WUE y minimizarlo.» |

**Ninguno de los tres servicios conoce el WUE de su alojamiento.** El RGESN lo anunciaba: el consumo de agua está «todavía relativamente poco documentado».

**DiaLog** se apoya en la [página sobre el RGESN de Scalingo](https://doc.scalingo.com/compliance/rgesn), donde «no se hace un seguimiento» del WUE, que «podrá constituir, no obstante, una vía de mejora para el año 2023». La página no se ha actualizado desde el 26 de mayo de 2023.

Para estos tres servicios, la ley de 2025 aporta una fuente: si sus centros de datos alcanzan 500 kW de potencia informática, el explotador publica ahora cada año su consumo de agua (véase el [criterio 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de alojamiento

- el [criterio 8.3](../8-3_pue/) (PUE): debe leerse junto con el WUE, porque la refrigeración los hace variar en sentido inverso;
- el [criterio 8.1](../8-1_demarche-hebergeur/) (compromiso del proveedor de alojamiento): el consumo de agua es uno de los cuatro indicadores que el proveedor de alojamiento debe seguir;
- el [criterio 8.6](../8-6_localisation/) (localización): el estrés hídrico depende del lugar del centro de datos.

{{% /tab %}}
{{< /tabs >}}
