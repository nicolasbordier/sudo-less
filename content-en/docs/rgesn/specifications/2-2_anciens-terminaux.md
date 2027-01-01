---
weight: 200
title: "2.2 - Older device models"
description: "RGESN criterion 2.2: why and how to make sure a digital service can be used on older equipment (7 to 10 years old), to avoid replacing it prematurely."
icon: "history"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Can the digital service be used on older model devices?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.2 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | IT Manager, CSR/digital sustainability manager, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

According to the ADEME-Arcep study, devices – and their production in particular – account for **65% to 90% of ICT’s environmental footprint**, depending on the indicator considered. **Extending devices’ lifespan** is therefore an essential lever for reducing the environmental impacts of digital technology. The digital service must limit its contribution to their obsolescence by running **on the oldest possible devices**.

*Editor's note: the French text gives 65% to 92%.*

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Ensure that the digital service is **compatible with old equipment for each feature**. For instance, this criterion can be added in tests or QA (Quality Assurance) audits.

Clarification of the criterion:

- This refers to **compatibility with hardware** and not with an operating system or any other software running the digital service (e.g. a browser). It is therefore not a question of making the digital service compatible with software or operating systems for which security updates have not been made.
- The definition of **“usable”** here: degraded mode accepted but without loss of essential or critical functionality or content for the service.
- If the digital service is a **native application**: the digital service must be usable on equipment put on the market **seven or more years ago**, using the latest version of the operating system offered by this equipment.
- If the digital service runs on a **web browser**: the digital service must be usable on devices equipped with a microprocessor that was put on the market **ten years ago or more**.
- For other digital services, their use must be guaranteed on devices or peripherals put on the market seven or more years ago.
- **A longer compatibility period is recommended**. In this case, specify the goal, e.g. in the Ecodesign declaration of conformity.
- This criterion does not exclude the use of recent features enabling a reduction in the environmental impacts as long as the service remains available on older versions (principle of **continuous improvement**).

*Editor's note: the French text refers to the principle of progressive enhancement (“{{< lang fr >}}amélioration progressive{{< /lang >}}”), not “continuous improvement”.*

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Monitor implementation according to the nature of the service by verifying the following:

- If the digital service is a **native application**: test the digital service’s critical features on an older device (e.g. a smartphone, tablet or smart TV), in other words that was put on the market **seven or more years ago**, using the latest version of the operating system offered by this equipment.
- If the digital service runs on a **web browser**: the critical features must work on a laptop – or other device, as long as this is consistent with the devices most commonly used by the service’s target users, defined by criterion 1.2 – equipped with a microprocessor that was put on the market **ten years ago or more**.
- For other digital services: test the service’s critical features on a device (e.g. connected device) that was released on the market seven years ago or more.

Indicate the **hardware and software characteristics** of the old equipment that allows the service to operate in the service’s Ecodesign declaration of conformity.

Take into account **when the assessment was performed** and not the date the service went live.

The criterion is **validated** if the service is usable under the abovementioned conditions.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, IT Manager

**1. Work out the threshold at the date of the test**, not at the date the service went live. The testing methods require equipment put on the market at least 10 years ago for a web service, and 7 years ago for a native application or another service. For a test in December 2026, this means a processor released in December 2016 or earlier, or a smartphone released in December 2019 or earlier, running the last OS version it receives. Equipment that meets the threshold one year also meets it in the following years: it only has to be obtained once (see [“Testing tools”](#complement-outils-de-test)).

**2. Identify the processor** of a candidate machine:

```sh
# Linux
grep -m1 'model name' /proc/cpuinfo
# Windows (PowerShell)
Get-CimInstance Win32_Processor | Select-Object Name
```

The release date appears on the manufacturer's product page. For example, 6th generation Intel Core processors (“Skylake”) were released in 2015: a laptop that has one is suitable for any test carried out from 2026 onwards.

**3. Write the scenario for the critical features**, with the expected result for each. “Usable” allows a degraded mode, but no loss of critical functionality or content: for each step, note whether it succeeds, and how long it takes. For a web service, these two lines, pasted into the console after a page has loaded, give the time taken:

```js
const n = performance.getEntriesByType('navigation')[0];
console.log(`page interactive: ${Math.round(n.domInteractive)} ms, fully loaded: ${Math.round(n.loadEventEnd)} ms`);
```

Running the same scenario on a recent machine gives the difference to comment on in the declaration. If a step fails, the **Performance** tab of the developer tools shows which scripts are keeping the processor busy: making them lighter benefits every device.

**4. Keep a safeguard between two tests.** The processor slowdown simulated by the developer tools is no substitute for real hardware, but it does flag regressions: by default, Lighthouse simulates a processor 4 times slower for its mobile measurements, and its continuous integration tool fails any version that exceeds the budget from [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/).

**5. Document** in the ecodesign declaration, as the testing methods require: the model of the equipment, the processor and its year of release, the memory, the system and the browser with their versions, the date of the test and the result for each critical feature. For example, for a fictional service: “Tested on 12 December 2026 on a laptop from 2016: Intel Core i5-6200U (2015), 8 GB of RAM, Ubuntu 24.04 and Firefox 158. All five critical paths succeed; the map displays in 6 s, compared with 2 s on a recent machine.”

{{% /tab %}}

{{% tab tabName="Testing tools" id="Outils de test" %}}

Occupation(s) concerned: Developer, IT Manager

To carry out real tests on old equipment rather than relying on emulation:
- The French [Ordi3.0](https://www.ordi3-0.fr/) network (302 certified organisations reusing IT equipment in 2025) is a practical source of old, inexpensive machines, in the spirit of the [End of life](../../../outils/par-phase-projet/fin-de-vie/) page.
- [BrowserStack](https://www.browserstack.com/) (paid) gives remote access to a catalogue of real devices and OS versions. This is useful when no old device is available in-house, and better than an emulator, which does not faithfully reproduce the real limits of an old microprocessor.

**A point of method**, from [RWEB factsheet 0058](https://rweb.greenit.fr/en/fiches/RWEB_0058-ensure-compatibility-with-older-devices-and-software-configurations): traffic statistics are not enough to justify dropping an old device or browser, because of **survivorship bias** — users who can already no longer access the service because of their configuration do not, by definition, appear in these statistics. Field research is still needed to find out what equipment the service's target users actually have.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: IT Manager, Developer

Criterion 2.2 directly echoes [recommendation 4 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Reduce the effects of obsolescence”, also mentioned under [criterion 1.9](../../strategie/1-9_technologies-standard/): is the intended backward compatibility range defined? Is a lighter version of the service available for older equipment or limited connections? Will older equipment remain compatible, and within what limits?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer, IT Manager

The [“Testing, assessing, and maintaining”](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) chapter of the Designers Éthiques guide explicitly mentions this criterion: testing the service on old devices helps validate criterion 2.2, and testing it on old browser and OS versions helps validate [criterion 2.4](../2-4_anciennes-versions-os/).

The guide quotes a figure from 2021: **37% of French people** changed their smartphone because the old one no longer worked properly or because its operating system was no longer up to date.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, IT Manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) deal with this criterion in [**“Provide cross-platform compatibility support”**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support). They ask teams to “Avoid planned obsolescence” and to test under a range of conditions, including “older or low-performance devices”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) writes: “The digital service is a web product. It has been successfully tested on a **10-year-old laptop** running **Debian Linux**.” The test meets the criterion's 10-year threshold, but the declaration gives neither the processor, nor the memory, nor the browser version, which the testing methods require. These characteristics only appear in its line 2.1, as a minimum profile (see the [“Case studies”](../2-1_profils-materiels/#plus-loin-retours-dexperience) of criterion 2.1).

The [ecodesign declaration of Alt Impact](https://altimpact.fr/ecoconception-du-site/) (a site run by ADEME, audited by Conserto, RGESN v1) aims for “any mobile equipment dating from 2014 (year Y-10) or later”. The audit checks this compatibility on real configurations through BrowserStack, including a Galaxy Tab S7 and a Galaxy A11 released in 2020, then on a low-powered device: a **Raspberry Pi 3 (2016) running RPiOS and Chromium 90** (1024×768 screen). The site remains usable, including its CO2 footprint calculator, with only a slowdown on loading. Yet none of the devices tested dates from 2014: the stated goal has not been checked. Its tests on old browsers appear under [criterion 2.4](../2-4_anciennes-versions-os/#plus-loin-retours-dexperience).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) publish videos of their tests: a **2017 Samsung J3 running Android 7**, a **Samsung Galaxy S5 running Android 6.0.1**, and Windows XP, 7 and 10. The Windows XP test runs in a UTM emulator on an M1 Mac, limited to **512 MB of RAM and a 1 GHz CPU**: as pointed out in the [“Testing tools”](#complement-outils-de-test) tab, an emulator does not reproduce the real limits of an old processor. The declaration does not claim complete success and describes the degradation observed: “the service works on old devices, but it is less comfortable to use: emojis are not rendered, and accessibility is reduced because the text does not adapt perfectly in old browsers.”

The [life cycle assessment of the Treebal messaging service](https://gauthierroussilhe.com/book/treebal/) (Eric Fourboul and Gauthier Roussilhe for Treebal, study carried out from November 2021 to March 2022) quantifies this lever on a real service. Smartphones account for 83% of the carbon footprint of a message sent, mainly because of their manufacture. Keeping a phone for 4 years instead of 3 reduces this footprint by about 20%, and 6 years instead of 3 by about 40%. For mineral and metal resources, the gain at 6 years is 31%. These results rest on an assumption: the study allocates to the service a share of the phone's manufacture proportional to the time spent on it (3 hours a day). To keep the service usable on old devices, Treebal ships its own root certificates, among other measures (see [criterion 2.4](../2-4_anciennes-versions-os/)).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: IT Manager, Developer

- [criterion 2.1](../2-1_profils-materiels/) (hardware profiles): which old devices to choose;
- [criterion 2.4](../2-4_anciennes-versions-os/) (older OS and browser versions): an old device often has an old system;
- [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) (weight and requests per screen): a light screen remains usable on a modest device;
- [criterion 6.5](../../frontend/6-5_chargement-ressources/) (loading only useful resources): less code to run on a slow processor;
- [criterion 3.4](../../architecture/3-4_mises-a-jour-correctives/) (corrective updates for equipment): the updates that extend the life of the device.

{{% /tab %}}
{{< /tabs >}}
