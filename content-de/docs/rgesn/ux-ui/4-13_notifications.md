---
weight: 1300
title: "4.13 - Begrenzung der Benachrichtigungen"
description: "Kriterium 4.13 des RGESN: warum und wie Benachrichtigungen (Push, E-Mail, SMS, Pop-in) begrenzt, Mehrfachmeldungen über mehrere Kanäle vermieden und einfache Möglichkeiten zum Deaktivieren geboten werden."
icon: "notifications_off"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Begrenzt der digitale Dienst den Einsatz von Benachrichtigungen und lässt den Nutzenden zugleich die Möglichkeit, sie zu deaktivieren?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.13/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.13 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Mensch-Maschine-Schnittstelle (HMI) umfasst |
| **Betroffene Rollen** | UX/UI-Design, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.13/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Viele Anwendungen sind so voreingestellt, dass sie den Nutzenden Benachrichtigungen auf ihr Endgerät schicken. Das sind Anreize, den Dienst und gegebenenfalls das zugehörige Endgerät zu nutzen. Ziel ist es also, die Nutzung von IT-Ressourcen zu verringern, indem vermieden wird, unnötig die Aufmerksamkeit der Nutzenden auf sich zu ziehen oder unnötig IT-Ressourcen zu verbrauchen.

Die Zahl der Benachrichtigungen ist daher zu minimieren, ihre standardmäßige Aufnahme in das Design des digitalen Dienstes zu überdenken und den Nutzenden die Möglichkeit zu geben, sie zu deaktivieren.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die vom digitalen Dienst vorgesehenen Benachrichtigungen liegen im Interesse der Nutzenden und entsprechen einem Bedarf. Sie vermeiden auch die Vervielfachung über verschiedene redundante Kanäle (SMS, E-Mail, App-Benachrichtigung, Benachrichtigung in der Oberfläche, Pop-in usw.).

Es geht also darum, eine Standardkonfiguration anzubieten, die Benachrichtigungen begrenzt.

Die Nutzenden können Benachrichtigungen deaktivieren oder wählen, wie häufig sie sie erhalten.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Häufigkeit und Menge der Benachrichtigungen verfolgen und sich dafür bezifferte Ziele setzen.

Die Entscheidungen, mit denen Benachrichtigungen auf das strikte Minimum reduziert werden, in der Ökodesign-Erklärung dokumentieren.

Das Kriterium ist erfüllt, wenn der digitale Dienst:

- keine Benachrichtigungen anbietet oder standardmäßig eine begrenzte Zahl davon (anzustreben ist ein Schwellenwert von weniger als fünf pro Tag);
- den Nutzenden die Möglichkeit gibt, die vom Dienst angebotenen Benachrichtigungen über ihre Oberfläche einfach und schnell zu deaktivieren und zu reduzieren (zum Beispiel über eine in der Benutzeroberfläche direkt sichtbare Schaltfläche). Die Möglichkeiten, Benachrichtigungen abzustellen oder zu reduzieren, müssen im digitalen Dienst hervorgehoben sein.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Eine Einstellungsseite nach Art der Benachrichtigung**, mit nur einem standardmäßig aktivierten Kanal für das Nützliche; alles Optionale ist deaktiviert:

```html
<form id="benachrichtigungen-einstellungen">
  <fieldset>
    <legend>Antwort auf eine Ihrer Anfragen</legend>
    <label><input type="checkbox" name="anfrage-email" checked> Per E-Mail</label>
    <label><input type="checkbox" name="anfrage-browser"> Im Browser</label>
  </fieldset>

  <fieldset>
    <legend>Neuigkeiten zum Dienst</legend>
    <label><input type="radio" name="neuigkeiten" value="nie" checked> Nie</label>
    <label><input type="radio" name="neuigkeiten" value="monatlich"> Eine Zusammenfassung pro Monat</label>
  </fieldset>

  <button type="submit">Meine Einstellungen speichern</button>
</form>
```

- **Ein einziger Kanal als Standard** für jede Art: die E-Mail für die Antwort auf eine Anfrage, nicht E-Mail **und** Browser. Das ist die „Vervielfachung über verschiedene redundante Kanäle“, die nach dem RGESN zu vermeiden ist.
- **Optional = deaktiviert**: Die Neuigkeiten zum Dienst stehen standardmäßig auf „Nie“, entsprechend der Opt-in-Regel des [W3C](#sources-w3c-web-sustainability-guidelines).
- **Eine Zusammenfassung statt eines Stroms**: Eine Häufigkeit anzubieten (sofort, täglich, monatlich), entspricht der Vorgabe des RGESN zu „wählen, wie häufig sie sie erhalten“, und fasst mehrere Benachrichtigungen in einer Sendung zusammen.

**2. Die Berechtigung des Browsers erst in dem Moment anfragen, in dem die Nutzenden sie wählen**:

```js
const browserKaestchen = document.querySelector('[name="anfrage-browser"]');

browserKaestchen.addEventListener('change', async () => {
  if (!browserKaestchen.checked) return;
  const permission = await Notification.requestPermission();
  if (permission !== 'granted') browserKaestchen.checked = false;
});
```

Die Anfrage erscheint nur, wenn die Nutzenden das Kästchen selbst ankreuzen, nie beim Laden der Seite. Lehnen sie die Berechtigung ab, wird das Kästchen wieder abgewählt: Die Oberfläche bleibt im Einklang mit dem, was der Browser tatsächlich erlaubt.

**3. Das Deaktivieren sichtbar machen**, wie es die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt („eine in der Benutzeroberfläche direkt sichtbare Schaltfläche“): ein Link „Meine Benachrichtigungen verwalten“ im Kopfbereich des Kontos und **in jeder versendeten E-Mail**, der direkt zu dieser Seite führt.

**4. Messen**, um das von der Prüfmethode verlangte bezifferte Ziel zu verfolgen. Wird jede Sendung gespeichert, genügt eine Abfrage, um Nutzende zu finden, die den Schwellenwert überschreiten:

```sql
SELECT nutzer_id, DATE(gesendet_am) AS tag, COUNT(*) AS anzahl
FROM gesendete_benachrichtigungen
GROUP BY nutzer_id, DATE(gesendet_am)
HAVING COUNT(*) >= 5;
```

**5. In der Erklärung dokumentieren**: die Arten von Benachrichtigungen, ihre Kanäle und ihre Standardeinstellung, mit dem Messergebnis. Zum Beispiel: „Zwei Arten von Benachrichtigungen: Antwort auf eine Anfrage (E-Mail, standardmäßig aktiviert) und Neuigkeiten (standardmäßig deaktiviert). Seite ‚Meine Benachrichtigungen verwalten‘ über den Kopfbereich und jede E-Mail erreichbar. Im November 2026 hat niemand 5 oder mehr Benachrichtigungen an einem Tag erhalten.“

{{% /tab %}}

{{% tab tabName="Berechtigungen der Plattformen" id="Permissions des plateformes" %}}

Betroffene Rollen: Entwicklung

Betriebssysteme und Browser haben den Zugang zu Benachrichtigungen selbst verschärft. Sie setzen inzwischen standardmäßig einen Teil dessen um, was das Kriterium verlangt:

- **Android**: Seit Android 13 (API 33) sind die Benachrichtigungen einer neu installierten App **standardmäßig deaktiviert**; die App muss die Berechtigung `POST_NOTIFICATIONS` anfragen und die Zustimmung der Nutzenden abwarten ([Android-Dokumentation](https://developer.android.com/develop/ui/compose/notifications/notification-permission)). Google empfiehlt, diese Anfrage durch eine Aktion der Nutzenden auszulösen, zum Beispiel wenn sie auf eine Schaltfläche mit Glockensymbol tippen, und im passenden Kontext, damit klar ist, wozu die Benachrichtigungen dienen.
- **Web**: Die [MDN-Dokumentation zu `Notification.requestPermission()`](https://developer.mozilla.org/de/docs/Web/API/Notification/requestPermission_static) stellt klar, dass es „nicht nur eine gute Praxis“ ist, die Berechtigung als Reaktion auf eine Geste der Nutzenden anzufragen: Firefox blockiert seit Version 72 Anfragen, die nicht durch eine solche Geste ausgelöst werden.

Diese Schutzmechanismen decken nur einen Teil des Kriteriums ab. Sie regeln die anfängliche **Berechtigung**, aber nicht die **Zahl** der Benachrichtigungen, die nach erteilter Berechtigung gesendet werden. Und sie gelten weder für E-Mails noch für SMS noch für Benachrichtigungen in der Oberfläche. Der Schwellenwert von „weniger als fünf pro Tag“ und die Möglichkeit, die Häufigkeit einzustellen, bleiben in der Verantwortung des Dienstes.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Kriterium 4.13 hat eine direkte Entsprechung in der [Empfehlung Nr. 4 des Themenbereichs Inhalte](https://gr491.isit-europe.org/en/?famille=contents&num_reco=4) des [GR491](https://gr491.isit-europe.org/en/) (INR), die auch [Kriterium 4.10](../4-10_format-saisie/) nennt, mit ihrem [Kriterium zu Benachrichtigungen](https://gr491.isit-europe.org/en/crit.php?id=4-contents-the-notification-methods-can-use-resource-consuming-technologies-3801a5): „Sind die Benachrichtigungen notwendig und durch die Nutzenden deaktivierbar?“

Seine beiden Tests decken sich mit dem RGESN, und der zweite ergänzt einen eigenen Ansatz:

- „Können die Nutzenden die Benachrichtigungsmechanismen und ihre Häufigkeit wählen, damit sie nicht standardmäßig alles erhalten?“
- „Wird das Abonnement eines RSS-Feeds als Alternative zu spontanen Push-Benachrichtigungen angeboten?“

Der RSS-Feed kehrt die Logik der Benachrichtigung um. Nicht mehr der Dienst wendet sich an die Nutzenden: Die Nutzenden holen sich die Information, wenn sie es wollen, mit dem Feedreader ihrer Wahl. Die Erläuterungen des Kriteriums verbinden die beiden Anliegen des RGESN: Benachrichtigungen zu verringern, ist nützlich, „um den Energieverbrauch sowie die Ablenkung der Aufmerksamkeit der Nutzenden zu verringern“.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat kein mit „RGESN 4.13“ gekennzeichnetes Blatt, aber zwei Blätter betreffen E-Mails, einen der im Kriterium genannten Kanäle. Beide tragen bei der RGESN-Entsprechung den Vermerk „NA“:

- [**RWEB 0103 – „Schwere und redundante E-Mails begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0103-avoid-heavy-and-redondant-emails) erinnert daran, dass E-Mails beim E-Mail-Anbieter gespeichert werden, bei IMAP- und POP3-Konten auch lokal. Das Blatt empfiehlt, „die Versandhäufigkeit auf das strikt Nötige oder nach Wahl der Nutzenden festzulegen“, und für die Kundenverwaltung, „bei Internetbestellungen auf eine einzige Sendung zu reduzieren“, statt einer E-Mail pro Schritt (Bestellung, Zahlung, Versand, Lieferung, Rechnung …). Validierungsprinzip: **keine** E-Mail wird gesendet, „ohne dass die Nutzenden die volle Kontrolle über Häufigkeit und Inhalt haben“.
- [**RWEB 0102 – „Die Größe versendeter E-Mails begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0102-limit-the-size-of-email-sent) betrifft das Gewicht jeder per E-Mail gesendeten Benachrichtigung. Laut dem Blatt ist eine Bestätigungs-E-Mail in HTML durchschnittlich 26 KB groß, gegenüber 4 KB als reiner Text.

Das Validierungsprinzip des Blatts 0103 ist strenger als das RGESN: Es betrifft **jede** gesendete E-Mail, während sich das RGESN mit einer standardmäßig begrenzten Zahl und einer Möglichkeit zum Deaktivieren begnügt.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 4.13 **ausdrücklich** in seinem Abschnitt [**7.8 Interaktionen**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-8-interactions), unter der Überschrift „Benachrichtigungen neu denken“: „Zwischen Informieren und ständigem Ansprechen kann die Grenze fließend sein. Einmal mehr treffen sich Ökodesign und Ethik.“ Er schlägt mehrere Ansätze vor:

- „Über die verschiedenen Formate der Benachrichtigungen je nach Dringlichkeit nachdenken.“
- „Ermöglichen, individuell einzustellen, von wem, wann und wie sie Benachrichtigungen erhalten.“
- „Unnötige Bestätigungs-E-Mails vermeiden (z. B. Abmeldung von einem Newsletter).“
- „Einen Bestätigungs-Toast durch eine Zustandsänderung ersetzen. Zum Beispiel kann ein Toast, der meldet, dass ein neues Element angelegt wurde, einfach durch einen Fokus auf dem neuen Element ersetzt werden.“

Der letzte Ansatz zeigt, dass das Kriterium nicht nur Push-Benachrichtigungen oder E-Mails betrifft. Das RGESN nennt unter den Kanälen, die nicht zu vervielfachen sind, auch die „Benachrichtigung in der Oberfläche“ und das „Pop-in“. Eine in der Oberfläche angezeigte Bestätigungsmeldung lässt sich oft durch den sichtbaren Zustand des Ergebnisses selbst ersetzen.

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) übernimmt den bezifferten Schwellenwert des Kriteriums: „Sich Höchstmengen und -häufigkeiten für Benachrichtigungen setzen (z. B. höchstens 5 pro Tag) und sie verfolgen.“

Ihre [Captology-Matrix](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (Arbeitsdokument, Version 0.1, auf Französisch) widmet den Benachrichtigungen rund zehn Fragen: Haben die Nutzenden sie verlangt, akzeptiert oder nur hingenommen, können sie die Kategorien wählen, sind sie so formuliert, dass sie zum Klicken verleiten? Die Summe wird in eine Note von A bis G umgerechnet, mit der sich zwei Versionen eines Dienstes vergleichen lassen.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) enthalten ein eigenes Blatt, [**„{{< lang en >}}Avoid unwanted notifications{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-unwanted-notifications), mit zwei Erfolgskriterien:

- **{{< lang en >}}Need for notification{{< /lang >}}**: „{{< lang en >}}Only send notifications that match user preferences or that the user has explicitly requested. Avoid unnecessary emails, (SMS) messages, and push notifications. Give users clear control over each notification type.{{< /lang >}}“
- **{{< lang en >}}Notification settings{{< /lang >}}**: „{{< lang en >}}Let users manage their notification and messaging settings easily. Make unsubscribe, logout, and account closure options visible and accessible. Turn off optional notifications by default and enable them only after user opt-in.{{< /lang >}}“

Der letzte Satz ist genauer als das RGESN. Wo das RGESN „eine Standardkonfiguration, die Benachrichtigungen begrenzt“, verlangt, legt das W3C die Regel fest: Jede **optionale** Benachrichtigung ist standardmäßig deaktiviert und wird erst nach ausdrücklicher Einwilligung der Nutzenden aktiviert (Opt-in). Das W3C verlangt auch eine Kontrolle **pro Art der Benachrichtigung**, nicht nur einen globalen Schalter.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“**. Es ist das einzige nicht erfüllte „vorrangige“ Kriterium seines Themenbereichs UX/UI. Die Begründung zeigt, was fehlt: „Die Benachrichtigungen erscheinen in der Anwendung, auf unaufdringliche Weise (keine Browserbenachrichtigung), und per E-Mail. Die E-Mail-Benachrichtigungen lassen sich nicht deaktivieren.“

Der Dienst begrenzt seine Benachrichtigungen dabei bereits: nichts im Browser und dezente Benachrichtigungen in der Anwendung. Es fehlt die zweite Bedingung des Kriteriums, die Möglichkeit zum Deaktivieren oder Reduzieren. Sind bestimmte E-Mails für den Ablauf eines Förderantrags nötig, besteht die Lösung nicht unbedingt darin, sie einzeln deaktivierbar zu machen. Sie in einer täglichen oder wöchentlichen Zusammenfassung zu bündeln, entspricht dem Kriterium ebenfalls („wählen, wie häufig sie sie erhalten“).

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Der Dienst verwendet keinen Benachrichtigungsmechanismus. Nur eine E-Mail zur Aktivierung des Kontos.“ Eine Aktivierungs-E-Mail ist einmalig, wird von den Nutzenden ausgelöst und ist für die Nutzung des Dienstes nötig: Sie gehört zu den Benachrichtigungen „im Interesse der Nutzenden“, die das Kriterium zulässt. Auch das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als erfüllt: „Keine Benachrichtigungen.“

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als **„Nicht anwendbar“**: „Wir haben kein Benachrichtigungssystem“ (Bewertung vom 28. Mai 2024). Das Kriterium ist jedoch nur bei einem Dienst ohne Oberfläche „N/A“: Ohne Benachrichtigung ist es **„Erfüllt“**, wie bei DiaLog. Die Website bietet zudem einen Newsletter per E-Mail an, einen der im RGESN genannten Kanäle: Die Erklärung hätte seine Häufigkeit und die Möglichkeit zur Abmeldung angeben können.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

- [Kriterium 4.1](../4-1_lecture-automatique/) (Autoplay) und [Kriterium 4.2](../4-2_defilement-infini/) (Endlos-Scrollen): Zusammen mit 4.13 behandeln sie die „Strategien zur Bindung von Aufmerksamkeit“, auf die Artikel 25 des französischen Gesetzes vom 15. November 2021 (Loi REEN) zielt, der dem RGESN zugrunde liegt. Alle drei Mechanismen verlängern die Nutzung des Dienstes oder stoßen sie erneut an, ohne dass die Nutzenden es entschieden haben;
- [Kriterium 4.14](../4-14_dark-patterns/) (manipulative Verfahren): Eine Benachrichtigung, die die Nutzenden durch falsche Dringlichkeit oder einen aufgeblähten Zähler ungelesener Nachrichten zurückholen soll, fällt unter beide Kriterien.

{{% /tab %}}
{{< /tabs >}}
