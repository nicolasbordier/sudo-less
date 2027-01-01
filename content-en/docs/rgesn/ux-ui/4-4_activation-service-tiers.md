---
weight: 400
title: "4.4 - User's choice to enable a third-party service"
description: "RGESN criterion 4.4: why and how to let users decide whether to enable a third-party service, rather than loading it systematically by default."
icon: "cookie"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Does the digital service give users the ability to enable a third-party service?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.4 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Low |
| **Applicability** | N/A if the service does not rely on third-party services |
| **Occupations concerned** | Developer, Quality control manager, Data protection manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Limit the loading on of third-party services that are not necessary for the service to operate properly. For instance, without cookies enabled, some video players are disabled and awaiting consent to be able to watch the video.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

If not critical to the service’s essential features, only load third-party services underlying the digital service at users’ explicit request.

If the third-party service requires the processing of personal data, this criterion aligns with a GDPR obligation to request consent before any processing of personal data, including as part of the provision of a third-party service.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the activation of third-party services incorporated into the digital service is conditional on the clear and explicit consent of the user, from a data protection standpoint where applicable, along with specific information on the possible environmental cost.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Data protection manager

**1. Take stock of the third-party services** loaded when each page template opens: in the **Network** tab of the developer tools, with the cache disabled, sort by the **Domain** column and note everything that does not come from the service itself. Then assess each service, for example for a fictional service:

| Third-party service | Loaded | Essential? | Personal data | Decision |
|---|---|---|---|---|
| Online payment | at the payment step | yes | yes | no change |
| YouTube video | when the page opens | no | yes | facade and consent |
| Interactive map | when the page opens | no | IP address | facade |
| Third-party audience measurement | when the page opens | no | yes | consent |

A service that is essential for operation can be loaded without asking: the RGESN's [“Implementation”](#rgesn-mise-en-oeuvre) section only targets non-critical services.

**2. Wait for consent** for services that process personal data. By default, the open source consent manager [tarteaucitron.js](https://tarteaucitron.io/en/) blocks the third-party services it knows (YouTube, Google Analytics, Facebook Pixel…) until the user has accepted them. The “Accept all” and “Reject all” buttons must be given equal prominence ([criterion 4.14](../4-14_dark-patterns/)).

**3. Load on demand with a facade** for services that are expensive to load, such as a video player or a map: a clickable image replaces the third-party service, which is only loaded on click. This is the example in the RGESN's [“Goal”](#rgesn-objectif) section, and the technique presented under [criterion 2.10](../../specifications/2-10_services-tiers/) with [lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed).

**4. Inform users of the environmental cost**, as the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require in addition to consent. In the **Network** tab, measure what the third-party service transfers on click, and state it on the facade:

```html
<lite-youtube videoid="VIDEO_ID" playlabel="Play the video: Tour of the exhibition"></lite-youtube>
<p>
  Playing the video loads the YouTube player from Google's servers:
  about N MB before the video itself (recorded in the Network tab).
</p>
```

A consent banner does not meet this requirement: it provides information about personal data, not about the weight or the servers called.

**5. Document in the declaration** each third-party service, how it is enabled and the information displayed. For example: “YouTube videos and the map are only loaded on click, after information about their weight. Payment, which is essential, is loaded at the last step of the order.”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Data protection manager

Criterion 4.4 ties in with [recommendation 6 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=6) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Enabling users to reduce their impacts”, through its criterion [“Is the user able to manage activation and use of third party solutions?”](https://gr491.isit-europe.org/en/crit.php?id=6-uxui-third-party-solutions-may-provide-value-to-afc105), with **High** priority. Its test repeats the RGESN's question word for word: “Does the digital service give users the ability to enable a third-party service?”

Its details give a reason that has nothing to do with the environment: a third-party service can “tie users to practices they do not agree with”. Hence the rule: “The choice of using third-party services must be transparent and left to the user.”

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer, Data protection manager

The chapter [“7.5 Plugins and widgets (third party)”](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party) of the Designers Éthiques guide **explicitly mentions criterion 4.4**: “Allowing the user to decide what third-party services to use would fulfill the recommendations of Criterion 4.4” of the RGESN. The chapter, also mentioned under [criterion 2.10](../../specifications/2-10_services-tiers/), asks two questions in a row: is the third-party service necessary? And if it is, should it be loaded for all visitors, or only for those who ask for it?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Quality control manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover this criterion in the guideline [**“Address unsustainable practices in your supply chain as if they were your own”**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own), also mentioned under [criterion 2.10](../../specifications/2-10_services-tiers/). Beyond the choice of third-party service, it recommends loading third-party content **only when the user interacts with it**, and not when the page loads: this is the mechanism required by criterion 4.4.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not applicable”**: “The third-party service Chorus is necessary for the product to operate for the purposes of regulatory checks.” This status does not match the applicability of the criterion, “N/A if the service does not rely on third-party services”: FACE does rely on Chorus. As Chorus is essential, it can be loaded without asking; the criterion could therefore have been **“Validated”**, provided that no other third-party service is loaded by default.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion **“Validated”** (assessment of 21 September 2026). Yet their audience measurement tool, Wysistat, is loaded by default: according to the justification, users can only prevent it with a “blocking extension” or a browsing mode “that refuses third-party scripts”. The criterion asks for the opposite: activation “conditional on the clear and explicit consent of the user”. Signing up for the newsletter, on the other hand, only calls Mailchimp when the form is submitted.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) also marks it **“Validated”**, with the “option of disabling data transfer via Matomo”. Disabling it afterwards is not the same as the user deciding to enable it, and the declaration does not mention any information on the environmental cost.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validation in progress”**. Its site uses tarteaucitron.js, and the third-party services wait for consent, with one exception noted by the declaration itself: YouTube, “which is rather surprising”. There is a second one: the site's configuration loads the audience measurement tool Piano Analytics before the user makes any choice, in a restricted mode called “essential” (recorded on 13 December 2026). This mode is aimed at the CNIL's exemption from consent, but criterion 4.4 asks for the user to decide on the activation of any third-party service that is not essential for operation.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Data protection manager

- [criterion 2.10](../../specifications/2-10_services-tiers/) (environmental impacts of third-party services): 2.10 is about the **choice** of the third-party service, 4.4 about **when** it is enabled. A third-party service may be the leanest in its category and yet be loaded for all visitors;
- [criterion 4.1](../4-1_lecture-automatique/) (autoplay): a third-party video player loaded on click cannot start by itself;
- [criterion 4.3](../4-3_parcours-navigation/) (clickstream): the audience analysis tool it requires must respect privacy;
- [criterion 4.14](../4-14_dark-patterns/) (manipulative techniques): a consent banner that highlights “Accept all” is one of them.

{{% /tab %}}
{{< /tabs >}}
