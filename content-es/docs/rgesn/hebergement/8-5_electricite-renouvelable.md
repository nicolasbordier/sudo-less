---
weight: 500
title: "8.5 - Electricidad de origen renovable"
description: "Criterio 8.5 del RGESN: distinguir electricidad baja en carbono y renovable, preferir los contratos de compra directa (PPA) a las garantías de origen y pedir al proveedor de alojamiento la cantidad contratada por modo de suministro."
icon: "solar_power"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un alojamiento cuyo origen del consumo de electricidad está documentado y es mayoritariamente renovable?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.5/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.5 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio no utiliza alojamiento |
| **Perfiles implicados** | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.5/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El objetivo de este criterio es promover la transparencia sobre el origen del consumo eléctrico de los centros de datos y contribuir a la transición energética, en particular al desarrollo de las energías renovables.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Pedir al proveedor de alojamiento su política en materia de compra de electricidad. Los PPA (Power Purchase Agreements), contratos de energía renovable a largo plazo, se consideran de mejor calidad que los certificados de origen de la electricidad.

Véase a este respecto el informe [{{< lang en >}}Development of the EU Green Public Procurement (GPP) criteria for data centres, server rooms and cloud services{{< /lang >}}](https://publications.jrc.ec.europa.eu/repository/handle/JRC118558). Así, deberá indicarse la cantidad anual de energía contratada, precisando las modalidades de suministro de energía renovable: mediante PPA en la red francesa pero fuera del emplazamiento, mediante autoconsumo y, por tanto, en el emplazamiento (potencialmente mediante PPA o asunción completa de los costes de capital y otros) y mediante garantías de origen. En el caso de las garantías de origen renovable, debe probarse la adicionalidad.

De forma secundaria, puede seguirse un indicador de desempeño normalizado: el REF, Renewable Energy Factor. La parte de electricidad baja en carbono es también un dato pertinente para comprender la huella ambiental del mix energético del alojamiento.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Asegurarse de la transparencia del proveedor de alojamiento en materia de energías renovables.

Pedir justificantes sobre la procedencia de la electricidad que consume el proveedor de alojamiento (PPA de forma prioritaria; en su defecto, certificado de origen de la electricidad).

El criterio se valida si el proveedor de alojamiento del servicio digital es transparente sobre su mix energético y documenta una política de recurso mayoritario a las energías renovables que tenga un impacto efectivo en la reducción de la demanda de energía fósil. Más allá del indicador REF, el proveedor de alojamiento deberá indicar la cantidad anual de energía contratada tal como se describe en la sección «Puesta en práctica» para documentar su política de recurso a las energías renovables.

La procedencia de la electricidad que consume el alojamiento se documentará en la declaración de ecodiseño del servicio, por ejemplo remitiendo a la documentación detallada pertinente del proveedor.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de compras, Responsable de alojamiento

**1. Pedir al proveedor de alojamiento la cantidad anual de electricidad contratada**, repartida entre los tres medios de la pestaña [«Bajo en carbono no es renovable»](#complement-bas-carbone-nest-pas-renouvelable), como exige el medio de prueba. Una mención «contrato de energía verde» no basta: suele ser un contrato respaldado por garantías de origen.

**2. Pedir los justificantes**: contrato de PPA, o certificados de garantías de origen con su país y su año de producción.

**3. Comprobar la parte mayoritaria** en la electricidad del centro que aloja el servicio, no en la de las oficinas del proveedor de alojamiento.

**4. Documentar** en la declaración de ecodiseño: la parte renovable, su reparto por medio y el enlace a la documentación del proveedor de alojamiento. Si la parte no es mayoritaria, decirlo, como FACE (véase la pestaña [«Casos prácticos»](#plus-loin-retours-dexperience)).

{{% /tab %}}

{{% tab tabName="Bajo en carbono no es renovable" id="Bas carbone n'est pas renouvelable" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable de alojamiento

En Francia, la distinción decide el criterio. Según [Electricity Maps](https://www.electricitymaps.com/grid-in-review-2025/france), la parte de la electricidad consumida en Francia era:

| Parte de la electricidad consumida en Francia | 2024 | 2025 |
|---|---:|---:|
| Baja en carbono (renovable y nuclear) | 95,9 % | 96,3 % |
| Renovable | 28,6 % | 27,9 % |

Un centro de datos francés alimentado por la red, sin un contrato particular, consume, por tanto, una electricidad con muy pocas emisiones de carbono, pero **no mayoritariamente renovable**. Valida el [criterio 8.6](../8-6_localisation/) (localización), no el 8.5.

Para alcanzar una parte mayoritaria, el proveedor de alojamiento dispone de tres medios, que el RGESN pide detallar; considera que los PPA son de mejor calidad que las garantías de origen:

| Medio | En qué consiste | Qué hay que pedir |
|---|---|---|
| PPA fuera del emplazamiento | Un contrato de compra a largo plazo con un parque eólico o solar concreto, que puede financiar su construcción | La cantidad anual y el lugar de producción |
| Autoconsumo | Una producción en el emplazamiento del centro de datos | La cantidad producida y consumida in situ |
| Garantías de origen | Un certificado por MWh renovable producido, comprado por separado de la electricidad | La cantidad, el origen y la prueba de adicionalidad |

El indicador REF de la norma ISO/IEC 30134-3 da la parte renovable, pero no el medio empleado: un REF del 100 % obtenido con garantías de origen no financia forzosamente nueva producción.

**Los certificados también hacen bajar las emisiones declaradas.** Las emisiones *market-based* deducen los certificados comprados. Las emisiones *location-based* se basan en el mix de la red que alimenta realmente el centro. La diferencia puede ser considerable. Según [The Guardian](https://www.theguardian.com/technology/2024/sep/15/data-center-gas-emissions-tech) (15 de septiembre de 2024), de 2020 a 2022, las emisiones *location-based* de los centros de datos propios de Google, Microsoft, Meta y Apple eran 7,62 veces más altas que sus cifras oficiales. En 2022, Meta declaraba 273 tCO2e para sus centros de datos, frente a más de 3,8 millones de toneladas en *location-based*. Microsoft declaraba 280 782 tCO2e, frente a 6,1 millones. El [criterio 8.1](../8-1_demarche-hebergeur/) pide los dos valores.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de compras, Responsable de RSE/sostenibilidad digital

El [GR491](https://gr491.isit-europe.org/en/) (INR) plantea la pregunta en su [recomendación n.º 4 de la familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=4): «¿Procede la electricidad de energías renovables?»

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Responsable de compras, Responsable de RSE/sostenibilidad digital

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula al 8.5 la ficha [**RWEB 0095: «Favorecer a un proveedor de electricidad responsable»**](https://rweb.greenit.fr/es/fiches/RWEB_0095-favorecer-a-un-proveedor-de-electricidad-responsable). Reconoce que «no existe un mecanismo sólido» para garantizar el origen de la electricidad consumida. Su principio de validación se conforma, sin embargo, con la prueba de compra de garantías de origen. El RGESN va más lejos: sitúa los PPA por delante de las garantías de origen y pide, para estas últimas, probar la adicionalidad.

{{% /tab %}}

{{% tab tabName="RCP de la ADEME" id="RCP de l'ADEME" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable de alojamiento

La [RCP de un servicio digital](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) de la ADEME (versión 2, junio de 2026; en francés), el método de ACV de los servicios digitales, no acepta los mismos medios que el 8.5. Calcula la electricidad con el mix medio del país. Solo una producción en el emplazamiento reduce la huella evaluada: autoconsumida, si no se ha revendido ningún certificado, o comprada mediante un PPA en el emplazamiento. Las garantías de origen no cuentan. Los PPA fuera del emplazamiento, tampoco: la RCP contempla admitirlos cuando un marco normativo permita probar que financian nueva producción.

Validar el 8.5 con garantías de origen o con un PPA fuera del emplazamiento no reduce, por tanto, la huella calculada según la RCP.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital

En la ficha [**«{{< lang en >}}Use sustainable hosting{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting) de las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026), dos criterios de éxito enmarcan el 8.5:

- «{{< lang en >}}Low-carbon electricity{{< /lang >}}» pide medir la intensidad de carbono con los datos de la red local (*location-based*), antes de cualquier compra de certificados;
- «{{< lang en >}}Remaining emissions{{< /lang >}}» acepta los certificados para las emisiones restantes, a condición de que correspondan a «{{< lang en >}}the time and location of the electricity used{{< /lang >}}» y de que no se contabilicen dos veces.

Una garantía de origen anual, comprada en otro país, no respeta esta correspondencia de lugar y de momento.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 13 de diciembre de 2026.

| Sitio | Declaración | Justificación |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No validado | Un «contrato de energía verde» de los proveedores de Outscale, sin detallar |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validado | Centros de datos «abastecidos al 100 % con energías renovables» |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No validado | Electricidad de la red francesa, baja en carbono pero minoritariamente renovable |

**FACE** distingue bajo en carbono y renovable: Francia produce una electricidad «muy mayoritariamente baja en carbono (93 % en un año)», pero sigue siendo «minoritariamente de origen renovable (28 % en un año)». El criterio, por tanto, no se valida, y la declaración lo explica.

**DiaLog** también lo escribe: como el contrato no está detallado, «no es posible saber si se trata de una parte mayoritaria». Es lo que hay que preguntar a Outscale: la cantidad y el medio.

**El Museo de Arte de Nantes** valida el criterio basándose en la palabra de sus centros de datos, «abastecidos al 100 % con energías renovables», sin precisar ni el medio ni la cantidad contratada. El medio de prueba pide estos dos elementos. Sin más precisiones, este abastecimiento puede basarse en garantías de origen, cuya adicionalidad habría que probar entonces.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de alojamiento

- el [criterio 8.6](../8-6_localisation/) (localización): la intensidad de carbono del país, que no hay que confundir con la parte renovable;
- el [criterio 8.1](../8-1_demarche-hebergeur/) (compromiso del proveedor de alojamiento): las emisiones *market-based* tienen en cuenta los certificados; las *location-based*, no;
- el [criterio 8.10](../8-10_decalage-asynchrone/) (procesamientos diferidos): desplazar un cálculo a las horas en las que la red tiene menos emisiones de carbono actúa sobre la electricidad realmente producida.

{{% /tab %}}
{{< /tabs >}}
