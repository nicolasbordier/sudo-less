---
weight: 300
title: "7.3 - Information about processing in progress"
description: "RGESN criterion 7.3: block the second submission of a form, display an accessible status message, process long tasks in the background and ignore duplicates on the server side."
icon: "hourglass_top"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
source_lastmod: "2026-12-31"
draft: false
toc: true
---

---

## Does the digital service inform users of background processing?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Backend |
| **Criterion** | 7.3 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not perform background processing |
| **Occupations concerned** | Developer, Product manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Avoid concurrent requests caused by the user if they do not know that their action is being taken into account.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Make the action that generates the processing (for instance, a form submission button) unavailable when it is initiated by the user while the request is being processed. The user should also be informed that the processing is ongoing, and possibly given an approximate timeframe for its completion.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Perform functional tests to verify that when an action is being processed, the button or trigger is disabled and a visual indicator or wait message is present to inform the user.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Product manager

**1. List the processing that takes time**, as the GR491 asks: form submission, export, import, file conversion. The response time log from [criterion 7.1](../7-1_cache-serveur/) reveals them.

**2. Lock the form and announce the wait.** The script tested in the [“The double click”](#complement-le-double-clic) tab:

```html
<form method="post" action="/request" id="request">
  …
  <button name="action" value="send">Send</button>
</form>
<p id="status" role="status"></p>
```

```js
const form = document.querySelector('#request');
const button = form.querySelector('button');
const status = document.querySelector('#status');
const label = button.textContent;

form.addEventListener('submit', (e) => {
  if (e.defaultPrevented) return; // input rejected by validation: do not lock
  if (form.dataset.sending) { e.preventDefault(); return; }
  form.dataset.sending = 'yes';
  button.setAttribute('aria-disabled', 'true');
  button.textContent = 'Sending…';
  status.textContent = 'Sending in progress, please wait.';
});

// When going back, the page comes out of the browser cache still locked.
window.addEventListener('pageshow', (e) => {
  if (!e.persisted) return;
  delete form.dataset.sending;
  button.removeAttribute('aria-disabled');
  button.textContent = label;
  status.textContent = '';
});
```

The `role="status"` area exists, empty, as soon as the page loads: a screen reader announces the text that is added to it. A `button[aria-disabled="true"]` style makes the state visible. If a script validates the input (criterion [4.10](../../ux-ui/4-10_format-saisie/#complement-mise-en-oeuvre)), place it before this one: a rejected submission then does not lock the form.

**3. Process long tasks in the background.** For an export or import that takes several seconds, record the request and respond straight away. The work then goes into a task queue (Symfony Messenger, Celery, Sidekiq…). The waiting page gives an approximate duration, for example “Generation in progress, about 30 seconds”. For processing that takes several minutes, an email notifies the user at the end, as RWEB 0007 suggests.

**4. Ignore duplicates on the server side**, for cases where the script does not run. The form carries a unique token, generated when it is displayed, in a hidden `submission_token` field. A uniqueness constraint prevents the second record:

```sql
CREATE UNIQUE INDEX request_submission_token ON request (submission_token);

INSERT INTO request (submission_token, subject) VALUES ($1, $2)
ON CONFLICT (submission_token) DO NOTHING;
```

If the request already exists, the server returns the same confirmation page.

**5. Test**, as the testing methods require. In the **Network** tab of the developer tools, choose a slow connection, then click the button twice. Check that only one request is sent, that the button is unavailable and that the message is displayed. Then go back and check that the form can be used again.

**6. Document** in the ecodesign declaration. For example: “Forms locked during submission, with a status message. Exports processed in the background, with an estimated duration displayed. Duplicates discarded on the server side.”

{{% /tab %}}

{{% tab tabName="The double click" id="Le double clic" %}}

Occupation(s) concerned: Developer

Tested on 30 October 2026 in Chromium 155, on a local server that responds in two seconds: a double click on the submit button of a `POST` form, 150 and then 600 ms apart.

| Form | Requests processed by the server | Button value sent |
|---|---:|---|
| Without a script | **2** | Yes |
| `disabled` set on the button in the `submit` event | 1 | **No** |
| JavaScript lock and `aria-disabled`, script from the [“Implementation”](#complement-mise-en-oeuvre) tab | 1 | Yes |
| Submission by Turbo 7.3, used by DiaLog | 1 | Yes |

**Without a script, the server processes the request twice.** On the second click, the browser abandons the first request (`net::ERR_ABORTED`), but the server has already received it. It creates two records, or sends two emails.

**`disabled` causes the button's value to be lost.** The browser builds the form data after the `submit` event, and excludes disabled fields from it ([HTML](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#constructing-the-form-data-set)). The button's `name` and `value` disappear. A server that uses them to tell “Save” from “Publish” receives an incomplete request.

**Going back restores the locked page.** After submission, the “Back” button brings the page back from the browser cache with the button still showing “Sending…”. The script must reset it on the `pageshow` event.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Product manager

Criterion 7.3 takes up almost word for word a piece of advice in [recommendation 2 of the Backend family](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) of the [GR491](https://gr491.isit-europe.org/en/) (INR): [“Is the user informed of a processing in progress in the background?”](https://gr491.isit-europe.org/en/crit.php?id=2-backend-some-processing-is-invisible-from-the-users-df0953). Its details give the reason: some processing “can produce response times that are not understood and encourage the user to repeat their operations”. Its test: “Has the list of processing operations that do not require an immediate result been drawn up?”

The neighbouring advice, [“Has the integration of asynchronous processing been evaluated?”](https://gr491.isit-europe.org/en/crit.php?id=2-backend-deferred-processing-of-operations-allows-the-demands-a0e1c9), adds that deferred processing makes it possible “to spread load requests over a longer period of time”.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, Product manager

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) do not link any factsheet to 7.3. [**RWEB 0007 — “Provide asynchronous processing whenever possible”**](https://rweb.greenit.fr/en/fiches/RWEB_0007-provide-asynchronous-processing-whenever-possible) deals with its longest case: the user starts the processing, then is notified at the end by email or notification. Its validation rule: **no** synchronous processing lasting more than one minute.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Developer, Product manager

Designers Éthiques, in [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French), place 7.3 among the interactions to be designed. Without information, users “risk triggering the action again and generating superfluous requests”.

{{% /tab %}}

{{% tab tabName="Accessibility" id="Accessibilité" %}}

Occupation(s) concerned: Developer, Product manager

**The waiting message must be announced.** Criterion 7.5 of the [RGAA](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/) (the French accessibility standard), which corresponds to WCAG success criterion 4.1.3 (level AA), covers status messages. A result message uses `role="status"` (test 7.5.1). A message that shows the progress of a process uses `role="log"`, `role="progressbar"` or `role="status"` (test 7.5.3). Without this role, a screen reader does not necessarily announce the message.

**A disabled button is also a problem.** The [GOV.UK Design System](https://design-system.service.gov.uk/components/button/) says so: “Disabled buttons have poor contrast and can confuse some users, so avoid them if possible.” The `disabled` attribute also removes the button from keyboard navigation. With `aria-disabled="true"`, the button remains readable and reachable, but it is up to the script to ignore the clicks.

GOV.UK offers `data-prevent-double-click="true"`, which ignores a second click. It points out that this only works with JavaScript: you must also “think about the issue server-side”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reread and DiaLog's source code consulted on 30 October 2026.

| Site | Declaration | Justification |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Validated | “The user is informed of background processing in progress, for example when the Word document is generated.” |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Not applicable | “No background processing.” |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not applicable | “the digital service does not perform any background processing triggered by the user” |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Not detailed | — |

**DiaLog** covers the criterion in two ways, according to its [source code](https://github.com/MTES-MCT/dialog):
- its forms are submitted by Turbo 7.3, which no template disables with `data-turbo="false"`. Turbo disables the button during submission and displays a progress bar after 500 ms. The test in the [“The double click”](#complement-le-double-clic) tab was carried out with this version;
- the Word export link displays “Document being generated…” and ignores further clicks until the download is finished. If it fails, a message says so.

The export message replaces the text of the link, without a `role="status"` area, which criterion 7.5 of the RGAA requires for a progress message. A screen reader may therefore not announce it.

**The Musée and FACE** declare the criterion not applicable. Yet the RGESN gives the submit button of a form as an example: a service that has forms is concerned as soon as processing them takes time. The Musée has at least a search engine. For a search, a duplicate request costs little; for a form that saves data or sends an email, it creates a duplicate.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Product manager

- [criterion 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (requests during input): limit requests before submission, as 7.3 limits them during it;
- [criterion 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) (impacts of features): inform before starting expensive processing, whereas 7.3 informs during it;
- [criterion 4.13](../../ux-ui/4-13_notifications/) (notifications): the email sent at the end of processing is one of them;
- [criterion 7.1](../7-1_cache-serveur/) (server cache): a result that has already been computed does not need a waiting page;
- [criterion 8.10](../../hebergement/8-10_decalage-asynchrone/) (deferred processing): a background task can wait for the time when electricity is least carbon-intensive.

{{% /tab %}}
{{< /tabs >}}
