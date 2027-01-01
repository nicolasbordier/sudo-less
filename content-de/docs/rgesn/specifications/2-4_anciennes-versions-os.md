---
weight: 400
title: "2.4 - Alte OS- und Browserversionen"
description: "Kriterium 2.4 des RGESN: warum und wie die Nutzbarkeit eines digitalen Dienstes auf alten Versionen von Betriebssystemen (5 Jahre) und Webbrowsern (2 Jahre) sichergestellt wird."
icon: "update"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Ist der digitale Dienst auf alten Versionen von Betriebssystemen und Webbrowsern nutzbar?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.4 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf einem Betriebssystem oder Webbrowser beruht |
| **Betroffene Rollen** | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ziel ist es, dass **alte Betriebssysteme oder Webbrowser** weiter genutzt werden können, um ihre Lebensdauer zu verlängern. Da Betriebssysteme und Browser manchmal an ein Endgerät gebunden sind, kann diese Praxis also **teilweise dazu beitragen, dass der digitale Dienst deren Obsoleszenz weniger fördert**.

Dieses Kriterium berücksichtigt die **europäischen Bestimmungen**, die sicherstellen sollen, dass Korrekturupdates für fünf Jahre alte Betriebssysteme bereitgestellt werden.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Ist der digitale Dienst eine **native App**, muss er die neuesten Versionen der unterstützten Betriebssysteme unterstützen und auf den **alten Versionen** dieser Betriebssysteme (ohne Korrekturupdates) nutzbar sein, bis zu **fünf Jahre** zurück, gerechnet ab dem Datum der ersten Bereitstellung als stabile Version.

Läuft der digitale Dienst in einem **Webbrowser**, muss er die neuesten Versionen der Webbrowser (ohne Korrekturupdates) unterstützen und auf den alten Versionen der wichtigsten Webbrowser nutzbar sein, bis zu **zwei Jahre** zurück, gerechnet ab dem Datum der ersten Bereitstellung als stabile Version.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Umsetzung je nach Art des Dienstes anhand folgender Punkte prüfen:

- Ist der digitale Dienst eine **native App**: die kritischen Funktionen des digitalen Dienstes auf den unterstützten, fünf Jahre alten Betriebssystemen testen, gerechnet ab dem Datum der ersten Bereitstellung als stabile Version.
- Läuft der digitale Dienst in einem **Webbrowser**: sicherstellen, dass die kritischen Funktionen auf den wichtigsten Webbrowsern in einer mindestens zwei Jahre alten Version funktionieren, gerechnet ab dem Datum der ersten Bereitstellung als stabile Version.

Die **Ökodesign-Erklärung** des digitalen Dienstes sollte angeben:

- Ist der digitale Dienst eine **native App**: die Mindestversionen der unterstützten Betriebssysteme.
- Läuft der digitale Dienst in einem **Webbrowser**: die Softwarevoraussetzungen, die Mindestversionen der kompatiblen Webbrowser und deren Erscheinungsjahr. Sinnvoll ist es, auch die Ursache der Inkompatibilität der vorherigen Version anzugeben, sofern sie sich ermitteln lässt.

Erfordern bestimmte Funktionen eine neuere Version, sind die Mindestversionen mit und ohne Unterstützung dieser Funktionen anzugeben.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

**1. Die Mindestversionen zum Testdatum berechnen.** Das Kriterium zählt ab der ersten stabilen Version: zwei Jahre bei Browsern, fünf Jahre bei den Systemen einer nativen App. Die Kompatibilitätsdaten von MDN enthalten die Erscheinungsdaten der Browser, mit einigen Dutzend KB pro Browser (unter macOS `date -d '2 years ago'` durch `date -v-2y` ersetzen):

```sh
D=$(date -d '2 years ago' +%F)
for b in chrome edge firefox safari safari_ios chrome_android; do
  curl -s "https://cdn.jsdelivr.net/gh/mdn/browser-compat-data/browsers/$b.json" \
  | jq -r --arg d "$D" '.browsers[] | .name + " " + ([.releases | to_entries[]
      | select(.value.release_date <= $d)] | max_by(.value.release_date)
      | .key + " (" + .value.release_date + ")")'
done
```

Am 12. Dezember 2026 liefert der Befehl Chrome und Edge 131, Firefox 133 und Safari 18.2 (macOS und iOS), erschienen im November und Dezember 2024. Bei einer nativen App liefert die API von endoflife.date, die in [Kriterium 3.4](../../architecture/3-4_mises-a-jour-correctives/#complement-mise-en-oeuvre) verwendet wird, die vor mindestens fünf Jahren erschienenen Systeme: zum selben Datum Android 12 (Oktober 2021) und iOS 15 (September 2021).

**2. Diese Versionen in der Projektkonfiguration festhalten**, damit Build- und Prüfwerkzeuge sie anwenden (siehe [„Testwerkzeuge“](#complement-outils-de-test)):

- **Web**: eine Datei `.browserslistrc`. Die Abfrage `baseline widely available` von Browserslist wählt die Versionen aus, die alle Baseline-Funktionen mit Status „{{< lang en >}}Widely available{{< /lang >}}“ beherrschen, also seit mindestens 30 Monaten in den wichtigsten Browsern interoperabel sind. Prüfen, dass die ausgewählten Versionen mindestens bis zu denen aus Schritt 1 zurückreichen;
- **Android**: `minSdk = 31` (Android 12) in `build.gradle.kts`. Google Play schreibt jedes Jahr ein aktuelles `targetSdk` vor, doch `minSdk` bestimmt die älteste Version, auf der sich die App installieren lässt;
- **iOS**: das Deployment Target, `IPHONEOS_DEPLOYMENT_TARGET = 15.0`.

**3. Die kritischen Funktionen auf diesen Versionen testen.** Chrome for Testing veröffentlicht die alten Chrome-Versionen: `npx @puppeteer/browsers install chrome@131` installiert eine davon neben dem gewohnten Browser. Mozilla bewahrt alle Firefox-Versionen auf [ftp.mozilla.org](https://ftp.mozilla.org/pub/firefox/releases/) auf. Für Safari braucht es ein Apple-Gerät, das auf der passenden Version geblieben ist, oder einen Dienst wie BrowserStack.

**4. Neuere Funktionen nutzen, ohne alte Versionen auszuschließen**, durch progressive Verbesserung: `@supports` in CSS, in JavaScript die API vor dem Aufruf prüfen (`if ('share' in navigator)`). Die neuere Funktion bleibt eine Zugabe, keine Zugangsvoraussetzung.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung, wie es die Prüfmethode verlangt: die Mindestversionen und ihr Erscheinungsjahr sowie die Ursache der Inkompatibilität der vorherigen Version, wenn sie bekannt ist. Die Meldungen von eslint-plugin-compat und doiuse nennen die betreffende Funktion. Ein Beispiel für einen fiktiven Dienst: „Funktioniert mit Chrome und Edge 131, Firefox 133 und Safari 18.2 (Ende 2024) sowie neueren Versionen. Die animierten Übergänge zwischen den Bildschirmen nutzen die View Transitions API, die Firefox seit Version 144 (Oktober 2025) beherrscht; mit einer älteren Version wechselt der Bildschirm ohne Animation.“

{{% /tab %}}

{{% tab tabName="Testwerkzeuge" id="Outils de test" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Um einen Bereich der Softwarekompatibilität festzulegen und zu prüfen, statt ihn erst im Nachhinein zu entdecken:

- [Browserslist](https://browsersl.ist/) (Open Source) gibt in einer einzigen Datei, die Autoprefixer, Babel, ESLint und PostCSS gemeinsam nutzen, den unterstützten Browserbereich an, zum Beispiel die Abfrage `baseline widely available` aus Schritt 2 der [„Umsetzung“](#complement-mise-en-oeuvre). Die Build-Werkzeuge wenden dann die für diesen Bereich nötigen CSS-Präfixe und Polyfills an, und die Website browsersl.ist zeigt die Versionen, die eine Abfrage auswählt.
- [eslint-plugin-compat](https://github.com/amilajack/eslint-plugin-compat) und [doiuse](https://github.com/anandthakker/doiuse) (PostCSS-Plugin), beide Open Source, lesen diese Konfiguration und lassen das Linting fehlschlagen, sobald eine JavaScript-API oder eine CSS-Eigenschaft im angegebenen Bereich nicht unterstützt wird, ohne dass ein echter Browser nötig ist.
- [BrowserStack](https://www.browserstack.com/) (kostenpflichtig) bietet Zugang zu echten alten Browser- und Systemversionen, um die kritischen Funktionen auf den Grenzversionen von Hand zu prüfen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

Kriterium 2.4 entspricht der [Empfehlung Nr. 4 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Obsoleszenzeffekte verringern“, die auch [Kriterium 2.2](../2-2_anciens-terminaux/) für die Hardware zitiert: Ist der angestrebte Bereich der Abwärtskompatibilität festgelegt? Auf Softwareversionen statt auf Hardware angewendet, lautet die Frage: Bis zu welchem Alter von Browser oder OS funktioniert der Dienst garantiert, und ist diese Grenze dokumentiert?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Das Kapitel [„Testen, bewerten und pflegen“](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) im Leitfaden der Designers Éthiques erwähnt dieses Kriterium ausdrücklich, in direkter Fortsetzung des [Kriteriums 2.2](../2-2_anciens-terminaux/): „Für Kriterium 2.4 empfiehlt es sich außerdem, auf alten Versionen von Browsern und Betriebssystemen zu testen“. Der Testaufwand auf alter Hardware (2.2) ist also durch einen Test auf **alten Softwareversionen** zu ergänzen, da sich beide Dimensionen (Hardware und Software) unterscheiden können: Auf einem alten Endgerät kann ein aktueller Browser laufen und umgekehrt.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen in [**„{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), die Kompatibilität „{{< lang en >}}for as long as reasonably possible{{< /lang >}}“ aufrechtzuerhalten, solange die noch verwendeten Komponenten die Sicherheits- und Betriebsanforderungen erfüllen. Außerdem soll angegeben werden, ob ein Update umfangreich ist und die Leistung beeinträchtigen kann oder ob es nur Fehler oder Sicherheitslücken behebt („{{< lang en >}}smaller updates that fix issues or improve security{{< /lang >}}“).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) listet seine Mindestversionen und deren Erscheinungsdatum auf: „Der digitale Dienst in Form einer Webanwendung wird in folgenden Browsern korrekt dargestellt: Firefox 109.0 (Januar 2023) oder höher, Chrome/Chromium/Edge 110.0 (Januar 2023) oder höher (TODO noch zu prüfen), Safari 14.1 (April 2021) oder höher, das heißt auf Apple-Computern ab 2012.“ Der Hinweis „TODO noch zu prüfen“ war berechtigt: Laut den Daten von MDN erschienen Chrome 110 und Edge 110 am 7. und 9. Februar 2023. Da die Kriterien am 17. Januar 2025 bewertet wurden, ist nur Firefox 109, erschienen am 17. Januar 2023, genau die verlangten zwei Jahre alt; Chrome und Edge 110 sind etwas jünger. Die Angabe zu Safari verknüpft die Browserversion mit dem Alter des Endgeräts (Macs von 2012), wie [Kriterium 2.2](../2-2_anciens-terminaux/).

Die [Ökodesign-Erklärung von „Les entreprises s'engagent“](https://lesentreprises-sengagent.gouv.fr/eco-conception) (zuletzt aktualisiert am 25. November 2022, auf Französisch) geht über das von diesem Kriterium verlangte Minimum hinaus: „Der Dienst unterstützt alle Browserversionen, die weniger als **5 Jahre** alt sind und mehr als 0,2 % Marktanteil in Frankreich haben“ – also das Zweieinhalbfache der zwei Jahre Abwärtskompatibilität, die das RGESN mindestens verlangt. Diese Erklärung folgt der Version 1 des Referenzrahmens (2022).

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, zur v2 des RGESN, auf Französisch) führt dieses Kriterium als „Erfüllt“ und verweist auf eine Browserliste im Impressum: Google Chrome 63+, Internet Explorer 9+, Microsoft Edge 16+, Mozilla Firefox 52+, Firefox Quantum ESR 60+, Safari 11+. Diese Versionen stammen von 2011 bis 2018, und Microsoft pflegt den Internet Explorer seit Juni 2022 nicht mehr: Eine solche Liste muss angeben, wann und wie sie getestet wurde, denn die Prüfmethode verlangt, die kritischen Funktionen zu überprüfen.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (Website der ADEME, Audit durch Conserto, auf Französisch) formuliert seine Vorgabe als Regel statt als starre Liste – „Kompatibilität mit den Browsern der Jahre N bis N-3“ –, bestätigt mit [BrowserStack](https://www.browserstack.com/) in echten Konfigurationen, bis hin zu einem Extremfall: **Windows XP mit Chrome 49 oder Opera 36**, was als kompatibel mit PCs ab 15 Jahren gilt. Das Audit vermerkt jedoch eine Grenze: Der eingebaute Rechner für den CO2-Fußabdruck zeigt bei verringerter CPU-Leistung eine Schwäche. Eine breite Browserkompatibilität garantiert also für sich allein noch keine gute Leistung aller Komponenten der Seite.

Die [Ökobilanz des Messengers Treebal](https://gauthierroussilhe.com/book/treebal/CONCLUSION.html) (Eric Fourboul und Gauthier Roussilhe für Treebal, 2021-2022) beschreibt eine weniger sichtbare Ursache von Inkompatibilität. Ein System, das keine Updates mehr erhält, behält dieselbe Liste von Stammzertifikaten. Läuft eines davon ab, scheitern die HTTPS-Verbindungen, obwohl die App selbst noch funktionieren würde. Treebal liefert daher die benötigten Stammzertifikate in seiner mobilen App mit. Die Studie empfiehlt, solche Praktiken dauerhaft beizubehalten, ebenso wie Abwärtskompatibilität und Ausweichlösungen. [Kriterium 2.2](../2-2_anciens-terminaux/) nennt den Gewinn, den sie für die Lebensdauer von Smartphones beziffert.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

- [Kriterium 2.2](../2-2_anciens-terminaux/) (alte Endgeräte): Beide Kriterien werden zusammen getestet;
- [Kriterium 1.9](../../strategie/1-9_technologies-standard/) (Standardtechnologien): Die Standards werden von alten Versionen weiter unterstützt;
- [Kriterium 5.1](../../contenus/5-1_format-images/) (Bildformat): Ein neueres Format braucht eine Ausweichlösung;
- [Kriterium 3.4](../../architecture/3-4_mises-a-jour-correctives/) (Korrekturupdates der Geräte): die Zeit, in der ein System noch Patches erhält.

{{% /tab %}}
{{< /tabs >}}
