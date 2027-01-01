---
weight: 100
title: "8.1 - Proveedor de alojamiento comprometido con la reducción de su huella"
description: "Criterio 8.1 del RGESN: elegir un proveedor de alojamiento que publique sus indicadores ambientales y se apoye en marcos verificables como el Código de Conducta Europeo, y remontar toda la cadena de alojamiento hasta el centro de datos."
icon: "domain"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un alojamiento que aplica un enfoque de reducción de su huella ambiental?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.1 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no se basa en la actividad de un centro de datos |
| **Perfiles implicados** | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras, Administrador de sistemas |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.1/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Los centros de datos representan alrededor del 15 % de la huella de carbono de lo digital en Francia y su huella ambiental no se limita a las emisiones de GEI (estudio ADEME-Arcep). Es importante, por tanto, tener en cuenta en la elección de la solución de alojamiento las prácticas del centro de datos en materia ambiental. Conviene favorecer un alojamiento que siga su huella ambiental y haya emprendido un enfoque proactivo para reducirla.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Seleccionar un proveedor de alojamiento transparente sobre su huella ambiental y con compromisos ambientales para reducirla. Se recomienda un ACV o, como mínimo, la publicación de los siguientes indicadores: emisiones de GEI (market-based y location-based), consumo energético, de agua, de recursos abióticos (minerales/metálicos). Más concretamente, el proveedor de alojamiento deberá haber asumido compromisos para minimizar su huella ambiental, referidos como mínimo a los siguientes indicadores: emisiones de GEI (market-based y location-based), consumo energético, de agua, de recursos abióticos (minerales/metálicos). Para poder verificar los compromisos ambientales asumidos por el proveedor de alojamiento, estos deberán basarse en marcos o normas existentes, específicamente:

- Código de Conducta Europeo sobre los centros de datos, establecido por la Comisión Europea;
- Norma ambiental: ISO 14001...;
- Certificación ambiental: ISO 14001, LEED, BREEAM, HQE...;
- Evaluación y comunicación de los impactos mediante marcos reconocidos (por ejemplo: Product Category Rules (PCR), Bilan Carbone/GHG Protocol, ISO14063, normas UIT, Carbon Disclosure Project (CDP), Science Based Targets (SBTi)...), puesta en común de los recursos de máquinas;
- Tipo de refrigeración que minimice el consumo del entorno técnico en fluidos refrigerantes, en agua y en energía;
- Mecanismo de recuperación del calor residual;
- Esfuerzos de mejora del rendimiento energético del alojamiento mediante una certificación ISO 50001;
- Análisis de impacto ambiental del «{{< lang en >}}move to cloud{{< /lang >}}» para los actores que tienen sus servidores on premise, o incluso calculadoras que ofrecen los proveedores antes de la migración;
- Política de construcción del centro de datos y minimización de la artificialización del suelo;
- Carta, política de RSE certificada, etc.

Conviene mantenerse vigilante ante el greenwashing cuando se trata de comunicaciones sobre la neutralidad de carbono, de una carta, de una política o de una hoja de ruta interna, sin posibilidad de verificar su aplicación o sin un tercero independiente que certifique su aplicación.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Seleccionar un proveedor de alojamiento transparente sobre su huella ambiental y sus compromisos en favor del medio ambiente. Para verificar la veracidad de los datos que comunican los centros de datos, se aconseja pedir al proveedor de alojamiento los certificados relativos al desempeño ambiental, así como las metodologías utilizadas, basándose en normas y estándares reconocidos (ISO, etc.).

Comprobar o pedir compromisos al proveedor de alojamiento para disminuir su huella ambiental, como mínimo en lo que respecta a los siguientes indicadores: emisiones de GEI (market-based y location-based), consumo de energía, de agua, de recursos abióticos (minerales/metálicos). Asegurarse de que el proveedor de alojamiento ha ratificado el Código de Conducta sobre los centros de datos (remitirse, si es posible, a la metodología de la Comisión Europea en el contexto del acto delegado sobre la taxonomía climática, que permite evaluar el cumplimiento de este Código de Conducta por parte de los centros de datos) y de las acciones asociadas.

Documentar en la declaración de ecodiseño del servicio la huella ambiental del alojamiento y los compromisos ambientales asumidos para minimizarla.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de compras, Responsable de alojamiento

**1. Remontar la cadena de alojamiento.** Un servicio en una plataforma (PaaS) depende a menudo de tres actores: la plataforma, el proveedor de infraestructura (IaaS) y el explotador del edificio. En DiaLog: Scalingo, después 3DS Outscale y después los centros de datos que alquila Outscale. Los indicadores del 8.1 proceden del último eslabón, y los compromisos, de cada uno.

**2. Pedir los elementos que exige el medio de prueba**, con el método y el periodo:

| Elemento | Qué hay que obtener | Punto de atención |
|---|---|---|
| Emisiones de GEI | Valores *location-based* y *market-based* | El segundo integra las compras de certificados y puede ser mucho más bajo (véase el [criterio 8.5](../8-5_electricite-renouvelable/#complement-bas-carbone-nest-pas-renouvelable)) |
| Energía, agua, recursos abióticos | Valores anuales, por centro | Una media de grupo oculta las diferencias entre centros |
| Código de Conducta Europeo | El nombre del centro en la lista de participantes del JRC | La adhesión de una empresa matriz no cubre todos sus centros |
| ISO 14001, ISO 50001 | El certificado y su alcance | El certificado debe cubrir el centro que aloja el servicio |
| «Neutralidad de carbono» | La parte de reducción y la parte de compensación | Sin verificación de un tercero, el RGESN ve en ella un riesgo de ecoblanqueo |

**3. Incluir estas peticiones en el contrato.** En una compra pública, estos elementos pueden figurar entre los criterios de selección. La obligación de publicación (pestaña [«Lo que exige la ley»](#sources-ce-que-la-loi-impose)) hace que estos valores estén disponibles para los centros de datos de 500 kW de potencia informática o más.

**4. Documentar** en la declaración de ecodiseño: cada actor de la cadena, sus compromisos, los marcos que sigue y la fecha de los datos.

{{% /tab %}}

{{% tab tabName="Huella completa" id="Empreinte complète" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Responsable de alojamiento

El RGESN pide también el agua y los recursos abióticos: la electricidad consumida es solo una parte de la huella de un centro de datos.

**Un análisis del ciclo de vida publicado.** Data4 publicó en enero de 2026 el [ACV de su centro de datos DC19](https://www.data4group.com/wp-content/uploads/2026/01/Data4-French_LIVRE-BLANC-ACV_LONG_FINAL.pdf), en Marcoussis (Essonne): 5 MW IT durante veinte años, según las [RCP de la ADEME para el alojamiento en centro de datos y la nube](https://ecoresponsable.numerique.gouv.fr/docs/2025/RCP_datacenter_services_cloud_FR.pdf) (en francés). En el cambio climático, antes del crédito de fin de vida:

| Fase | Parte de las emisiones |
|---|---:|
| Explotación | 48 % |
| Producción de los materiales y equipos | 39 % |
| Transporte al emplazamiento | 6 % |
| Mantenimiento | 4 % |
| Obra | 3 % |

La fabricación del edificio y de sus equipos técnicos (estructura, refrigeración, alimentación eléctrica, respaldo) pesa casi tanto como la electricidad consumida. Dos límites: los servidores están excluidos, «debido al perímetro de responsabilidad de Data4», como prevén las RCP; la explotación se calcula con un mix renovable, que corresponde a las compras de electricidad de Data4 (véase el [criterio 8.5](../8-5_electricite-renouvelable/)).

**Sin ACV publicado.** [DCFootprint](https://dcfootprint.org/), calculadora de código abierto de Hubblo (versión beta 0.1.0), estima la huella anual de un centro de datos en varios criterios, siguiendo las mismas RCP. Parte de la superficie, la potencia, la energía, la tasa de carga, el país y el PUE del centro. Da también la huella de un armario alquilado en colocación. Todavía no tiene en cuenta el WUE.

Para encontrar estos datos, la base abierta [DCWatch](https://dcwatch.hubblo.org/) de Hubblo registra más de 2200 centros de datos en actividad en Europa. Sus estimaciones de huella se basan en datos públicos a menudo incompletos: son órdenes de magnitud, no mediciones.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de RSE/sostenibilidad digital

En la [familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=1) del [GR491](https://gr491.isit-europe.org/en/) (INR), dos criterios con prioridad **High** cubren el 8.1:

- [«¿Sigue el proveedor de alojamiento las mejores prácticas de su sector de actividad?»](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-datacenter-business-give-more-and-more-rules-f11396) plantea la misma pregunta que el RGESN: ¿sigue el centro de datos el Código de Conducta Europeo? Su puntuación da 50 puntos a una adhesión «en curso»;
- [«¿Expone el proveedor todos sus indicadores?»](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-the-level-of-sustainable-it-maturity-of-382042), como recomendación imprescindible, añade una reserva: «La comunicación de indicadores no presupone la pertinencia ni la fiabilidad de los indicadores», cuyo método también debe publicarse.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de compras

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) no vincula ninguna ficha al 8.1. Su ficha general sobre el alojamiento, [**RWEB 0096: «Elegir un proveedor de alojamiento web "eco-responsable"»**](https://rweb.greenit.fr/es/fiches/RWEB_0096-elegir-un-proveedor-de-alojamiento-web-eco-responsable), vinculada a los criterios de [8.2](../8-2_gestion-equipements/) a [8.4](../8-4_wue/), enumera seis puntos que hay que examinar: residuos electrónicos, PUE, CUE y WUE, compras, dimensión social, electricidad baja en carbono y «compensación de carbono».

Este último punto va en contra del RGESN, que advierte de las comunicaciones «sobre la neutralidad de carbono» que no verifica ningún tercero. La compensación no reduce las emisiones del centro de datos.

{{% /tab %}}

{{% tab tabName="Lo que exige la ley" id="Ce que la loi impose" %}}

Perfiles implicados: Responsable de compras, Responsable de RSE/sostenibilidad digital

Desde la Directiva europea 2023/1791 relativa a la eficiencia energética, una parte de los indicadores del 8.1 es obligatoria. Francia la ha transpuesto con la ley n.º 2025-391 de 30 de abril de 2025 y el [decreto n.º 2025-1382 de 29 de diciembre de 2025](https://aida.ineris.fr/reglementation/decret-ndeg-2025-1382-291225-relatif-a-transposition-directive-ue-ndeg-20231791) (en francés; artículos L. 236-1 y siguientes del Código de la Energía francés), según el [bufete CMS](https://cms.law/en/fra/publication/performances-energetiques-des-data-centers-de-nouvelles-obligations) y el [sitio del ministerio francés encargado de la ecología](https://www.ecologie.gouv.fr/politiques-publiques/efficacite-energetique-centres-donnees-datacenters):

| Centro de datos | Obligación |
|---|---|
| 500 kW de potencia informática instalada o más | Transmitir sus indicadores anuales de energía y de sostenibilidad a la plataforma europea del Reglamento Delegado (UE) 2024/1364, y publicarlos en su sitio web, a más tardar el 15 de mayo de cada año |
| 1 MW o más | Recuperar su calor residual (véase el [criterio 8.7](../8-7_chaleur-fatale/)) |

En un centro de datos de este tamaño, el proveedor de alojamiento ya no tiene, por tanto, motivo para no facilitar su PUE, su WUE y su parte de electricidad renovable: el explotador del centro ya debe publicar cada año los datos de los que se derivan.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de compras, Responsable de alojamiento

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tratan el alojamiento en la ficha [**«{{< lang en >}}Use sustainable hosting{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting). Dos de sus criterios de éxito corresponden al 8.1:

- «{{< lang en >}}Provider selection{{< /lang >}}» pide dar preferencia a los proveedores que publican «{{< lang en >}}their environmental policies and related performance indicators{{< /lang >}}»: PUE, WUE, CUE, parte de electricidad renovable, compromisos de reducción y prácticas de mantenimiento del hardware;
- «{{< lang en >}}Efficient operation{{< /lang >}}» pide seguir estos indicadores a lo largo del tiempo, tanto si el alojamiento es externo como interno.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 13 de diciembre de 2026.

| Sitio | Declaración | Proveedor de alojamiento |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No validado | Scalingo, en la infraestructura de 3DS Outscale |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En curso de validación | Ecritel, en centros de datos de sus proveedores |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No validado | Plataforma (PaaS) en el alojamiento ECO4 |

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) describe la cadena completa: Scalingo, Outscale y después Telehouse, firmante del Código de Conducta Europeo. Los demás proveedores de Outscale no lo son, pero han firmado el Climate Neutral Data Centre Pact, una iniciativa del sector que el RGESN no cita. Su fuente, la [página sobre el RGESN de Scalingo](https://doc.scalingo.com/compliance/rgesn), data del 26 de mayo de 2023, da un PUE de 2021 y sigue las preguntas de la versión anterior del marco. Una página actualizada, sobre la versión de 2024, permitiría a los clientes de Scalingo documentar el 8.1 sin tener que investigar.

**El Museo de Arte de Nantes** lo escribe: «Ecritel no es firmante del Código de Conducta sobre los Centros de Datos. Estos no les pertenecen y los gestionan sus proveedores.» La declaración añade: «Ecritel realizó nuestra evaluación de la huella de carbono en junio de 2024, y está finalizando su plan de descarbonización.» La cadena tiene, por tanto, dos eslabones, y los indicadores del 8.1 hay que pedirlos al segundo.

**FACE** precisa que el alojamiento ECO4 «todavía no es firmante del Código de Conducta europeo», y que «el proceso está en curso para 2025». Habrá que volver a evaluar el criterio una vez obtenida la adhesión.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de compras

- el [criterio 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (proveedores): el mismo enfoque, aplicado a todos los proveedores;
- los criterios [8.3](../8-3_pue/) (PUE), [8.4](../8-4_wue/) (WUE) y [8.5](../8-5_electricite-renouvelable/) (electricidad renovable): los indicadores que hay que obtener, uno por uno;
- el [criterio 8.2](../8-2_gestion-equipements/) (equipos del proveedor de alojamiento): los recursos abióticos proceden sobre todo de la fabricación del hardware;
- el [criterio 8.7](../8-7_chaleur-fatale/) (calor residual): la recuperación del calor forma parte de los marcos que enumera el RGESN.

{{% /tab %}}
{{< /tabs >}}
