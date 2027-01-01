---
weight: 700
title: "8.7 - Tratamiento del calor que producen los servidores"
description: "Criterio 8.7 del RGESN: elegir un proveedor de alojamiento que recupere el calor residual de sus servidores o, en su defecto, cuyo PUE real sea inferior a 1,3, y pedir su factor de reutilización de la energía (ERF), que en Francia ya regula la ley."
icon: "heat_pump"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un alojamiento que trata eficazmente el calor que producen los servidores?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.7 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio no utiliza alojamiento |
| **Perfiles implicados** | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.7/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Fomentar las iniciativas que permitan disminuir o recuperar la energía producida, por ejemplo para calentar edificios en invierno. Véase la [definición de calor residual de la ADEME](https://fondschaleur.ademe.fr/chaleur-fatale-2/).

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Seleccionar un proveedor de alojamiento que haya asumido compromisos de recuperación o reutilización del calor residual generado (por ejemplo, para calentar directamente las oficinas u otras instalaciones cercanas) o que implante mecanismos alternativos que permitan gestionar la temperatura de los servidores y minimizar la huella ambiental del alojamiento.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el proveedor de alojamiento ha implantado iniciativas que garantizan la recuperación y la reutilización del calor residual que genera su instalación, y estas se documentan en la declaración de ecodiseño del servicio digital. Para la validación del criterio, es necesario que el balance ambiental global de la reutilización del calor producido sea positivo, teniendo en cuenta la inversión inicial para la construcción o la adaptación de las instalaciones.

De forma alternativa, el criterio puede validarse si el centro de datos utilizado para el servicio tiene un PUE inferior a 1,3 en valor real (o un PUE {{< lang en >}}by design{{< /lang >}} inferior o igual a 1,2 si las instalaciones del proveedor de alojamiento entraron en actividad hace menos de dos años; el criterio debe, por tanto, volver a evaluarse pasado este plazo de dos años de actividad de las instalaciones). Un centro de datos con un PUE bajo, aunque energéticamente eficiente, puede hacer imposible o complicada esta reutilización del calor residual.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de alojamiento

**1. Preguntar al proveedor de alojamiento si recupera el calor**, y de qué forma: ERF, cantidad anual de calor suministrada, destino (red de calor, edificios vecinos, invernaderos) y fecha de puesta en servicio.

**2. Comprobar el balance global**, como exige el medio de prueba. El calor de los servidores es de baja temperatura: a menudo hay que elevarlo con una bomba de calor, que consume a su vez electricidad. El balance puede ser positivo si el calor sustituye a una calefacción con más emisiones, de gas o de gasóleo, una vez contabilizadas la bomba de calor y la inversión en las instalaciones.

Un ejemplo: Equinix había anunciado en 2022 la conexión de su centro de datos PA10, en Saint-Denis, a la red de calor urbana para calentar la piscina municipal ([Next, 19 de enero de 2022](https://next.ink/brief-article/pa10-equinix-ouvre-un-dixieme-datacenter-a-saint-denis-avec-recuperation-de-la-chaleur/), en francés). En 2024, este calor contribuía a calentar la piscina del Centro Acuático Olímpico ([Fox Business, 8 de agosto de 2024](https://www.foxbusiness.com/technology/olympic-swimming-pool-heated-ai-data-center)).

**3. En su defecto, comprobar el PUE real** del centro: menos de 1,3, o 1,2 como máximo «{{< lang en >}}by design{{< /lang >}}» en un centro de menos de dos años (véase el [criterio 8.3](../8-3_pue/)). El RGESN reconoce que un PUE muy bajo puede hacer la recuperación «imposible o complicada».

**4. Documentar** en la declaración de ecodiseño: la existencia de la recuperación, su destino y su ERF o, en su defecto, el PUE real con su periodo.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de alojamiento

La [recomendación n.º 1 de la familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=1) del [GR491](https://gr491.isit-europe.org/en/) (INR) plantea la pregunta: «¿Se reutiliza la energía indirecta producida (calor)?» El 30 de octubre de 2026, la página de este consejo no se mostraba; su título figura en la lista de la recomendación.

Tres criterios vecinos se refieren a la eficiencia de la refrigeración: una refrigeración ajustada según «un análisis de temperatura preciso», una organización de las salas que facilite la refrigeración y unas fuentes de alimentación de servidores eficientes.

Ni RWEB ni las Web Sustainability Guidelines del W3C tratan del calor de los servidores.

{{% /tab %}}

{{% tab tabName="Lo que exige la ley" id="Ce que la loi impose" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de RSE/sostenibilidad digital

En Francia, la recuperación del calor es una obligación para los grandes centros de datos. El artículo L. 236-2 del Código de la Energía francés, creado por la ley n.º 2025-391 de 30 de abril de 2025, la impone a los centros «cuya potencia instalada es superior o igual a un (1) megavatio», según el [bufete CMS](https://cms.law/en/fra/publication/performances-energetiques-des-data-centers-de-nouvelles-obligations). El [decreto n.º 2025-1382 de 29 de diciembre de 2025](https://aida.ineris.fr/reglementation/decret-ndeg-2025-1382-291225-relatif-a-transposition-directive-ue-ndeg-20231791), en vigor desde el 1 de enero de 2026, fija sus modalidades (artículos R. 237-4 a R. 237-6 del mismo código):

- se considera que un centro recupera su calor si su factor de reutilización de la energía (ERF) es como mínimo de **0,20**. Este umbral podrá elevarse por orden ministerial hasta 0,40;
- es posible una excepción si las condiciones técnicas y económicas no permiten alcanzar este umbral; el centro sigue entonces obligado a recuperar la parte de calor que pueda recuperarse;
- los centros cuya licencia de obras se solicitó antes de 2026, y que no recuperan su calor, tienen hasta el 1 de octubre de 2027 para transmitir un análisis de costes y beneficios.

El ERF, que define la norma ISO/IEC 30134-6, relaciona la energía reutilizada fuera del centro de datos con la energía total que consume. Un ERF de 0,20 significa que una quinta parte de la energía consumida sirve después, por ejemplo, para calentar edificios.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 13 de diciembre de 2026.

| Sitio | Declaración | Justificación |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No validado | Sin recuperación; PUE de 1,64 |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En curso de validación | Pasillos fríos para optimizar la climatización |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validado | «No es necesario, porque el PUE del proveedor de alojamiento es inferior o igual a 1,2» |

**FACE** valida el criterio por la vía del PUE, pero su propia declaración da un PUE de 1,46 en el [criterio 8.3](../8-3_pue/). Este valor no permite la vía alternativa, que pide menos de 1,3. Sin embargo, en el [criterio 8.2](../8-2_gestion-equipements/), FACE cita «la recuperación del calor residual» entre los compromisos de su alojamiento. Es esta recuperación, con su destino y su magnitud, la que debería justificar el 8.7.

**El Museo de Arte de Nantes** describe pasillos fríos, que reducen el consumo de la climatización «de un 15 a un 20 %». Es una medida de eficiencia de la refrigeración, que influye en el PUE, no una recuperación del calor.

**DiaLog** retoma la respuesta de Scalingo: la recuperación «se hace en los centros de datos y es, por tanto, responsabilidad del proveedor del centro de datos». Es cierto, y es a este proveedor, por tanto, a quien hay que plantear la pregunta.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de alojamiento

- el [criterio 8.3](../8-3_pue/) (PUE): la vía alternativa del 8.7 depende de él;
- el [criterio 8.1](../8-1_demarche-hebergeur/) (compromiso del proveedor de alojamiento): el RGESN incluye en él la recuperación del calor residual entre los compromisos esperados;
- el [criterio 8.4](../8-4_wue/) (WUE): el modo de refrigeración determina a la vez el calor recuperable y el agua consumida.

{{% /tab %}}
{{< /tabs >}}
