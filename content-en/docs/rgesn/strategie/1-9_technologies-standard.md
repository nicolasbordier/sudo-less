---
weight: 900
title: "1.9 - Standard and interoperable technologies"
description: "RGESN criterion 1.9: why to favour standard, interoperable technologies (web rather than native) to combat device obsolescence."
icon: "integration_instructions"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Has the digital service been designed using standard, interoperable technologies rather than dedicated, closed-source technologies?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.9 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | IT Manager, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.9/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The goal is to **combat the equipment’s software-induced obsolescence**. Any digital service that strives to be the most **stable and sustainable over time** will extend the devices’ useful life.

Typically, the use of **new application programming interfaces (APIs)** or **new standards not supported by older devices** is likely to hasten devices’ obsolescence. As a result, **standards interoperability** is a crucial means of extending the devices’ useful life and their lifespan. As another example, **native applications** may need the latest OS (operating system) versions or even the latest versions of equipment to function, which leads to hardware obsolescence.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

**Well in advance of development**, assess feasibility with **standard technologies** (e.g., web rather than native applications) to meet the needs of users and occupations/team members. It is also a question of ensuring that the **APIs used are standard and are well supported** (JavaScript APIs in web browsers, for instance).

Relying on interoperable technologies creates the ability to combat **software obsolescence**. Similarly, building your service from **open source components** enables ongoing control over the maintenance of the code used, thereby improving the code’s longevity and reducing the risk of the hardware’s software-induced obsolescence.

In the event that a **native application is required** (e.g., in some cases, if the digital service requires particularly sensitive data processing), ensure that it uses standards that are **compatible with the main operating systems**.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verify that the digital service can be **used by the same interface on all relevant devices** (e.g. a Web app). If the digital service is a native application, assess the **need to have chosen to develop a native application**: technical constraints, control over target hardware?

The criterion is **validated** if the service is based on **interoperable standards that are common to the main ecosystems** (devices, operating systems, browsers, etc.).

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer

**1. Check an API's Baseline status before adopting it.** The W3C WebDX Community Group publishes the status of all web features in the [web-features](https://github.com/web-platform-dx/web-features) package, which can be read without Node.js:

```sh
curl -sL https://cdn.jsdelivr.net/npm/web-features/data.json -o web-features.json
for f in intl structured-clone share; do
  jq -r --arg f "$f" '.features[$f].status | "\($f): \(.baseline) \(.baseline_high_date // "")"' web-features.json
done
```

```
intl: high 2020-03-28
structured-clone: high 2024-09-14
share: false
```

`high`, `low` and `false` correspond to the statuses “Widely available” (since the date shown), “Newly available” and “Limited”, defined in the [“Tools”](#complement-outils) tab. Tested on 30 October 2026 with web-features 3.44.0. To check all the code at once, eslint-plugin-compat, presented under [criterion 2.4](../../specifications/2-4_anciennes-versions-os/), compares the APIs used with the list of target browsers.

**2. Replace a library with a standard API**, in the spirit of GR491 recommendation 3 ([“INR - GR491”](#sources-inr-gr491) tab):

| Need | Common library | Standard API | Widely available since |
|---|---|---|---|
| Format dates and numbers | Moment.js, Numeral.js | `Intl` | March 2020 |
| Cancellable HTTP requests | Axios | `fetch()` and `AbortController` | September 2021 |
| Deep-copy an object | Lodash's `cloneDeep` | `structuredClone()` | September 2024 |

For interface components (`<dialog>`, `<details>`…), see [criterion 4.5](../../ux-ui/4-5_composants-natifs/).

**3. Detect the feature, not the browser**, for an API that is still “Limited”. `navigator.share()` opens the system's share menu, but does not exist everywhere. The link works for everyone; the system menu replaces it where it exists:

```html
<a id="share" href="mailto:?body=https://example.com/page">Share by email</a>
<script>
  if ('share' in navigator) {
    document.querySelector('#share').addEventListener('click', (e) => {
      e.preventDefault();
      navigator.share({ title: document.title, url: location.href });
    });
  }
</script>
```

Tested on 30 October 2026 in Chromium 155 on Linux, which does not have `navigator.share`: the link remains a simple link. With a simulated `navigator.share`, clicking calls the share function with the page's title and address.

**4. For a native application**, justify this choice in the declaration (technical constraint, controlled target hardware), as the testing methods require, with the minimum versions of Android and iOS (see the [“Tools”](#complement-outils) tab).

**5. Document** in the ecodesign declaration: the standards chosen (HTML, CSS, “Widely available” JavaScript APIs), the exceptions and their fallback.

{{% /tab %}}

{{% tab tabName="Tools" id="Outils" %}}

Occupation(s) concerned: Developer

To check in practice that an API or a web feature is “standard and well supported” before adopting it:

- [**Baseline**](https://web.dev/baseline) (a cross-industry initiative of the W3C WebDX Community Group, supported by Google, Microsoft, Apple and Mozilla) gives a single, standardised verdict for each web feature: **Widely available** (supported by all major browsers for at least 2.5 years), **Newly available** (recent, not yet reliable on older devices) or **Limited** (partial support). This status is shown directly on [MDN Web Docs](https://developer.mozilla.org/) and [Can I Use](https://caniuse.com/) pages.
- A **Web App** (or even a [Progressive Web App](https://web.dev/learn/pwa/progressive-web-apps)) remains, by design, the most direct way to meet the criterion: a single HTML/CSS/JS code base, natively interoperable between operating systems and devices, without going through an app store or requiring a minimum OS version. Two quantified case studies confirm this (see the [“Case studies”](#plus-loin-retours-dexperience)).

On mobile, three additional pointers:

- [**Can I Use**](https://caniuse.com/) and **Baseline** also cover mobile browsers (Chrome Android, Safari iOS, Samsung Internet): a “Widely available” feature is also widely available on mobile, not only on desktop.
- **Android System WebView**, the rendering engine used by applications that embed web content, has been updated **via the Play Store independently of the Android version** since Android 5 (2014) — a concrete argument in favour of embedded web content: a phone stuck on an old version of Android keeps an up-to-date rendering engine, unlike native APIs, which are frozen by the system version, but only as long as Google supports that version. Since version 139 (August 2025), the Chromium code on which Chrome and WebView are based has required at least Android 10 ([Chromium](https://groups.google.com/a/chromium.org/g/chromium-dev/c/vEZz0721rUY)).
- [**PWABuilder**](https://www.pwabuilder.com/) (Microsoft, open source) packages an existing Progressive Web App as an installable application for the Play Store, via [Bubblewrap](https://github.com/GoogleChromeLabs/bubblewrap), and for the App Store — useful when a presence in an app store is required, without giving up a single, interoperable web code base.

If a truly native application is still necessary, avoid setting a `minSdkVersion` (Android) or a minimum iOS version higher than strictly necessary from a technical standpoint: each step up without justification immediately excludes older devices from the service, contrary to the goal of the criterion.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: IT Manager, Developer

RGESN criterion 1.9 corresponds directly to [recommendation 4 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) of the [GR491](https://gr491.isit-europe.org/en/) (INR): “Reduce the effects of obsolescence”, whose first criterion is classed as **“Essential”**. It takes the questions beyond the simple web/native choice:

- **Backward compatibility**: is the intended backward compatibility range explicitly defined?
- **Light version**: is there a lighter version of the service for older equipment or limited connections?
- **Future compatibility**: will older equipment remain compatible, and within what limits?

[Recommendation 3](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3) (“Use environments and tools that limit impacts”) of the same family adds a directly actionable criterion: could the expected feature be covered by a **native capability of the browser**, rather than by an external dependency?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer

In [**“Provide cross-platform compatibility support”**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) ask teams to document the devices, systems and browsers supported, with their version ranges, and to maintain this compatibility “for as long as reasonably possible”. They also ask for the service to be tested on slow or unstable connections and on old or low-powered devices, like criteria [2.2](../../specifications/2-2_anciens-terminaux/) and [2.3](../../specifications/2-3_connexion-bas-debit/).

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) validates this criterion with a simple justification that can be directly transposed: “The digital service is a web application based on interoperable standards that are common to the main ecosystems (devices, operating systems, browsers…).”

This case illustrates the logic of the criterion well: unlike other criteria in this family (1.7, 1.8) where compliance requires a dedicated effort, choosing a **standard web architecture from the design stage** makes criterion 1.9 almost automatic — whereas a native application would require, after the fact, justifying this choice and documenting its compatibility limits in the ecodesign declaration.

Two quantified case studies, documented by their own engineering teams, confirm how much lighter and more compatible a Web App can be:

- [**Twitter Lite**](https://web.dev/case-studies/twitter) (2017): the PWA weighed only **600 KB** compared with **23.5 MB** for the equivalent native Android application — 1 to 3% of its size — with average loading time reduced by 30% for logged-in users, and up to 70% less data thanks to image optimisation.
- [**Uber (m.uber.com)**](https://www.uber.com/GB/en/blog/m-uber/) (2017): designed to weigh only **50 KB** so as to remain usable on 2G networks, it is described by the engineering team as “compatible with all modern browsers”, with an app-like experience on low-end devices, “including those not supported by our native client”. This is the most direct illustration of the gain in backward compatibility that this criterion aims for.

More radical still, [Low-tech Magazine](https://solar.lowtechmagazine.com/2018/09/how-to-build-a-low-tech-website/) takes the same logic of technological sufficiency to the extreme, while sticking to open standards: a **static** site (no generation at each visit), no JavaScript framework, image weight reduced to a minimum, no logo, no video, no cookies or advertising. The site is even hosted on a **server powered 100% by solar energy** — which means that its availability depends on sunshine, something it openly states rather than hides (source: [ADEME, review of low-tech approaches — Digital factsheet](https://librairie.ademe.fr/economie-circulaire-et-dechets/5421-demarches-low-tech.html), in French, 2021).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: IT Manager, Developer

- [criterion 1.8](../1-8_efforts-open-source/) (open source): open technologies that anyone can maintain;
- [criterion 1.10](../1-10_api-materiel/) (open APIs for hardware): documented interfaces for hardware;
- [criterion 2.4](../../specifications/2-4_anciennes-versions-os/) (older OS and browser versions): standards remain supported by older versions;
- [criterion 4.5](../../ux-ui/4-5_composants-natifs/) (native components): the standard components of the browser or the system.

{{% /tab %}}
{{< /tabs >}}
