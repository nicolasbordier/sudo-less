---
weight: 1000
title: "4.10 - Information about the expected input format"
description: "RGESN criterion 4.10: why and how to state the expected input format and validate forms on the client side, to avoid incorrect submissions and unnecessary round trips to the server."
icon: "fact_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## Does the digital service inform users of the expected input format, avoiding unnecessary server requests when submitting a form?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.10 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not use forms |
| **Occupations concerned** | UX/UI designer, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.10/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Limit client-server exchanges by verifying input on the user device side, thereby reducing input errors and incorrect form submissions that would require feedback to the server for correction.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

The expected input formats should be defined and indicated clearly and explicitly when the user enters their information before submitting the form (e.g. in the form of help texts, examples or restricted default formats). In the event of an error, the relevant field and the correction to be made should be clearly indicated. Validate mandatory data entries and formats when submitting a form without a server request whenever possible. This can be achieved by using validation features built into web programming languages, such as JavaScript. N.B.: Pre-validating data on the frontend does not exempt validation on the backend. Additional server-side validation is therefore still required to ensure data integrity.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Monitor implementation by testing the service’s browsing path or by conducting a design review of the digital service’s source code to ensure that the expected format indications are properly listed on the user device. Test the service by filling out the form with incorrect or missing data and verifying that appropriate error messages are displayed to flag input errors.

The criterion is validated if the user is informed of the expected input formats before the form is submitted. The service's mandatory data entries and formats will also need to be validated first on the client side before the form is submitted.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. Take stock of the fields and their format.** For each form, note the expected format, how it is constrained and the error message. For example, for a fictional service:

| Field | Expected format | Constraint | Error message |
|---|---|---|---|
| Postcode | 5 digits | `pattern="[0-9]{5}"`, numeric keypad | “The postcode must contain 5 digits, for example 34000.” |
| Email | name@domain.com | `type="email"` | “The email address must be in the format name@domain.com.” |
| Appointment date | day, month, year | `type="date"` | — (browser calendar) |
| Title | 3 choices | radio buttons | — (no format error possible) |

A list of choices or a radio button removes format errors at the source: these are the “restricted default formats” of the RGESN's [“Implementation”](#rgesn-mise-en-oeuvre) section.

**2. State the format under the label**, and not in a `placeholder`, which disappears as soon as the user types (see [Designers Éthiques](#sources-designers-ethiques) and the [“Accessibility”](#complement-accessibilite-au-dela-de-lecoconception) tab). The `aria-describedby` attribute makes screen readers read the help text and the error; `autocomplete` lets the browser fill in what it already knows:

```html
<form id="registration" action="/registration" method="post" novalidate>
  <p>All fields are required.</p>

  <label for="postcode">Postcode</label>
  <p id="postcode-help">Expected format: 5 digits, for example 34000</p>
  <input id="postcode" name="postcode" type="text" inputmode="numeric"
         autocomplete="postal-code" required pattern="[0-9]{5}"
         aria-describedby="postcode-help postcode-error"
         data-error="The postcode must contain 5 digits, for example 34000.">
  <p id="postcode-error"></p>

  <label for="email">Email address</label>
  <p id="email-help">Expected format: name@domain.com</p>
  <input id="email" name="email" type="email"
         autocomplete="email" required
         aria-describedby="email-help email-error"
         data-error="The email address must be in the format name@domain.com.">
  <p id="email-error"></p>

  <button type="submit">Send</button>
</form>
```

**3. Validate in the browser, on submission.** `novalidate` replaces the native error bubbles with persistent messages under each field, as the RGESN requires (“the relevant field and the correction to be made”); `checkValidity()` applies the rules declared in the HTML, without a library:

```js
const form = document.querySelector('#registration');
form.addEventListener('submit', (event) => {
  let firstInvalidField = null;
  for (const field of form.querySelectorAll('input, select, textarea')) {
    const valid = field.checkValidity();
    field.setAttribute('aria-invalid', String(!valid));
    const area = document.getElementById(`${field.id}-error`);
    // the field's message, otherwise the one from the browser or setCustomValidity()
    const message = valid ? '' : field.dataset.error ?? field.validationMessage;
    if (area) area.textContent = message;
    if (!valid && !firstInvalidField) firstInvalidField = field;
  }
  if (firstInvalidField) {
    event.preventDefault(); // no server request
    firstInvalidField.focus();
  }
});
```

It is `preventDefault()` that removes the round trip to the server: as long as a field is invalid, the form is not sent.

**4. Keep server validation, with the same rules.** Client-side validation can be bypassed, and the server takes over if the JavaScript does not load. A `pattern` that is more permissive than the server check would recreate the round trips that the criterion seeks to avoid.

**5. Check**, as the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) suggest: with the **Network** tab open, submit the form with empty or incorrectly filled fields. No request should appear, and each field with an error must display its message.

**6. Document in the declaration** the forms checked. For example: “The service's 3 forms state the expected format under each field and are validated in the browser before being sent. Checked in the Network tab on 13 December 2026.”

{{% /tab %}}
{{% tab tabName="Accessibility: beyond ecodesign" id="Accessibilité : au-delà de l'écoconception" %}}

Occupation(s) concerned: Developer, UX/UI designer

The first part of criterion 4.10 — informing the user of the expected format — is also an **accessibility requirement** in its own right. [Criterion 11.10 of the RGAA](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#11.10) (in French), the French accessibility standard (“In each form, is input validation used in a relevant way?”), requires in particular, in its test 11.10.5, that an indication of the type of data or the mandatory format be “visible in the label or the text associated with the field before the form is validated”. It is based on WCAG success criteria [3.3.1 “Error Identification”](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html) and [3.3.2 “Labels or Instructions”](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html). A form that complies with the RGAA on this point already meets half of the RGESN criterion.

The second part — validating on the client side — calls for some qualification. The [GOV.UK Design System](https://design-system.service.gov.uk/patterns/validation/), the British government's design system, recommends disabling the browsers' native HTML5 validation (“To turn off HTML5 validation, add 'novalidate' to your form tags”), because the appearance and content of its error bubbles cannot be controlled, and only adding client-side validation if a user need justifies it, warning that “it's hard to tell the user about errors in a way that works reliably across different browsers and assistive technologies”. It also advises against validating a field as soon as the user leaves it, and suggests waiting for them to click on “continue” or “send”. For a date that the user knows, such as their date of birth, its [“Dates” pattern](https://design-system.service.gov.uk/patterns/dates/) asks for three fields (day, month, year) and reserves the calendar for dates in the near future, such as an appointment.

The two approaches are not incompatible: it is possible to validate **on the client side, at the time of submission**, by displaying your own error messages, which are persistent and associated with the field — this avoids both the server request targeted by the RGESN and the limitations of native bubbles noted by GOV.UK. This is the approach in the [“Implementation”](#complement-mise-en-oeuvre) tab.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, UX/UI designer

Criterion 4.10 has a direct match in [recommendation 4 of the Content family](https://gr491.isit-europe.org/en/?famille=contents&num_reco=4) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Facilitate the perception of content by the user”, through its [criterion on forms](https://gr491.isit-europe.org/en/crit.php?id=4-contents-data-entry-in-forms-is-a-source-38a974): “Is the validity of the data checked before submitting the form?”

Its two tests overlap almost exactly with the two parts of the RGESN criterion — inform, then check:
- “Do you have a range of values or a format associated with each input area?”
- “Is the data expected in each field clearly expressed and checked as early as possible after it has been entered by the user?”

The details of the criterion sum up its environmental mechanism: “If the data is only checked after the form has been submitted, the number of exchanges will increase. Checking the format of the expected data before sending it to the server reduces data transfers and unnecessary processing.” The GR491 also gives the **Network** tab of Chrome's developer tools as a means of verification — the very one used in the [“Implementation”](#complement-mise-en-oeuvre) tab.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have no factsheet labelled “RGESN 4.10”. The factsheet [**RWEB 0014 — “Prefer assisted input to autocomplete”**](https://rweb.greenit.fr/en/fiches/RWEB_0014-prefer-assisted-input-to-autocomplete), mentioned under [criterion 4.9](../4-9_requetes-saisie-utilisateur/), nevertheless ties in with its first part: assisted input guides the user with a set of information and hints managed locally, which reduces exchanges with the server. Stating the expected format under each field is its simplest form.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 4.10 in its section [**7.7 Forms**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-7-forms): “Informing the user of the expected format of input before the form is submitted would fulfill the recommendations of Criterion 4.10”. It explains the mechanism from the user's point of view: “If a user does not know ahead of time what format input is expected to be provided in, there is a risk they will fill the form wrong or have to submit it multiple times, thus leading to unnecessary queries.” And it recommends:
- “clearly label compulsory fields (and at the top of the page for screen readers)”;
- “provide an input example above or under the input field (putting it inside the field makes for poor accessibility since it disappears once input starts)”;
- “impose, where possible and relevant, the format of input (numbers only, date format, etc.)”;
- “display clear error messages in case there is an issue with input, and next to the concerned field”;
- “validate input without server queries on the frontend side (necessitate support from developers)”.

The second recommendation adds a detail that the RGESN does not give: the format example must not be placed in the field's `placeholder` attribute, which disappears as soon as the user starts typing — at the very moment when they need it. The same section points out that before optimising a form, you should ask whether it is useful (see the [case studies](#plus-loin-retours-dexperience)).

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French), also mentioned under [criterion 4.9](../4-9_requetes-saisie-utilisateur/), includes the criterion under its **Forms** heading in the prototyping phase: “Inform users of the expected input format before validation and indicate input errors before the form is submitted.”

{{% /tab %}}

{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks this criterion **“Validated”** and applies the Designers Éthiques recommendation: “The fields are accompanied by a description with an example of the expected format, below the label when necessary.” Not all fields need help text (a name, a town); adding it everywhere would make the form heavier.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) also validates it, on both parts of the criterion: “The forms are based on lists of choices, checkboxes, dates and free text. The date formats are specified, as are the text lengths. Client-side validation is carried out before sending a request.” Each list of choices or checkbox replaces a free field and removes format errors at the source.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate it for their only form, the newsletter sign-up, “whose format is displayed and checked by the browser” (assessment of 28 May 2024). For a single field, the browser's native validation is enough.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks it **“Validated”**, although its justification describes a case of non-applicability: “To date, forms are only included on third-party sites.” The criterion is “N/A if the digital service does not use forms”; if these third-party sites are part of the user journey, such as ticketing, their forms must be assessed.

Finally, the [Designers Éthiques guide](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-7-forms) reports their own case: on their site, “the WordPress contact form has been replaced with a simple email address”. The amount of spam received “went from a dozen a day to only a few per week”. Without a form, the criterion becomes not applicable.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, UX/UI designer

- [criterion 4.9](../4-9_requetes-saisie-utilisateur/) (requests during input): 4.9 is about the requests triggered **during** input, 4.10 about those on **submission**. A form without autocomplete but only validated by the server complies with one and not the other;
- [criterion 4.11](../4-11_poids-formats-fichiers/) (expected file weight and formats): the same logic for files, where an error costs the transfer of the whole file;
- [criterion 4.5](../4-5_composants-natifs/) (native components): the browser's native validation rather than a library.

{{% /tab %}}
{{< /tabs >}}
