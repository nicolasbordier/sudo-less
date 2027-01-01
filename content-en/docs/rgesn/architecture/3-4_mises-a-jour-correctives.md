---
weight: 400
title: "3.4 - Corrective updates for equipment"
description: "RGESN criterion 3.4: why and how to guarantee that corrective updates are available throughout the expected lifespan of the equipment tied to the service (IoT, connected objects)."
icon: "security_update_good"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service guarantee the supply of patch updates throughout the entire expected lifespan of the devices and software tied to the service?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Architecture |
| **Criterion** | 3.4 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A for digital services that are not marketed with an associated device |
| **Occupations concerned** | Project leader, Software architect, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The obsolescence of software marketed with a device linked to a digital service (e.g. operating system, connected object software, voice assistants, etc.) often renders the equipment unusable, whereas its lifespan could be extended if the software were maintained for a longer period of time. This is particularly important in the context of the development of the Internet of Things (IoT), characterised by connected equipment that requires continuous maintenance to ensure optimal operation, security, and interoperability. The goal is therefore to limit the contribution to obsolescence of service-related equipment by ensuring the availability of patch updates throughout their expected lifetime.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Maintain the digital service for the duration of device’s expected lifespan. This means providing an appropriate support infrastructure, technical and financial resources, and long-term maintenance planning – consistent with the hardware’s estimated lifespan. Dedicated equipment and connected objects (IoT) are targeted here, for instance.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate this criterion, indicate the duration of the service’s maintenance in the Ecodesign declaration of conformity and verify that updates are actually available throughout the life of the associated devices.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Project leader, Software architect

**1. Set the expected lifespan of the equipment**, then the support period that follows from it. The [Cyber Resilience Act](#sources-cadre-reglementaire-europeen) (Article 13(8)) requires the support period to reflect the length of time during which the product is expected to be in use, with a minimum of five years, unless the product is expected to be used for less time. Start from how long users are expected to use it, not from the release date of the next model.

**2. Take stock of the software components and when their support ends.** The period promised cannot exceed that of the building blocks that receive the fixes: kernel, distribution, libraries, the chip manufacturer's development kit. The same article also allows the support of third-party components that provide core functions to be taken into account. The [endoflife.date](https://endoflife.date/) API, also mentioned under [criterion 3.5](../3-5_dissociation-mises-a-jour/#complement-support-a-long-terme-lts), gives these dates:

```sh
curl -s https://endoflife.date/api/v1/products/yocto/ \
  | jq -r '.result.releases[] | select(.isLts) | "\(.name)  end of support: \(.eolFrom)"'
```

For example, for an embedded Linux device placed on the market in December 2026 with a promise of eight years of support, i.e. until December 2034 (dates recorded on 12 December 2026):

| Component | Latest LTS version | End of support |
|---|---|---|
| Yocto Project | 6.0 | April 2030 |
| Linux kernel | 6.18 | December 2028 |

Both stop before the end of the commitment. At least one migration to the next LTS version must therefore be planned and budgeted for, or components with longer support chosen. For example, the [Civil Infrastructure Platform](https://www.cip-project.org/about/linux-kernel-core-packages) project (Linux Foundation) maintains “Super-Long-Term Stable” kernels for ten years, but only for the subsystems and drivers selected by its members.

**3. Set aside the resources**, as the implementation section asks: who monitors the vulnerabilities of the components listed, who produces and tests the fixes, with what annual budget and until when. Distributing fixes also has a lasting cost: the Cyber Resilience Act (Article 13(9)) requires each security update to remain available for at least ten years after it is issued, or for the remainder of the support period if that is longer.

**4. Test each fix on the oldest hardware revision still in service.** A fix that no longer fits in flash memory, or that slows the equipment down, creates the very obsolescence that the criterion seeks to avoid. Deliver fixes separately from feature updates ([criterion 3.5](../3-5_dissociation-mises-a-jour/)) and, if possible, incrementally ([criterion 3.6](../3-6_mises-a-jour-incrementielles/)).

**5. Prepare for the end of support** from the design stage: a final update that leaves the equipment usable without the manufacturer's servers, and an API open to third parties ([criterion 1.10](../../strategie/1-10_api-materiel/#complement-mise-en-oeuvre)). The Cyber Resilience Act (Article 13(19)) also requires users to be notified when the end of support is reached, where technically feasible.

**6. Document** in the ecodesign declaration, as the testing methods require: the end-of-support date of each model, at least the month and the year, which the Cyber Resilience Act requires to be stated at the time of purchase; the components on which it depends; the address of a dated log of the updates published, which makes it possible to check that they remain available; and the end-of-support plan.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="European regulatory framework" id="Cadre réglementaire européen" %}}

Occupation(s) concerned: Project leader, CSR/digital sustainability manager

This criterion matches, without mentioning them, three European texts that impose a legal obligation where the RGESN makes a recommendation:
- The [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) ([Regulation (EU) 2024/2847](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2847), in force since 10 December 2024, fully applicable on 11 December 2027) requires manufacturers of products with digital elements to provide **free security updates for a minimum of 5 years** after they are placed on the market — or for the expected lifetime of the product if it is shorter.
- [Directive (EU) 2019/771](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L0771) on the sale of goods requires that, for any goods with digital elements, the **updates necessary to keep the goods in conformity** are provided for the period that the consumer may reasonably expect, without putting a figure on it.
- For smartphones and tablets, the ecodesign [Regulation (EU) 2023/1670](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1670), applicable since 20 June 2025, puts a figure on this period: a manufacturer that releases operating system updates must make them available free of charge for all units of the model **until at least 5 years after the end of its placement on the market**, and security fixes at the latest four months after the fix has been released in the original system.

These texts complement one another: the Cyber Resilience Act targets **security** updates, the Sale of Goods Directive maintaining **conformity**, and Regulation 2023/1670 the period of availability on mobile devices. Documenting compliance with them in the ecodesign declaration helps to meet the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle), without replacing them: the maintenance period must cover the whole expected lifespan of the equipment.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not applicable”**, without further justification. This is the exclusion provided for by the “Applicability” line: FACE is a web service, marketed without an associated device.

For consumer hardware, [Fairphone](https://www.fairphone.com/software-longevity) publishes the update history of each model. The Fairphone 3, released in 2019, received its last update in June 2026, almost seven years later. The Fairphone 5 (2023) is guaranteed for at least eight years, with five major Android updates. Google (Pixel 8, October 2023) and Samsung (Galaxy S24, January 2024) have since extended their own commitment to **7 years** of updates.

Bose's SoundTouch speakers, also mentioned under [criterion 1.10](../../strategie/1-10_api-materiel/#complement-mise-en-oeuvre), show step 5 of the [“Implementation”](#complement-mise-en-oeuvre) tab applied at the end of life rather than from the design stage. Bose published their local API on 7 January 2026 and updated the application so that it controls them without its servers, before shutting down its cloud on 6 May 2026. The speakers remain usable, but no longer receive security updates.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

- [criterion 1.10](../../strategie/1-10_api-materiel/) (open APIs for hardware): APIs that allow others to take over after the end of support;
- [criterion 3.5](../3-5_dissociation-mises-a-jour/) (separating updates): fixes delivered without feature updates;
- [criterion 3.6](../3-6_mises-a-jour-incrementielles/) (incremental updates): fixes that only transfer what changes;
- [criterion 2.2](../../specifications/2-2_anciens-terminaux/) (older devices): how long the equipment remains usable.

{{% /tab %}}
{{< /tabs >}}
