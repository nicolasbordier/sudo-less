---
weight: 1000
title: "2.10 - Umweltauswirkungen von Drittanbieterdiensten"
description: "Kriterium 2.10 des RGESN: warum und wie die Umweltauswirkungen von Drittanbieterdiensten (Analytics, Video, soziale Netzwerke, Captcha …) bei ihrer Auswahl berücksichtigt werden."
icon: "hub"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## Hat der digitale Dienst die Umweltauswirkungen der genutzten Drittanbieterdienste bei ihrer Auswahl berücksichtigt?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.10/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.10 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf Drittanbieterdiensten beruht |
| **Betroffene Rollen** | Leitung Partnerschaften, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.10/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Drittanbieterdienste sind Dienste externer Anbieter (Entwickelnde, Organisationen oder Unternehmen), die gebrauchsfertige Funktionen bereitstellen (zum Beispiel Reichweitenmessung, Videoplayer, Feed sozialer Netzwerke, Captcha-Mechanismus …) und so eine interne Neuentwicklung ersparen. Ziel ist es also, die Umweltauswirkungen dieser nicht intern entwickelten Drittanbieterdienste zu verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Meistens lassen sich die Umweltauswirkungen eines Drittanbieterdienstes durch eine Messung mit Analysewerkzeugen im A/B-Test ermitteln, um die Entscheidung unter dem Umweltaspekt zu unterstützen. Auch die vom Drittanbieterdienst gelieferten Messwerte sind zu berücksichtigen, um Bewertungen oder Vergleiche vorzunehmen, die die getroffene Wahl bestätigen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Umsetzung kontrollieren. Insbesondere kann geprüft werden, ob die Drittanbieterdienste, auf denen der digitale Dienst beruht, folgende Kriterien erfüllen:

- bei allen bereitgestellten Drittanbieterdiensten die Kriterien 1.4 und 1.5;
- ergänzend:
  - Ist der untersuchte Drittanbieterdienst ein Video: die Kriterien 4.4, 4.11, 4.12, 4.15, 5.3, 5.4 und 5.5;
  - Ist der untersuchte Drittanbieterdienst ein soziales Netzwerk: die Kriterien 4.1, 4.6, 4.9, 4.12, 4.13 und 4.15;
  - Ist der untersuchte Drittanbieterdienst ein Bildgenerator: die Kriterien 4.6, 4.11, 4.12, 4.13 und 4.15.

Die genutzten Drittanbieterdienste sind in der Ökodesign-Erklärung aufzulisten, mit ihrem Stand bei diesen Kriterien (sofern anwendbar).

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Softwarearchitektur, Leitung Partnerschaften

**1. Die tatsächlich geladenen Drittanbieterdienste auflisten.** Im Tab **Netzwerk** der Entwicklerwerkzeuge von Chrome blendet der Filter `-domain:beispiel.de -domain:*.beispiel.de` die Anfragen der Website aus: Die Statusleiste zeigt dann Zahl der Anfragen und übertragene Datenmenge allein der Drittanbieterdienste. Das für jede Seitenvorlage wiederholen und noch einmal nach dem Akzeptieren der Cookies, denn manche Dienste laden erst dann. Der Request Map Generator (Tab [„Messwerkzeuge“](#complement-outils-de-mesure)) zeigt zusätzlich die Kaskadenaufrufe.

**2. Jeden Dienst mit und ohne ihn messen**, der Vergleich, den die Umsetzung nahelegt. In Chrome blockiert das Panel **Request conditions** („{{< lang en >}}Network request blocking{{< /lang >}}“ vor Chrome 144) der Entwicklerwerkzeuge eine Domain, ohne den Code anzufassen; in einem Playwright-Test leistet `page.route(/youtube\.com/, route => route.abort())` dasselbe. Der Unterschied bei Gewicht, Anfragen und Prozessorzeit zwischen beiden Messungen ergibt die Kosten des Dienstes.

**3. Die Kriterien prüfen, die die Prüfmethode auflistet**, je nach Art des Dienstes, und den Stand jedes Kriteriums notieren. Die meisten Anbieter veröffentlichen keine Ökodesign-Erklärung: das so festhalten und die Entscheidung auf die gemessenen Kosten stützen. Ein Beispiel für einen fiktiven Dienst:

| Drittanbieterdienst | Funktion | Gemessene Kosten | Verlangte Kriterien | Entscheidung |
|---|---|---|---|---|
| Eingebetteter Videoplayer | Tutorials | 1,3 MB vor jeder Wiedergabe | 1.4, 1.5, 4.4, 4.11, 4.12, 4.15, 5.3 bis 5.5: nicht veröffentlicht | Fassade, Player lädt beim Klick |
| Feed eines sozialen Netzwerks | Neuigkeiten | 600 KB, 40 Anfragen | 1.4, 1.5, 4.1, 4.6, 4.9, 4.12, 4.13, 4.15: nicht veröffentlicht | durch einen Link ersetzt |

**4. Die leichteste Alternative suchen**, bevor zwei Anbieter verglichen werden: ein einfacher Link, eine Fassade, die den Dienst erst bei der Interaktion lädt ([„Leichte Alternativen“](#complement-alternatives-legeres)), oder gar nichts.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die Liste der Drittanbieterdienste und ihr Stand bei den Kriterien, wie es die Prüfmethode verlangt, auch wenn der Anbieter nichts veröffentlicht.

{{% /tab %}}

{{% tab tabName="Leichte Alternativen" id="Alternatives légères" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Für die gängigsten Arten von Drittanbieterdiensten gibt es sparsamere und oft datenschutzfreundlichere Alternativen:

- **Reichweitenmessung**: Das Tracking-Skript von [Matomo](https://matomo.org/) 5 ist mit gzip übertragen 22 KB groß, gegenüber 4 KB bei [Umami](https://umami.is/) und 1,3 KB bei [Plausible](https://plausible.io/) (Messungen vom 12. Dezember 2026). Alle drei sind Open Source, lassen sich selbst hosten und können ohne Einwilligungsbanner arbeiten: Plausible und Umami setzen keine Cookies, und Matomo lässt sich ohne Cookies oder nach der Ausnahmeregelung der CNIL konfigurieren (siehe die [„Umsetzung“](../../strategie/1-6_collecte-donnees/#complement-mise-en-oeuvre) des Kriteriums 1.6).
- **Video**: [lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed) (Paul Irish) zeigt nur ein anklickbares Vorschaubild und lädt den YouTube-Player erst beim Klick. Skript und Stylesheet sind zusammen mit gzip weniger als 6 KB groß, dazu kommt das Vorschaubild. Die Kosten des vollständigen Players werden wie in Schritt 2 der [„Umsetzung“](#complement-mise-en-oeuvre) gemessen.
- **Captcha**: Am leichtesten ist es, darauf zu verzichten. Ein Köderfeld („Honeypot“), für Menschen und Screenreader verborgen, aber von Bots ausgefüllt, lädt nichts. Bleibt ein Captcha nötig, sind [Cloudflare Turnstile](https://www.cloudflare.com/products/turnstile/) und [hCaptcha](https://www.hcaptcha.com/) anders als reCAPTCHA nicht von Google abhängig; ihr Gewicht vor der Wahl auf dieselbe Weise messen.

{{% /tab %}}

{{% tab tabName="Messwerkzeuge" id="Outils de mesure" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Um das tatsächliche Gewicht bereits eingesetzter Drittanbieterdienste zu objektivieren, statt es erst im Nachhinein zu entdecken, erzeugt der [Request Map Generator](https://requestmap.webperf.tools/) (Simon Hearne, auf Basis der WebPageTest-API) eine interaktive Karte aller Anfragen, die eine Seite auslöst. Er unterscheidet eigene Domains von Drittdomains und zeigt, welche Anfragen diese ihrerseits nach sich ziehen – nützlich, um das Ausmaß der Drittanbieterdienste konkret zu sehen, bevor nach der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) über ihren Verbleib entschieden wird.

Bei einer Android-App sind Drittanbieterdienste Bibliotheken, die in die App selbst eingebettet sind: Reichweitenmessung, Werbung, Absturzberichte. Die Plattform [εxodus](https://reports.exodus-privacy.eu.org/de/) des Vereins Exodus Privacy listet Tracker und Berechtigungen der bei Google Play veröffentlichten Apps auf. Ihr Werkzeug [exodus-standalone](https://github.com/Exodus-Privacy/exodus-standalone) führt dieselbe Analyse in wenigen Sekunden an einer APK-Datei durch und lässt sich in die Lieferkette einbinden: Sein Exit-Code ist die Zahl der gefundenen Tracker, sodass der Build scheitert, sobald ein Tracker auftaucht. Mit der Option `-i` lassen sich die vom Team akzeptierten ignorieren. OCTO zeigt ein [Beispiel für die Einbindung in GitLab](https://blog.octo.com/detectez-les-pisteurs-sur-android-avec-exodus-standalone) (auf Französisch). Die Analyse ist statisch: Sie findet den Code eines Trackers, weiß aber nicht, ob er ausgeführt wird. iOS-Apps analysiert Exodus Privacy nicht, da sie durch die Verschlüsselung von Apple geschützt sind.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Kriterium 2.10 entspricht einem der Kriterien der [Empfehlung Nr. 5 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=5) des [GR491](https://gr491.isit-europe.org/en/) (INR), „‚{{< lang en >}}Less is More{{< /lang >}}‘: Konzentrieren Sie sich auf die wesentlichen Funktionen und vereinfachen Sie Ihre Oberfläche“: „Werden Drittanbieterdienste (Social-Media-Feeds, Social Wall, Karussells, Google Maps usw.) nicht aus Bequemlichkeit genutzt, um fehlende Ressourcen für eigene Inhalte auszugleichen?“

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) hat eine direkte Entsprechung zu diesem Kriterium: Das Blatt [**RWEB 0059 – „Offizielle Teilen-Schaltflächen sozialer Netzwerke ersetzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0059-replace-the-official-social-network-sharing-buttons) stellt fest, dass die offiziellen Plug-ins von Facebook, X oder Pinterest schwere JavaScript-Bibliotheken sind, die viele Anfragen auslösen, und empfiehlt, sie durch einen direkten Link zur Teilen-Seite zu ersetzen. Am einfachsten bleibt ein HTML-Link ohne JavaScript:

```html
<a href="https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fbeispiel.de%2Fseite">Diese Seite auf Facebook teilen</a>
```

Das Blatt stellt selbst klar, dass sich diese gute Praxis „nicht auf soziale Netzwerke beschränkt“ – dasselbe Prinzip (direkter Link statt eingebettetes Widget) gilt für die anderen Drittanbieterdienste im Tab [„Leichte Alternativen“](#complement-alternatives-legeres).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Das Kapitel [„7.5 Plugins und Widgets (Drittanbieterdienst)“](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-5-plugins-and-widgets-third-party) im Leitfaden der Designers Éthiques nennt die Kriterien **2.10 und 4.4** des RGESN ausdrücklich. Es empfiehlt, die Verwendung von Widgets und Plugins zu begrenzen (Symbole sozialer Netzwerke, Google Maps, eingebettete Videos …), und nennt ein anschauliches Zahlenbeispiel: Das Google-Maps-Plugin allein ist etwa 1 MB schwer, was mit dem tatsächlichen Wert für die Nutzenden zu vergleichen ist.

Drei Fragen des Leitfadens lassen sich direkt als Checkliste übernehmen: Brauchen alle Nutzenden diese Karte? Rechtfertigt ihr Mehrwert ihr Gewicht? Würde für die wirklich Interessierten nicht ein einfacher Link genügen? Als Alternative zu Google Maps schlägt der Leitfaden einen Link zu [OpenStreetMap](https://www.openstreetmap.org/) statt eines eingebetteten Plugins vor (er nennt auch Qwant Maps, das im Juni 2024 eingestellt wurde).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) enthalten eine Empfehlung, die sich fast Punkt für Punkt mit Kriterium 2.10 deckt, [**„{{< lang en >}}Address unsustainable practices in your supply chain as if they were your own{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own): Inhalte und Dienste Dritter (Plugins, Widgets, Feeds, Karten, Karussells, Tracking-Skripte) schon bei der Konzeption durchgehen, so wenige wie möglich nutzen und die leichtesten Optionen bevorzugen und von Drittanbietern dieselben Standards für Konformität, Sicherheit und Datenaufbewahrung verlangen wie für eigenen Code.

Die Empfehlung ergänzt zwei konkrete Punkte, die sich mit den anderen Tabs dieses Merkblatts decken: Inhalte Dritter erst laden, wenn die Nutzenden damit interagieren (statt beim Laden der Seite), und einfache Alternativen wie einen Link zu einem Formular einem vollständig eingebetteten Widget vorziehen.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht anwendbar“**: „Der digitale Dienst stützt sich auf den internen Drittdienst Chorus (per API), für: Batches, verschiedene Prüfungen. Bislang gibt es keine Studie zu den Umweltauswirkungen dieses Drittdienstes. Dieser Dienst ist jedoch nicht öffentlich und liefert Informationen, über die nur er verfügt.“

Das Kriterium ist jedoch nur dann nicht anwendbar, wenn der Dienst auf keinem Drittanbieterdienst beruht. Chorus, das Finanzinformationssystem des Staates, ist vorgeschrieben und ohne Alternative, bleibt aber ein Drittanbieterdienst: Die Prüfmethode verlangt, ihn mit seinem Stand bei den Kriterien 1.4 und 1.5 aufzulisten. Ein „Nicht erfüllt“ mit dieser Erklärung wäre richtiger gewesen als eine Nichtanwendbarkeit.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (Website der ADEME, Audit durch Conserto, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“** und nennt die beiden betreffenden Drittanbieterdienste: „Die Einbindung zweier Drittanbieterdienste mit hohen Auswirkungen ist zu hinterfragen: Google Tag Manager, Rechner impactco2.fr.“ Das Audit beziffert den zweiten: Der Rechner „ist nicht optimiert (66 Anfragen beim Laden + 2 MB Daten) und verschlechtert die Umweltbilanz der Seite erheblich“, und folgert: „Die Art der Einbindung dieses Dienstes ist zu überarbeiten.“ Ein einziges schlecht eingebundenes Widget belastet so zwei Kriterien, 2.10 und [2.9](../2-9_composants-interface/).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium in ihrer Bewertung vom 21. September 2026 als „Erfüllt“. Sie listen jeden Drittanbieterdienst mit seinen Kosten bei der Anzeige einer Seite auf: Ikoula für das Hosting, Cloudflare für die Auslieferung und Wysistat für die Reichweitenmessung, „das einzige im Browser geladene Drittskript“. Mailchimp, Brevo, Stripe und HelloAsso werden vom eigenen Server aus aufgerufen „und fügen dem Browser der Lesenden daher keine Anfrage hinzu“. Die Website enthält „weder Werbenetzwerk noch Schaltflächen sozialer Netzwerke noch Tag-Manager“. Die Erklärung gibt dagegen nicht an, wie diese Dienste bei den Kriterien 1.4 und 1.5 stehen, was die Prüfmethode verlangt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

- [Kriterium 4.4](../../ux-ui/4-4_activation-service-tiers/) (Aktivierung eines Drittanbieterdienstes): einen Drittanbieterdienst erst auf Wunsch der Nutzenden laden;
- [Kriterium 2.8](../2-8_fournisseurs-impacts-environnementaux/) (Anbieter): dieselbe Anforderung, in den Verträgen verankert;
- [Kriterium 2.9](../2-9_composants-interface/) (Oberflächenkomponenten): die Bewertung gebrauchsfertiger Komponenten;
- [Kriterium 1.6](../../strategie/1-6_collecte-donnees/) (Datenerhebung): die Reichweitenmessung, der häufigste Drittanbieterdienst.

{{% /tab %}}
{{< /tabs >}}
