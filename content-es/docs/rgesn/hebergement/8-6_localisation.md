---
weight: 600
title: "8.6 - Localización del alojamiento"
description: "Criterio 8.6 del RGESN: alojar el servicio en un país cuya electricidad emita menos de 100 gCO2eq/kWh, preferiblemente cerca de los usuarios, comprobar dónde están realmente los servidores y citar la fuente de la intensidad de carbono."
icon: "location_on"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital un alojamiento cuya localización geográfica es coherente con sus actividades y que minimiza su huella ambiental?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.6 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no utiliza alojamiento |
| **Perfiles implicados** | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Responsable de logística |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.6/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El objetivo es, en primer lugar, dar preferencia a un alojamiento en el país en el que la intensidad de carbono es poco elevada y, de forma secundaria, en una región en la que se encuentra la mayoría de los clientes, a fin de reducir la distancia que recorren los datos y, por tanto, reducir la infraestructura de red movilizada y su huella ambiental.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Dar preferencia a un proveedor de alojamiento cuyos servidores estén situados en un país con una electricidad baja en carbono (fuente: [Electricity Maps](https://app.electricitymaps.com/map)). En la medida de lo posible, también es pertinente dar preferencia a un proveedor de alojamiento cercano a los usuarios o a las actividades identificadas (esto no equivale a adoptar las tecnologías de Edge Computing, sino a elegir un centro de datos cercano a los usuarios).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Identificar la localización de los usuarios y la de los servidores del alojamiento.

Para validar este criterio, convendrá comprobar que el proveedor de alojamiento del servicio digital está situado en un país en el que la intensidad de carbono del consumo eléctrico es mínima. Para ello, comprobar que esta intensidad está por debajo del umbral anual de 100 gCO₂eq/kWh, en relación con la trayectoria de reducción de las emisiones de gases de efecto invernadero tal como la define la iniciativa Science-Based Targets (SBTi) y de conformidad con los objetivos del Acuerdo de París (a partir de 2030, el umbral que debe respetarse es de 80 gCO₂eq/kWh y después de 0 gCO₂eq/kWh a partir de 2050; fuente: [{{< lang en >}}Quick start guide for electric utilities{{< /lang >}}](https://files.sciencebasedtargets.org/production/legacy/2020/06/SBTi-Power-Sector-15C-guide-FINAL.pdf) (PDF, 2 MB)). De forma complementaria (no es necesario para la validación de este criterio), favorecer la elección de un alojamiento en el país en el que está localizada la mayoría de sus usuarios...

Documentar en la declaración de ecodiseño la localización (país, ciudad) del alojamiento del servicio digital.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de alojamiento

**1. Situar a los usuarios**, con la analítica web del servicio: país y, si hace falta, región.

**2. Situar los servidores.** El proveedor de alojamiento indica la región elegida (por ejemplo, `osc-fr1` en Scalingo). Para comprobar a quién pertenece la dirección de un sitio y en qué país está registrada:

```sh
ip=$(dig +short example.com | tail -n 1)
curl -sL "https://rdap.db.ripe.net/ip/$ip" | jq -r '.name, .country'
```

La consulta RDAP se probó el 30 de octubre y el 13 de diciembre de 2026 en los sitios de los casos prácticos. En el caso de una dirección registrada fuera de Europa, la consulta se redirige al registro correspondiente, que no siempre indica el país. El país que se muestra es el del registro de la dirección, no forzosamente el del servidor. Detrás de una CDN, la dirección es la del servidor de caché más cercano al visitante, y el origen hay que preguntárselo al proveedor de alojamiento.

Para situar el propio centro de datos, el [mapa DCWatch](https://datacenters.hubblo.org/) de Hubblo registra más de 2200 centros de datos europeos en actividad, con su explotador y sus coordenadas, en datos abiertos con licencia ODbL.

**3. Enumerar todo lo que calcula para el servicio**: tareas programadas, integración continua, servicios de terceros de procesamiento. Una tarea que se ejecuta fuera del proveedor de alojamiento declarado tiene su propia localización (véase la pestaña [«Casos prácticos»](#plus-loin-retours-dexperience)).

**4. Comprobar la intensidad de carbono del país** en [Electricity Maps](https://app.electricitymaps.com/map): media anual, por debajo de 100 gCO2eq/kWh.

**5. Documentar** en la declaración de ecodiseño: país y ciudad de los servidores, país de los usuarios e intensidad de carbono con su fuente, su año y su método.

{{% /tab %}}

{{% tab tabName="¿Qué intensidad de carbono?" id="Quelle intensité carbone ?" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital

El umbral de 100 gCO2eq/kWh se aplica a la media anual del país. En el caso de Francia, las fuentes dan valores diferentes, según lo que contabilizan:

| Fuente | Año | Qué se contabiliza | Intensidad |
|---|---|---|---:|
| [Electricity Maps](https://www.electricitymaps.com/grid-in-review-2025/france) | 2024 | Electricidad consumida, importaciones incluidas | 33,5 g |
| Electricity Maps | 2025 | Electricidad consumida, importaciones incluidas | 32,0 g |
| [RTE](https://analysesetdonnees.rte-france.com/en/annual-review-2025/ghg-emissions) | 2025 | Electricidad producida, emisiones directas | 19,6 g |
| RTE | 2025 | Electricidad producida, ciclo de vida | 29,0 g |
| Base Empreinte de la ADEME, [retomada por Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone) (en francés) | 2025 | Electricidad consumida, incluidas las fases previas de los combustibles y la construcción de las centrales | 46,1 g |

Todas están muy por debajo del umbral de 100 g, y del umbral de 80 g que se aplicará a partir de 2030. La diferencia entre ellas cuenta cuando se comparan países: hay que comparar valores de la misma fuente, del mismo año y del mismo método.

El enlace del RGESN a la guía de la SBTi, origen de estos umbrales, empieza por `chrome-extension://`: solo se abre en el navegador de la persona que lo copió. La dirección directa figura en la pestaña [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle).

{{% /tab %}}

{{% tab tabName="Cerca de los usuarios" id="Proche des utilisateurs" %}}

Perfiles implicados: Responsable de alojamiento

La proximidad es secundaria para la validación, pero sigue siendo útil. Para un público francés, un alojamiento en Francia reduce la distancia que recorren los datos y el tiempo de respuesta. Evita también una CDN mundial, que multiplica las copias de los recursos sin beneficio para un público local.

La proximidad no debe prevalecer sobre la intensidad de carbono. Un centro de datos vecino, en un país cuya electricidad emite 300 g/kWh, emite diez veces más que un centro más alejado a 30 g, para el mismo trabajo.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable de alojamiento, Responsable de logística

El [GR491](https://gr491.isit-europe.org/en/) (INR) añade un argumento propio del **responsable de logística**: [«¿Está situado el centro de datos cerca de la actividad principal?»](https://gr491.isit-europe.org/en/crit.php?id=2-hosting-physical-trips-to-datacenters-are-by-nature-e27365). Los equipos técnicos tienen que desplazarse a veces al lugar, y la distancia «debe minimizarse para reducir los impactos de estos desplazamientos». Un consejo vecino pregunta si los trayectos son posibles «en transporte público o con movilidad blanda».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de alojamiento

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) piden, en la ficha [**«{{< lang en >}}Use sustainable hosting{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), medir la intensidad de carbono con los datos de la red local («{{< lang en >}}Low-carbon electricity{{< /lang >}}»). La ficha [**«{{< lang en >}}Use Content Delivery Networks (CDNs) when beneficial{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) aconseja también, en su criterio de éxito «{{< lang en >}}Global CDNs{{< /lang >}}», preferir un alojamiento geográficamente cercano a una CDN para un público exclusivamente local (véase el [criterio 6.7](../../frontend/6-7_domaine-unique/)).

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron y las direcciones de los sitios se comprobaron el 13 de diciembre de 2026.

| Sitio | Declaración | Red de la dirección (RDAP) | Localización declarada | Intensidad de carbono declarada |
|---|---|---|---|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) | Validado | Outscale, Francia | Île-de-France | 33 g |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validado | Ecritel, Francia | Clichy | 56 g, «en 2023» |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validado | No verificable (requiere iniciar sesión) | Grenoble, tres centros de datos | 53 g |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Sin detallar | Ministerio francés de Transición Ecológica, Francia | — | — |
| [Sitio del RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | No conforme (RGESN 2022) | GitHub, Estados Unidos | «No lo sé» | — |

**DiaLog, el Museo y FACE validan el criterio, con tres valores** para el mismo país: 33, 53 y 56 g. Datan de años diferentes y no todos citan su método. El criterio se valida en los tres casos, porque todos están por debajo de 100 g.

**DiaLog** tiene una parte de sus cálculos fuera de Outscale. Según su [código fuente](https://github.com/MTES-MCT/dialog), la importación de las ordenanzas desde Litteralis se ejecuta cada día laborable en un servidor de GitHub Actions (`runs-on: ubuntu-latest`), que se conecta después a la base de datos de Scalingo. La localización de este servidor no se elige ni se declara.

**El sitio del RGESN** se sirve desde GitHub Pages. Su [declaración de ecodiseño](https://ecoresponsable.numerique.gouv.fr/declaration-ecoconception/), publicada el 28 de febrero de 2023 según la versión de 2022 del marco, considera el criterio de localización, entonces numerado 8.8, «no conforme» en su [tabla de diagnóstico](https://ecoresponsable.numerique.gouv.fr/docs/2023/NumEcoDiag-site-ecoresponsable-numerique-gouv-fr-2023-02-28.ods), con la justificación «No lo sé», como los otros once criterios de alojamiento. La dirección está registrada en Estados Unidos, pero la respuesta viene de una caché en París (`X-Served-By: cache-par-…`). En un sitio estático, es esta caché la que sirve a los visitantes franceses; el origen no está publicado.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de alojamiento

- el [criterio 8.5](../8-5_electricite-renouvelable/) (electricidad renovable): una electricidad baja en carbono no es forzosamente renovable;
- el [criterio 8.4](../8-4_wue/) (WUE): el estrés hídrico depende también del lugar;
- el [criterio 6.7](../../frontend/6-7_domaine-unique/) (dominio único): una CDN solo es útil si aporta un beneficio claro;
- el [criterio 8.10](../8-10_decalage-asynchrone/) (procesamientos diferidos): más allá del lugar, el momento del cálculo también hace variar la intensidad de carbono.

{{% /tab %}}
{{< /tabs >}}
