---
weight: 400
title: "1.4 - Ökodesign-Review"
description: "Kriterium 1.4 des RGESN: wie regelmäßige Reviews und Messwerkzeuge dauerhaft sicherstellen, dass der Ökodesign-Ansatz eingehalten wird."
icon: "checklist"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Führt der digitale Dienst regelmäßig Reviews durch, um die Einhaltung seines Ökodesign-Ansatzes sicherzustellen?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Strategie |
| **Kriterium** | 1.4 |
| **Phase** | Alle Phasen |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Leitung CSR/digitale Nachhaltigkeit, IT-Leitung, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Je nach Kontext kann sich ein **digitaler Dienst weiterentwickeln**: wechselndes Team, neue Inhalte von Nutzenden, immer aufwendigere Verarbeitung usw.

Damit der Ökodesign-Ansatz auf Dauer Bestand hat, ist es wichtig, **regelmäßig ein Review durchzuführen**.

Außerdem trägt die **Veröffentlichung einer Ökodesign-Erklärung** dazu bei, die Umweltleistung digitaler Dienste für Nutzende und Beteiligte transparenter zu machen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

**Ein Review, eine Selbstbewertung oder ein regelmäßiges Audit nach diesem Referenzrahmen durchführen**. Außerdem **Performance-Audits** und **Lasttests** in der Anwendung, der Komponente oder dem Microservice durchführen und dabei die Engpässe (Bottlenecks), die genutzten Ressourcen usw. ermitteln. Die Häufigkeit dieser Verfahren ist an Größe und Art des digitalen Dienstes anzupassen.

Anschließend ist diese (Selbst-)Bewertung in einer Ökodesign-Erklärung darzulegen, die regelmäßig zu aktualisieren ist, mindestens bei jeder wesentlichen Änderung des Dienstes. Die **Ökodesign-Erklärung** muss auch **die Maßnahmen nennen, die zur Verbesserung der Umweltleistung** des Dienstes geplant sind.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen, ist **regelmäßig ein Review oder eine Selbstbewertung nach diesem Referenzrahmen durchzuführen** und in der **Ökodesign-Erklärung** des Dienstes darzulegen. Außerdem sind regelmäßig **Performance-Audits** und **Lasttests** durchzuführen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="6" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

**1. Den Rhythmus festlegen.** Das Kriterium gibt keine Häufigkeit vor. Üblich sind: eine vollständige RGESN-Selbstbewertung jedes Jahr und bei jeder wesentlichen Änderung (Überarbeitung, größere Funktion, Wechsel des Hosting-Anbieters) sowie automatische Messungen bei jedem Release. In einem Informationssystem mit vielen Diensten hilft die [EROOM-Schnelldiagnose](https://boavizta.org/en/eroom/quick-diagnosis) von Boavizta (16 Fragen, 10 bis 15 Minuten pro Dienst) zu entscheiden, welche Dienste zuerst überprüft werden, noch vor der vollständigen Selbstbewertung.

**2. Das Performance-Audit automatisieren**, auf einigen repräsentativen Nutzungswegen: den meistbesuchten und den schwersten. Die Lighthouse-CI-Assertions aus [Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/) blockieren eine Version, die das Budget überschreitet. Um auch die schleichende Zunahme durch Inhalte zu erkennen, die zwischen zwei Versionen hinzukommen, dieselben Messungen wöchentlich starten. Mit GitHub Actions:

```yaml
on:
  release:
    types: [published]   # bei jedem Release
  schedule:
    - cron: "0 6 * * 1"  # und jeden Montag um 6 Uhr UTC
```

**3. Einen Lasttest ergänzen**, den das Kriterium ebenfalls verlangt. Mit [k6](https://grafana.com/docs/k6/latest/) (Grafana Labs, Open Source) wird das Szenario in JavaScript geschrieben, mit Schwellenwerten, die den Test fehlschlagen lassen:

```js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '1m', target: 50 },  // Anstieg auf 50 gleichzeitige Nutzende
    { duration: '3m', target: 50 },
    { duration: '1m', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'],  // 95 % der Antworten in weniger als 500 ms
    http_req_failed: ['rate<0.01'],    // weniger als 1 % Fehler
  },
};

export default function () {
  const res = http.get(`${__ENV.BASE_URL}/carte`);
  check(res, { 'statut 200': (r) => r.status === 200 });
  sleep(1);
}
```

```sh
K6_WEB_DASHBOARD=true K6_WEB_DASHBOARD_EXPORT=charge-2026-10.html \
  k6 run -e BASE_URL=https://staging.beispiel.de charge.js
```

Der exportierte HTML-Bericht hält jedes Review fest. Die Zahl der gleichzeitigen Nutzenden ergibt sich aus der Spitze der Reichweitenmessung, nicht aus einer willkürlichen Zahl. Der Test läuft in einer Staging-Umgebung; im Produktivbetrieb wird er dem Hosting-Anbieter angekündigt.

**4. Den Engpass finden.** Während des Tests Prozessor und Arbeitsspeicher jedes Containers erfassen (`docker stats`) oder die Leistung pro Prozess mit Scaphandre (Tab [„Backend-Anwendung (API, Batch …)“](#complement-application-backend-api-batch)). Die Ressource, die zuerst ausgelastet ist, zeigt die nächste Optimierung an: langsame SQL-Abfrage, fehlender Server-Cache ([Kriterium 7.1](../../backend/7-1_cache-serveur/)), zu verschiebende Verarbeitung.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: das Datum des Reviews und den RGESN-Fortschrittsgrad, die gemessenen Nutzungswege und ihre Ergebnisse, das Lastszenario und den gefundenen Engpass, dann die geplanten Maßnahmen, wie es die [„Umsetzung“](#rgesn-mise-en-oeuvre) des Kriteriums verlangt. Die Vorlagen stehen im Tab [„Ökodesign-Erklärung“](#complement-declaration-decoconception).

{{% /tab %}}

{{% tab tabName="Website" id="Site Web" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Das Kapitel „**Die Auswirkungen des Nutzungswegs bewerten**“ der Seite [Bewerten und messen](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/3-assessing-and-measuring) im Leitfaden der **Designers Éthiques** erklärt, wie sich der Fußabdruck einer Website regelmäßig mit [`GreenIT-Analysis`](https://github.com/cnumr/GreenIT-Analysis) bewerten lässt ([Chrome](https://chromewebstore.google.com/detail/greenit-analysis/mofbfhffeklkbebfclfaiifefjflcpad?pli=1), [Firefox](https://addons.mozilla.org/en-US/firefox/addon/greenit-analysis/)), der Erweiterung des [Collectif GreenIT](https://collectif.greenit.fr/index_en.html).

Sie ist in die Entwicklerwerkzeuge integriert und berechnet den **EcoIndex** der Seite aus drei Messwerten: der **Komplexität des DOM**, der **übertragenen Datenmenge** und der **Zahl der Anfragen**. Sie vergibt eine Note auf einer Skala bis 100, einen Buchstaben von A bis G und eine Schätzung des Wasserverbrauchs und der Treibhausgasemissionen. Da sie im Browser läuft, misst sie auch einen **Nutzungsweg hinter einer Anmeldung**. Einzelheiten zum Algorithmus: [{{< lang fr >}}Sous le capot de la mesure{{< /lang >}} (Pierrick Crepy, 2021)](https://blog.octo.com/sous-le-capot-de-la-mesure-ecoindex) (auf Französisch). Das [EcoIndex-Badge](https://github.com/cnumr/ecoindex_badge) des Collectif Numérique Responsable zeigt diesen Wert auf der Seite selbst an, 7 Tage im Cache, mit einem Link zu den Einzelheiten der Messung; es fügt bei jeder Anzeige eine Anfrage an einen Drittanbieterdienst hinzu.

Noch bevor Code geschrieben wird, sagt das Figma-Plugin [EcoSimulateur](https://www.figma.com/community/plugin/1430170108116488365/ecosimulateur) (Adveris) den EcoIndex eines Entwurfs voraus.

Um das Review zu automatisieren:

- [EcoIndex CLI](https://github.com/cnumr/EcoIndex_python/tree/main/projects/ecoindex_cli) vom [Collectif Numérique Responsable](https://github.com/cnumr) berechnet denselben Wert auf der Kommandozeile für eine Liste von URLs, die Sitemap oder die ganze Website, mit CSV- oder JSON-Export: Den Vergleich mit dem Budget übernimmt ein CI-Skript;
- [EcoSonar](https://github.com/green-code-initiative/EcoSonar) von der [Green Code Initiative](https://www.greencodeinitiative.org/) kombiniert EcoIndex, Lighthouse und den W3C-Validator mit einer **statischen Codeanalyse** in SonarQube: eine gute Option für Teams, die es bereits nutzen;
- [Fruggr](https://www.fruggr.io/en/) von [Digital4Better](https://digital4better.com/) (auf Französisch), eine **kostenpflichtige** Lösung, misst den Fußabdruck über eine **Ökobilanz** des gesamten Systems, breiter als der EcoIndex ([Carenews](https://www.carenews.com/carenews-pro/news/fruggr-la-tech-au-service-de-la-reduction-de-l-impact-numerique), auf Französisch);
- [**Lighthouse CI**](https://github.com/GoogleChrome/lighthouse-ci) lässt einen Build fehlschlagen, der ein **Performance-Budget** überschreitet. Lighthouse misst das wahrgenommene Nutzererlebnis, nicht direkt die Umweltauswirkungen, aber beide hängen zusammen;
- die [**Core Web Vitals**](https://web.dev/articles/vitals) (LCP, INP, CLS) lassen sich als **Felddaten** echter Besuche in der [Search Console](https://support.google.com/webmasters/answer/9205520) verfolgen: nützlich, um eine schleichende Verschlechterung zu erkennen.

{{% /tab %}}

{{% tab tabName="Mobile App" id="Application mobile" %}}

Betroffene Rollen: Entwicklung

Bei einer nativen App genügt das Gewicht einer Seite nicht: Zu messen ist der **tatsächliche Verbrauch auf dem Endgerät** (Prozessor, Akku, Netz).

[GreenSpector](https://greenspector.com/en/consulting/software-ecodesign/), ein französischer Softwarehersteller, misst Apps auf echten Smartphones und Tablets. Er zählt [14 Kriterien des RGESN zu denen, die „auf Messungen beruhen“](https://greenspector.com/ressources/blog/greenspector-studio-et-rgesn/) (auf Französisch), darunter 1.4. Sein Werkzeug Greenspector Studio automatisiert repräsentative Nutzungswege, verfolgt ein **Performance-Budget über die Zeit** und lässt sich in CI/CD einbinden.

Ohne Messplatz messen kostenlose Werkzeuge eine **funktionelle Einheit**, die sich in jedem Sprint wiederholen lässt:

- [Maestro](https://maestro.dev/) ([Open Source](https://github.com/mobile-dev-inc/maestro)) automatisiert einen Nutzungsweg, zum Beispiel „einen Artikel in den Warenkorb legen“, auf Emulator oder echtem Gerät;
- [Proxyman](https://proxyman.com/) zeichnet den HTTP-Verkehr dieses Wegs auf, um sein Volumen zu beziffern;
- [Flashlight](https://flashlight.dev/) ([Open Source](https://github.com/bamlab/flashlight)) misst unter Android Prozessor, Arbeitsspeicher und flüssige Darstellung und [spielt dabei die Maestro-Abläufe ab](https://docs.flashlight.dev/test/maestro/);
- unter iOS liest [py-ios-device](https://github.com/YueChen-C/py-ios-device) diese Messwerte auf der Kommandozeile aus, beruht aber auf einem per Reverse Engineering erschlossenen privaten Protokoll von Apple: vor dem Einsatz testen.

Die Profiler von [Android Studio](https://developer.android.com/studio/profile/power-profiler) und [Xcode](https://developer.apple.com/documentation/Xcode/measuring-your-app-s-power-use-with-power-profiler) dienen dazu, eine Verschlechterung von Hand zu untersuchen.

Für eine veröffentlichte App:

- [Android Vitals](https://developer.android.com/google/play/vitals) (Play Console) meldet von echten Geräten die **übermäßigen Teil-Wakelocks**: [insgesamt 2 Stunden oder mehr in 24 Stunden](https://developer.android.com/google/play/vitals/excessive-wakelock), während die App im Hintergrund läuft. Seit dem 1. März 2026 kann eine App, bei der 5 % der Sitzungen diesen Schwellenwert überschreiten, im Play Store mit einer Warnung zum Akkuverbrauch erscheinen ([BleepingComputer](https://www.bleepingcomputer.com/news/security/google-to-flag-android-apps-with-excessive-battery-use-on-the-play-store/));
- der [Pre-Launch-Bericht](https://support.google.com/googleplay/android-developer/answer/9842757) testet jeden Build vor dem Release auf echten Geräten;
- [MetricKit](https://developer.apple.com/documentation/MetricKit) meldet unter iOS täglich Messwerte zu Prozessor, Arbeitsspeicher, Netz und **energetischer Auswirkung**.

Für das Review des Codes selbst melden die SonarQube-Erweiterungen [creedengo](https://github.com/green-code-initiative/creedengo-rules-specifications/blob/main/RULES.md) bei jeder Analyse einen Teil der Mängel aus dem Referenzrahmen [Best Practices Mobile](https://github.com/cnumr/best-practices-mobile) des CNUMR: dauerhafte Wakelocks (Regel GCI508), nie gestoppte Sensoren oder Standortabfragen (siehe [Kriterium 6.6](../../frontend/6-6_capteurs-terminaux/)).

{{% /tab %}}

{{% tab tabName="Backend-Anwendung (API, Batch …)" id="Application Backend (API, batch …)" %}}

Betroffene Rollen: Entwicklung

Bei einer API oder einer Batch-Verarbeitung ist der Verbrauch **auf Prozessebene** zu messen, nicht nur für die ganze Maschine.

[Scaphandre](https://github.com/hubblo-org/scaphandre), ein Open-Source-Agent von [Hubblo](https://hubblo.org/) (auf Französisch), misst in Echtzeit die Leistungsaufnahme der Maschine und **jedes Prozesses**, auf physischen Servern, VMs oder Kubernetes. Mit Export nach Prometheus und Grafana wird aus dem punktuellen Review eine **laufende Überwachung**. [PowerAPI](https://powerapi.org/) (Inria, Universität Lille), ein Open-Source-Framework in Python, schätzt auf ähnliche Weise den Verbrauch eines Prozesses, eines Containers oder einer VM anhand der Prozessorzähler, ohne Wattmeter.

[GreenFrame](https://greenframe.io/) ([Open-Source-CLI](https://github.com/marmelab/greenframe-cli) von [Marmelab](https://marmelab.com/)) misst **vor dem Release**: Es startet den Stack in Docker-Containern, spielt ein Szenario ab und schätzt den Verbrauch in Wh. In der CI kann es einen Pull Request blockieren, der einen **Emissionsschwellenwert** überschreitet.

{{% /tab %}}

{{% tab tabName="Infrastruktur / Architektur" id="Infrastructure / Architecture" %}}

Betroffene Rollen: IT-Leitung

Für ein regelmäßiges Review der Infrastruktur:

- [Boavizta](https://boavizta.org/en), eine offene Arbeitsgruppe, stellt eine API bereit ([Boaviztapi](https://boavizta.org/en/blog/empreinte-de-la-fabrication-d-un-serveur)), die per **Ökobilanz** den Fußabdruck von Herstellung und Nutzung eines Servers oder einer Cloud-Instanz schätzt. [Cloud Scanner](https://www.sfeir.dev/cloud/surveillez-limpact-environnemental-de-vos-instances-ec2-avec-cloud-scanner-de-boavizta/) (auf Französisch) wendet sie auf AWS-EC2-Instanzen an, und [Datavizta](https://dataviz.boavizta.org/) vergleicht Geräte vor der Auswahl;
- [Cloud Carbon Footprint](https://www.cloudcarbonfootprint.org/) (Thoughtworks, Open Source) schätzt die Emissionen anhand der Abrechnung, mit einer **Multi-Cloud**-Übersicht (AWS, Azure, GCP);
- die Dashboards der Cloud-Anbieter, [AWS](https://aws.amazon.com/sustainability/tools/console/), [Google Cloud](https://cloud.google.com/carbon-footprint) und [Azure](https://learn.microsoft.com/de-de/azure/carbon-optimization/overview), sind praktisch für ein schnelles Review, aber ungenauer als Boavizta, wenn zwischen zwei technischen Optionen zu entscheiden ist;
- bei den europäischen Hosting-Anbietern schlüsseln der [OVHcloud Impact Tracker](https://www.ovhcloud.com/de/about-us/environmental-impact-tracker/) (Scopes 1 bis 3) und der [Rechner von Scaleway](https://www.scaleway.com/en/environmental-footprint-calculator/) (CO2 **und** Wasser, ADEME-Methode) den Fußabdruck nach Produkt auf. [Infomaniak](https://www.infomaniak.com/en/ecology) weist ihn auf der Rechnung aus.

{{% /tab %}}

{{% tab tabName="Ökodesign-Erklärung" id="Déclaration d'écoconception" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit

Die Ökodesign-Erklärung dient als Nachweis für dieses Kriterium (dokumentiertes Review) und für [Kriterium 1.5](../1-5_objectifs-environnementaux/) (über die Zeit verfolgte Ziele). Arcep und Arcom bieten dafür **amtliche Vorlagen** auf Französisch an:

- **ohne Berechnung des Fortschrittsgrads**: [Word](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.docx), [OpenDocument](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.odt), [HTML](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.html) oder [reiner Text](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.txt) oder die Tabellen ohne Berechnung ([xlsx](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_outil_declaration_ecoconception_sans_score.xlsx), [ods](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_outil_declaration_ecoconception_sans_score.ods));
- **mit automatischer Berechnung des Fortschrittsgrads**: [Excel-Tabelle](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.xlsx) oder [OpenDocument](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.ods).

Die Browsererweiterung [NumEcoDiag](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/numecodiag/) (MiNumEco, auf Französisch) führt durch die Selbstbewertung nach den Kriterien des RGESN und erzeugt einen Export für die Erklärung.

In der Tabelle mit Berechnung wird jedes Kriterium, Themenbereich für Themenbereich, als konform, nicht konform oder nicht anwendbar angekreuzt. Das Blatt „{{< lang fr >}}Score d'avancement{{< /lang >}}“ (Fortschrittsgrad) berechnet daraus einen gewichteten Wert:

```
Wert = [ (erfüllte Kriterien „Vorrangig“ × 1,5) + (erfüllte Kriterien „Empfohlen“ × 1,25) + (erfüllte Kriterien „Moderat“ × 1) ]
        ÷ [ (anwendbare Kriterien „Vorrangig“ × 1,5) + (anwendbare Kriterien „Empfohlen“ × 1,25) + (anwendbare Kriterien „Moderat“ × 1) ]
        × 100
```

Ein „vorrangiges“ Kriterium wie 1.4 wiegt also mehr als ein „moderates“. Der PDF-Export der Tabelle ergibt eine 14-seitige, veröffentlichungsreife Erklärung samt Verlauf der Werte aus früheren Bewertungen: So lässt sich das regelmäßige Review von Version zu Version belegen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit, IT-Leitung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C entsprechen diesem Kriterium in zwei Empfehlungen:

- [**„{{< lang en >}}Implement continuous improvement procedures{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#implement-continuous-improvement-procedures): bei jeder Weiterentwicklung angeben, was sich ändert, warum, und ob sich die Umweltauswirkungen verbessern; regelmäßig alle Funktionen überprüfen und je nach ihren Auswirkungen entscheiden, ob sie bleiben, geändert oder entfernt werden;
- [**„{{< lang en >}}Ensure transparent sustainability reporting{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-transparent-sustainability-reporting): mindestens einmal im Jahr einen Wirkungsbericht veröffentlichen, der die Ergebnisse mit den vorherigen und mit den Zielen vergleicht, ohne Doppelzählung und ohne Datenauswahl. Bei einem Dienst übernimmt die Ökodesign-Erklärung diese Rolle.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[Territoires en Transitions](https://beta.gouv.fr/startups/territoires-en-transitions.html) (beta.gouv.fr, ADEME, auf Französisch) baut das Review in den Entwicklungsrhythmus ein: „**Alle Seiten werden am Ende jedes Sprints (alle 2 Wochen) getestet, um die Entwicklung des Produkts zu verfolgen**“, mit Seitengewicht, Zahl der Anfragen und DOM-Elemente sowie Geschwindigkeitswerten ([RGESN-Praxisberichte](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/), auf Französisch).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (auf Französisch) lösen das Review bei jedem Release aus: [Playwright](https://playwright.dev/)-Tests prüfen die wichtigsten Seiten, danach wird für die Startseite, einen neuen Artikel und die Artikelliste ein **EcoIndex** über 50 verlangt.

Das [Audit von Extia für Vamos](https://www.extia-group.com/fr-fr/blog/audit-d-ecoconception-d-un-service-numerique-existant-l-exemple-de-vamos-1) (auf Französisch) ist dagegen ein **einmaliges Audit**: ein guter Ausgangspunkt, um Maßnahmen zu priorisieren, das aber ohne wiederkehrendes Review das Kriterium nicht erfüllt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit, IT-Leitung

- [Kriterium 1.3](../1-3_referent-ecoconception/) (Ansprechperson für Ökodesign): die Person, die die Reviews organisiert;
- [Kriterium 1.5](../1-5_objectifs-environnementaux/) (Umweltziele): Jedes Review misst den Abstand zu den Zielen;
- [Kriterium 2.6](../../specifications/2-6_revue-conception-code/) (Design- und Code-Review): das technische Review, laufend während der Entwicklung;
- [Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/) (Gewicht und Anfragen pro Bildschirm): einfache Indikatoren, die bei jedem Review erhoben werden.

{{% /tab %}}
{{< /tabs >}}

