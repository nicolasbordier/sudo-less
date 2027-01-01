---
weight: 300
title: "8.3 - PUE del alojamiento"
description: "Criterio 8.3 del RGESN: obtener el PUE real del centro de datos que aloja el servicio, con su método, su categoría y su periodo, y comprobar que es inferior a 1,5."
icon: "bolt"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un alojamiento cuyo PUE (Power Usage Effectiveness) está minimizado?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.3 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no utiliza alojamiento |
| **Perfiles implicados** | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Se trata de conocer el PUE del alojamiento y favorecer la reducción del consumo de energía necesario para el buen funcionamiento y la refrigeración de los servidores necesarios para el alojamiento.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Se recomienda tener en cuenta el PUE del centro de datos en la elección de la solución de alojamiento. En los alojamientos en actividad desde hace más de dos años, el PUE deberá medirse según su valor llamado «real» y no «{{< lang en >}}by design{{< /lang >}}», sobre la base de una metodología que se refiera a normas y estándares reconocidos internacionalmente (por ejemplo, normas ISO).

Seleccionar un proveedor de alojamiento que indique su PUE y la estrategia aplicada para reducirlo. La comunicación de este indicador se acompaña de la comunicación de la metodología utilizada para medirlo, basada en estándares reconocidos internacionalmente (por ejemplo, ISO/IEC 30134), y en particular del tipo de PUE que se mide (tipo 1, 2 o 3).

El PUE es un indicador de eficiencia energética que consiste en un ratio entre la energía total consumida por el conjunto del centro de explotación (con, entre otros, la refrigeración, el tratamiento de aire, los SAI...) y la parte que consumen efectivamente los sistemas informáticos que explota este centro (servidores, almacenamiento, red). Un PUE cercano a 1 indica un excelente desempeño energético del centro de datos. Por lo general, se constata un PUE de 1,1 en los hyperscalers y de 2 en los centros de datos más antiguos. Sin embargo, mejorar este indicador puede degradar otros indicadores, sin que ello reduzca ni el impacto global ni el consumo de energía; de ahí el interés de seguir varios indicadores (consumo de energía, consumo de agua, política de gestión del hardware, etc. Véase el criterio 8.1).

Nota: Los centros de datos más recientes todavía no tienen la tasa de ocupación suficiente para que el PUE real sea el indicador apropiado. Así, por debajo de dos años de actividad, el PUE {{< lang en >}}by design{{< /lang >}} es un mejor indicador de referencia, pero en ese caso únicamente para evitar los riesgos de obsolescencia.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

¿Cuál es el PUE del proveedor de alojamiento del servicio digital? Comprobar que el proveedor de alojamiento del servicio digital publica este indicador de desempeño energético. Para validar el criterio, hay que elegir un proveedor de alojamiento con un PUE inferior a 1,5 en valor real (o un PUE {{< lang en >}}by design{{< /lang >}} inferior o igual a 1,3 si las instalaciones del proveedor de alojamiento entraron en actividad hace menos de dos años; en consecuencia, el criterio deberá volver a evaluarse pasado este plazo de dos años de actividad de las instalaciones).

Si es posible, facilitar un enlace o justificante que incluya el PUE del alojamiento en la declaración de ecodiseño del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de compras, Responsable de alojamiento

**1. Identificar el centro de datos** que aloja el servicio, al final de la cadena de alojamiento ([criterio 8.1](../8-1_demarche-hebergeur/)). Una plataforma puede apoyarse en varios centros, cada uno con su PUE.

**2. Pedir el PUE real de este centro**, con los cinco puntos de la pestaña [«Interpretar un PUE»](#complement-lire-un-pue). Un centro de datos de 500 kW de potencia informática o más publica cada año, a más tardar el 15 de mayo, los datos de su PUE (véase la pestaña «Lo que exige la ley» del [criterio 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**3. Comparar con el umbral**: menos de 1,5 en valor real. En un centro reciente, 1,3 como máximo «{{< lang en >}}by design{{< /lang >}}», con una fecha de reevaluación dos años después de la puesta en servicio.

**4. Elegir la oferta o la región.** Cuando un proveedor de alojamiento publica un PUE por centro, la región del servicio puede elegirse en consecuencia.

**5. Documentar** en la declaración de ecodiseño: el valor, el centro, el periodo, la categoría, la verificación, en su caso, y el enlace a la publicación del proveedor de alojamiento.

{{% /tab %}}

{{% tab tabName="Interpretar un PUE" id="Lire un PUE" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de RSE/sostenibilidad digital

Un PUE de 1,5 significa que, por cada 1 kWh que consumen los servidores, el centro de datos consume 0,5 más en refrigeración, SAI e iluminación. Antes de comparar dos valores, comprobar cinco puntos:

| Punto | Por qué |
|---|---|
| **Real o «{{< lang en >}}by design{{< /lang >}}»** | El valor de diseño es un objetivo. El RGESN solo acepta un PUE real a partir de los dos años de actividad |
| **Periodo** | El PUE se calcula con la energía de un año entero: un valor instantáneo, medido un día frío, es mejor de lo que será en verano |
| **Categoría** | La norma ISO/IEC 30134-2 distingue tres categorías, según el lugar en el que se mide la energía informática: a la salida del SAI (1), a la salida de la distribución eléctrica (2) o a la entrada de los equipos (3). Cuanto más alta es la categoría, más precisa es la medición |
| **Alcance** | Una media de grupo o «ponderada» mezcla centros diferentes. Hace falta el PUE del centro que aloja el servicio |
| **Verificación** | Un valor publicado sin informe de auditoría no dice si el cálculo sigue la norma (ISO/IEC 30134-2 o la serie europea EN 50600-4). Preguntar si lo ha verificado un tercero |

**El PUE no lo mide todo.** No dice nada de la eficiencia de los propios servidores. También puede bajar a costa de un mayor consumo de agua, con una refrigeración por evaporación ([criterio 8.4](../8-4_wue/)), o dificultar la recuperación del calor ([criterio 8.7](../8-7_chaleur-fatale/)).

**Un ratio no es un consumo.** Según su [informe ambiental de 2026](https://sustainability.google/google-2026-environmental-report/), Google mantuvo un PUE medio de 1,09 en 2025. Al mismo tiempo, la electricidad que consumen sus centros de datos pasó de 30,6 a 42,4 TWh, es decir, un 38 % más. Un buen PUE no dice nada del crecimiento del parque.

**Un ejemplo de publicación completa.** Los [indicadores de 2025 de OVHcloud](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf), del ejercicio cerrado a finales de agosto de 2025, dan para cada centro el PUE, su categoría, el WUE y la parte de electricidad renovable, con el historial del PUE de tres años. En Francia: Roubaix 1,30, Gravelines 1,21, Estrasburgo 1,19, todos en categoría 2.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de compras

El [GR491](https://gr491.isit-europe.org/en/) (INR) pide el PUE con prioridad **High**, con una prueba más exigente que la del RGESN: [«¿Es el PUE inferior o igual a 1,2?»](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-the-total-power-consumed-by-the-data-2afccb) La nota va de 100, con 1,2 o menos, a 0, por encima de 1,8. Un alojamiento con 1,4 valida el RGESN, que pide menos de 1,5 en valor real, pero solo obtiene 75 puntos de 100 en el GR491.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de compras

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula al 8.3 la ficha [**RWEB 0096: «Elegir un proveedor de alojamiento web "eco-responsable"»**](https://rweb.greenit.fr/es/fiches/RWEB_0096-elegir-un-proveedor-de-alojamiento-web-eco-responsable). Su principio de validación pide un PUE del proveedor de alojamiento de 1,5 como máximo, el umbral del RGESN para un PUE real. No prevé el umbral de 1,3 que el RGESN fija para un PUE «{{< lang en >}}by design{{< /lang >}}».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de compras

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) piden, en el criterio de éxito «{{< lang en >}}Provider selection{{< /lang >}}» de la ficha [**«{{< lang en >}}Use sustainable hosting{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), dar preferencia a los proveedores que publican su PUE. No fijan ningún umbral.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 13 de diciembre de 2026.

| Sitio | Declaración | PUE declarado | Método y periodo |
|---|---|---:|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No validado | 1,64 | Media ponderada de los proveedores de Outscale, 2021 |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En curso de validación | — | — |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validado | 1,46 | Sin precisar |

**DiaLog** es el más preciso en cuanto al método, y es lo que muestra el límite de su valor. Según la [página sobre el RGESN de Scalingo](https://doc.scalingo.com/compliance/rgesn), este PUE ponderado es «una media de los PUE de los proveedores de centros de datos, en proporción al número de armarios». Data de 2021 y supera el umbral de 1,5. El PUE del centro que aloja realmente el servicio sigue siendo desconocido.

**El Museo de Arte de Nantes** escribe que «El PUE depende de los proveedores de centros de datos de Ecritel». El museo puede pedírselo: en un centro de 500 kW de potencia informática o más, el explotador publica ahora cada año los datos del PUE (véase el [criterio 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**FACE** declara un PUE de 1,46, por debajo del umbral, pero sin periodo ni categoría. Su declaración justifica también el [criterio 8.7](../8-7_chaleur-fatale/) con un PUE «inferior o igual a 1,2», que contradice este valor.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de alojamiento

- el [criterio 8.1](../8-1_demarche-hebergeur/) (compromiso del proveedor de alojamiento): el PUE es uno de los indicadores que deben publicarse;
- el [criterio 8.4](../8-4_wue/) (WUE): debe leerse junto con el PUE, porque uno puede bajar a costa del otro;
- el [criterio 8.7](../8-7_chaleur-fatale/) (calor residual): un PUE real inferior a 1,3 permite también validar el 8.7.

{{% /tab %}}
{{< /tabs >}}
