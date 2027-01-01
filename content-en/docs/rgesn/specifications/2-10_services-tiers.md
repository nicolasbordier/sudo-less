---
weight: 1000
title: "2.10 - Third-party services"
description: "RGESN criterion 2.10: why and how to consider the environmental impacts of third-party services (analytics, video, social media, captcha…) when selecting them."
icon: "hub"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## Has the digital service considered the environmental impacts of third-party services used when selecting them?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Specifications |
| **Criterion** | 2.10 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | High |
| **Applicability** | N/A if the digital service does not use third-party services |
| **Occupations concerned** | Partnership manager, Software architect, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.10/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Third-party services are services supplied by outside providers (developers, organisations or companies) that provide ready-to-use features (e.g. audience tracking, video player, social media news feed, captcha mechanism, etc.) thereby saving from having to redevelop them in-house. The goal is thus to reduce the environmental impacts of third-party services, i.e. which are not the product of in-house development.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

In most instances, a measurement from an A/B analytical testing tool will reveal its environmental impacts and so help in decision-making on the environmental aspect. Take into account the measurements provided by the third-party service with regard to environmental impact reduction by conducting assessments or comparisons to validate the choice.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Monitor implementation. In particular, check whether the third-party services on which the digital service relies validate the following criteria:

- For all of the third-party services provided, validation of criteria 1.4 and 1.5;
- As a supplementary measure:
  - If the analysed third-party service is a video, check validation of the following criteria: 4.4, 4.11, 4.12, 4.15, 5.3, 5.4 and 5.5;
  - If the analysed third-party service is a social network, have the third-party service check validation of the following criteria: 4.1, 4.6, 4.9, 4.12, 4.13 and 4.15;
  - If the analysed third-party service is an image generator, have the third-party service check validation of the following criteria: 4.6, 4.11, 4.12, 4.13 and 4.15.

List the third-party services used and record their progress with respect to these criteria in the Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Software architect, Partnership manager

**1. List the third-party services actually loaded.** In the **Network** tab of Chrome's developer tools, the filter `-domain:example.com -domain:*.example.com` hides the site's own requests: the status bar then gives the number of requests and the weight transferred for third-party services alone. Repeat for each page template, then after accepting cookies, as some services only load at that point. Request Map Generator ([“Measurement tools”](#complement-outils-de-mesure) tab) also shows cascading calls.

**2. Measure with and without each service**, the comparison suggested by the implementation section. In Chrome, the **Request conditions** panel of the developer tools (“Network request blocking” before Chrome 144) blocks a domain without touching the code; in a Playwright test, `page.route(/youtube\.com/, route => route.abort())` does the same. The difference in weight, requests and processor time between the two measurements gives the cost of the service.

**3. Check the criteria listed in the testing methods**, according to the type of service, and note the status of each one. Most providers do not publish an ecodesign declaration: say so, and base the decision on the measured cost. For example, for a fictional service:

| Third-party service | Function | Measured cost | Criteria required | Decision |
|---|---|---|---|---|
| Embedded video player | tutorials | 1.3 MB before any playback | 1.4, 1.5, 4.4, 4.11, 4.12, 4.15, 5.3 to 5.5: not published | facade, player loaded on click |
| Social media feed | news | 600 KB, 40 requests | 1.4, 1.5, 4.1, 4.6, 4.9, 4.12, 4.13, 4.15: not published | replaced with a link |

**4. Look for the lightest alternative** before comparing two providers: a simple link, a facade that only loads the service on interaction ([“Lightweight alternatives”](#complement-alternatives-legeres)), or nothing at all.

**5. Document** in the ecodesign declaration the list of third-party services and their progress against the criteria, as the testing methods require, including when the provider publishes nothing.

{{% /tab %}}

{{% tab tabName="Lightweight alternatives" id="Alternatives légères" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

For the most common families of third-party services, there are leaner alternatives that often respect privacy better:
- **Analytics**: the tracking script of [Matomo](https://matomo.org/) 5 weighs 22 KB transferred with gzip, compared with 4 KB for that of [Umami](https://umami.is/) and 1.3 KB for that of [Plausible](https://plausible.io/) (measured on 12 December 2026). All three are open source and can be self-hosted, and can run without a consent banner in France: Plausible and Umami do not store any cookie, and Matomo can be configured without cookies or under the CNIL exemption (see the [“Implementation”](../../strategie/1-6_collecte-donnees/#complement-mise-en-oeuvre) tab of criterion 1.6).
- **Video**: [lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed) (Paul Irish) only displays a clickable thumbnail and does not load the YouTube player until it is clicked. Its script and stylesheet together weigh less than 6 KB with gzip, plus the thumbnail image. The cost of the full player is measured as in step 2 of the [“Implementation”](#complement-mise-en-oeuvre) tab.
- **Captcha**: the lightest option is to do without one. A honeypot field, hidden from people and from screen readers but filled in by bots, loads nothing. If a captcha is still necessary, [Cloudflare Turnstile](https://www.cloudflare.com/products/turnstile/) and [hCaptcha](https://www.hcaptcha.com/) do not depend on Google, unlike reCAPTCHA; measure their weight in the same way before choosing.

{{% /tab %}}

{{% tab tabName="Measurement tools" id="Outils de mesure" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

To get an objective view of the real weight of the third-party services already in place, [Request Map Generator](https://requestmap.webperf.tools/) (Simon Hearne, based on the WebPageTest API) generates an interactive map of all the requests triggered by a page, distinguishing internal domains from third-party ones and showing the requests that these trigger in turn. This is useful for seeing the extent of third-party services before deciding whether to keep them in light of the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle).

For an Android application, third-party services are libraries embedded in the application itself: analytics, advertising, crash reports. The [εxodus](https://reports.exodus-privacy.eu.org/en/) platform of the French non-profit Exodus Privacy lists the trackers and permissions of applications published on Google Play. Its [exodus-standalone](https://github.com/Exodus-Privacy/exodus-standalone) tool runs the same analysis on an APK file, in a few seconds, and fits into the delivery pipeline: its exit code is the number of trackers detected, which fails the build as soon as a tracker appears. The `-i` option ignores those whose presence the team has accepted. OCTO gives an [example of integration into GitLab](https://blog.octo.com/detectez-les-pisteurs-sur-android-avec-exodus-standalone) (in French). The analysis is static: it spots the code of a tracker, without knowing whether it runs. Exodus Privacy does not analyse iOS applications, which are protected by Apple's encryption.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

Criterion 2.10 echoes one of the criteria in [recommendation 5 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=5) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “"Less is More": Focus on essential features and simplify your interface”: are third-party services (social media feeds, social walls, carousels, Google Maps, etc.) being used simply because they are convenient, to make up for a lack of resources for producing content?

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) match this criterion directly: the factsheet [**RWEB 0059 — “Replace the official social network sharing buttons”**](https://rweb.greenit.fr/en/fiches/RWEB_0059-replace-the-official-social-network-sharing-buttons) notes that the official Facebook, X or Pinterest plugins are JavaScript libraries that are heavy to download and generate many requests, and recommends replacing them with a direct link to the sharing page. The simplest solution is still an HTML link, without JavaScript:

```html
<a href="https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fexample.com%2Fpage">Share this page on Facebook</a>
```

The factsheet itself points out that this good practice is not limited to social networks — the same principle (a direct link rather than an embedded widget) applies to the other third-party services in the [“Lightweight alternatives”](#complement-alternatives-legeres) tab.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

The chapter on [plugins and widgets (7.5)](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party) of the Designers Éthiques guide explicitly mentions RGESN criteria **2.10 and 4.4**. It recommends limiting the use of widgets and plugins (social media icons, Google Maps, embedded videos…) and gives a telling example: the Google Maps plugin alone weighs about 1 MB, to be compared with the real value it brings to the user.

The guide asks three questions that can be used directly as a checklist: do all users need this map? Does its added value justify its weight? Would a simple link not be enough for the users who are really interested? As an alternative to Google Maps, the guide suggests a link to [OpenStreetMap](https://www.openstreetmap.org/) rather than an embedded plugin (it also mentions Qwant Maps, which closed in June 2024).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) include a guideline that matches criterion 2.10 almost point by point, [**“Address unsustainable practices in your supply chain as if they were your own”**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own): review third-party content and services (plugins, widgets, feeds, maps, carousels, tracking scripts) from the design stage, use as few as possible and prefer the lightest options, and require third-party providers to meet the same standards of compliance, security and data retention as for internal code.

The guideline adds two practical points that match the other tabs of this factsheet: only load third-party content when the user interacts with it (rather than when the page loads), and prefer simple alternatives, such as a link to a form, to embedding a complete widget.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not applicable”**: “The digital service relies on the internal third-party service Chorus (through an API), for: batches, various checks. No environmental impact study of this third-party service exists to date. However, this service is not public and provides information that it alone holds.”

Yet the criterion is only not applicable if the service does not rely on any third-party service. Chorus, the French government's financial information system, is imposed and has no alternative, but it is still a third-party service: the testing methods require it to be listed with its progress against criteria 1.4 and 1.5. A “Not validated” status with this explanation would have been more accurate than non-applicability.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (a site run by ADEME, audited by Conserto) marks this criterion **“Not validated”**, naming the two third-party services responsible: “The integration of two third-party services with a significant impact should be questioned: Google Tag Manager, impactco2.fr impact calculator.” The audit gives figures for the second: the calculator “is not optimised (66 requests on loading + 2 MB of data) and considerably increases the environmental impact of the page”, and concludes that “the way this service is integrated needs to be reviewed”. A single poorly integrated widget thus affects two criteria, 2.10 and [2.9](../2-9_composants-interface/).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion “Validated” in their assessment of 21 September 2026. They list each third-party service with what it costs when a page is displayed: Ikoula for hosting, Cloudflare for delivery, and Wysistat for analytics, “the only third-party script loaded in the browser”. Mailchimp, Brevo, Stripe and HelloAsso are called from their server, “and therefore add no request to the reader's browser”. The site includes “no advertising network, no social media button, no tag manager”. However, the declaration does not specify the progress of these services against criteria 1.4 and 1.5, which the testing methods require.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

- [criterion 4.4](../../ux-ui/4-4_activation-service-tiers/) (enabling third-party services): only load a third-party service at the user's request;
- [criterion 2.8](../2-8_fournisseurs-impacts-environnementaux/) (suppliers): the same requirement, set out in contracts;
- [criterion 2.9](../2-9_composants-interface/) (interface components): assessing off-the-shelf components;
- [criterion 1.6](../../strategie/1-6_collecte-donnees/) (data collection): analytics, the most common third-party service.

{{% /tab %}}
{{< /tabs >}}
