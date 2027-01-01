---
weight: 300
title: "2.3 - Langsame Verbindung oder offline"
description: "Kriterium 2.3 des RGESN: warum und wie die Nutzbarkeit eines digitalen Dienstes bei langsamer Verbindung (3G, 512 kbit/s) oder offline sichergestellt wird."
icon: "wifi_off"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Ist der digitale Dienst bei langsamer Verbindung oder offline nutzbar?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.3 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.3/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Richtet sich der digitale Dienst an ein breites Publikum, lässt sich **die Qualität der Verbindung nicht steuern**. Es ist darauf zu achten, **bestimmte Personengruppen nicht auszuschließen**, die keinen Zugang zu hohen Bandbreiten haben: Das verringert nicht nur die digitale Kluft, sondern ist auch eine gute Praxis für die Umwelt.

Denn Nutzende wissen nicht immer, was einen digitalen Dienst verlangsamt: die Netzverbindung, der Dienst selbst oder das verwendete Endgerät? Ein **leichterer** digitaler Dienst braucht viel weniger Netzressourcen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

**Die Nutzbarkeit des Dienstes bei langsamen Verbindungen testen**, die Antwortzeit messen und verbessern. Inhalte können bei Bedarf in **verringerter Qualität** ausgeliefert werden.

**Nativen Apps** wird empfohlen, einen **Offline-Modus** für die Funktionen vorzusehen, die sich technisch offline anbieten lassen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Nutzbarkeit des Dienstes ist bei langsamen Verbindungen (**3G mobil** und **512 kbit/s im Festnetz**) oder offline zu testen.

Das Kriterium ist **erfüllt**, wenn der digitale Dienst **ohne Netzverbindung** oder mit einer **langsamen Verbindung** nutzbar ist. Die Mindestbandbreite ist in der **Ökodesign-Erklärung** anzugeben.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

**1. Die beiden Testprofile festlegen**, die die Prüfmethode nennt, 3G mobil und 512 kbit/s im Festnetz, und dabei Upload-Rate und Latenz ergänzen, die das Kriterium nicht angibt. Zum Beispiel:

| Profil | Download | Upload | Latenz |
|---|---|---|---|
| 3G, Profil „Regular 3G“ der Entwicklerwerkzeuge von Firefox | 750 kbit/s | 250 kbit/s | 100 ms |
| Langsames Festnetz | 512 kbit/s | 256 kbit/s | 100 ms |

**2. Die Mindestzeit berechnen**, bevor getestet wird: Die übertragene Datenmenge setzt eine Untergrenze. Bei 512 kbit/s braucht jedes übertragene MB fast 16 Sekunden (8000 kbit ÷ 512), ohne Latenz: Ein Nutzungsweg, der 3 MB überträgt, dauert nie weniger als 47 Sekunden. Erst das Budget des [Kriteriums 6.1](../../frontend/6-1_poids-requetes-ecran/) macht einen Dienst bei langsamer Verbindung nutzbar.

**3. Die kritischen Nutzungswege mit jedem Profil testen**, im Browser mit einem eigenen Profil der Entwicklerwerkzeuge (siehe [„Testwerkzeuge“](#complement-outils-de-test)) oder automatisch. Mit sitespeed.io lautet das Festnetzprofil laut Dokumentation so (unter Linux verlangt die Drosselung vorher `sudo modprobe ifb numifbs=1` auf dem Hostsystem):

```sh
docker run --cap-add=NET_ADMIN --rm sitespeedio/sitespeed.io \
  -c custom --downstreamKbps 512 --upstreamKbps 256 --latency 100 \
  --connectivity.engine throttle https://beispiel.de/
```

**4. Prüfen, dass nichts vor dem Ende abläuft.** Bei langsamer Verbindung sind es oft die Timeouts, die den Dienst unbrauchbar machen, mehr als die Langsamkeit: eine Anfrage, die der Client nach 10 Sekunden abbricht, ein Datei-Upload, den der Server kappt. Die Dauer jedes Uploads mit der Upload-Rate berechnen: 5 MB bei 256 kbit/s brauchen mehr als 2 min 30 (40 000 kbit ÷ 256 = 156 s).

**5. Eine reduzierte Version** schwerer Inhalte vorsehen, wie es die Umsetzung erlaubt: kleinere Bilder, Video in geringerer Auflösung ([Kriterium 5.3](../../contenus/5-3_definition-videos/)), Laden auf Abruf. Am sichersten ist es, den Nutzenden die Wahl zu lassen, zum Beispiel mit einem Link zu einer leichteren Version. Die Network Information API (`navigator.connection`), die die Bandbreite schätzt, gibt es nur in Chromium-basierten Browsern: Sie kann diese Wahl vorschlagen, aber nicht ersetzen.

**6. Bei einer nativen App den Offline-Modus testen** (Tab [„Offline-Modus“](#complement-mode-hors-ligne)), im Flugmodus und für jede Funktion, die ohne Netz auskommt.

**7. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die getesteten Profile (Bandbreiten und Latenz), das Datum, Ergebnis und Dauer jedes kritischen Nutzungswegs und was ohne Verbindung funktioniert.

{{% /tab %}}

{{% tab tabName="Offline-Modus" id="Mode hors ligne" %}}

Betroffene Rollen: Entwicklung

Bei **nativen Apps** beruht der vom Kriterium empfohlene Offline-Modus konkret auf einer sogenannten **Offline-first-Architektur** mit drei Bausteinen:

- **Dauerhafter lokaler Speicher**: bereits abgerufene Daten lokal vorhalten (Datenbank [Room](https://developer.android.com/training/data-storage/room) unter Android, [Core Data](https://developer.apple.com/documentation/coredata) unter iOS oder eine plattformübergreifende Lösung auf Basis von SQLite wie [SQLDelight](https://sqldelight.github.io/sqldelight/) oder [WatermelonDB](https://watermelondb.dev/)), damit die App sie auch ohne Netz anzeigt, statt mit einem leeren Bildschirm zu scheitern.
- **Warteschlange der offline ausgeführten Aktionen** („Outbox“): Jede Aktion, die das Netz braucht (Absenden eines Formulars, Like, Änderung), wird lokal gespeichert und nach der Wiederverbindung automatisch nachgeholt, über eine verzögerte Aufgabe – [WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager) unter Android, [Background Tasks](https://developer.apple.com/documentation/backgroundtasks) unter iOS –, statt stillschweigend fehlzuschlagen oder die Nutzenden zu blockieren.
- **Klare Anzeige des Synchronisationsstands**: den Nutzenden mitteilen, dass sie Daten aus dem Cache sehen oder dass Aktionen auf den Versand warten, damit klar ist, was auf dem Server tatsächlich angekommen ist.

Die **Behandlung von Konflikten** (dieselben Daten werden offline und inzwischen auch auf dem Server geändert) muss von Anfang an eingeplant werden: Strategie „Der letzte Schreibvorgang gewinnt“, Zusammenführung oder manuelle Auflösung durch die Nutzenden, je nachdem, wie kritisch die Daten sind.

{{% /tab %}}

{{% tab tabName="Testwerkzeuge" id="Outils de test" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Um dieses Kriterium zu testen, gibt es drei sich ergänzende Ansätze:

- Die **Entwicklerwerkzeuge der Browser** (kostenlos) simulieren lokal eine geringere Bandbreite. In Firefox die Werkzeuge öffnen (`F12`), zum Tab **Netzwerkanalyse** wechseln und im Drosselungsmenü ein Profil wählen, zum Beispiel **Regular 3G** (750 kbit/s), das 3G-Profil aus Schritt 1 der [„Umsetzung“](#complement-mise-en-oeuvre). Chrome und Edge erlauben zusätzlich ein eigenes Profil, zum Beispiel das Festnetzprofil mit 512 kbit/s.
- [WebPageTest](https://www.webpagetest.org/) (kostenloses Angebot) führt den Test auf weltweit verteilten Maschinen aus und drosselt deren Verbindung nach vorgegebenen Profilen (darunter 3G): Die Messung hängt weder vom Rechner noch vom Netz der testenden Person ab.
- Um **diesen Test in CI/CD zu automatisieren**: [sitespeed.io](https://www.sitespeed.io/documentation/sitespeed.io/connectivity/) mit dem Befehl aus Schritt 3 der [„Umsetzung“](#complement-mise-en-oeuvre) oder [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci), das über `settings.throttling` eine eigene Bandbreite annimmt (siehe die Seite [Implementierung](../../../outils/par-phase-projet/implementation/)). Standardmäßig lädt Lighthouse die Seite ungedrosselt und berechnet dann, wie lange sie bei dieser Bandbreite gebraucht hätte; `throttlingMethod: 'devtools'` drosselt die Verbindung tatsächlich.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Leitung CSR/digitale Nachhaltigkeit

Kriterium 2.3 entspricht der [Empfehlung Nr. 6 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Sicherstellen, dass die Nutzung des Dienstes die Kontrolle der Auswirkungen erlaubt“, die direkt die ausgetauschten Datenströme betrifft – den konkreten Hebel, um einen Dienst bei langsamer Verbindung nutzbar zu machen: Sind die ausgetauschten Datenströme begrenzt? Wird die Zahl der Anfragen verfolgt? Werden die ausgetauschten Datenmengen bewertet und verringert (Komprimierung, Minifizierung)? Gibt es doppelte Dateien? Wie viele verschiedene Domains werden angesprochen?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Das Kapitel [„Testen, bewerten und pflegen“](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) im Leitfaden der Designers Éthiques nennt dieses Kriterium 2.3 ausdrücklich, mit einer direkt umsetzbaren Empfehlung: „prüfen, ob der Dienst bei eingeschränkten Verbindungen gut funktioniert, zum Beispiel 3G“. Das genannte Ziel ist dasselbe wie im RGESN: vermeiden, dass sich Nutzende gezwungen sehen, ihr Gerät oder ihren Tarif zu wechseln, um auf den Dienst zuzugreifen.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken beide Teile des Kriteriums ab:

- [**„{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support) verlangt, mit langsamen, eingeschränkten oder instabilen Verbindungen zu testen („{{< lang en >}}slow, restricted or unstable connections{{< /lang >}}“);
- [**„{{< lang en >}}Optimize caching and support offline access{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access) verlangt, wesentliche Inhalte und Funktionen bei einem Netzausfall verfügbar zu halten („{{< lang en >}}Keep essential content and functionality available during network interruptions{{< /lang >}}“), zum Beispiel mit einer Progressive Web App und einem Service Worker. Sie überträgt damit den Offline-Modus, den das RGESN nativen Apps empfiehlt, auf das Web.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) beziffert seinen Test: „Die Startseite ohne Anmeldung mit insgesamt etwa 1,35 MB übertragenen (komprimierten) Daten braucht etwa 15 Sekunden, bis sie vollständig geladen und nutzbar ist, mit dem Verbindungsprofil **Regular 3G** (750 kbps).“ Diese Zeit entspricht der Untergrenze aus Schritt 2 der [„Umsetzung“](#complement-mise-en-oeuvre): 1,35 MB bei 750 kbit/s brauchen mindestens 14,4 Sekunden. Die Seite mit Anmeldung liefert dasselbe Ergebnis, und die folgenden Seiten sind schneller, da der Dienst eine Single-Page-Anwendung (SPA) ist. Die Erklärung testet dagegen nicht das Festnetzprofil mit 512 kbit/s, das die Prüfmethode ebenfalls verlangt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) dokumentieren einen Test, der über die Simulation in den Entwicklerwerkzeugen hinausgeht: in Firefox mit dem Profil „Regular 2G“ (250 kbit/s) nach Leeren des Caches getestet, also unterhalb der beiden Schwellenwerte der Prüfmethode, dann unter realen Bedingungen bestätigt, **im Zug, auch in Tunneln und bei Netzausfällen** (mit Video). Dank Next.js und einer PWA-Architektur lädt der Text zuerst, die Bilder folgen per Lazy Loading, und ein Cache ermöglicht es, bereits geladene Inhalte offline zu lesen – „was zum Beispiel im Zug praktisch ist“.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

- [Kriterium 2.1](../2-1_profils-materiels/) (Hardwareprofile): das zu berücksichtigende Verbindungsprofil;
- [Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/) (Gewicht und Anfragen pro Bildschirm): Die Datenmenge bestimmt die Ladezeit bei langsamer Verbindung;
- [Kriterium 6.2](../../frontend/6-2_cache-navigateur/) (Browser-Cache): Eine Ressource im Cache geht nicht noch einmal durchs Netz;
- [Kriterium 6.3](../../frontend/6-3_compression-ressources/) (Komprimierung der Ressourcen): weniger zu übertragende Daten;
- [Kriterium 6.5](../../frontend/6-5_chargement-ressources/) (nur nützliche Ressourcen laden): nur übertragen, was gebraucht wird.

{{% /tab %}}
{{< /tabs >}}
