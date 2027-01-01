---
weight: 600
title: "6.6 - Nutzung der Sensoren auf den Bedarf des Dienstes begrenzt"
description: "Kriterium 6.6 des RGESN: Standortbestimmung, Kamera oder Mikrofon nur auf Wunsch der Nutzenden auslösen, eine Alternative ohne Sensor anbieten, den Sensor abschalten, sobald er nicht mehr gebraucht wird, und ungenutzte Sensoren mit dem Header Permissions-Policy deaktivieren."
icon: "sensors"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Beschränkt der digitale Dienst die Nutzung der Sensoren der Endgeräte auf den Bedarf des Dienstes?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Frontend |
| **Kriterium** | 6.6 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst ohne die Sensoren der Endgeräte der Nutzenden funktioniert |
| **Betroffene Rollen** | Entwicklung, UX/UI-Design |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.6/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die mit dem digitalen Dienst ausgetauschten Daten, darunter personenbezogene Daten (zum Beispiel Webcam, Mikrofon oder Standort), verringern oder begrenzen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Hinweis-, Informations- und Einwilligungsmechanismen sowie eine Bestätigung durch die Nutzenden vor jedem Auslösen eines Sensors des Endgeräts vorsehen. Es geht darum, die Aktivierung der Sensoren auf die Momente zu begrenzen, in denen sie für das ordnungsgemäße Funktionieren des Dienstes tatsächlich nötig sind, oder auf die Aktivierung einer von den Nutzenden ausdrücklich verlangten Funktion. Die Festlegung des „Moments, in dem sie tatsächlich nötig sind“, muss für jede Nutzung objektiv begründet werden: Die Nutzung der Sensoren muss standardmäßig minimal sein, den Nutzenden kann aber auch ein „reduzierter Modus“ angeboten werden, der die gewünschte wesentliche Nutzung ermöglicht und dabei die Hardwareressourcen, insbesondere den Akku, schont, ohne den nominalen oder idealen Betrieb zu erreichen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Prüfen, dass vor jedem von den Nutzenden akzeptierten Auslösen eines Sensors des Endgeräts Hinweis- und Einwilligungsmechanismen angezeigt werden. Regelmäßig untersuchen, dass die Nutzungsdauer der Sensoren der Endgeräte minimiert wird.

Das Kriterium ist erfüllt, wenn bei jedem Auslösen eines Sensors des Endgeräts ein Hinweis- und Einwilligungsmechanismus greift.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Die Sensoren erfassen** und für jeden die Funktion, die ihn rechtfertigt, die nötige Genauigkeit und die Alternative ohne Sensor: Standortbestimmung, Kamera, Mikrofon, aber auch Beschleunigungssensor, Gyroskop oder Ausrichtung.

**2. Den Sensor nur auf Wunsch auslösen, mit einer Alternative.** Die Eingabe bleibt der Hauptweg, die Standortbestimmung eine Hilfe, die vor dem Fenster des Browsers erklärt wird:

```html
<label for="gemeinde">Gemeinde oder Postleitzahl</label>
<input id="gemeinde" name="gemeinde" autocomplete="postal-code">
<button type="button" id="standort-nutzen">Meinen Standort verwenden</button>
<p>Ihr Standort dient nur dazu, die nächstgelegenen Orte zu finden. Er wird nicht gespeichert.</p>
```

```js
// zeigeUmgebung und bieteEingabeAn: Funktionen des Dienstes
document.querySelector('#standort-nutzen').addEventListener('click', () => {
  navigator.geolocation.getCurrentPosition(zeigeUmgebung, bieteEingabeAn, {
    enableHighAccuracy: false,  // ungefährer Standort
    maximumAge: 10 * 60 * 1000, // verwendet einen weniger als 10 Minuten alten Standort wieder
    timeout: 10000,
  });
});
```

Laut [MDN](https://developer.mozilla.org/de/docs/Web/API/Geolocation/getCurrentPosition) kann `enableHighAccuracy: true` zu „{{< lang en >}}increased power consumption (with a GPS chip on a mobile device for example){{< /lang >}}“ führen; mit `false`, dem Standardwert, kann das Gerät seine Ressourcen schonen. Das ist der „reduzierte Modus“ des RGESN. Bei einer fortlaufenden Verfolgung (`watchPosition`) `clearWatch()` aufrufen, sobald sie nicht mehr gebraucht wird.

**3. Den Sensor abschalten, sobald er nicht mehr gebraucht wird.** Das Video von der Seite zu entfernen, schaltet die Kamera nicht aus. Getestet in Chromium 155: Zwei Sekunden nach dem Entfernen des Elements `<video>` ist die Spur noch aktiv (`live`); erst `stop()` setzt sie auf `ended`.

```js
let stream;
async function kameraOeffnen(video) {
  // Auflösung und Bildrate auf den Bedarf begrenzt
  stream = await navigator.mediaDevices.getUserMedia({ video: { width: 640, height: 480, frameRate: 15 } });
  video.srcObject = stream;
}
function kameraSchliessen(video) {
  stream?.getTracks().forEach((spur) => spur.stop());
  video.srcObject = null;
}
```

Im Test wurde die Kamera tatsächlich mit 640 × 480 bei 15 Bildern pro Sekunde geöffnet. Die Kamera auch schließen, wenn die Seite verborgen ist (Ereignis `visibilitychange`, siehe [Kriterium 5.5](../../contenus/5-5_ecoute-seule/)).

**4. Die ungenutzten Sensoren** mit dem Header `Permissions-Policy` **deaktivieren**. Für einen Dienst ohne Sensor, mit Nginx:

```nginx
add_header Permissions-Policy "accelerometer=(), camera=(), geolocation=(), gyroscope=(), magnetometer=(), microphone=()" always;
```

Ein Dienst, der den Standort seiner Nutzenden bestimmt, ersetzt `geolocation=()` durch `geolocation=(self)`.

**5. Prüfen.** Beim Öffnen einer Seite darf keine Berechtigungsanfrage erscheinen. Das Panel **Sensoren** (Sensors) der Entwicklerwerkzeuge von Chrome simuliert einen Standort oder eine Ausrichtung. Um die Nutzungsdauer „regelmäßig zu untersuchen“, im Code die Zeit zwischen dem Öffnen und dem Abschalten des Sensors messen.

**6. In der Ökodesign-Erklärung dokumentieren.** Zum Beispiel: „Standortbestimmung als Option angeboten, per Klick, mit Standardgenauigkeit; Suche nach Gemeinde oder Postleitzahl immer verfügbar. Kamera abgeschaltet, sobald das Dokument gelesen ist. Übrige Sensoren durch den Header Permissions-Policy deaktiviert.“ Ein Dienst ohne Sensor führt das Kriterium als „Nicht anwendbar“.

{{% /tab %}}

{{% tab tabName="Berechtigungen des Browsers" id="Permissions du navigateur" %}}

Betroffene Rollen: Entwicklung

**Die Berechtigung des Browsers genügt nicht.** Standortbestimmung, Kamera und Mikrofon funktionieren erst nach der Zustimmung der Nutzenden in einem Fenster des Browsers. Dieses Fenster sagt nicht, warum der Dienst den Sensor braucht, und wird der Zugriff dauerhaft gewährt, fragt der Browser nicht erneut. Die Information und das Auslösen im richtigen Moment bleiben also Aufgabe des Dienstes.

**Der Header `Permissions-Policy` deaktiviert, was nicht gebraucht wird.** Getestet am 30. Oktober 2026 in Chromium 155, auf einer Seite, die den Standort anfragt, bei erteilter Berechtigung:

| Konfiguration | Ergebnis |
|---|---|
| Ohne Header | Standort erhalten |
| `Permissions-Policy: geolocation=()` | Sofortige Ablehnung, ohne Fenster: „{{< lang en >}}Geolocation has been disabled in this document by permissions policy{{< /lang >}}“ |
| `Permissions-Policy: geolocation=(self)` | Standort erhalten |
| iframe eines anderen Ursprungs, ohne Attribut `allow` | Sofortige Ablehnung |
| iframe eines anderen Ursprungs, mit `allow="geolocation"` | Standort erhalten |
| Derselbe iframe, Seite mit `geolocation=(self)` | Sofortige Ablehnung |

iframes anderer Ursprünge sind also standardmäßig geschützt. Der Header sperrt vor allem Skripte Dritter, die in die Seite selbst geladen werden, und dokumentiert, welche Sensoren der Dienst verwendet. Laut [MDN](https://developer.mozilla.org/de/docs/Web/HTTP/Reference/Headers/Permissions-Policy) deaktiviert eine leere Liste `()` die Funktion „{{< lang en >}}in top-level and nested browsing contexts{{< /lang >}}“.

**Der Code eines Sensors ist nicht seine Nutzung.** Im JavaScript eines Dienstes nach `geolocation` zu suchen, genügt nicht: Das von DiaLog enthält den gesamten Code zur Standortbestimmung von MapLibre, ohne ihn je aufzurufen (siehe die Praxisbeispiele). Zu kontrollieren sind die tatsächlichen Aufrufe.

{{% /tab %}}

{{% tab tabName="Native Apps" id="Applications natives" %}}

Betroffene Rollen: Entwicklung

Dieselben Regeln gelten für eine Android- oder iOS-App. Der Referenzrahmen [Best Practices Mobile](https://github.com/cnumr/best-practices-mobile) des CNUMR beschreibt sie als Codefehler: ein Sensor, der aktiv bleibt, wenn die App in den Hintergrund wechselt („{{< lang en >}}Sensor Leak{{< /lang >}}“), eine genauere oder häufigere Standortbestimmung als nötig („{{< lang en >}}Thrifty Geolocation{{< /lang >}}“), einzeln gelieferte Sensorereignisse („{{< lang en >}}Sensor Coalesce{{< /lang >}}“). Mit den aktuellen APIs:

| Regel | Android | iOS |
|---|---|---|
| Den Sensor abschalten, sobald er nicht mehr gebraucht wird | `SensorManager.unregisterListener()` in `onPause()`, `removeLocationUpdates()` | `stopUpdatingLocation()`, `stopAccelerometerUpdates()` |
| Nur die nötige Genauigkeit | `Priority.PRIORITY_BALANCED_POWER_ACCURACY` des Standortanbieters von Google Play; Berechtigung `ACCESS_COARSE_LOCATION`, wenn ein ungefährer Standort genügt | `desiredAccuracy = kCLLocationAccuracyHundredMeters` (Genauigkeit von hundert Metern) |
| Ein einmaliger Standort statt einer Verfolgung | `getCurrentLocation()` | `requestLocation()` |
| Messungen bündeln oder seltener ausführen | `registerListener(…, maxReportLatencyUs)` | `accelerometerUpdateInterval`; `pausesLocationUpdatesAutomatically` auf `true` belassen, seinem Standardwert |

**Diese Fehler lassen sich im Code erkennen.** Die SonarQube-Erweiterungen [creedengo](https://github.com/green-code-initiative/creedengo-rules-specifications/blob/main/RULES.md) melden unter Android und iOS einen nie abgeschalteten Sensor oder eine nie beendete Standortbestimmung (Regeln GCI514 und GCI513) und eine zu hohe Genauigkeit der Standortbestimmung (GCI524); nur unter Android nicht gebündelte Ereignisse (GCI500). Die Android-Beispiele des Referenzrahmens sind teilweise veraltet: Die dort genannte API `Camera` gilt seit Android 5.0 als überholt, zugunsten von `camera2` ([Dokumentation](https://developer.android.com/reference/android/hardware/Camera)).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Die [Empfehlung Nr. 7 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Die Nutzung von Hardwarekomponenten oder Sensoren auf den Endgeräten begrenzen“, ergänzt ein Argument, das das RGESN nicht nennt: Die Beanspruchung der Sensoren „kann zu vorzeitigem Verschleiß führen und bei einem Defekt zum Austausch des Geräts drängen“. Sie enthält:

- [„Werden die Sensoren nach tatsächlichem Bedarf beansprucht statt dauerhaft?“](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-technical-operations-carried-out-on-the-49de3d), mit Priorität **Medium**, bei jedem Update erneut zu prüfen;
- [„Sind Pausenfunktionen verfügbar?“](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-optimizing-the-uses-of-the-physical-components-298221);
- den Ratschlag [„Werden Vorhersagealgorithmen eingesetzt, um die Nutzung physischer Sensoren zu vermeiden?“](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-physical-sensors-provide-data-known-to-be-7a13ec), dessen Test hilft, den Bedarf objektiv zu begründen: „Welcher Genauigkeitsverlust wird von den Fachbereichen akzeptiert?“;
- den Ratschlag [„Wird die Nichtverfügbarkeit eines Sensors […] so behandelt, dass der Dienst dennoch (wenn möglich) funktioniert?“](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-inaccessibility-of-physical-components-of-the-10ccbf): Ein Dienst, der ohne Sensor funktioniert, bleibt auf einem alten Endgerät oder bei einem defekten Sensor nutzbar.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) der Designers Éthiques nennt Kriterium 6.6: „Vermeiden, auf die Sensoren der Endgeräte zurückzugreifen.“ Ihre drei Beispiele sind Alternativen, die schon beim Entwurf vorzusehen sind:

- „den Standort der Nutzenden zu bestimmen, ist nicht unbedingt nötig, wenn eine einfache Suche nach Postleitzahl verfügbar ist“;
- „vermeiden, die Webcam für die Zwei-Faktor-Authentisierung zu verwenden, wenn eine SMS genügen kann“;
- „das Schreiben der Nutzung des Mikrofons vorziehen“.

Das ist der „reduzierte Modus“ des RGESN: Die wesentliche Nutzung bleibt ohne Sensor möglich, was auch denen dient, die den Zugriff ablehnen oder den Sensor nicht haben.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) sprechen nicht von Sensoren, aber zwei Erfolgskriterien gelten auch hier:

- „{{< lang en >}}API requests{{< /lang >}}“ im Blatt [**„{{< lang en >}}Use sustainable JavaScript and APIs{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis): „{{< lang en >}}Only call client-side or server-side APIs when needed{{< /lang >}}“;
- „{{< lang en >}}Data ownership{{< /lang >}}“ im Blatt [**„{{< lang en >}}Promote responsible data practices{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices): „{{< lang en >}}Only collect and retain personal data for a defined purpose and for no longer than necessary{{< /lang >}}“.

Standort, Bild und Ton sind personenbezogene Daten: Das Ziel von 6.6 trifft sich hier mit der DSGVO und [Kriterium 1.6](../../strategie/1-6_collecte-donnees/).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Seiten wurden am 30. Oktober 2026 in Chromium 155 in der Smartphone-Emulation erfasst. Die Aufrufe der Sensor-APIs (Standort, Kamera, Mikrofon, Ausrichtung, Bewegung) wurden ab dem Laden und dann während des Scrollens überwacht.

**Weder DiaLog noch das Kunstmuseum Nantes noch SPOTE noch die Website des RGESN verwenden einen Sensor**, und keine sendet einen Header `Permissions-Policy`. Die Erklärungen geben das auf zwei Arten an:

- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) und [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führen das Kriterium als **„Nicht anwendbar“**: „Keine Nutzung von Sensoren der Endgeräte“ (DiaLog). Die Erfassung bestätigt das für DiaLog, auch auf seiner Karte der Beschränkungen. Sein JavaScript enthält jedoch `getCurrentPosition` und `watchPosition`: Das ist das Steuerelement zur Standortbestimmung von MapLibre, das mit der Bibliothek geliefert wird, auf der Karte aber fehlt;
- das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) führt es als **„Erfüllt“**: „Die Sensoren der Endgeräte werden nicht verwendet.“ Das RGESN sieht in diesem Fall „Nicht anwendbar“ vor, und ein nicht anwendbares Kriterium zählt nicht für den Fortschrittsgrad.

[{{< lang fr >}}Prix des carburants{{< /lang >}}](https://www.prix-carburants.gouv.fr/) (staatlicher Vergleich der Kraftstoffpreise, auf Französisch) zeigt eine sparsame Nutzung. Gesucht wird „nach Gemeinde oder Postleitzahl“; die Standortbestimmung ist eine Option, die die Seite beim Öffnen nicht auslöst. Ihr Header `Permissions-Policy` erlaubt die Standortbestimmung nur für die Website selbst (`geolocation=(self)`) und deaktiviert die übrigen Sensoren: `accelerometer=()`, `camera=()`, `gyroscope=()`, `magnetometer=()`, `microphone=()` …

Auch [cartes.gouv.fr](https://cartes.gouv.fr/explorer-les-cartes/) und [France services](https://www.france-services.gouv.fr/) (beide auf Französisch) bieten die Standortbestimmung an, ohne sie beim Öffnen auszulösen, aber ohne Header `Permissions-Policy`.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

- [Kriterium 1.6](../../strategie/1-6_collecte-donnees/) (Datenerhebung): Standort, Bild und Ton sind personenbezogene Daten;
- [Kriterium 2.2](../../specifications/2-2_anciens-terminaux/) (alte Endgeräte): Ein Dienst, der ohne Sensor funktioniert, bleibt nutzbar, wenn der Sensor fehlt oder nicht mehr funktioniert;
- die Kriterien [2.10](../../specifications/2-10_services-tiers/) und [4.4](../../ux-ui/4-4_activation-service-tiers/) (Drittanbieterdienste): Ein Skript eines Dritten darf keinen Sensor auslösen, was der Header `Permissions-Policy` verhindert;
- [Kriterium 4.1](../../ux-ui/4-1_lecture-automatique/) (Autoplay): Wie ein Video startet auch ein Sensor nicht ohne Aktion der Nutzenden;
- [Kriterium 6.5](../6-5_chargement-ressources/) (nützliche Ressourcen): Der Code eines nie verwendeten Sensors ist ebenfalls eine umsonst geladene Ressource.

{{% /tab %}}
{{< /tabs >}}
