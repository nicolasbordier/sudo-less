---
weight: 200
title: "8.2 - Gestión sostenible de los equipos del proveedor de alojamiento"
description: "Criterio 8.2 del RGESN: elegir un proveedor de alojamiento que publique la vida útil de sus equipos, aspire a más de ocho años, repare y reutilice, y garantice la trazabilidad del fin de vida de su hardware."
icon: "recycling"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un alojamiento que proporciona una política de gestión sostenible de los equipos?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.2 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no utiliza alojamiento |
| **Perfiles implicados** | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de compras |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Favorecer un alojamiento que tenga compromisos en favor del medio ambiente en lo relativo a su gestión de los equipos: impactos ambientales de la compra de estos equipos, política de compra (compra sostenible, reparable), política de uso (upgrade, reparación, por ejemplo) y política de fin de uso (reutilización y gestión de los RAEE, los residuos de aparatos eléctricos y electrónicos).

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Seleccionar un proveedor de alojamiento, o pedir compromisos a un proveedor de alojamiento, que tenga una política transparente y ecológica de su gestión de los equipos: comunicación sobre la vida útil de estos últimos (servidores, conmutadores de red, firewalls, routers...) y sobre la gestión del ciclo de vida de su parque. Por ejemplo, sería interesante que el proveedor de alojamiento indicara una vida útil total de sus equipos de más de ocho años (o un objetivo en este sentido, si las instalaciones del proveedor de alojamiento tienen menos de ocho años).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar que el proveedor de alojamiento ha implantado un plan de gestión sostenible de los equipos informáticos. El plan deberá incluir informaciones sobre la vida útil de los equipos, la política de compra sostenible y las acciones implantadas para minimizar la huella ambiental del ciclo de vida del hardware que utiliza el proveedor de alojamiento. Para validar el criterio, este plan deberá estar referenciado en la declaración de ecodiseño del servicio digital.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de compras, Responsable de alojamiento

**1. Pedir el plan de gestión de los equipos**, que el medio de prueba exige referenciar. Debe responder a cinco preguntas:

| Pregunta | Qué hay que obtener |
|---|---|
| ¿Cuánto tiempo permanecen en servicio los equipos? | La vida útil media por tipo (servidores, almacenamiento, red) y el objetivo |
| ¿Cómo se compran? | Los criterios de compra: garantía, disponibilidad de las piezas, reparabilidad |
| ¿Se reparan? | La tasa de reparación, como pide el GR491 |
| ¿Qué ocurre con sus componentes? | La parte reutilizada. OVHcloud, por ejemplo, [anuncia](https://corporate.ovhcloud.com/en/newsroom/press-kit/sustainability/) de un 20 a un 30 % de componentes de servidores reutilizados cada año |
| ¿Dónde acaban? | El circuito de reacondicionamiento o de reciclaje, con sus justificantes |

**2. Comparar con el objetivo de ocho años** del RGESN. Una vida útil media que no se publica, o que es inferior a ocho años sin un objetivo, no permite validar el criterio.

**3. Actuar sobre la propia parte.** El servicio no elige los servidores del proveedor de alojamiento, pero elige cuántos ocupa. Dimensionar las instancias según la necesidad real ([criterio 3.2](../../architecture/3-2_architecture-elastique/)) y apagar los entornos no utilizados ([criterio 3.7](../../architecture/3-7_environnements-developpement-test/)) reducen la parte de hardware movilizada.

**4. Documentar** en la declaración de ecodiseño el enlace al plan del proveedor de alojamiento, la vida útil anunciada y su fecha.

{{% /tab %}}

{{% tab tabName="Por qué ocho años" id="Pourquoi huit ans" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital

La [API de Boavizta](https://api.boavizta.org/) (versión 3.0.0, consultada el 13 de diciembre de 2026) estima, para un servidor tipo Dell PowerEdge R740:

- la fabricación en **1200 kgCO2e**, sin el fin de vida, en una horquilla de 634 a 2102 kg;
- un consumo medio de **557 W**, es decir, unos 4900 kWh al año.

Boavizta contabiliza la electricidad francesa a 98 gCO2e/kWh, un valor publicado en 2021. Con 46 g, el valor de 2025 de la Base Empreinte de la ADEME para el mix medio consumido, fases previas incluidas ([retomado por Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone), en francés), el uso emite unos 225 kgCO2e al año, sin la refrigeración:

| Vida útil | Fabricación | Uso | Total al año |
|---|---:|---:|---:|
| 4 años | 1200 kg | 898 kg | 525 kg |
| 8 años | 1200 kg | 1797 kg | 375 kg |

En 4 años, la fabricación representa más de la mitad de la huella del servidor (57 %). Conservarlo 8 años reduce su huella anual cerca de un 30 %. Un servidor nuevo que consumiera un 20 % menos solo ahorraría 45 kg al año, es decir, 27 años para amortizar su fabricación.

El cálculo se refiere solo al clima. La fabricación pesa aún más en el agotamiento de los recursos abióticos, que el [8.1](../8-1_demarche-hebergeur/) pide también seguir.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de RSE/sostenibilidad digital

La [recomendación n.º 4 de la familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=4) del [GR491](https://gr491.isit-europe.org/en/) (INR) sigue el ciclo de vida del hardware:

- [«¿Se reparan los equipos en lugar de sustituirlos?»](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-the-repairability-of-equipment-and-the-effective-bec25d) (prioridad **Medium**), con una prueba: «¿Se comunica la tasa de reparación?»;
- [«¿Se valorizan los equipos al final de su vida (venta / donación / reciclaje...)?»](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-the-renewal-of-the-technical-park-is-cab234), con la prueba «¿Es trazable la cadena?».

Un tercer consejo parece ir en sentido contrario: [«¿Se renuevan los servidores y routers cuando las tecnologías permiten una mejor eficiencia energética?»](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-technological-advances-and-the-efficiency-of-technical-1825e4). En Francia, donde la electricidad tiene pocas emisiones de carbono, un servidor más eficiente rara vez compensa la fabricación de su sustituto (pestaña [«Por qué ocho años»](#complement-pourquoi-huit-ans)).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Responsable de compras, Responsable de alojamiento

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula al 8.2 la ficha [**RWEB 0096: «Elegir un proveedor de alojamiento web "eco-responsable"»**](https://rweb.greenit.fr/es/fiches/RWEB_0096-elegir-un-proveedor-de-alojamiento-web-eco-responsable), dos de cuyos puntos corresponden a los equipos: la gestión de los residuos electrónicos (RAEE) y la «política de compras responsable». No menciona la vida útil, que es el centro del 8.2.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de compras, Responsable de alojamiento

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) hacen de la vida útil del hardware un criterio de éxito, «{{< lang en >}}Equipment longevity{{< /lang >}}», en la ficha [**«{{< lang en >}}Use sustainable hosting{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting): «{{< lang en >}}Extend the lifespan of hardware{{< /lang >}}», y comprar el hardware nuevo a proveedores que se comprometan sobre la vida útil, las actualizaciones y la reparación.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 13 de diciembre de 2026.

| Sitio | Declaración | Vida útil publicada |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No validado | No |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En curso de validación | No |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validado | No |

**DiaLog** retoma la respuesta de Scalingo: «Outscale no tiene una política de gestión sostenible de los equipos». La reparación es prioritaria, y después el hardware de la nube se «revende a un prestador». El criterio, por tanto, no se valida.

**El Museo de Arte de Nantes** describe el plan de Ecritel: incluye la «vida útil media del parque de equipos», el impacto de la compra y el fin de vida. La política de compra sostenible está «en curso de redacción». El plan existe, pero la declaración no da ni el enlace ni la vida útil: habría que añadirlos para validar el criterio.

**FACE** valida el criterio con tres compromisos de su alojamiento, entre ellos «la prolongación de la vida útil del hardware» en una infraestructura «de más de 5 años». Sin embargo, el medio de prueba pide que el plan esté referenciado en la declaración, lo que no es el caso.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de compras

- el [criterio 8.1](../8-1_demarche-hebergeur/) (compromiso del proveedor de alojamiento): el plan de gestión de los equipos forma parte de él;
- el [criterio 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (proveedores): las mismas preguntas, planteadas a todos los proveedores;
- el [criterio 2.2](../../specifications/2-2_anciens-terminaux/) (dispositivos antiguos): la misma lógica de vida útil, del lado del usuario.

{{% /tab %}}
{{< /tabs >}}
