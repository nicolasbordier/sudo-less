---
weight: 1000
title: "1.10 - Open APIs for hardware"
description: "RGESN criterion 1.10: why to document and open the APIs of connected objects and peripherals, so that working hardware does not become unusable when its software is abandoned."
icon: "api"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Does the digital service use documented and open APIs to interact with the hardware?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.10 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | High |
| **Applicability** | N/A if the digital service does not rely on a connected object or peripheral device |
| **Occupations concerned** | IT Manager, Developer, Systems architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.10/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

A connected object or device interacts with its environment via **APIs** (dedicated program access interfaces), typically called via a "pilot" or "**driver**" program, or an application on a smartphone.

- When these APIs are **not open**, it is often impossible to extend the object’s lifespan beyond that of the application or driver originally designed for the object: if this software is **abandoned**, a perfectly functional object or peripheral becomes **unusable**.
- When the APIs are **open** (documented and open use), a third-party developer can develop an **alternative application** and extend the life of the object or peripheral.

For connected objects marketed with an application or driver, the obsolescence of the application or driver marks the end of life for the object.

Open source software makes it possible to compensate for this obsolescence provided the APIs and formats are documented and open, the only way for third-party software developers to develop alternatives and extend the life of these objects or devices. It also makes it possible to run the connected object or device on operating systems that are not supported by the hardware designer.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

If the software/driver is associated with a piece of equipment, device or peripheral, the designer must provide **open and documented APIs** (application programming interfaces) to allow alternative digital services to be used on the device in the event of a **software defect or abandonment**, to **extend the life** of the object or device.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

If the digital service is based on the use of a device, equipment or peripheral, the provider must make available the **APIs necessary to operate** the connected object. The peripheral’s APIs must be **documented and open use**, so that an alternative program or driver can be created to extend the object or device's lifespan.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Systems architect

**1. Expose a local API**, on the user's network, in addition to the manufacturer's cloud: the object remains usable if the servers shut down. Bose's SoundTouch speakers are an example: they respond to HTTP commands on port 8090, and the application has controlled them locally since the cloud was shut down on 6 May 2026 ([Bose](https://www.bose.com/soundtouch-end-of-life)).

**2. Announce the object on the network** with a standard discovery protocol, mDNS and DNS-SD, rather than a manufacturer-specific mechanism. Third-party software can then find it without any configuration; on Linux, to check:

```sh
avahi-browse -rt _http._tcp
```

The first documentation of Bose's API, published on 7 January 2026, did not describe how to discover the speakers. Version 1.1 of 1 April added it ([SoundTouch Web API](https://assets.bosecreative.com/m/496577402d128874/original/SoundTouch-Web-API.pdf)).

**3. Describe the API in a standard format.** An [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0.html) file, readable by humans and by tools, is enough to generate documentation and clients. Example for a thermostat:

```yaml
openapi: 3.1.0
info:
  title: Local thermostat API
  version: 1.0.0
  license: { name: Licence Ouverte 2.0, identifier: etalab-2.0 }
servers:
  - url: http://thermostat.local:8080/api/v1
paths:
  /setpoint:
    get:
      summary: Read the temperature setpoint
      responses:
        "200":
          description: Setpoint in degrees Celsius
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Setpoint" }
    put:
      summary: Change the setpoint
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Setpoint" }
      responses:
        "204": { description: Setpoint saved }
  /readings:
    get:
      summary: Export the history of readings
      responses:
        "200":
          description: One line per reading
          content:
            text/csv:
              schema: { type: string }
components:
  schemas:
    Setpoint:
      type: object
      required: [celsius]
      properties:
        celsius: { type: number, minimum: 5, maximum: 30 }
```

With an open licence, this description can be freely reused, for example to generate a client. The CSV export meets the Data Act's requirement for a structured, commonly used and machine-readable format ([“Data Act (EU)”](#sources-data-act-ue) tab).

**4. Plan for the end of support** from the design stage (see [criterion 3.4](../../architecture/3-4_mises-a-jour-correctives/)): a final software version that enables local mode and, if possible, allows free firmware to be installed. Bose published its API and updated its application before the shutdown, but its speakers no longer receive security updates.

**5. Document** in the ecodesign declaration: the address of the API documentation, its licence, what works without the manufacturer's cloud, and the end-of-support plan.

{{% /tab %}}

{{% tab tabName="Tools and examples" id="Outils & cas concrets" %}}

Occupation(s) concerned: Developer, Systems architect

When the manufacturer does not offer an open API, the **free firmware** ecosystem sometimes makes it possible to take back control: [**Tasmota**](https://tasmota.github.io/docs/) (created by Theo Arends) is an open source firmware that replaces the proprietary firmware of thousands of Wi-Fi smart plugs and switches (often based on Tuya chips), so that they communicate **locally**, without depending on the manufacturer's cloud. [**Home Assistant**](https://www.home-assistant.io/), an open source home automation hub, then brings these devices together (via Tasmota, [ESPHome](https://esphome.io/) or third-party integrations) in a single, durable interface.

There is a caveat, however: since 2022, several manufacturers have **replaced the ESP8266** with other chips (Beken BK7231, Realtek RTL8720), which Tasmota does not support. Free firmware such as OpenBeken handles them, but the procedure is trickier. Free firmware therefore remains a **workaround**, not a substitute for genuinely opening up APIs from the design stage, which is what criterion 1.10 aims for.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="Data Act (EU)" id="Data Act (UE)" %}}

Occupation(s) concerned: IT Manager, Systems architect

For connected objects, this criterion partly overlaps with a **European legal obligation**: the Data Act deals with access to data, not with opening up control APIs or drivers. The [European Data Act](https://digital-strategy.ec.europa.eu/en/policies/data-act), which has applied since **12 September 2025**, requires manufacturers and connected service providers to make the data generated by a connected object **directly accessible** to the user and to third parties, in a **structured, commonly used and machine-readable format** (JSON, XML or CSV, for example), which often involves a **documented API**.

Connected objects and related services placed on the market since **12 September 2026** must also be designed so that this data is accessible by default (Article 3 of the regulation): an obligation that directly concerns manufacturers of connected objects, software publishers and integrators. The obligation applies to the data made available to users and third parties, **not** to the product's internal formats.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The consumer home automation sector provides, unfortunately in abundance, examples of the scenario this criterion seeks to avoid — objects whose **hardware still works, made unusable** by the shutdown of an API or a proprietary cloud service ([How-To Geek](https://www.howtogeek.com/smart-home-brands-that-bricked-products/)):

- **Revolv**: bought by Google/Nest in 2014, the home automation hub — sold with the promise of “lifetime” use — had its servers shut down as early as 2016, leaving every unit inert overnight.
- **Insteon**: in mid-April 2022, the company shut down its cloud servers without notice to its customers, some of whom had invested several hundred or even several thousand dollars in their installation. A group of users bought the company in June and restored the service in October 2022 ([Wikipedia](https://en.wikipedia.org/wiki/Insteon)).
- **Wink**: switched in 2020 to a paid monthly subscription to keep access to features (including the API) that had previously been included for free — without shutting down the service, but making it inaccessible to anyone who refused to pay.

By contrast, free firmware installed in time keeps these devices usable without the manufacturer's cloud (see [“Tools and examples”](#complement-outils-cas-concrets)).

This risk is not limited to home automation — two examples affecting other categories of hardware:

- **Virtual reality headsets**: with the Windows 11 24H2 update (2024), Microsoft **removed the Windows Mixed Reality portal from the system**, disabling all the headsets that relied on it — including the **HP Reverb G2** — unless users stayed on an earlier version of Windows. An unofficial driver, [**Oasis**](https://www.heise.de/en/news/HP-Reverb-G2-Co-New-driver-makes-Windows-VR-glasses-usable-again-10511180.html), developed by a former member of Microsoft's Mixed Reality team, relies directly on SteamVR (without depending on the removed portal) to bring these headsets back to life. It works with Nvidia graphics cards and, on Windows 11 24H2 or later, with recent AMD cards (RX 5000 and above); Intel cards still have no solution ([Oasis Steam page](https://store.steampowered.com/app/3824490/Oasis_Driver_for_Windows_Mixed_Reality)).
- **Smart speakers**: until March 2020, Sonos offered a 30% discount on a new model to anyone who activated, on their old speaker, a [“Recycle Mode”](https://www.digitalmusicnews.com/2020/03/06/sonos-scraps-recycle-mode/) that made it unusable after 30 days. The brand scrapped it after the controversy: a case of obsolescence organised by the manufacturer itself, rather than suffered.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: IT Manager, Developer

- [criterion 1.9](../1-9_technologies-standard/) (standard technologies): standard interfaces that other software can use;
- [criterion 3.4](../../architecture/3-4_mises-a-jour-correctives/) (corrective updates for equipment): documented hardware can continue to be updated;
- [criterion 2.2](../../specifications/2-2_anciens-terminaux/) (older devices): the same determination to extend the life of hardware;
- [criterion 1.8](../1-8_efforts-open-source/) (open source): the code that controls the hardware can be published.

{{% /tab %}}
{{< /tabs >}}
