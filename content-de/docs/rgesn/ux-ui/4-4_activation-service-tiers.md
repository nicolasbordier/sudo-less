---
weight: 400
title: "4.4 - Entscheidung der Nutzenden über die Aktivierung eines Drittanbieterdienstes"
description: "Kriterium 4.4 des RGESN: warum und wie Nutzende über die Aktivierung eines Drittanbieterdienstes entscheiden, statt dass er standardmäßig immer geladen wird."
icon: "cookie"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Ermöglicht der digitale Dienst den Nutzenden, über die Aktivierung eines Drittanbieterdienstes zu entscheiden?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.4 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst nicht auf einem Drittanbieterdienst beruht |
| **Betroffene Rollen** | Entwicklung, Qualitätsmanagement, Leitung Datenschutz |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Das Laden von Drittanbieterdiensten begrenzen, die für den Betrieb des Dienstes nicht nötig sind. So sind zum Beispiel manche Videoplayer ohne aktivierte Cookies deaktiviert und warten auf die Einwilligung, bevor das Video angesehen werden kann.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Sind sie für die wesentlichen Funktionen des Dienstes nicht kritisch, die dem digitalen Dienst zugrunde liegenden Drittanbieterdienste nur auf ausdrücklichen Wunsch der Nutzenden laden.

Muss der Drittanbieterdienst personenbezogene Daten verarbeiten, knüpft dieses Kriterium an eine der Pflichten der DSGVO an, nämlich die Einwilligung vor einer etwaigen Verarbeitung personenbezogener Daten einzuholen, auch bei der Bereitstellung eines Drittanbieterdienstes.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn die Aktivierung der in den digitalen Dienst eingebundenen Drittanbieterdienste von der klaren und ausdrücklichen Zustimmung der Nutzenden abhängt, gegebenenfalls unter dem Gesichtspunkt des Datenschutzes, und wenn auch eigens über die möglichen Umweltkosten informiert wird.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Leitung Datenschutz

**1. Die Drittanbieterdienste erfassen**, die beim Öffnen jeder Seitenvorlage geladen werden: im Tab **Netzwerk** der Entwicklerwerkzeuge bei deaktiviertem Cache nach der Spalte **Domain** sortieren und alles notieren, was nicht vom Dienst selbst kommt. Dann jeden Dienst einordnen, zum Beispiel für einen fiktiven Dienst:

| Drittanbieterdienst | Geladen | Unverzichtbar? | Personenbezogene Daten | Entscheidung |
|---|---|---|---|---|
| Online-Zahlung | beim Zahlungsschritt | ja | ja | keine Änderung |
| YouTube-Video | beim Öffnen der Seite | nein | ja | Fassade und Einwilligung |
| Interaktive Karte | beim Öffnen der Seite | nein | IP-Adresse | Fassade |
| Reichweitenmessung Dritter | beim Öffnen der Seite | nein | ja | Einwilligung |

Ein für den Betrieb unverzichtbarer Dienst darf ohne Nachfrage laden: Die [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN zielt nur auf nicht kritische Dienste.

**2. Die Einwilligung abwarten**, wenn Dienste personenbezogene Daten verarbeiten. Das quelloffene Werkzeug zur Einwilligungsverwaltung [tarteaucitron.js](https://tarteaucitron.io/en/) blockiert standardmäßig die ihm bekannten Drittanbieterdienste (YouTube, Google Analytics, Facebook Pixel …), solange die Nutzenden sie nicht akzeptiert haben. Die Schaltflächen „Alle akzeptieren“ und „Alle ablehnen“ müssen gleich stark gewichtet sein ([Kriterium 4.14](../4-14_dark-patterns/)).

**3. Auf Abruf mit einer Fassade laden**, wenn Dienste aufwendig zu laden sind, etwa ein Videoplayer oder eine Karte: Ein anklickbares Bild ersetzt den Drittanbieterdienst, der erst beim Klick lädt. Das ist das Beispiel aus dem [„Ziel“](#rgesn-objectif) des RGESN und die Technik, die [Kriterium 2.10](../../specifications/2-10_services-tiers/) mit [lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed) vorstellt.

**4. Über die Umweltkosten informieren**, wie es die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) zusätzlich zur Einwilligung verlangt. Im Tab **Netzwerk** messen, was der Drittanbieterdienst beim Klick überträgt, und es auf der Fassade angeben:

```html
<lite-youtube videoid="VIDEO_ID" playlabel="Video abspielen: Rundgang durch die Ausstellung"></lite-youtube>
<p>
  Beim Abspielen wird der YouTube-Player von den Google-Servern geladen:
  etwa N MB vor dem eigentlichen Video (abgelesen im Tab Netzwerk).
</p>
```

Ein Einwilligungsbanner erfüllt diese Anforderung nicht: Es informiert über personenbezogene Daten, nicht über das Gewicht oder die beanspruchten Server.

**5. In der Erklärung dokumentieren**: jeden Drittanbieterdienst, die Art seiner Aktivierung und die angezeigte Information. Zum Beispiel: „Die YouTube-Videos und die Karte laden erst beim Klick, nach einem Hinweis auf ihr Gewicht. Die unverzichtbare Zahlung lädt beim letzten Schritt der Bestellung.“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Leitung Datenschutz

Kriterium 4.4 entspricht der [Empfehlung Nr. 6 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=6) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Den Nutzenden ermöglichen, ihre Auswirkungen zu verringern“, mit ihrem Kriterium [„Können Nutzende die Aktivierung von Drittlösungen steuern?“](https://gr491.isit-europe.org/en/crit.php?id=6-uxui-third-party-solutions-may-provide-value-to-afc105), eingestuft mit Priorität **High**. Sein Test übernimmt die Frage des RGESN wörtlich: „Ermöglicht der digitale Dienst den Nutzenden, über die Aktivierung eines Drittanbieterdienstes zu entscheiden?“

Die Erläuterungen nennen einen Grund, der nichts mit der Umwelt zu tun hat: Ein Drittanbieterdienst kann „Nutzende an Praktiken binden, die sie nicht befürworten“. Daher die Regel: „Die Entscheidung über die Nutzung von Drittanbieterdiensten muss transparent sein und bei den Nutzenden liegen.“

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung, Leitung Datenschutz

Das Kapitel [„7.5 Plugins und Widgets (Drittanbieterdienst)“](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party) im Leitfaden der Designers Éthiques nennt **Kriterium 4.4 ausdrücklich**: „Die Nutzenden über die Aktivierung eines Drittanbieterdienstes entscheiden zu lassen, erfüllt Kriterium 4.4“ des RGESN. Das Kapitel, das auch [Kriterium 2.10](../../specifications/2-10_services-tiers/) nennt, stellt nacheinander zwei Fragen: Ist der Drittanbieterdienst nötig? Und wenn ja, muss er für alle Besuchenden laden oder nur für die, die ihn wünschen?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Qualitätsmanagement

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken dieses Kriterium im Blatt [**„{{< lang en >}}Address unsustainable practices in your supply chain as if they were your own{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own) ab, das auch [Kriterium 2.10](../../specifications/2-10_services-tiers/) nennt. Über die Wahl des Drittanbieterdienstes hinaus empfiehlt es, Inhalte Dritter **erst dann zu laden, wenn die Nutzenden damit interagieren**, und nicht beim Laden der Seite: Das ist der Mechanismus, den Kriterium 4.4 verlangt.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht anwendbar“**: „Der Drittdienst Chorus ist für den Betrieb des Produkts zu Zwecken vorgeschriebener Prüfungen nötig.“ Dieser Status entspricht nicht der Anwendbarkeit des Kriteriums, „N/A, wenn der Dienst nicht auf einem Drittanbieterdienst beruht“: FACE beruht gerade auf Chorus. Da Chorus unverzichtbar ist, darf es ohne Nachfrage laden; das Kriterium konnte also **„Erfüllt“** sein, sofern kein anderer Drittanbieterdienst standardmäßig lädt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium als **„Erfüllt“** (Bewertung vom 21. September 2026). Ihr Werkzeug zur Reichweitenmessung, Wysistat, lädt jedoch standardmäßig: Laut Begründung lässt es sich nur mit einer „Blockiererweiterung“ oder einem Browsermodus verhindern, „der Skripte Dritter ablehnt“. Das Kriterium verlangt das Umgekehrte: eine Aktivierung, die „von der klaren und ausdrücklichen Zustimmung der Nutzenden abhängt“. Die Anmeldung zum Newsletter dagegen ruft Mailchimp erst beim Absenden des Formulars auf.

Auch [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt es als **„Erfüllt“**, mit der „Möglichkeit, die Datenübertragung über Matomo zu deaktivieren“. Eine nachträgliche Deaktivierung ist keine von den Nutzenden entschiedene Aktivierung, und die Erklärung erwähnt keine Information über die Umweltkosten.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„In Prüfung“**. Seine Website verwendet tarteaucitron.js, und die Drittanbieterdienste warten auf die Einwilligung, mit einer Ausnahme, die die Erklärung selbst nennt: YouTube, „was ziemlich erstaunlich ist“. Es gibt eine zweite: Die Konfiguration der Website lädt das Werkzeug zur Reichweitenmessung Piano Analytics vor jeder Entscheidung der Nutzenden, in einem eingeschränkten, „essenziell“ genannten Modus (Stand vom 13. Dezember 2026). Dieser Modus zielt auf die Ausnahme der CNIL von der Einwilligungspflicht, Kriterium 4.4 verlangt jedoch, dass die Nutzenden über die Aktivierung jedes Drittanbieterdienstes entscheiden, der für den Betrieb nicht wesentlich ist.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Leitung Datenschutz

- [Kriterium 2.10](../../specifications/2-10_services-tiers/) (Umweltauswirkungen von Drittanbieterdiensten): Bei 2.10 geht es um die **Wahl** des Drittanbieterdienstes, bei 4.4 um den **Zeitpunkt** seiner Aktivierung. Ein Drittanbieterdienst kann der sparsamste seiner Art sein und trotzdem für alle Besuchenden laden;
- [Kriterium 4.1](../4-1_lecture-automatique/) (Autoplay): Ein beim Klick geladener Videoplayer Dritter kann nicht von selbst starten;
- [Kriterium 4.3](../4-3_parcours-navigation/) (Nutzungswege): Das dort verlangte Werkzeug zur Reichweitenanalyse muss datenschutzfreundlich sein;
- [Kriterium 4.14](../4-14_dark-patterns/) (manipulative Verfahren): Ein Einwilligungsbanner, das „Alle akzeptieren“ hervorhebt, ist eines davon.

{{% /tab %}}
{{< /tabs >}}
