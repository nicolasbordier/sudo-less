---
weight: 320
title: "Huella ambiental del sitio"
description: "Huella ambiental de sudo-less.dev: método, resultados por lectura y por año, hipótesis, límites, objetivos de reducción y presupuesto por página."
icon: "footprint"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

*Esta página se ha traducido del francés. La huella es la de las fichas en francés; el presupuesto por página se mide en los cuatro idiomas.*

Esta página detalla la huella ambiental de **sudo-less.dev**, sus objetivos y su presupuesto por página. Completa la [declaración de ecodiseño](../declaration-ecoconception/), para los criterios 1.5, 4.15 y 6.1.

## Método {id="méthode"}

Evaluada el 1 de noviembre de 2026 y actualizada el 29 de diciembre de 2026, para el criterio 1.5. Es una evaluación simplificada, no un análisis de ciclo de vida completo: se basa en datos genéricos, también para el alojamiento. Sigue la [RCP de un servicio digital](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) (en francés) de la ADEME (versión 2, junio de 2026), releída el 12 de diciembre de 2026 sin cambiar los cálculos. La parte de un dispositivo se asigna al tiempo de uso, y la de la red, al volumen de datos transferidos: son reglas de segundo rango de la RCP, justificadas en los [límites](#limites). Los impactos de fabricación de los dispositivos proceden de la Base IMPACTS de la ADEME, a través de la [API de Boavizta](https://api.boavizta.org/) 3.0.0, y no de las declaraciones de los fabricantes, cuyos perímetros difieren. La vida útil, los consumos y la red proceden del [estudio de la ADEME y la Arcep](https://www.arcep.fr/uploads/tx_gspublication/etude-numerique-environnement-ademe-arcep-volet02-synthese_janv2022.pdf) de 2022. El script [`scripts/estimate-footprint.py`](https://github.com/nicolasbordier/sudo-less/blob/main/scripts/estimate-footprint.py) rehace todo el cálculo.

**Unidad funcional: leer una ficha del RGESN completa**, en Francia, en un ordenador portátil conectado a un router doméstico o en un smartphone con 4G. Una ficha se lee en 7,6 minutos de media (78 fichas en francés, tiempo de lectura indicado bajo su título). El cálculo cuenta 100 KB transferidos: el [presupuesto por página](#budget-par-page).

## Por lectura de una ficha {id="par-lecture-dune-fiche"}

| Por lectura de una ficha | Ordenador portátil | Smartphone |
|---|---:|---:|
| Emisiones de gases de efecto invernadero | 1,8 g CO2e | 1,6 g CO2e |
| Energía primaria | 39 kJ | 24 kJ |
| Recursos abióticos (minerales y metales) | 83 µg Sb eq. | 39 µg Sb eq. |
| Agua azul, solo para la electricidad | 1,3 mL | 0,19 mL |

La fabricación del dispositivo representa el 96 % de las emisiones de una lectura en ordenador portátil y el 99 % en smartphone. El resto procede casi por completo de la electricidad del dispositivo: la red supone menos del 0,1 % y el alojamiento, menos del 0,01 %. La huella de una lectura depende, por tanto, de su duración y no del peso de la página. Una ficha de 10 minutos, la más larga permitida, emite 2,4 g CO2e en un ordenador portátil. Cada ficha muestra la huella de su lectura bajo su título, junto al tiempo de lectura: 0,23 g CO2e por minuto, la media del ordenador portátil y del smartphone (criterio 4.15).

## Proyección anual {id="projection-annuelle"}

Las visitas solo se siguen desde el 1 de enero de 2027 ([estadísticas de visitas](../declaration-ecoconception/#statistiques-de-visite)): la proyección toma como hipótesis 10 000 lecturas de fichas al año, que se sustituirán por un valor observado en la revisión de octubre de 2027.

| Al año | Gases de efecto invernadero | Energía primaria | Recursos abióticos | Agua, solo electricidad |
|---|---:|---:|---:|---:|
| 10 000 lecturas, todas en ordenador portátil | 18 kg CO2e | 390 MJ | 827 mg Sb eq. | 13 L |
| 10 000 lecturas, todas en smartphone | 16 kg CO2e | 237 MJ | 394 mg Sb eq. | 1,9 L |
| Compilación y publicación del sitio: 153 publicaciones en 12 meses, desde el 1 de julio de 2026 | 0,027 kg CO2e | 0,7 MJ | 0,12 mg Sb eq. | No evaluada |

Según el porcentaje de smartphones, el sitio emitiría por tanto entre 16 y 18 kg CO2e al año, alrededor del 4 % de la huella digital anual de un habitante de Francia (434 kg CO2e en 2022, según la [actualización del estudio de la ADEME y la Arcep](https://ecoresponsable.numerique.gouv.fr/docs/2024/etude-ademe-impacts-environnementaux-numerique.pdf) publicada en enero de 2025, en francés). Las publicaciones representan menos del 0,2 % de esa cifra. Una publicación en GitHub Actions dura 193 segundos y emite 0,29 g CO2e, 8,0 kJ y 1,3 µg Sb eq. La comprobación del presupuesto por página ocupa 143 segundos. Estos valores, registrados el 29 de diciembre de 2026, antes del cambio de proveedor de alojamiento, son la media de las cuatro publicaciones del sitio en sus cuatro idiomas, que duraron entre 182 y 207 segundos (véanse los [objetivos](#objectifs)).

## Hipótesis {id="hypothèses"}

| Elemento | Hipótesis | Fuente |
|---|---|---|
| Ordenador portátil | 181 kg CO2e en la fabricación, 5 años de vida útil, 29,1 kWh al año | Base IMPACTS de la ADEME a través de la API de Boavizta, ADEME-Arcep |
| Smartphone | 84 kg CO2e en la fabricación, 2,5 años de vida útil, 3,9 kWh al año | Base IMPACTS de la ADEME a través de la API de Boavizta, ADEME-Arcep |
| Uso de un dispositivo | 7,2 horas al día. A una lectura se le asigna una parte de la fabricación y del consumo proporcional a su duración. | Boavizta (valor por defecto), RCP de la ADEME (criterio de tiempo) |
| Electricidad en Francia | Por kWh: 46 g CO2e, para el mix medio consumido en 2025, que la RCP impone, incluidas la fase previa de los combustibles y la construcción de las centrales; 11,3 MJ de energía primaria; 0,9 L de agua, es decir, el agua de refrigeración de las centrales (el 12 % de los 4100 millones de m³ de agua dulce consumidos cada año en Francia) en relación con los 542 TWh producidos al año entre 2010 y 2018 | Base Empreinte de la ADEME, [recogida por Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone) (GEI); Boavizta (energía primaria); [SDES](https://www.statistiques.developpement-durable.gouv.fr/leau-en-france-ressource-et-utilisation-synthese-des-connaissances-en-2021) y RTE (agua) |
| Red | 0,034 kWh por GB en la red fija, sin contar el router; 0,24 kWh por GB en la red móvil | ADEME-Arcep |
| Alojamiento | Límite superior: un servidor entero, ocupado en enviar la página a 1 Gbit/s | Boavizta (servidor por defecto) |
| Compilación | Máquina de GitHub Actions con 4 procesadores y 16 GB de memoria, cargada a la mitad, en Estados Unidos | Boavizta (instancia de Azure d4ads_v5) |
| Audiencia | 10 000 lecturas de fichas al año | Hipótesis, hasta la revisión de octubre de 2027 |

## Límites {id="limites"}

- **Energía primaria**: la API no la calcula para la fabricación de los dispositivos. La sustituye el indicador «recursos fósiles» (`adpf`), que incluye el uranio. En el estudio de la ADEME y la Arcep, los dos indicadores difieren en un 3 % para el conjunto del sector digital francés.
- **Agua**: solo se contabiliza el agua consumida para producir la electricidad en Francia. Ninguna fuente abierta indica el agua que consume la fabricación de los dispositivos: el valor de la Base IMPACTS, facilitado por Boavizta, es negativo, y el estudio de la ADEME y la Arcep no mide el agua. El valor publicado es, por tanto, un mínimo, sin duda muy inferior a la realidad. La RCP clasifica este consumo de agua entre los indicadores de flujo opcionales; su indicador de impacto sobre el agua, el agotamiento del recurso, no se calcula aquí. El agua de la compilación, en Estados Unidos, no se evalúa.
- **Tiempo de uso**: la RCP antepone a este un criterio físico, el almacenamiento y la potencia de cálculo que una lectura moviliza en el dispositivo, que el sitio no mide. Con 3,6 horas al día en lugar de 7,2, la parte de la fabricación asignada a una lectura se duplica.
- **Red**: no se contabiliza la parte fija del router, encendido de forma permanente: la RCP permite despreciarla cuando la conexión sirve para numerosos servicios. Tampoco se contabiliza la fabricación de la red. Incluso multiplicada por diez, la parte de la red seguiría por debajo del 1 %.
- **Tasa de carga**: la RCP pide tenerla en cuenta. El límite superior del alojamiento supone un servidor ocupado por completo durante el envío; con un servidor cargado al 10 %, la parte del alojamiento sería diez veces mayor y seguiría por debajo del 0,1 %.

## Objetivos {id="objectifs"}

| Objetivo | Indicadores | Punto de partida (noviembre de 2026) | Meta | Medios |
|---|---|---|---|---|
| No hacer más pesada la lectura de una ficha | Los cuatro | Ordenador portátil: 1,6 g CO2e, 34 kJ, 73 µg Sb eq., 1,1 mL. Smartphone: 1,4 g CO2e, 21 kJ, 35 µg Sb eq., 0,17 mL | Hasta 2030, con hipótesis constantes, no superar los valores de diciembre de 2026: 1,8 g CO2e en ordenador portátil y 1,6 g en smartphone | Tiempo medio de lectura de las fichas de 7,6 minutos como máximo, 10 minutos como máximo para cada una (página [Contribuir](../contribuer/)); presupuesto por página comprobado en cada publicación |
| Reducir la huella de una publicación | Gases de efecto invernadero, energía primaria, recursos abióticos | 0,37 g CO2e, 10 kJ, 1,6 µg Sb eq. | −50 % de aquí a octubre de 2027 | Acelerar la comprobación del presupuesto por página |

**El objetivo de lectura se elevó el 26 de diciembre de 2026.** Fijado en noviembre, el primer límite era de 6,7 minutos de media. No se cumplió: los contenidos añadidos en diciembre, entre ellos una pestaña «Puesta en práctica» en 66 fichas, llevaron la media a 7,6 minutos, y la huella de una lectura aumentó en la misma proporción, un 13 %. Estos contenidos ayudan a aplicar los criterios: se conservan, y el límite pasa a 7,6 minutos. El límite de 10 minutos por ficha no cambia, y todas las fichas lo respetan.

**La huella de una publicación apenas ha bajado.** Con la hipótesis de una máquina cargada a la mitad, es de 0,29 g CO2e, frente a 0,37 g en el punto de partida. Pero los procesadores están ahora plenamente ocupados durante la comprobación del presupuesto: si se tiene en cuenta, es de 0,35 g, un 6 % menos que en el punto de partida. Desde el 26 de diciembre de 2026, varios Chrome se reparten las páginas durante esta comprobación, y cada página se mide ya con un solo tamaño de pantalla. Las traducciones han absorbido la mayor parte de la mejora: el sitio tiene unas cuatro veces más páginas que en noviembre, y cada una se comprueba. Antes de las páginas en alemán, una publicación duraba 161 segundos y emitía 0,28 g con el mismo cálculo. En local, con 4 procesadores como en GitHub, las 552 páginas de los cuatro idiomas tardan 141 segundos, frente a unos 13 minutos una tras otra con los dos tamaños.

En el caso de la lectura, el objetivo es una limitación, no una reducción. Una bajada del 6 % al año, alineada con la ITU-T L.1470, obligaría a acortar las fichas cada año: la fabricación del dispositivo representa más del 90 % de la huella y no depende del sitio. El sitio actúa, sin embargo, sobre ella al seguir siendo utilizable en dispositivos antiguos (criterios 2.2 y 2.4), lo que alarga su vida útil; este cálculo no mide ese efecto.

La evaluación se repite cada año en octubre, con la declaración de ecodiseño: el script da los nuevos valores, el tiempo medio de lectura, la duración media de las últimas publicaciones y la huella por minuto que se muestra bajo el título de las fichas.

## Presupuesto por página {id="budget-par-page"}

Cada página del sitio debe respetar este presupuesto en la primera carga: caché desactivada, página desplazada por completo, sin interacción.

| | Presupuesto | Máximo medido | Página más pesada |
|---|---:|---:|---|
| Peso transferido | 100 KB | 78 KB | [Declaración de ecodiseño](../declaration-ecoconception/), versión alemana |
| Peticiones | 10 | 7 | Todas las páginas, salvo las de inicio y de error |
| Elementos del DOM | 1500 | 1179 | [Ficha 6.5](../../rgesn/frontend/6-5_chargement-ressources/), versión alemana |

Medido el 31 de diciembre de 2026 en Chromium 159 en las 552 páginas del sitio, en francés, inglés, español y alemán, páginas de error incluidas, a 1366 × 768 y 390 × 844 píxeles: todas respetan el presupuesto. El DOM cuenta todas las etiquetas de la página, incluidas las de las imágenes SVG.

El presupuesto se comprueba en cada publicación, antes de la puesta en línea: el sitio compilado se sirve en local, comprimido con gzip, y cada página se carga en Chrome a 1366 × 768 píxeles. Una página carga los mismos archivos con todos los tamaños de pantalla: la medición a 390 × 844 píxeles, que lo comprueba, se repite cada año en octubre (opción `--all-sizes` del script `check-budget.py`). Si una página supera el presupuesto, la publicación falla. Cada página muestra en el pie su propio peso y su número de peticiones, obtenidos de esta medición y redondeados al KB superior.

A 512 kbit/s, la velocidad probada para el criterio 2.3, 100 KB se transfieren en 1,6 segundos aproximadamente.

El presupuesto se refiere a la carga de la página. No incluye la búsqueda: al empezar a escribir, esta descarga su biblioteca y su índice, en 2 peticiones y 420 KB (425 KB en francés), un peso que se anuncia en cuanto se abre (criterio 4.12).

Con la caché, pasar de una página a otra solo descarga el HTML: 1 petición y 24 KB como máximo. Una página que se vuelve a ver antes de una hora no requiere ninguna descarga; pasado ese plazo, solo se descarga de nuevo su HTML (criterio 6.2).
