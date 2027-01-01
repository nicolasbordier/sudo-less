---
weight: 100
title: "2.1 - Hardware profiles"
description: "RGESN criterion 2.1: why and how to define the hardware profiles a digital service supports, giving priority to compatibility with older equipment."
icon: "devices"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Has the digital service drawn up a list of the hardware profiles that users will be able to employ to access it?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.1 |
| **Phase** | Exploration |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | IT Manager, CSR/digital sustainability manager, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.1/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

A digital service that uses **only the latest generation of technical resources** can push users to **replace their equipment** to be able to access it (**hardware obsolescence**). As a result, some uses may be constrained by their devices. To allow for a wider choice of devices, including old ones, and to reduce the need to replace them, it is important to **profile the hardware** that users will be able to employ, both today and in future: minimum internet connection speed, screen size, microprocessor speed, number of Gb of RAM, touch screen or not, smartphone, tablet, etc. laptop, desktop computer, etc.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

**Define the profile of supported hardware**, **as old as possible**, to avoid any hardware obsolescence.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is **validated** if the profile of the equipment supported by the service, **as old as possible**, is defined and **included in the service's Ecodesign declaration of conformity**.

If some features require a newer version, **indicate the minimum versions** with and without support for those features.

Indicate any **future changes** to the minimum hardware requirements.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: IT Manager, Developer

**1. Find out what equipment target users really have**, using the targets defined in [criterion 1.2](../../strategie/1-2_cibles-utilisatrices/). The source depends on the service:
- **internal service**: the hardware inventory kept by the IT department, with GLPI for example ([criterion 2.7](../2-7_maintenance-decommissionnement/#complement-cartographie-des-dependances)), gives the exact model of the oldest workstation;
- **existing public service**: twelve months of reports from the analytics tool (device type and model, system, browser, resolution), bearing in mind the survivorship bias described in the [“Testing tools” tab of criterion 2.2](../2-2_anciens-terminaux/#complement-outils-de-test);
- **new service**: the interviews from criterion 1.2 and the [Baromètre du numérique](#sources-arcep-barometre-du-numerique), the French digital technology survey.

**2. Choose the reference device**: the oldest one the service commits to running on, not the team's own machine. Note its year of release, then derive the rest of the profile from it. On iPhone, Safari is updated along with iOS: the last iOS version a model receives also determines its browser version.

**3. Write the profile**, for each of the dimensions listed in the goal of the criterion. For example, for a fictional service:

| Dimension | Minimum profile | Where the value comes from |
|---|---|---|
| Device type | smartphone, tablet, computer; touch screen or mouse | targets from criterion 1.2 |
| Age | devices released in 2017 or later | findings from step 1 |
| System and browser | Android 8, iOS 15, Windows 10, and their browsers | [criterion 2.4](../2-4_anciennes-versions-os/) |
| Processor and memory | those of the reference device, for example 2 GB of RAM | device data sheet |
| Screen | 320 CSS px wide, the width in [RGAA criterion 10.11](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.11) | [criterion 2.5](../2-5_terminaux-affichage/) |
| Connection | minimum speed and latency | [criterion 2.3](../2-3_connexion-bas-debit/) |

**4. Obtain the reference device** for the tests in [criterion 2.2](../2-2_anciens-terminaux/), whose [“Testing tools”](../2-2_anciens-terminaux/#complement-outils-de-test) tab explains where to find reused equipment.

**5. Document** in the ecodesign declaration, as the testing methods require:
- the minimum profile;
- the features that need more, with their minimum version, for example “video calls require Android 10”;
- planned changes: when the minimum profile will change and how users will be told.

Review this profile at each [criterion 1.4](../../strategie/1-4_revue-ecoconception/) review, rather than letting it creep up as dependencies are updated.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: IT Manager, CSR/digital sustainability manager

RGESN criterion 2.1 echoes [recommendation 5 of the Specifications family](https://gr491.isit-europe.org/en/?famille=specifications&num_reco=5) of the [GR491](https://gr491.isit-europe.org/en/) (INR): “Prepare the monitoring of the project life cycle and performance indicators / Sustainable IT profit”. It takes the questions beyond the initial definition of the hardware profile:
- **Current situation**: is the equipment users have today assessed?
- **Impact of updates**: is the way software updates contribute to hardware obsolescence assessed and managed?
- **Target lifespan**: does the product aim for a defined lifespan?

{{% /tab %}}

{{% tab tabName="ARCEP - Baromètre du numérique" %}}

Occupation(s) concerned: CSR/digital sustainability manager, Developer

To base the profile on the equipment people actually have rather than on the latest models, the [Baromètre du numérique](https://www.arcep.fr/cartes-et-donnees/nos-publications-chiffrees/barometre-du-numerique/le-barometre-du-numerique-edition-2026.html) (Arcep, Arcom, CGE and ANCT, CRÉDOC survey of 4,145 people, February 2026 edition, in French) describes what the French population owned in 2025:
- 91% of people aged 12 and over have a smartphone, but those aged 70 and over remain the least equipped (73%), as do retired people (79%);
- 20% of the population bought a second-hand or refurbished smartphone, a rate that has been stable since 2022;
- 38% had at least one digital device repaired in the past three years.

A profile based on the project team's own hardware first excludes these second-hand, repaired or long-kept devices. For a service aimed at another country, look for the equivalent national survey.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: IT Manager, Developer

In [**“Provide cross-platform compatibility support”**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) ask teams to document the devices, systems and browsers supported, with their version ranges (“Document supported devices, operating systems, and browsers, including version ranges”), and to review this list with every new version. This is the minimum profile that criterion 2.1 asks to be published in the ecodesign declaration.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) publishes a complete profile. Its product, “intended for professionals in a standard office situation”, requires a 2-core processor at 2 GHz, 4 GB of RAM and a 1,200 × 800 screen, and the declaration states that “the display is not suited to smartphones”. It also gives the minimum browser versions, Firefox 109, Chromium 110 and Safari 14.1, tested “either directly or by emulation/virtualisation”. Yet this profile contradicts line 2.5 of the same declaration: at 1,200 × 800, the “Notes” component overflows the window, and it only displays correctly from about 1,760 pixels (see the [“Case studies”](../2-5_terminaux-affichage/#plus-loin-retours-dexperience) of criterion 2.5). A minimum profile is only worth something if it has been tested.

[SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (ecology ministries), also a web application, publishes a mobile profile: “**Mobile device with Android 6.0 or later (mobile devices from 2015 or later)**” and “**Mobile device with iOS 10.3 or later (devices from 2012 or later)**”. Giving both the system version and the year of the devices makes it possible to choose the test device for [criterion 2.2](../2-2_anciens-terminaux/).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: IT Manager, Developer

- [criterion 1.2](../../strategie/1-2_cibles-utilisatrices/) (target users): hardware profiles are derived from the targets;
- [criterion 2.2](../2-2_anciens-terminaux/) (older devices): the oldest profile determines what has to be tested;
- [criterion 2.3](../2-3_connexion-bas-debit/) (low-speed connection): the connection profile, alongside the hardware profile;
- [criterion 2.4](../2-4_anciennes-versions-os/) (older OS and browser versions): the software versions running on this hardware;
- [criterion 2.5](../2-5_terminaux-affichage/) (display devices): the screen sizes of this hardware.

{{% /tab %}}
{{< /tabs >}}
