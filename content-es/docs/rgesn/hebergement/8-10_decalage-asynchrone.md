---
weight: 1000
title: "8.10 - Cálculos y transferencias asíncronos en el momento adecuado"
description: "Criterio 8.10 del RGESN: planificar copias de seguridad, importaciones y actualizaciones fuera de los picos de la red y cuando la electricidad tiene menos emisiones de carbono, con los datos abiertos de éCO2mix, y aplazar las transferencias móviles a la conexión wifi."
icon: "schedule"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Tiene en cuenta el servicio digital las limitaciones externas para minimizar el impacto ambiental de los cálculos y transferencias de datos asíncronos?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.10/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.10 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital no incluye cálculos ni transferencias de datos asíncronos |
| **Perfiles implicados** | Responsable de programación, Arquitecto de software, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.10/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Planificar los cálculos y transferencias de datos asíncronos (copias de seguridad, actualizaciones, entrenamiento...) que consumen mucha energía fuera de los picos diarios de consumo eléctrico, para los algoritmos y procesamientos de gran consumo que puedan aplazarse en el tiempo.

Ajustar el momento de los cálculos y transferencias de datos asíncronos para evitar los momentos en los que los servidores o las redes están más solicitados, a fin de evitar la compra de nuevos equipos para soportar los «picos». Preferir las transferencias de datos de un dispositivo móvil cuando este está conectado a la red fija (que es menos sensible a los usos que la red móvil en términos de recursos y de consumo energético).

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Configurar los cálculos y transferencias de datos asíncronos teniendo en cuenta estos parámetros:

- Energía: Evitar planificar los cálculos o transferencias de datos asíncronos en el momento de los picos diarios de consumo eléctrico (cuando la producción eléctrica tiene más emisiones de carbono) en el caso de las operaciones que puedan aplazarse en el tiempo (por ejemplo, utilizar la API Ecowatt desarrollada por RTE y la ADEME).
- Infraestructura: Aplazar los cálculos y actualizaciones importantes cuando la disponibilidad de los recursos de cálculo es baja (a fin de evitar la compra de nuevos equipos).
- Red: Se trata de aplazar las utilizaciones importantes, limitando la utilización de la red de internet entre las 19:00 y las 23:00. Por ejemplo, si una actualización voluminosa está lista para difundirse a las 18:00, declarar su puesta en producción a las 23:00. De forma complementaria, cuando el servicio móvil se utiliza en un dispositivo móvil que puede conectarse a una red móvil y a una red fija, aplazar las transferencias de datos no urgentes (por ejemplo: actualizaciones no críticas, copias de seguridad, envío de estadísticas) al momento en que el dispositivo esté conectado a la red fija (wifi, en particular).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El servicio digital justifica en la declaración de ecodiseño la aplicación de métodos para aplazar los cálculos y transferencias de datos asíncronos en función de la disponibilidad de la energía eléctrica (evitar los picos diarios de consumo eléctrico, que implican una electricidad con más emisiones de carbono), de la carga de las infraestructuras de internet y, eventualmente, en función de la disponibilidad de los recursos de cálculo cuando sea pertinente.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de programación, Arquitecto de software

**1. Enumerar los procesamientos que pueden aplazarse**: copias de seguridad, importaciones, exportaciones, reindexaciones, actualizaciones, entrenamientos de modelos. Para cada uno, anotar la hora actual y el plazo realmente aceptable.

**2. Lanzar el procesamiento cuando la electricidad emite poco carbono**, como máximo después de un plazo. Este script espera a que la intensidad baje de un umbral, con una comprobación cada 30 minutos:

```python
#!/usr/bin/env python3
"""Ejecuta el comando cuando la electricidad producida en Francia emite poco carbono,
como máximo después de ESPERA_MAX horas."""
import json, subprocess, sys, time, urllib.request

UMBRAL = 25         # gCO2eq/kWh
ESPERA_MAX = 16     # horas
URL = ('https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/eco2mix-national-tr/records'
       '?select=date_heure,taux_co2&where=taux_co2%20is%20not%20null&order_by=date_heure%20desc&limit=1')

fin = time.time() + ESPERA_MAX * 3600
while time.time() < fin:
    try:
        medida = json.load(urllib.request.urlopen(URL, timeout=30))['results'][0]
    except Exception as e:
        print('éCO2mix no disponible:', e, file=sys.stderr)
        break
    print(f"{medida['date_heure']}: {medida['taux_co2']} gCO2eq/kWh", file=sys.stderr)
    if medida['taux_co2'] <= UMBRAL:
        break
    time.sleep(30 * 60)
sys.exit(subprocess.call(sys.argv[1:]))
```

Probado el 30 de octubre de 2026: ejecución inmediata por debajo del umbral, ejecución al vencer el plazo por encima y ejecución inmediata si la API no responde. Se conserva el código de salida del comando. En la crontab, un inicio a las 23 h abarca la noche y las horas centrales del día siguiente, hasta las 15 h:

```
0 23 * * * /usr/local/bin/esperar-co2.py /usr/local/bin/copia.sh
```

**3. En el móvil, esperar a la conexión wifi.** En Android, WorkManager aplaza una tarea hasta que se cumplen sus condiciones:

```kotlin
val restricciones = Constraints.Builder()
    .setRequiredNetworkType(NetworkType.UNMETERED)
    .setRequiresCharging(true)
    .build()
val envio = OneTimeWorkRequestBuilder<EnvioEstadisticasWorker>()
    .setConstraints(restricciones)
    .build()
WorkManager.getInstance(context).enqueue(envio)
```

`UNMETERED` designa una red que no se factura por volumen, en la práctica la wifi, y `setRequiresCharging(true)` espera a que el dispositivo se esté cargando. En iOS, `allowsExpensiveNetworkAccess = false`, en la configuración de `URLSession`, prohíbe las transferencias por la red móvil.

**4. Documentar** en la declaración de ecodiseño: los procesamientos aplazados, la regla aplicada (umbral, franja, plazo máximo) y la fuente de los datos.

{{% /tab %}}

{{% tab tabName="¿Cuándo emite menos carbono la electricidad?" id="Quand l'électricité est-elle la moins carbonée ?" %}}

Perfiles implicados: Responsable de RSE/sostenibilidad digital, Arquitecto de software

RTE, el gestor de la red de transporte de electricidad francesa, publica cada cuarto de hora una estimación de las emisiones de la producción francesa, en datos abiertos ([éCO2mix](https://odre.opendatasoft.com/explore/dataset/eco2mix-national-tr/), campo `taux_co2`). Valores del 24 al 30 de octubre de 2026, en hora de París:

| Horas | Intensidad media |
|---|---:|
| 0 h – 9 h | de 27 a 30 g/kWh |
| 10 h – 15 h | de 17 a 24 g/kWh, mínimo entre las 12 h y las 14 h |
| 16 h – 23 h | de 29 a 33 g/kWh, meseta de 17 h a 23 h |

Dos enseñanzas:

- **la noche no es el momento con menos emisiones de carbono**, al menos esa semana: la producción solar hace bajar la intensidad en las horas centrales del día;
- **la diferencia entre los días supera la diferencia entre las horas**: la media diaria pasó de 14,5 g el 24 de octubre a 39,8 g el 29 de octubre.

Una hora fija no basta, por tanto. Es mejor consultar el valor del momento, con un plazo máximo. El RGESN cita también la API Ecowatt de RTE y de la ADEME, que señala los días de tensión en la red; requiere inscribirse en el portal de RTE.

El pico de la red de internet, entre las 19 h y las 23 h según el RGESN, y el pico de carga de los servidores deben evitarse en todos los casos.

{{% /tab %}}

{{% tab tabName="Lo que no se puede aplazar" id="Ce qui ne se décale pas" %}}

Perfiles implicados: Arquitecto de software

El criterio se refiere a los procesamientos **que pueden esperar**. Una notificación de emergencia, un pago o la respuesta a una acción del usuario no se aplazan.

El aplazamiento tampoco reduce la cantidad de cálculo. Es complementario de un procesamiento más ligero, de una caché ([criterio 7.1](../../backend/7-1_cache-serveur/)) o de una copia de seguridad incremental ([criterio 8.9](../8-9_duplication-donnees/)), que reducen lo que se calcula o se transfiere.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Arquitecto de software, Responsable de programación

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula al 8.10 dos fichas, [RWEB 0017](https://rweb.greenit.fr/es/fiches/RWEB_0017-evitar-la-transferencia-de-una-gran-cantidad-de-datos-para-realizar-un-tratamiento) (tratar los datos en la base de datos en lugar de transferirlos) y [RWEB 0025](https://rweb.greenit.fr/es/fiches/RWEB_0025-promover-el-request-collapsing) (agrupar las llamadas a un servicio de terceros). Reducen el volumen de las transferencias, pero no dicen nada de su momento, que es el tema del 8.10.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de software, Responsable de programación

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) hacen de ello un criterio de éxito, «{{< lang en >}}Carbon shifting{{< /lang >}}», en la ficha [**«{{< lang en >}}Assess the impact and requirements of data processing{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing). Se trata de programar o agrupar las tareas «{{< lang en >}}at a time when carbon intensity is lower{{< /lang >}}», según datos en tiempo real de la red eléctrica.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron y el código fuente de DiaLog se consultó el 13 de diciembre de 2026.

| Sitio | Declaración | Justificación |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No validado | «Las tareas asíncronas de importación de datos se realizan a una hora fija, el lunes entre las 16 h y las 18 h.» |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En curso de validación | Procesamientos posibles por la noche, a la hora que elija el cliente |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No aplicable | «El servicio digital no incluye cálculos ni transferencias de datos asíncronos.» |

**DiaLog** tiene hoy más tareas programadas de las que describe su declaración. Según su [código fuente](https://github.com/MTES-MCT/dialog):

- la importación de las ordenanzas desde Litteralis se ejecuta de lunes a viernes a las 16:15 UTC, es decir, las 17:15 en París en invierno. Es una de las horas con más emisiones de carbono de la semana medida, justo antes del pico de la red;
- otras sincronizaciones se ejecutan durante el día;
- la depuración de los tokens y la exportación CSV completa se ejecutan por la noche.

Si la necesidad del servicio lo permite, la importación podría pasar a las horas centrales del día, o lanzarse con un script como el de la etapa 2.

**El Museo de Arte de Nantes** propone los procesamientos «por la noche». Por la noche, la demanda en la red y la carga de los servidores son bajas. En cuanto a la electricidad, en Francia, las horas centrales del día pueden ser más favorables, como muestran los valores de éCO2mix.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software

- el [criterio 7.3](../../backend/7-3_traitement-arriere-plan/) (procesamiento en segundo plano): un procesamiento largo que pasa a segundo plano puede aplazarse;
- el [criterio 8.6](../8-6_localisation/) (localización): el lugar del cálculo fija la intensidad de carbono media; el momento la hace variar;
- el [criterio 8.5](../8-5_electricite-renouvelable/) (electricidad renovable): consumir cuando la red emite poco carbono actúa sobre la electricidad realmente producida.

{{% /tab %}}
{{< /tabs >}}
