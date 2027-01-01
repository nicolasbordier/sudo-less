---
weight: 1000
title: "8.10 - Asynchronous computing and transfers at the right time"
description: "RGESN criterion 8.10: schedule backups, imports and updates outside network peaks and when electricity is least carbon-intensive, with éCO2mix open data, and postpone mobile transfers until Wi-Fi is available."
icon: "schedule"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service factor in outside constraints to minimise the environmental impact of asynchronous computing and data transfers?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.10 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | High |
| **Applicability** | N/A if the digital service does not include asynchronous computing or data transfers |
| **Occupations concerned** | Programming manager, Software architect, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.10/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Plan energy-intensive asynchronous computing and data transfers (backup, updates, training, etc.) outside of daily power consumption peaks, for consumer algorithms and processing that can be time shifted. Adjust the timing of asynchronous computing and data transfers to avoid times when servers and networks are the most stressed, to avoid having to purchase new equipment to handle spikes. Prefer data transfers from a mobile device when it is connected to the wireline network (which is less sensitive to traffic than mobile networks in terms of resources and energy consumption).

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

1. Energy: avoid planning asynchronous computing or data transfers during daily peak power consumption times (when electricity production is the most carbon-intensive) for operations that can be time shifted (e.g. use the Ecowatt API developed by RTE and ADEME).

2. Infrastructure: delay important calculations and updates when computing resource availability is low (to avoid having to purchase new equipment).

3. Network: time shift heavy operations, by limiting the use of the internet between 7:00 p.m. and 11:00 p.m. For example, if a large update is ready to go live at 6:00 p.m., declare it ready to go live at 11:00 p.m.

When the mobile service is used on a mobile device that can connect to both a mobile and a wireline network, postpone non-urgent data transfers (e.g. non-critical updates, backups, statistical feedback) until the device is connected to the wireline network (Wi-Fi in particular).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The digital service must substantiate the implementation of methods used to stagger asynchronous computing and data transfers according to power availability (avoiding daily power consumption peaks which mean more carbon-intensive electricity), the load on internet infrastructures and possibly according to the availability of computing resources, when relevant, in the service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Programming manager, Software architect

**1. List the processing that can be deferred**: backups, imports, exports, reindexing, updates, model training. For each one, note the current time and the delay that is really acceptable.

**2. Start the processing when electricity is low-carbon**, or after a maximum delay. This script waits for the intensity to fall below a threshold, checking every 30 minutes:

```python
#!/usr/bin/env python3
"""Runs the command when the electricity produced in France is low-carbon,
after MAX_WAIT hours at the latest."""
import json, subprocess, sys, time, urllib.request

THRESHOLD = 25      # gCO2eq/kWh
MAX_WAIT = 16       # hours
URL = ('https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/eco2mix-national-tr/records'
       '?select=date_heure,taux_co2&where=taux_co2%20is%20not%20null&order_by=date_heure%20desc&limit=1')

end = time.time() + MAX_WAIT * 3600
while time.time() < end:
    try:
        reading = json.load(urllib.request.urlopen(URL, timeout=30))['results'][0]
    except Exception as e:
        print('éCO2mix unavailable:', e, file=sys.stderr)
        break
    print(f"{reading['date_heure']}: {reading['taux_co2']} gCO2eq/kWh", file=sys.stderr)
    if reading['taux_co2'] <= THRESHOLD:
        break
    time.sleep(30 * 60)

sys.exit(subprocess.call(sys.argv[1:]))
```

Tested on 30 October 2026: immediate start below the threshold, start at the deadline above it, and immediate start if the API does not respond. The command's exit code is preserved. In the crontab, starting at 11 pm covers the night and the middle of the following day, until 3 pm:

```
0 23 * * * /usr/local/bin/wait-co2.py /usr/local/bin/backup.sh
```

**3. On mobile, wait for Wi-Fi.** On Android, WorkManager postpones a task until its conditions are met:

```kotlin
val constraints = Constraints.Builder()
    .setRequiredNetworkType(NetworkType.UNMETERED)
    .setRequiresCharging(true)
    .build()

val upload = OneTimeWorkRequestBuilder<StatisticsUploadWorker>()
    .setConstraints(constraints)
    .build()

WorkManager.getInstance(context).enqueue(upload)
```

`UNMETERED` refers to a network that is not billed by volume, in practice Wi-Fi, and `setRequiresCharging(true)` waits for the device to be charging. On iOS, `allowsExpensiveNetworkAccess = false`, in the `URLSession` configuration, prohibits transfers over a mobile network.

**4. Document** in the ecodesign declaration: the processing deferred, the rule applied (threshold, window, maximum delay) and the source of the data.

{{% /tab %}}

{{% tab tabName="When is electricity least carbon-intensive?" id="Quand l'électricité est-elle la moins carbonée ?" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Software architect

Every quarter of an hour, RTE, the French transmission system operator, publishes an estimate of the emissions of French electricity production, as open data ([éCO2mix](https://odre.opendatasoft.com/explore/dataset/eco2mix-national-tr/), `taux_co2` field). Readings from 24 to 30 October 2026, Paris time:

| Hours | Average intensity |
|---|---:|
| 0:00 – 9:00 | 27 to 30 g/kWh |
| 10:00 – 15:00 | 17 to 24 g/kWh, minimum between 12:00 and 14:00 |
| 16:00 – 23:00 | 29 to 33 g/kWh, plateau from 17:00 to 23:00 |

Two lessons:
- **night is not the least carbon-intensive time**, at least that week: solar production lowers the intensity in the middle of the day;
- **the gap between days is greater than the gap between hours**: the daily average went from 14.5 g on 24 October to 39.8 g on 29 October.

A fixed time is therefore not enough. It is better to check the value at the time, with a maximum delay. The RGESN also mentions the Ecowatt API by RTE and ADEME, which flags days when the French power grid is under strain; it requires registration on RTE's portal.

The peak on the internet network, between 7 pm and 11 pm according to the RGESN, and the peak load of the servers should still be avoided in all cases.

{{% /tab %}}

{{% tab tabName="What cannot be deferred" id="Ce qui ne se décale pas" %}}

Occupation(s) concerned: Software architect

The criterion targets processing **that can wait**. An emergency notification, a payment or the response to a user's action cannot be deferred.

Nor does deferring reduce the amount of computation. It complements lighter processing, a cache ([criterion 7.1](../../backend/7-1_cache-serveur/)) or an incremental backup ([criterion 8.9](../8-9_duplication-donnees/)), which reduce what is computed or transferred.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Software architect, Programming manager

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link two factsheets to 8.10, [RWEB 0017](https://rweb.greenit.fr/en/fiches/RWEB_0017-avoid-transferring-large-amounts-of-data-for-processing-tasks) (processing data in the database rather than transferring them) and [RWEB 0025](https://rweb.greenit.fr/en/fiches/RWEB_0025-use-request-collapsing-as-much-as-possible) (grouping calls to a third-party service). They reduce the volume of transfers, but say nothing about their timing, which is the subject of 8.10.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Software architect, Programming manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) make this a success criterion, “Carbon shifting”, in the guideline [**“Assess the impact and requirements of data processing”**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing). It is about scheduling or grouping tasks “at a time when carbon intensity is lower”, based on real-time data from the power grid.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed and DiaLog's source code consulted on 13 December 2026.

| Site | Declaration | Justification |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not validated | “The asynchronous data import tasks take place at a fixed time on Mondays between 4 pm and 6 pm.” |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validation in progress | Processing possible at night, at a time chosen by the client |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not applicable | “The digital service does not include any asynchronous computing or data transfers.” |

**DiaLog** (beta.gouv.fr) now has more scheduled tasks than its declaration describes. According to its [source code](https://github.com/MTES-MCT/dialog):
- the import of orders from Litteralis runs from Monday to Friday at 16:15 UTC, i.e. 17:15 in Paris in winter. This is one of the most carbon-intensive hours of the week recorded, just before the network peak;
- other synchronisations run during the day;
- the purge of tokens and the full CSV export run at night.

If the business need allows it, the import could be moved to the middle of the day, or started by a script like the one in step 2.

**Musée d'arts de Nantes** (Nantes Métropole) offers processing “at night”. At night, demand on the network and server load are low. For electricity, in France, the middle of the day may be more favourable, as the éCO2mix readings show.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect

- [criterion 7.3](../../backend/7-3_traitement-arriere-plan/) (background processing): long processing moved to a background task becomes deferrable;
- [criterion 8.6](../8-6_localisation/) (location): the place of the computation determines the average carbon intensity, the time makes it vary;
- [criterion 8.5](../8-5_electricite-renouvelable/) (renewable electricity): consuming when the grid is low-carbon acts on the electricity actually produced.

{{% /tab %}}
{{< /tabs >}}
