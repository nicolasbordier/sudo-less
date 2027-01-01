---
weight: 200
title: "2.2 - Alte Endgeräte"
description: "Kriterium 2.2 des RGESN: warum und wie die Nutzbarkeit eines digitalen Dienstes auf alten Geräten (7 bis 10 Jahre) sichergestellt wird, um ihre vorzeitige Erneuerung zu begrenzen."
icon: "history"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Ist der digitale Dienst auf alten Endgerätemodellen nutzbar?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.2 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.2/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Laut der [ADEME-Arcep-Studie](https://www.arcep.fr/la-regulation/grands-dossiers-thematiques-transverses/lempreinte-environnementale-du-numerique/etude-ademe-arcep-empreinte-environnemental-numerique-2020-2030-2050.html) verursachen Endgeräte je nach betrachtetem Indikator **65 bis 92 % des ökologischen Fußabdrucks der Digitalisierung**, vor allem durch ihre Herstellung. Eine **längere Lebensdauer** der Endgeräte ist daher ein wesentlicher Hebel, um die Umweltauswirkungen der Digitalisierung zu verringern.

Der digitale Dienst muss **seinen Beitrag zu ihrer Obsoleszenz begrenzen**, indem er auf **möglichst alten** Geräten funktioniert.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Für jede Funktion sicherstellen, dass der digitale Dienst **mit alten Geräten kompatibel** ist. Dieses Kriterium kann zum Beispiel in die Tests oder die QA (Quality Assurance) aufgenommen werden.

Einige Erläuterungen zum Kriterium:

- Es geht um die Kompatibilität mit **Hardware**, nicht mit einem Betriebssystem oder anderer Software, auf der der digitale Dienst läuft (zum Beispiel einem Browser). Es geht hier also nicht darum, den digitalen Dienst mit Software oder Betriebssystemen kompatibel zu machen, deren **Sicherheitsupdates** nicht eingespielt wurden.
- Definition von „**nutzbar**“ hier: Ein eingeschränkter Modus ist zulässig, aber **ohne Verlust unverzichtbarer oder kritischer Funktionen** oder Inhalte des Dienstes.
- Ist der digitale Dienst eine **native App**: Der digitale Dienst muss auf Geräten nutzbar sein, die vor **sieben Jahren oder mehr** auf den Markt kamen, mit der neuesten Betriebssystemversion, die dieses Gerät anbietet.
- Läuft der digitale Dienst in einem **Webbrowser**: Der digitale Dienst muss auf Geräten nutzbar sein, deren Prozessor vor **zehn Jahren oder mehr** auf den Markt kam.
- Bei den **übrigen digitalen Diensten** muss die Nutzung auf Geräten oder Peripheriegeräten gewährleistet sein, die vor **sieben Jahren oder mehr** auf den Markt kamen.
- Eine **längere** Kompatibilitätsdauer wird **empfohlen**. In diesem Fall ist das Ziel anzugeben, zum Beispiel in der Ökodesign-Erklärung.
- Dieses Kriterium schließt neuere Funktionen nicht aus, mit denen sich die Umweltauswirkungen der Nutzung verringern lassen, solange der Dienst auf den alten Versionen verfügbar bleibt (Prinzip der **progressiven Verbesserung**).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Umsetzung je nach Art des Dienstes kontrollieren und dabei folgende Punkte prüfen:

- Ist der digitale Dienst eine **native App**: Die kritischen Funktionen des digitalen Dienstes sind auf einem alten Gerät zu testen (zum Beispiel Smartphone, Tablet oder Smart-TV), das heißt einem, das vor **sieben Jahren oder mehr** auf den Markt kam, mit der neuesten Betriebssystemversion, die dieses Gerät anbietet.
- Läuft der digitale Dienst in einem **Webbrowser**: Die kritischen Funktionen müssen auf einem Laptop – oder einem anderen Endgerät, sofern dies zu den Endgeräten passt, die die nach Kriterium 1.2 festgelegten Zielgruppen des Dienstes überwiegend nutzen – funktionieren, dessen Prozessor vor **zehn Jahren oder mehr** auf den Markt kam.
- Bei den **übrigen digitalen Diensten**: die kritischen Funktionen des Dienstes auf einem Endgerät testen (zum Beispiel vernetzte Geräte), das vor **sieben Jahren oder mehr** auf den Markt kam.

In der **Ökodesign-Erklärung** des Dienstes sind die **Hardware- und Softwaremerkmale** des alten Geräts anzugeben, auf dem der Dienst läuft.

Maßgeblich ist der Zeitpunkt der Bewertung, nicht das Datum der Onlinestellung des Dienstes.

Das Kriterium ist **erfüllt**, wenn der Dienst unter den genannten Bedingungen nutzbar ist.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

**1. Den Schwellenwert zum Testdatum berechnen**, nicht zum Datum der Onlinestellung. Die Prüfmethode verlangt ein Gerät, das bei einem Webdienst vor mindestens 10 Jahren und bei einer nativen App oder einem anderen Dienst vor 7 Jahren auf den Markt kam. Für einen Test im Dezember 2026 braucht es also einen Prozessor, der im Dezember 2016 oder früher erschienen ist, oder ein Smartphone von Dezember 2019 oder früher, mit der letzten OS-Version, die es erhält. Ein Gerät, das den Schwellenwert in einem Jahr erreicht, erreicht ihn auch in den folgenden: Man muss es sich nur einmal beschaffen (siehe [„Testwerkzeuge“](#complement-outils-de-test)).

**2. Den Prozessor ermitteln**, der in einem infrage kommenden Gerät steckt:

```sh
# Linux
grep -m1 'model name' /proc/cpuinfo
# Windows (PowerShell)
Get-CimInstance Win32_Processor | Select-Object Name
```

Das Erscheinungsdatum steht im Datenblatt des Herstellers. Die Intel-Core-Prozessoren der 6. Generation („Skylake“) erschienen zum Beispiel 2015: Ein Laptop damit eignet sich für jeden Test ab 2026.

**3. Das Szenario der kritischen Funktionen aufschreiben**, mit dem erwarteten Ergebnis für jede. „Nutzbar“ lässt einen eingeschränkten Modus zu, aber ohne Verlust kritischer Funktionen oder Inhalte: für jeden Schritt notieren, ob er gelingt und in welcher Zeit. Bei einem Webdienst geben diese zwei Zeilen, nach dem Laden einer Seite in die Konsole eingefügt, deren Dauer aus:

```js
const n = performance.getEntriesByType('navigation')[0];
console.log(`page interactive : ${Math.round(n.domInteractive)} ms, chargement complet : ${Math.round(n.loadEventEnd)} ms`);
```

Dasselbe Szenario auf einem neueren Gerät zeigt den Unterschied, der in der Erklärung zu kommentieren ist. Scheitert ein Schritt, zeigt der Tab **Leistung** der Entwicklerwerkzeuge die Skripte, die den Prozessor beanspruchen: Sie zu verschlanken, kommt allen Endgeräten zugute.

**4. Zwischen zwei Tests eine Leitplanke behalten.** Die von den Entwicklerwerkzeugen simulierte Verlangsamung des Prozessors ersetzt keine echte Hardware, zeigt aber eine Verschlechterung an: Lighthouse simuliert bei seinen mobilen Messungen standardmäßig einen 4-mal langsameren Prozessor, und seine Continuous Integration lässt eine Version scheitern, die das Budget des [Kriteriums 6.1](../../frontend/6-1_poids-requetes-ecran/) überschreitet.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung, wie es die Prüfmethode verlangt: das Gerätemodell, den Prozessor und sein Erscheinungsjahr, den Arbeitsspeicher, System und Browser mit Versionen, das Testdatum und das Ergebnis jeder kritischen Funktion. Ein Beispiel für einen fiktiven Dienst: „Getestet am 12. Dezember 2026 auf einem Laptop von 2016: Intel Core i5-6200U (2015), 8 GB RAM, Ubuntu 24.04 und Firefox 158. Die fünf kritischen Nutzungswege gelingen; die Karte erscheint nach 6 s, gegenüber 2 s auf einem neueren Gerät.“

{{% /tab %}}

{{% tab tabName="Testwerkzeuge" id="Outils de test" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Um wirklich auf einem alten Gerät zu testen, statt sich auf eine Emulation zu verlassen:

- Das Netzwerk [Ordi3.0](https://www.ordi3-0.fr/) (302 zertifizierte Einrichtungen für die Wiederverwendung von IT im Jahr 2025, auf Französisch) ist in Frankreich eine konkrete Quelle für günstige alte Geräte, im Sinne der Seite [Lebensende](../../../outils/par-phase-projet/fin-de-vie/).
- [BrowserStack](https://www.browserstack.com/) (kostenpflichtig) bietet Fernzugriff auf einen Katalog echter Endgeräte und OS-Versionen, nützlich, wenn intern kein altes Gerät verfügbar ist, und besser als ein Emulator, der die tatsächlichen Grenzen eines alten Prozessors nicht getreu nachbildet.

**Zur Methode**, nach dem Blatt [RWEB 0058](https://rweb.greenit.fr/en/fiches/RWEB_0058-ensure-compatibility-with-older-devices-and-software-configurations): Zugriffsstatistiken reichen nicht aus, um die Aufgabe eines alten Geräts oder Browsers zu rechtfertigen, und zwar wegen des **Survivorship Bias** – Nutzende, die wegen ihrer Konfiguration schon nicht mehr auf den Dienst zugreifen können, tauchen in diesen Statistiken naturgemäß nicht auf. Eine Untersuchung vor Ort bleibt nötig, um die Geräte zu kennen, die die Zielgruppen des Dienstes tatsächlich nutzen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

Kriterium 2.2 entspricht direkt der [Empfehlung Nr. 4 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=4) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Obsoleszenzeffekte verringern“, die auch [Kriterium 1.9](../../strategie/1-9_technologies-standard/) zitiert: Ist der angestrebte Bereich der Abwärtskompatibilität festgelegt? Gibt es eine leichtere Version des Dienstes für alte Geräte oder eingeschränkte Verbindungen? Bleiben ältere Geräte kompatibel, und in welchen Grenzen?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Das Kapitel [„Testen, bewerten und pflegen“](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/8-testing-assessing-and-maintaining) im Leitfaden der Designers Éthiques nennt dieses Kriterium ausdrücklich: Den Dienst auf alten Endgeräten zu testen, erfüllt Kriterium 2.2, auf alten Browser- und OS-Versionen zu testen, erfüllt [Kriterium 2.4](../2-4_anciennes-versions-os/).

Der Leitfaden nennt eine Zahl von 2021: **37 % der Menschen in Frankreich** haben ihr Smartphone gewechselt, weil das alte nicht mehr richtig funktionierte oder sein Betriebssystem nicht mehr aktuell war.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, IT-Leitung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) behandeln dieses Kriterium in [**„{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support). Sie verlangen, geplante Obsoleszenz zu vermeiden („{{< lang en >}}Avoid planned obsolescence{{< /lang >}}“) und unter verschiedenen Bedingungen zu testen, darunter auf alten oder leistungsschwachen Endgeräten („{{< lang en >}}older or low-performance devices{{< /lang >}}“).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) schreibt: „Der digitale Dienst ist ein Webprodukt. Er wurde erfolgreich auf einem **10 Jahre alten Laptop** mit einem **Debian-Linux**-System getestet.“ Der Test erreicht den Schwellenwert von 10 Jahren, doch die Erklärung nennt weder Prozessor noch Arbeitsspeicher noch Browserversion, die die Prüfmethode verlangt. Diese Merkmale stehen nur in ihrer Zeile 2.1 als Mindestprofil (siehe die [„Praxisbeispiele“](../2-1_profils-materiels/#plus-loin-retours-dexperience) des Kriteriums 2.1).

Die [Ökodesign-Erklärung von Alt Impact](https://altimpact.fr/ecoconception-du-site/) (Website der ADEME, Audit durch Conserto, RGESN v1, auf Französisch) strebt „jedes Mobilgerät aus dem Jahr 2014 (Jahr N-10) oder neuer“ an. Das Audit prüft diese Kompatibilität in echten Konfigurationen über BrowserStack, darunter ein Galaxy Tab S7 und ein Galaxy A11 von 2020, dann auf einem leistungsschwachen Gerät: einem **Raspberry Pi 3 (2016) mit RPiOS und Chromium 90** (Bildschirm 1024×768). Die Website bleibt nutzbar, auch ihr Rechner für den CO2-Fußabdruck, nur das Laden dauert länger. Keines der getesteten Endgeräte stammt jedoch von 2014: Das genannte Ziel ist nicht überprüft. Die Tests mit alten Browsern stehen bei [Kriterium 2.4](../2-4_anciennes-versions-os/#plus-loin-retours-dexperience).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) veröffentlichen Videos ihrer Tests: ein **Samsung J3 von 2017 mit Android 7**, ein **Samsung Galaxy S5 mit Android 6.0.1** sowie Windows XP, 7 und 10. Der Test unter Windows XP läuft in einem UTM-Emulator auf einem Mac M1, begrenzt auf **512 MB RAM und eine CPU mit 1 GHz**: Wie der Tab [„Testwerkzeuge“](#complement-outils-de-test) in Erinnerung ruft, bildet ein Emulator die tatsächlichen Grenzen eines alten Prozessors nicht nach. Die Erklärung behauptet keinen vollen Erfolg und beschreibt die festgestellten Einschränkungen: „Der Dienst funktioniert auf alten Endgeräten, aber der Nutzungskomfort ist eingeschränkt: Emojis werden nicht dargestellt, und die Barrierefreiheit leidet, weil sich der Text in alten Browsern nicht perfekt anpasst.“

Die [Ökobilanz des Messengers Treebal](https://gauthierroussilhe.com/book/treebal/) (Eric Fourboul und Gauthier Roussilhe für Treebal, Studie von November 2021 bis März 2022) beziffert diesen Hebel an einem realen Dienst. Smartphones machen 83 % des CO2-Fußabdrucks einer gesendeten Nachricht aus, vor allem wegen ihrer Herstellung. Wer sein Telefon 4 statt 3 Jahre behält, verringert diesen Fußabdruck um etwa 20 %, mit 6 statt 3 Jahren um etwa 40 %. Bei mineralischen und metallischen Ressourcen beträgt der Gewinn nach 6 Jahren 31 %. Diese Ergebnisse beruhen auf einer Annahme: Die Studie ordnet dem Dienst einen Anteil der Telefonherstellung zu, der der darauf verbrachten Zeit entspricht (3 Stunden pro Tag). Damit der Dienst auf alten Geräten nutzbar bleibt, bringt Treebal unter anderem eigene Stammzertifikate mit (siehe [Kriterium 2.4](../2-4_anciennes-versions-os/)).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

- [Kriterium 2.1](../2-1_profils-materiels/) (Hardwareprofile): die zu berücksichtigenden alten Endgeräte;
- [Kriterium 2.4](../2-4_anciennes-versions-os/) (alte OS- und Browserversionen): Ein altes Endgerät hat oft ein altes System;
- [Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/) (Gewicht und Anfragen pro Bildschirm): Ein leichter Bildschirm bleibt auf einem einfachen Endgerät nutzbar;
- [Kriterium 6.5](../../frontend/6-5_chargement-ressources/) (nur nützliche Ressourcen laden): weniger Code, den ein langsamer Prozessor ausführen muss;
- [Kriterium 3.4](../../architecture/3-4_mises-a-jour-correctives/) (Korrekturupdates der Geräte): die Updates, die das Leben des Endgeräts verlängern.

{{% /tab %}}
{{< /tabs >}}
