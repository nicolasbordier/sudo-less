---
weight: 400
title: "2.4 - Older OS and browser versions"
description: "RGESN criterion 2.4: why and how to make sure a digital service can be used on older versions of operating systems (5 years) and web browsers (2 years)."
icon: "update"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Can the digital service be used with older versions of the operating system and web browsers?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.4 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not rely on an OS or a web browser |
| **Occupations concerned** | IT Manager, CSR/digital sustainability manager, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The aim is to allow **older operating systems and web browsers** to be used, to **extend their lifespan**. As operating systems and browsers are sometimes linked to a device, this practice can partially reduce the digital service’s contribution to their obsolescence. This criterion takes into account European provisions to ensure the availability of patch updates for **five-year old operating systems**.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

If the digital service is a **native application**, it must support the latest versions of supported operating systems and be usable on older versions of these OS (excluding patch updates), **up to five years old**, taking into account the first release of a stable version.

If the digital service runs on a **web browser**, it must support the latest versions of web browsers (excluding patch updates) and be usable on older versions of major web browsers, **up to two years old**, taking into account the first release of a stable version.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Monitor implementation according to the nature of the service by verifying the following:

- If the digital service is a **native application**: test the digital service’s critical features on supported operating systems that are **five years old**, taking into account the first release of a stable version.
- If the digital service runs on a **web browser**: test that critical features work on major web browsers in a version that is **at least two years old**, taking into account the first release of a stable version.

The digital service’s Ecodesign declaration of conformity must specify:

- If the digital service is a native application: the **minimum versions** of the supported operating systems.
- If the digital service runs on a web browser: list the software requirements and minimum versions of compatible web browsers and their **year of release**. The **cause of the incompatibility** of the previous version should be added, if said cause can be diagnosed.

If some features require a newer version, indicate the minimum versions with and without support for those features.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, IT Manager

**1. Work out the minimum versions at the date of the test.** The criterion counts from the first stable release: two years for browsers, five years for the systems of a native application. MDN's compatibility data gives browser release dates, in a few dozen KB per browser (on macOS, replace `date -d '2 years ago'` with `date -v-2y`):

```sh
D=$(date -d '2 years ago' +%F)
for b in chrome edge firefox safari safari_ios chrome_android; do
  curl -s "https://cdn.jsdelivr.net/gh/mdn/browser-compat-data/browsers/$b.json" \
  | jq -r --arg d "$D" '.browsers[] | .name + " " + ([.releases | to_entries[]
      | select(.value.release_date <= $d)] | max_by(.value.release_date)
      | .key + " (" + .value.release_date + ")")'
done
```

On 12 December 2026, it returns Chrome and Edge 131, Firefox 133 and Safari 18.2 (macOS and iOS), released in November and December 2024. For a native application, the endoflife.date API, used under [criterion 3.4](../../architecture/3-4_mises-a-jour-correctives/#complement-mise-en-oeuvre), gives the systems released at least five years ago: on the same date, Android 12 (October 2021) and iOS 15 (September 2021).

**2. Write these versions into the project configuration**, so that build and checking tools apply them (see [“Testing tools”](#complement-outils-de-test)):
- **web**: a `.browserslistrc` file. Browserslist's `baseline widely available` query selects the versions that support every “Widely available” Baseline feature, interoperable for at least 30 months in the main browsers. Check that the versions selected go back at least as far as those from step 1;
- **Android**: `minSdk = 31` (Android 12) in `build.gradle.kts`. Every year Google Play requires a recent `targetSdk`, but it is `minSdk` that sets the oldest version on which the application can be installed;
- **iOS**: the deployment target, `IPHONEOS_DEPLOYMENT_TARGET = 15.0`.

**3. Test the critical features on these versions.** Chrome for Testing publishes old versions of Chrome: `npx @puppeteer/browsers install chrome@131` installs one alongside the usual browser. Mozilla keeps every version of Firefox on [ftp.mozilla.org](https://ftp.mozilla.org/pub/firefox/releases/). For Safari, you need an Apple device that has stayed on the right version, or a service such as BrowserStack.

**4. Use recent features without excluding older versions**, through progressive enhancement: `@supports` in CSS, testing for the API before calling it in JavaScript (`if ('share' in navigator)`). The recent feature remains a bonus, not a condition of access.

**5. Document** in the ecodesign declaration, as the testing methods require: the minimum versions and their year of release, and the cause of the incompatibility of the previous version when it is known. The messages from eslint-plugin-compat and doiuse name the feature responsible. For example, for a fictional service: “Works with Chrome and Edge 131, Firefox 133 and Safari 18.2 (late 2024) and later versions. Animated transitions between screens use the View Transitions API, which Firefox has supported since version 144 (October 2025); with an earlier version, the screen changes without animation.”

{{% /tab %}}

{{% tab tabName="Testing tools" id="Outils de test" %}}

Occupation(s) concerned: Developer, IT Manager

To define and check a software compatibility range rather than discovering it afterwards:
- [Browserslist](https://browsersl.ist/) (open source) declares, in a single file shared by Autoprefixer, Babel, ESLint or PostCSS, the range of browsers supported, for example the `baseline widely available` query from step 2 of the [“Implementation”](#complement-mise-en-oeuvre) tab. Build tools then apply the CSS prefixes and polyfills this range needs, and the browsersl.ist site displays the versions a query selects.
- [eslint-plugin-compat](https://github.com/amilajack/eslint-plugin-compat) and [doiuse](https://github.com/anandthakker/doiuse) (a PostCSS plugin), both open source, read this configuration and make linting fail as soon as a JavaScript API or a CSS property is not supported by the declared range, without having to set up a real browser.
- [BrowserStack](https://www.browserstack.com/) (paid) gives access to real old versions of browsers and systems, for checking critical features by hand on the oldest versions supported.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: IT Manager, Developer

Criterion 2.4 echoes [recommendation 4 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Reduce the effects of obsolescence”, which [criterion 2.2](../2-2_anciens-terminaux/) also mentions for hardware: is the intended backward compatibility range defined? Applied here to software versions rather than hardware, the question becomes: how old can the browser or OS be for the service still to be guaranteed to work, and is this limit documented?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer, IT Manager

The [“Testing, assessing, and maintaining”](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) chapter of the Designers Éthiques guide explicitly mentions this criterion, as a direct continuation of [criterion 2.2](../2-2_anciens-terminaux/): for criterion 2.4, it recommends also testing on old versions of browsers and operating systems. Testing on old hardware (2.2) must therefore be complemented by testing on **old software versions**, as the two dimensions (hardware and software) can diverge: an old device may run an up-to-date browser, and vice versa.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, IT Manager

In [**“Provide cross-platform compatibility support”**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) ask teams to maintain compatibility “for as long as reasonably possible”, as long as the components still in use meet security and operational requirements. They also ask them to state whether an update is major, with the risk of reducing performance, or one of the “smaller updates that fix issues or improve security”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) lists its minimum versions and their release dates: “The digital service, in the form of a web application, displays correctly in the following browsers: Firefox 109.0 (January 2023) or later, Chrome/Chromium/Edge 110.0 (January 2023) or later (TODO to be checked), Safari 14.1 (April 2021) or later, i.e. on Apple computers dating from 2012 or later.” The “TODO to be checked” note was justified: according to MDN's data, Chrome 110 and Edge 110 were released on 7 and 9 February 2023. As the criteria were assessed on 17 January 2025, only Firefox 109, released on 17 January 2023, is exactly the two years old required; Chrome and Edge 110 are slightly younger. The mention of Safari links the browser version to the age of the device (Macs from 2012), as in [criterion 2.2](../2-2_anciens-terminaux/).

The [ecodesign declaration of “Les entreprises s'engagent”](https://lesentreprises-sengagent.gouv.fr/eco-conception) (last updated on 25 November 2022) goes beyond the minimum required by this criterion: “The service supports all browser versions that are less than **5 years** old and that cover more than 0.2% of the market in France” — two and a half times the minimum two-year backward compatibility required by the RGESN. This declaration follows version 1 of the framework (2022).

The [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, on v2 of the RGESN) marks this criterion “Validated”, referring to a list of browsers published in its legal notice: Google Chrome 63+, Internet Explorer 9+, Microsoft Edge 16+, Mozilla Firefox 52+, Firefox Quantum ESR 60+, Safari 11+. These versions date from 2011 to 2018, and Microsoft has not maintained Internet Explorer since June 2022: a list like this must say when and how it was tested, since the testing methods require critical features to be checked.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (a site run by ADEME, audited by Conserto) words its policy as a rule rather than a fixed list — “compatibility with browsers from years Y to Y-3” — validated with [BrowserStack](https://www.browserstack.com/) on real configurations, up to an extreme case: **Windows XP with Chrome 49 or Opera 36**, judged compatible with PCs aged 15 years or more. However, the audit notes a limit: the built-in carbon footprint calculator performs poorly under reduced CPU, which shows that broad browser compatibility does not in itself guarantee good performance for every component of the page.

The [life cycle assessment of the Treebal messaging service](https://gauthierroussilhe.com/book/treebal/CONCLUSION.html) (Eric Fourboul and Gauthier Roussilhe for Treebal, 2021-2022) describes a less visible cause of incompatibility. A system that no longer receives updates keeps the same list of root certificates. When one of them expires, HTTPS connections fail, even though the application itself would still work. Treebal therefore includes in its mobile application the root certificates it needs. The study recommends making this type of practice permanent, along with backward compatibility and fallback solutions. [Criterion 2.2](../2-2_anciens-terminaux/) gives the gain it calculates for smartphone lifespan.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: IT Manager, Developer

- [criterion 2.2](../2-2_anciens-terminaux/) (older devices): the two criteria are tested together;
- [criterion 1.9](../../strategie/1-9_technologies-standard/) (standard technologies): standards remain supported by older versions;
- [criterion 5.1](../../contenus/5-1_format-images/) (image format): a recent format needs a fallback;
- [criterion 3.4](../../architecture/3-4_mises-a-jour-correctives/) (corrective updates for equipment): how long a system continues to receive fixes.

{{% /tab %}}
{{< /tabs >}}
