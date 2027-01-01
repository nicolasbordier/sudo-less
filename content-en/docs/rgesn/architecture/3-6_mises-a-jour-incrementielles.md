---
weight: 600
title: "3.6 - Incremental updates"
description: "RGESN criterion 3.6: why and how to offer incremental updates rather than replacing all of the service's code with each update."
icon: "difference"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service offer incremental updates, to avoid replacing the entire code with each update?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Architecture |
| **Criterion** | 3.6 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not provide updates |
| **Occupations concerned** | Software architect, Project leader, Quality control manager, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.6/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Updating applications can consume a great deal of data if the digital service’s entire code is updated. This criterion aims to drastically reduce the amount of data needed for an update. This means limiting updates to incremental additions.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Favour incremental updates (only modified data are transferred) or separating binary code into small chunks that are only downloaded if their code has changed. The goal is not to replace the program’s entire code every time an update is delivered.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Whenever possible, use an update mechanism that does not require replacing the program’s entire code with each update. If necessary, a full update of the program code can be provided for "reset" or "self-healing" features.

The criterion is validated if incremental updates are favoured for the digital service, aside from "reset" and "self-healing" features.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Software architect, Quality control manager

**1. Measure what an update makes users download again.** For a web service, a returning visitor only downloads again the files whose address has changed, provided that their name contains a fingerprint of their content (`app.33cc.js`) and that they are cached for a long time ([criterion 6.2](../../frontend/6-2_cache-navigateur/)). Comparing the files produced by two successive versions gives the size of the difference:

```sh
(cd v1/dist && find . -type f -exec sha256sum {} + | sort) > v1.txt
(cd v2/dist && find . -type f -exec sha256sum {} + | sort) > v2.txt
comm -13 v1.txt v2.txt | awk '{ print $2 }' | (cd v2/dist && xargs du -cb) | tail -1
```

The last line gives the total, in bytes before compression, of new or modified files, to be compared with the weight of `v2/dist`. If a small fix changes almost every file, the cause is often a single file that contains all the code: separate the dependencies, which rarely change, from the application code with the bundler's splitting option (*chunks*).

**2. Order the layers of container images.** An image ([Docker](https://docs.docker.com/build/cache/), OCI) is a stack of immutable layers, each identified by a checksum: only modified layers are rebuilt, sent to the registry and downloaded again by the servers. Arrange them from the least to the most frequently modified:

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
```

A change to the code only rebuilds and transfers the last layer; the dependencies are only reinstalled if `requirements.txt` changes. On a server already running the previous version, `docker pull` only downloads the missing layers (“Pull complete”): if they are all missing with every version, the order needs reviewing.

**3. Split up installed applications**, on mobile with the app stores' mechanisms ([“Application updates (mobile)”](#complement-mises-a-jour-applicatives-mobile)), on workstations with a binary diff ([“Software updates”](#complement-mises-a-jour-logicielles-navigateurs-desktop)).

**4. Keep full downloads for resets**, the only exception allowed by the testing methods: an explicit “reset” or “repair” function, which clears the cache or reinstalls everything, and never the default behaviour of an update.

**5. Document** in the ecodesign declaration the mechanism chosen for each channel (web, containers, mobile, workstation) and the share downloaded again with the latest version. For example, for a fictional service: “version 2.5 required 180 KB out of 1.2 MB to be downloaded again, i.e. 15%”.

{{% /tab %}}

{{% tab tabName="Application updates (mobile)" id="Mises à jour applicatives (mobile)" %}}

Occupation(s) concerned: Software architect, Project leader

The two main mobile app stores have each developed a mechanism for splitting the binary, a practical illustration of the criterion's “separating binary code into small chunks”:
- **Android**: the [Android App Bundle](https://developer.android.com/guide/app-bundle) format, mandatory for new applications published on Google Play since August 2021, allows Google Play to serve each device an APK limited to its processor, screen density and language; [Play Feature Delivery](https://developer.android.com/guide/playcore/feature-delivery) only downloads certain modules on demand. For an update, Google Play only sends a patch between the installed version and the new one. Since file-by-file patching was introduced in 2016, an update has weighed on average **65% less** than the full application, compared with 47% with bsdiff ([Google](https://android-developers.googleblog.com/2016/12/saving-data-reducing-the-size-of-app-updates-by-65-percent.html)).
- **iOS**: Apple's [“App Thinning”](https://help.apple.com/xcode/mac/current/en.lproj/devbbdc5ce4f.html) only delivers to each device the resources for its configuration (screen resolution, architecture), instead of a universal binary. **On-Demand Resources**, which downloaded certain content only when the user needed it, were declared deprecated at WWDC 2025, in favour of [Background Assets](https://developer.apple.com/videos/play/wwdc2025/325/), which follows the same principle.

In both cases, the principle is the one the criterion asks for: the more finely the binary is split beforehand, the more a later update can be limited to the parts that have really changed.

{{% /tab %}}

{{% tab tabName="Software updates (browsers, desktop)" id="Mises à jour logicielles (navigateurs, desktop)" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

For software installed on workstations, the best documented case is that of **binary diffing**: a patch that only contains the bytes changed between two versions of an executable, instead of the full binary.

[**Courgette**](https://www.chromium.org/developers/design-documents/software-updates-courgette/), the algorithm developed by Google for Chrome updates, improves on the generic [bsdiff](https://www.daemonology.net/bsdiff/) algorithm: it first disassembles the executable code to normalise relative addresses, then calculates the difference. In the example documented by [the Chromium blog](https://blog.chromium.org/2009/07/smaller-is-faster-and-safer-too.html), the patch went from **6.7% of the size of the full binary with bsdiff alone to 0.76% with Courgette**, i.e. about 9 times less. Chromium's code now contains its successor, [Zucchini](https://chromium.googlesource.com/chromium/src/+/HEAD/components/zucchini/README.md), designed for the same use.

This mechanism corresponds directly to the first option mentioned in the criterion's [“Implementation”](#rgesn-mise-en-oeuvre) section: “incremental updates” where “only modified data are transferred”, as opposed to splitting the binary into independent modules (the approach illustrated by [“Application updates (mobile)”](#complement-mises-a-jour-applicatives-mobile)).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) have no guideline on update mechanisms, but [**“Modularize bandwidth-heavy components”**](https://www.w3.org/TR/web-sustainability-guidelines/#modularize-bandwidth-heavy-components) overlaps with the underlying principle of the criterion: “Split large or bandwidth-heavy components into smaller modules that load only when needed. Avoid excessive splitting, as it can increase overhead, reduce caching efficiency, and make code harder to maintain.”

The W3C is concerned with the initial load, criterion 3.6 with updates, but splitting serves both: with code split into independent modules, only the modified modules have to be transferred again, as with Android App Bundle or iOS App Thinning ([“Application updates (mobile)”](#complement-mises-a-jour-applicatives-mobile)). The warning against excessive splitting also applies to updates: each module adds a request and a version to keep track of.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not applicable”**, without further justification. Yet the “Applicability” line only excludes services without updates. FACE is a single-page web application written with Angular ([criterion 3.1](../3-1_architecture-composants/#plus-loin-retours-dexperience)): at each deployment, its users' browsers download the modified files again, which is the web case in step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab. The declaration could have stated whether these files carry a fingerprint of their content, which limits the new download to the modified files only.

Three other web services show that the declaration and the way the service actually works do not always coincide. Findings of 13 December 2026:
- [Les e-novateurs](https://les-enovateurs.com/eco-conception) consider that the criterion “is not aimed at a web service” and mark it “Not applicable”. Yet Next.js names their files after their content (`/_next/static/css/bde73138bb0390cb.css`) and serves them with `Cache-Control: public, max-age=31536000, immutable`: a reader only downloads again what has changed.
- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) does not cover the criterion, although its files follow the same principle (`/build/app.69ef393d.css`, cached for a year).
- The [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) validates it, as its updates are, in its view, incremental “as for most websites”. Yet its files only carry a version number (`jquery.min.js?ver=3.7.1`) and arrive without `Cache-Control` or `Expires`: the browser has to guess how long to keep them. Its declaration acknowledges this under [criterion 6.2](../../frontend/6-2_cache-navigateur/): “Client-side caching is not in place.”

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect, Quality control manager

- [criterion 3.5](../3-5_dissociation-mises-a-jour/) (separating updates): the **nature** of the update, patch or feature, whereas 3.6 is about the **volume** transferred;
- [criterion 6.2](../../frontend/6-2_cache-navigateur/) (browser cache): files that are cached and named after their content, so that a deployment only requires the changed ones to be downloaded again;
- [criterion 3.4](../3-4_mises-a-jour-correctives/) (corrective updates for equipment): fixes provided throughout the lifespan of the equipment, which incremental updates make lighter.

{{% /tab %}}
{{< /tabs >}}
