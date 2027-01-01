---
weight: 300
title: "2.3 - Low-speed or offline connection"
description: "RGESN criterion 2.3: why and how to make sure a digital service can be used over a low-speed connection (3G, 512 Kbit/s) or offline."
icon: "wifi_off"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Can the digital service be used with a low-speed connection or offline?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.3 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | IT Manager, CSR/digital sustainability manager, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

If the digital service is aimed at a large audience, it will have **no control over the level of connectivity**. It is necessary to ensure that certain users who do not have broadband access are **not excluded**. In addition to bridging the digital divide, it is also a **best practice for the environment**. Indeed, users are not always aware of what slows down a digital service: the network connection, the digital service or the device being used. A lighter digital service therefore requires **far fewer network resources** to function.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Test the service’s usability with **low-speed connections**, measure and improve response time. Content can be delivered in **degraded quality** when necessary.

It is recommended that native applications include an **offline mode** for features that it is technically possible to provide offline.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Test the service’s usability with low-speed connections (**3G mobile and 512 Kbit/s fixed**) and **offline**. The criterion is **validated** if the digital service can be used without a network connection or with a dial-up connection. The **minimum speed** will be stipulated in the Ecodesign declaration of conformity.

*Editor's note: “dial-up connection” should be read as a low-speed connection (“{{< lang fr >}}connexion bas débit{{< /lang >}}” in the French text).*

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, IT Manager

**1. Set the two test profiles** from the testing methods, 3G on the move and 512 kbit/s fixed, specifying the upload speed and the latency, which the criterion does not give. For example:

| Profile | Download | Upload | Latency |
|---|---|---|---|
| 3G, “Regular 3G” profile in Firefox's developer tools | 750 kbit/s | 250 kbit/s | 100 ms |
| Low-speed fixed line | 512 kbit/s | 256 kbit/s | 100 ms |

**2. Calculate the minimum time** before testing: the weight transferred sets a floor. At 512 kbit/s, each MB transferred takes almost 16 seconds (8,000 kbit ÷ 512), not counting latency: a path that transfers 3 MB cannot take less than 47 seconds. It is the budget from [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) that makes a service usable at low speed.

**3. Test the critical paths under each profile**, in the browser with a custom profile in the developer tools (see [“Testing tools”](#complement-outils-de-test)), or automatically. With sitespeed.io, according to its documentation, the fixed-line profile is written as follows (on Linux, throttling first requires `sudo modprobe ifb numifbs=1` on the host machine):

```sh
docker run --cap-add=NET_ADMIN --rm sitespeedio/sitespeed.io \
  -c custom --downstreamKbps 512 --upstreamKbps 256 --latency 100 \
  --connectivity.engine throttle https://example.com/
```

**4. Check that nothing times out before the end.** At low speed, timeouts often break the service more than slowness does: a request abandoned by the client after 10 seconds, a file upload cut off by the server. Calculate the duration of each upload at the upload speed: 5 MB at 256 kbit/s takes more than 2 min 30 (40,000 kbit ÷ 256 = 156 s).

**5. Provide a degraded version** of heavy content, as the implementation section allows: smaller images, video in a lower definition ([criterion 5.3](../../contenus/5-3_definition-videos/)), loading on demand. The safest option is to leave the choice to the user, for example with a link to a lighter version. The Network Information API (`navigator.connection`), which estimates the connection speed, only exists in Chromium-based browsers: it can suggest this choice, not replace it.

**6. For a native application, test the offline mode** ([“Offline mode”](#complement-mode-hors-ligne) tab) in flight mode, for each feature that can do without a connection.

**7. Document** in the ecodesign declaration: the profiles tested (speeds and latency), the date, the result and the duration of each critical path, and what works without a connection.

{{% /tab %}}

{{% tab tabName="Offline mode" id="Mode hors ligne" %}}

Occupation(s) concerned: Developer

For **native applications**, the offline mode recommended by the criterion relies in practice on what is known as an **offline-first** architecture, built around three components:
- **Persistent local storage**: keep the data already viewed on the device (with [Room](https://developer.android.com/training/data-storage/room) on Android, [Core Data](https://developer.apple.com/documentation/coredata) on iOS, or a cross-platform solution based on SQLite such as [SQLDelight](https://sqldelight.github.io/sqldelight/) or [WatermelonDB](https://watermelondb.dev/)), so that the application displays it even without a network rather than failing on an empty screen.
- **Queue of actions written offline** (“outbox”): any user action that needs the network (submitting a form, a like, an edit) is saved locally, then replayed automatically as soon as the connection returns, through a deferred task — [WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager) on Android, [Background Tasks](https://developer.apple.com/documentation/backgroundtasks) on iOS — rather than failing silently or blocking the user.
- **Clear indication of the synchronisation status**: tell users that they are viewing cached data or that actions are waiting to be sent, to avoid any confusion about what the server has actually recorded.

**Conflict management** (the same data changed offline and then again on the server in the meantime) must be planned from the design stage: a “last write wins” strategy, merging, or manual resolution by the user, depending on how critical the data is.

{{% /tab %}}

{{% tab tabName="Testing tools" id="Outils de test" %}}

Occupation(s) concerned: Developer, IT Manager

Three complementary approaches to testing this criterion:
- **Browser developer tools** (free) simulate a reduced speed locally. In Firefox, open the tools (`F12`), go to the **Network** tab and choose a profile in the throttling menu, for example **Regular 3G** (750 kbit/s), the 3G profile from step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab. Chrome and Edge also let you create a custom profile, for example the fixed-line profile at 512 kbit/s.
- [WebPageTest](https://www.webpagetest.org/) (free tier) runs the test on machines around the world, throttling their connection according to predefined profiles (including 3G): the measurement depends neither on the tester's machine nor on their network.
- To **automate this test in CI/CD**: [sitespeed.io](https://www.sitespeed.io/documentation/sitespeed.io/connectivity/), with the command from step 3 of the [“Implementation”](#complement-mise-en-oeuvre) tab, or [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci), which accepts a custom speed through `settings.throttling` (see the [Implementation tools](../../../outils/par-phase-projet/implementation/) page). By default, Lighthouse loads the page without throttling, then calculates how long it would have taken at that speed; `throttlingMethod: 'devtools'` really throttles the connection.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, CSR/digital sustainability manager

Criterion 2.3 echoes [recommendation 6 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Ensure that the use of the service allows the control of impacts”, which deals directly with the data exchanged — the practical lever for making a service usable at low speed: are exchanges limited? Is the number of requests monitored? Are the volumes exchanged assessed and reduced (compression, minification)? Are there duplicate files? How many different domains are called?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer, IT Manager

The [“Testing, assessing, and maintaining”](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) chapter of the Designers Éthiques guide explicitly mentions criterion 2.3, with a directly actionable recommendation: check that the service works well on degraded connections, for example 3G. The goal is the same as in the RGESN: to prevent users from feeling forced to replace their hardware or change their subscription in order to access the service.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, IT Manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover both sides of the criterion:
- [**“Provide cross-platform compatibility support”**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support) asks teams to test with “slow, restricted or unstable connections”;
- [**“Optimize caching and support offline access”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access) asks them to “Keep essential content and functionality available during network interruptions”, for example with a Progressive Web App and a Service Worker. It thus extends to the web the offline mode that the RGESN recommends for native applications.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) gives figures for its test: “The unauthenticated home page, with a total weight of about 1.35 MB of data transferred (compressed), takes about 15 seconds to load completely and become usable, on a **Regular 3G** connection profile (750 kbps).” This time matches the floor given by step 2 of the [“Implementation”](#complement-mise-en-oeuvre) tab: 1.35 MB at 750 kbit/s takes at least 14.4 seconds. The authenticated page gives the same result, and the following pages are faster, as the service is a single-page application (SPA). However, the declaration does not test the fixed-line profile at 512 kbit/s, which the testing methods also require.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) document a test that goes further than simulation in DevTools: tested in Firefox with the “Regular 2G” profile (250 kbit/s) after clearing the cache, a speed below both thresholds in the testing methods, then validated in real conditions **on a train, including in tunnels and during network outages** (with video evidence). Thanks to Next.js and a PWA architecture, the text loads first, the images follow with lazy loading, and a caching system makes content that has already been loaded available offline — “which is handy on the train, for example.”

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: IT Manager, Developer

- [criterion 2.1](../2-1_profils-materiels/) (hardware profiles): which connection profile to choose;
- [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/) (weight and requests per screen): weight determines the loading time at low speed;
- [criterion 6.2](../../frontend/6-2_cache-navigateur/) (browser cache): a cached resource does not go through the network again;
- [criterion 6.3](../../frontend/6-3_compression-ressources/) (compression of resources): less data to transfer;
- [criterion 6.5](../../frontend/6-5_chargement-ressources/) (loading only useful resources): transfer only what is needed.

{{% /tab %}}
{{< /tabs >}}
