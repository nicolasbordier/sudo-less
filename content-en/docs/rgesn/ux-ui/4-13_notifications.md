---
weight: 1300
title: "4.13 - Limiting notifications"
description: "RGESN criterion 4.13: why and how to limit notifications (push, email, SMS, pop-in), avoid multiplying them across several channels and let users disable them simply."
icon: "notifications_off"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Does the digital service limit the use of notifications, while giving users the ability to disable them?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | User experience and interface (UX/UI) |
| **Criterion** | 4.13 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service has no HMI |
| **Occupations concerned** | UX/UI designer, Developer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.13/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Many apps are configured by default to send users notifications to their device. These are incentives to use the service and the associated device (if applicable). The goal is therefore to reduce the use of computing resources by avoiding unnecessary attention-grabbing or IT resource consumption.

The goal, then, is to minimise the number of notifications, consider whether to include them by default when designing the digital service and giving the users the ability to disable them.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

The notifications planned by the digital service serve the needs of the user. Also avoid multiple notifications on different redundant channels (SMS, emails, app notification, interface notification, pop-in, etc.). Provide a default configuration that limits notifications.

The user can turn off notifications or choose how often they are received.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Monitor the frequency and quantity of notifications, and set quantified targets.

Document the choices made to reduce notifications to an absolute minimum, so that these choices can be audited in the Ecodesign declaration of conformity.

The criterion is validated if the digital service:

- offers no notifications or a limited number of notifications by default (a target threshold of fewer than five per day);
- gives users the ability disable and reduce the service’s notifications, via its interface, in a simple and quick way for the user (for instance, a clearly visible button on the UI). The options to disable or reduce the number of notifications should be highlighted.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, UX/UI designer

**1. A preferences page by type of notification**, with a single channel enabled by default for what is useful, and everything optional disabled:

```html
<form id="notification-preferences">
  <fieldset>
    <legend>Reply to one of your requests</legend>
    <label><input type="checkbox" name="request-email" checked> By email</label>
    <label><input type="checkbox" name="request-browser"> In the browser</label>
  </fieldset>
  <fieldset>
    <legend>What's new in the service</legend>
    <label><input type="radio" name="news" value="never" checked> Never</label>
    <label><input type="radio" name="news" value="monthly"> One summary per month</label>
  </fieldset>
  <button type="submit">Save my preferences</button>
</form>
```

- **A single channel by default** for each type: email for the reply to a request, not email **and** the browser. These are the “multiple notifications on different redundant channels” that the RGESN asks to avoid.
- **Optional = disabled**: news about the service is set to “Never” by default, in accordance with the [W3C](#sources-w3c-web-sustainability-guidelines)'s opt-in rule.
- **A summary rather than a stream**: offering a frequency (immediate, daily, monthly) meets the RGESN's “choose how often they are received”, and groups several notifications into a single message.

**2. Only request the browser's permission when the user chooses it**:

```js
const browserBox = document.querySelector('[name="request-browser"]');
browserBox.addEventListener('change', async () => {
  if (!browserBox.checked) return;
  const permission = await Notification.requestPermission();
  if (permission !== 'granted') browserBox.checked = false;
});
```

The request only appears if users tick the box themselves, never when the page loads. If they refuse permission, the box is unticked: the interface remains consistent with what the browser actually allows.

**3. Make the option to disable visible**, as the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require (“a clearly visible button on the UI”): a “Manage my notifications” link in the account header, and **in each email sent**, leading directly to this page.

**4. Measure**, to track the quantified target required by the testing methods. If each message sent is recorded, one query is enough to identify the users who exceed the threshold:

```sql
SELECT user_id, DATE(sent_at) AS day, COUNT(*) AS notification_count
FROM sent_notifications
GROUP BY user_id, DATE(sent_at)
HAVING COUNT(*) >= 5;
```

**5. Document in the declaration** the types of notification, their channels and their default setting, with the result of the measurement. For example: “Two types of notification: reply to a request (email, enabled by default) and news (disabled by default). ‘Manage my notifications’ page accessible from the header and each email. No user received 5 or more notifications in one day in November 2026.”

{{% /tab %}}

{{% tab tabName="Platform permissions" id="Permissions des plateformes" %}}

Occupation(s) concerned: Developer

Operating systems and browsers have themselves tightened access to notifications. They now apply part of what the criterion asks for by default:
- **Android**: since Android 13 (API 33), the notifications of a newly installed application have been **disabled by default**; the application must request the `POST_NOTIFICATIONS` permission and wait for the user's agreement ([Android documentation](https://developer.android.com/develop/ui/compose/notifications/notification-permission)). Google recommends triggering this request from a user action, for example when the user taps an “alert bell” button, and in the right context, so that it is clear what the notifications are used for.
- **Web**: the [MDN documentation on `Notification.requestPermission()`](https://developer.mozilla.org/en-US/docs/Web/API/Notification/requestPermission_static) specifies that requesting permission in response to a user gesture is not just a best practice: Firefox has blocked requests not triggered by a user gesture since version 72.

These safeguards only cover part of the criterion. They govern the initial **permission**, but not the **number** of notifications sent once permission has been granted. And they do not apply to emails, SMS messages or interface notifications. The “fewer than five per day” threshold and the ability to set the frequency remain the responsibility of the service.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, UX/UI designer

Criterion 4.13 has a direct match in [recommendation 4 of the Content family](https://gr491.isit-europe.org/en/?famille=contents&num_reco=4) of the [GR491](https://gr491.isit-europe.org/en/) (INR), also mentioned under [criterion 4.10](../4-10_format-saisie/), through its [criterion on notifications](https://gr491.isit-europe.org/en/crit.php?id=4-contents-the-notification-methods-can-use-resource-consuming-technologies-3801a5): “Are user notifications necessary and can they be deactivated by the user?”

Its two tests overlap with the RGESN, and the second adds an idea of its own:
- “Can users choose the notification mechanisms and their frequency, to avoid receiving everything by default?”
- “Is subscription to an RSS feed offered as an alternative to spontaneous push notifications?”

An RSS feed reverses the logic of notifications. It is no longer the service that solicits users: it is the users who come and get the information when they decide to, with the reader of their choice. The details of the criterion bring together both of the RGESN's concerns: reducing notifications is useful “to reduce energy consumption as well as the diversion of users' attention”.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, UX/UI designer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have no factsheet labelled “RGESN 4.13”, but two factsheets are about emails, one of the channels mentioned by the criterion. Both are marked “NA” for RGESN correspondence:
- [**RWEB 0103 — “Avoid heavy and redondant emails”**](https://rweb.greenit.fr/en/fiches/RWEB_0103-avoid-heavy-and-redondant-emails) points out that emails are stored at the email provider, and also locally for IMAP and POP3 accounts. It recommends setting the sending frequency to what is strictly necessary or to the user's choice and, for customer management, a single message for online orders rather than one email per step (order, payment, dispatch, delivery, invoice…). Validation rule: **no** email sent without the user having full control over the frequency and content.
- [**RWEB 0102 — “Limit the size of sent emails”**](https://rweb.greenit.fr/en/fiches/RWEB_0102-limit-the-size-of-email-sent) is about the weight of each notification sent by email. According to the factsheet, a confirmation email in HTML weighs 26 KB on average, compared with 4 KB in plain text.

The validation rule in factsheet 0103 is stricter than the RGESN: it applies to **every** email sent, whereas the RGESN is satisfied with a limited number by default and the ability to disable them.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: UX/UI designer, Developer

The [Guide to the ecodesign of digital services](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) by Designers Éthiques **explicitly** mentions criterion 4.13 in its section [**7.8 Interactions**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-8-interactions), under the heading “Rethinking notifications”: “Between keeping users informed and pestering them with notifications, the boundary can be rather tenuous. Much like before, eco-design and ethical design agree on the approach to implement.” It suggests several ideas:
- “Think about different notifications formats based on how urgent they are.”
- “Allow users to personalize when, how and from whom they receive notifications.”
- “Avoid unnecessary confirmation emails (e.g. when unsubscribing for a newsletter).”
- “Replacing a toast notification with a change of state. For instance, a toast notification mentioning that a new element has been created could simply be replaced with a :focus state on the new element.”

The last idea shows that the criterion is not only about push notifications or emails. The RGESN also mentions “interface notification[s]” and “pop-in[s]” among the channels not to be multiplied. A confirmation message displayed in the interface can often be replaced by the visible state of the result itself.

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French) repeats the criterion's numerical threshold: “Set maximum quantities and frequencies for notifications (e.g. 5 per day maximum) and track them.”

Their [captology matrix](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (in French, working document, version 0.1) devotes about ten questions to notifications: has the user requested, accepted or been subjected to them, can they choose the categories, are they worded to make people click? The total is converted into a score from A to G, which can be used to compare two versions of a service.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, UX/UI designer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) have a dedicated guideline, [**“Avoid unwanted notifications”**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-unwanted-notifications), with two success criteria:
- **Need for notification**: “Only send notifications that match user preferences or that the user has explicitly requested. Avoid unnecessary emails, (SMS) messages, and push notifications. Give users clear control over each notification type.”
- **Notification settings**: “Let users manage their notification and messaging settings easily. Make unsubscribe, logout, and account closure options visible and accessible. Turn off optional notifications by default and enable them only after user opt-in.”

The last sentence is more specific than the RGESN. Whereas the RGESN asks for “a default configuration that limits notifications”, the W3C sets the rule: any **optional** notification is disabled by default, and is only enabled after the user's explicit consent (opt-in). The W3C also asks for control **by type of notification**, not just a global switch.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**. It is the only “Top priority” criterion not validated in its UX/UI family. The justification shows what is missing: “Notifications are present in the application, in a non-intrusive way (no browser notifications), and by email. Email notifications cannot be disabled.”

Yet the service already limits its notifications: nothing in the browser, and discreet notifications in the application. It is the second condition of the criterion that is not met, the ability to disable or reduce them. If some emails are necessary for a grant application to proceed, the solution is not necessarily to make it possible to disable them one by one. Offering to group them into a daily or weekly summary also meets the criterion (“choose how often they are received”).

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks this criterion **“Validated”**: “The service does not use any notification mechanism. Just an email to activate the account.” An activation email is a one-off, triggered by the user and necessary to use the service: it is one of the notifications that “serve the needs of the user”, which the criterion allows. [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) also validates it: “No notifications.”

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark it **“Not applicable”**: “We have no notification system” (assessment of 28 May 2024). Yet the criterion is only “N/A” for a service without an interface: without notifications, it is **“Validated”**, as for DiaLog. The site also offers an email newsletter, one of the channels mentioned by the RGESN: the declaration could have stated its frequency and how to unsubscribe.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: UX/UI designer, Developer

- [criterion 4.1](../4-1_lecture-automatique/) (autoplay) and [criterion 4.2](../4-2_defilement-infini/) (infinite scroll): with 4.13, they deal with the “attention-grabbing strategies” targeted by article 25 of the French Act of 15 November 2021 (REEN Act), which is the origin of the RGESN. All three mechanisms prolong or restart the use of the service without the user having decided it;
- [criterion 4.14](../4-14_dark-patterns/) (manipulative techniques): a notification designed to make users come back, through false urgency or an inflated unread message counter, comes under both criteria.

{{% /tab %}}
{{< /tabs >}}
