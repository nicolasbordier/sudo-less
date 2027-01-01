---
weight: 900
title: "4.9 - Limiting server requests during user input"
description: "RGESN criterion 4.9: why and how to limit the requests sent to the server during input, by setting rules for autocomplete (3 characters, 500 ms, enabled at the user's choice)."
icon: "keyboard"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## Does the digital service limit server requests during user input?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.9 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service has no HMI |
| **Occupations concerned** | Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.9/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Part of a digital service’s energy footprint is linked to the volume of data exchanged on networks. The goal is therefore to reduce the volume of data for a given service by avoiding unnecessary client/server requests. For instance, in the context of a form, suggesting results, etc. In most cases, this reduction can be done without degrading the user experience.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

To reduce client-server exchanges, it is important for digital services to reduce calls to third-party APIs, scripts, libraries and fonts.

It is advisable to limit online autocomplete. These autocomplete or suggestion mechanisms, which aim to auto-complete or suggest options, require a great many requests to the server. If such a mechanism is put in place because it is substantiated from the user point of view, it is recommended to wait, for instance, to have three characters and 500 ms after each input before launching a network request. Alternatively, it is possible to let the user choose to enable auto-complete if they wish (opt in) using a settings option.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate the criterion, ensure the service does not offer autocomplete and, in the opposite case, ensure that autocomplete is substantiated from a user point of view, and periodically check that autocomplete waits for at least 500 ms before activating and at least three characters are entered. The user interface provides the option of disabling autocomplete.

Monitor the number of HTTP requests between client and server and track this number over time. Periodically check for identical and redundant queries.

Verify that external requests made by calling the site (by clearing the cache or using an appropriate extension) are indeed those needed to run the service.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Software architect

**1. Decide, field by field, whether suggestions are needed.** For example, for a fictional service:

| Field | Possible values | Choice |
|---|---|---|
| Country | about 200, stable | `<datalist>` delivered with the page |
| Municipality | about 35,000 | server autocomplete, disabled by default |
| Article search | free text | no suggestions, search on submission |

`<datalist>` makes no request during input (see the [RWEB](#sources-rweb-greenit) tab). Firefox for Android does not display its suggestions, but the field can still be used for free input.

**2. If server autocomplete is still necessary, set rules for it** as the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require:

```html
<label for="search">Search for a municipality</label>
<input id="search" type="search">
<label>
  <input id="suggestions-enabled" type="checkbox">
  Show suggestions while typing
</label>
```

```js
const MIN_CHARACTERS = 3;
const DELAY_MS = 500;
const field = document.querySelector('#search');
const optIn = document.querySelector('#suggestions-enabled');
const cache = new Map();
let timer;
let controller;

field.addEventListener('input', () => {
  clearTimeout(timer);
  controller?.abort(); // a response to the previous input must no longer be displayed
  const input = field.value.trim().toLowerCase();
  if (!optIn.checked || input.length < MIN_CHARACTERS) return;

  timer = setTimeout(async () => {
    if (cache.has(input)) return display(cache.get(input));
    controller = new AbortController();
    try {
      const response = await fetch(
        `/api/municipalities?q=${encodeURIComponent(input)}&limit=5`,
        { signal: controller.signal }
      );
      const results = await response.json();
      cache.set(input, results);
      display(results); // display specific to your interface
    } catch (error) {
      if (error.name !== 'AbortError') throw error;
    }
  }, DELAY_MS);
});
```

- **`#suggestions-enabled` checkbox**: autocomplete is disabled by default and enabled at the user's choice, the “opt in” of the RGESN's [“Implementation”](#rgesn-mise-en-oeuvre) section. It also meets the testing methods: “The user interface provides the option of disabling autocomplete.”
- **`MIN_CHARACTERS = 3`**: no request as long as the input is shorter than three characters.
- **`clearTimeout` + `setTimeout(…, DELAY_MS)`**: the technique known as *debounce*. Each keystroke cancels the previous timer, so the request is only sent **500 ms after the last keystroke**, the RGESN's “500 ms after each input”. A user who types “montpellier” in one go triggers a single request, instead of nine with the three-character threshold alone (one per keystroke from the third).
- **`cache`**: an input that has already been queried (for example after a backspace) is served from memory, which meets the testing method “Periodically check for identical and redundant queries”.
- **`AbortController`**: at each keystroke, the browser abandons the request that is still unanswered: its suggestions, now outdated, are not displayed. The server may have started to process it: it is the *debounce* that reduces the load on the server side.
- **`limit=5`**: the limit on the number of results recommended by RWEB, and the [W3C](#sources-w3c-web-sustainability-guidelines)'s instruction to transfer only the necessary data.

**3. Check with the developer tools**:
- **Network** tab, **Fetch/XHR** filter: type a word and count the requests. There should be one per pause in typing, and none below three characters;
- **Disable cache** box ticked, then reload: this is the RGESN's method of “clearing the cache” to list external requests. In Chrome, the filter `-domain:my-service.com` only shows requests to third parties.

**4. Document in the declaration** the fields with suggestions and their settings. For example: “Autocomplete for municipalities disabled by default, from 3 characters and 500 ms after the last keystroke, 5 results at most. Typing ‘montpellier’ in one go triggers one request. List of countries in `<datalist>`, without any request.”

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer

Criterion 4.9 ties in with [recommendation 7 of the UX/UI family](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=7) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “"Barebone Iteration": Iterate your solution until minimalism "acceptable" by your users”, through its [criterion on internal search engines](https://gr491.isit-europe.org/en/crit.php?id=7-uxui-internat-search-engines-usage-in-the-service-835c00): “Have the most frequent searches been investigated and submited so that they are either cached or displayed to the user without sending unnecessary requests or clicks?”

The GR491 approaches the subject from an angle that complements the RGESN: rather than setting rules for *when* the request is sent (character threshold, delay), it suggests **avoiding the request itself** by first analysing the most frequent searches, in order to serve them from a cache. In particular, its tests ask whether “a list of the most frequent queries has been drawn up” and whether there are “solutions to help users refine their search in order to limit the number of requests sent to the server”. The details of the criterion sum up what is at stake: an internal search engine is an asset for sufficiency (it shortens browsing), provided that you “reduce the exchanges between your service and the remote servers so as not to cancel out the benefit gained”.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, Software architect

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have a direct match, explicitly labelled “RGESN 4.9”: the factsheet [**RWEB 0014 — “Prefer assisted input to autocomplete”**](https://rweb.greenit.fr/en/fiches/RWEB_0014-prefer-assisted-input-to-autocomplete), rated **3/5** on the environmental impact scale. It starts from the same observation as the RGESN: for each character typed, a request is sent to the server to retrieve the appropriate results. And it suggests an alternative: **assisted input**, which guides the user with a set of information and hints managed locally, reducing exchanges with the server.

If autocomplete is still necessary, the factsheet lists the same levers as the RGESN (delay of a few tenths of a second, minimum number of characters), adds a third — **limiting the number of results displayed** — and suggests, for small lists, removing the round trips altogether with the native HTML element `<datalist>`:

```html
<label for="ice-cream-choice">Choose a flavor:</label>
<input list="ice-cream-flavors" id="ice-cream-choice" name="ice-cream-choice" />

<datalist id="ice-cream-flavors">
  <option value="Chocolate"></option>
  <option value="Coconut"></option>
  <option value="Mint"></option>
  <option value="Strawberry"></option>
  <option value="Vanilla"></option>
</datalist>
```

The suggestions are delivered once with the page, then filtered by the browser itself during input — without any request. Validation rule chosen by RWEB: the number of fields with autocomplete must remain less than or equal to **20%**.

The factsheet [**RWEB 0047 — “Limit the number of HTTP requests”**](https://rweb.greenit.fr/en/fiches/RWEB_0047-limit-the-number-of-http-requests), labelled “RGESN 6.1 and 4.9”, covers the other side of the testing methods (tracking the number of HTTP requests over time), with a numerical threshold that the RGESN does not give: a **maximum of 40 HTTP requests** per page.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer

The Designers Éthiques resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French), also mentioned under [criterion 4.7](../4-7_choix-sobre-format/), devotes three lines to criterion 4.9 under the heading **Forms**, in the **prototyping** phase:
- “Limit server requests during user input: avoid autocomplete, suggested results…”
- “If its use is justified, wait for 3 characters and 500 ms after each input before launching a network request.”
- “Allow autocomplete to be enabled and disabled.”

The RGESN mentions the developer and the software architect as the occupations concerned; Designers Éthiques first entrust this criterion to the **designer**, at the prototype stage. This is where it is decided whether there will be autocomplete, and whether it will be enabled by default or offered as an option; the delay and the threshold are then only parameters.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Software architect

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) do not mention autocomplete as such, but the guideline [**“Use sustainable JavaScript and APIs”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis) sets out the general principle, in its “API requests” success criterion:
- “Only call client-side or server-side APIs when needed.”
- “Ensure only data required for the task is included in requests and responses.”

The first sentence corresponds to the heart of criterion 4.9 (not querying the server at each keystroke). The second adds a dimension that the RGESN does not detail: also reducing the **content** of each response — for autocomplete, only return the few fields displayed in the list of suggestions (a label, an identifier) rather than the full object for each result, and only the first results.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Validated”**: “The service does not offer autocomplete.” This is the first case of validation provided for by the testing methods: without suggestions, there is no delay or threshold to check. [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) validates it in the same way: “The search form does not include autocomplete.”

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) offers autocomplete and also marks the criterion **“Validated”**: “Requests are limited during input, in particular by triggering autocomplete at 3 characters, with an exception at 2 characters for national and departmental roads.” A road identifier such as “N7” only has two characters: a threshold of three would make it impossible to find. The RGESN's [“Implementation”](#rgesn-mise-en-oeuvre) section only gives the threshold of three as an example, but the testing methods require that “at least three characters are entered”: the exception must be justified, which DiaLog does. However, the declaration says nothing about the delay or about disabling autocomplete, which the testing methods also require.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion **“Not validated”** (assessment of 28 May 2024), and plan to “limit the number of calls on the search bar by waiting for the first 3 characters to be entered”. The threshold alone is not enough: without a delay, each subsequent keystroke would still trigger a request.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Software architect

- [criterion 4.4](../4-4_activation-service-tiers/) (enabling third-party services): the [“Implementation”](#rgesn-mise-en-oeuvre) section of 4.9 also asks to reduce calls to third-party scripts, whose loading time is governed by 4.4;
- [criterion 4.8](../4-8_polices-caracteres/) (fonts): it sets thresholds for fonts, one of the third-party calls mentioned by 4.9;
- [criterion 4.10](../4-10_format-saisie/) (expected input format): 4.9 deals with requests **during** input, 4.10 with those on **submission**;
- [criterion 4.5](../4-5_composants-natifs/) (native components): `<datalist>` replaces an autocomplete library.

{{% /tab %}}
{{< /tabs >}}
