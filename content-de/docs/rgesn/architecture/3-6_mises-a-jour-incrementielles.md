---
weight: 600
title: "3.6 - Inkrementelle Updates"
description: "Kriterium 3.6 des RGESN: warum und wie inkrementelle Updates angeboten werden, statt bei jedem Update den gesamten Code des Dienstes zu ersetzen."
icon: "difference"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Bietet der digitale Dienst inkrementelle Updates an, damit nicht bei jedem Update der gesamte Code ersetzt wird?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Architektur |
| **Kriterium** | 3.6 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Updates anbietet |
| **Betroffene Rollen** | Softwarearchitektur, Projektleitung, Qualitätsmanagement, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.6/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Das Update von Anwendungen kann viele Daten verbrauchen, wenn der gesamte Code des digitalen Dienstes aktualisiert wird. Dieses Kriterium soll die für ein Update nötige Datenmenge drastisch verringern. Dazu sind die Updates auf inkrementelle Ergänzungen zu begrenzen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Inkrementelle Updates bevorzugen (nur die geänderten Daten werden übertragen) oder den Binärcode in kleine Einheiten aufteilen, die nur heruntergeladen werden, wenn sich ihr Code geändert hat. Ziel ist es, nicht bei jedem ausgelieferten Update den gesamten Programmcode zu ersetzen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Wo es möglich ist, muss ein Updatemechanismus verwendet werden, der nicht bei jedem Update den gesamten Programmcode ersetzt. Gegebenenfalls kann für die Funktionen „Zurücksetzen“ oder „Selbstreparatur“ ein vollständiges Update des Programmcodes angeboten werden. Das Kriterium ist erfüllt, wenn der digitale Dienst inkrementelle Updates bevorzugt, abgesehen von den Funktionen „Zurücksetzen“ und „Selbstreparatur“.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Softwarearchitektur, Qualitätsmanagement

**1. Messen, was ein Update erneut herunterladen lässt.** Bei einem Webdienst laden wiederkehrende Besuchende nur die Dateien neu, deren Adresse sich geändert hat, sofern ihr Name einen Hash ihres Inhalts enthält (`app.33cc.js`) und sie lange im Cache bleiben ([Kriterium 6.2](../../frontend/6-2_cache-navigateur/)). Der Vergleich der Dateien zweier aufeinanderfolgender Versionen ergibt die Größe der Differenz:

```sh
(cd v1/dist && find . -type f -exec sha256sum {} + | sort) > v1.txt
(cd v2/dist && find . -type f -exec sha256sum {} + | sort) > v2.txt
comm -13 v1.txt v2.txt | awk '{ print $2 }' | (cd v2/dist && xargs du -cb) | tail -1
```

Die letzte Zeile zeigt die Gesamtgröße der neuen oder geänderten Dateien in Byte vor der Komprimierung, die ins Verhältnis zur Größe von `v2/dist` zu setzen ist. Ändert eine kleine Korrektur fast alle Dateien, liegt das oft an einer einzigen Datei, die den gesamten Code enthält: die Abhängigkeiten, die sich selten ändern, mit der Aufteilungsoption (*Chunks*) des Bundlers vom Anwendungscode trennen.

**2. Die Schichten der Container-Images ordnen.** Ein Image ([Docker](https://docs.docker.com/build/cache/), OCI) ist ein Stapel unveränderlicher Schichten, jede durch eine Prüfsumme identifiziert: Nur geänderte Schichten werden neu gebaut, an die Registry gesendet und von den Servern neu heruntergeladen. Sie sind von der am seltensten bis zur am häufigsten geänderten anzuordnen:

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
```

Eine Änderung am Code baut und überträgt nur die letzte Schicht neu; die Abhängigkeiten werden nur neu installiert, wenn sich `requirements.txt` ändert. Auf einem Server, auf dem bereits die vorherige Version läuft, lädt `docker pull` nur die fehlenden Schichten herunter („Pull complete“): Fehlen bei jeder Version alle, ist die Reihenfolge zu überarbeiten.

**3. Installierte Anwendungen aufteilen**, auf Mobilgeräten mit den Mechanismen der App-Stores ([„App-Updates (mobil)“](#complement-mises-a-jour-applicatives-mobile)), auf dem Desktop mit einer binären Differenz ([„Softwareupdates“](#complement-mises-a-jour-logicielles-navigateurs-desktop)).

**4. Den vollständigen Download dem Zurücksetzen vorbehalten**, der einzigen Ausnahme, die die Prüfmethode zulässt: eine ausdrückliche Funktion „Zurücksetzen“ oder „Reparieren“, die den Cache leert oder alles neu installiert, und niemals das Standardverhalten eines Updates.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: den gewählten Mechanismus für jeden Kanal (Web, Container, mobil, Desktop) und den bei der letzten Version erneut heruntergeladenen Anteil. Ein Beispiel für einen fiktiven Dienst: „Mit Version 2.5 wurden 180 KB von 1,2 MB erneut heruntergeladen, also 15 %“.

{{% /tab %}}

{{% tab tabName="App-Updates (mobil)" id="Mises à jour applicatives (mobile)" %}}

Betroffene Rollen: Softwarearchitektur, Projektleitung

Die beiden wichtigsten Stores für mobile Apps haben jeweils einen Mechanismus zur Aufteilung des Binärcodes entwickelt, der die vom Kriterium verlangte „Aufteilung des Binärcodes in kleine Einheiten“ konkret veranschaulicht:

- **Android**: Mit dem Format [Android App Bundle](https://developer.android.com/guide/app-bundle), seit August 2021 für neue Apps bei Google Play vorgeschrieben, kann Google Play jedem Gerät ein APK ausliefern, das auf dessen Prozessor, Pixeldichte und Sprache beschränkt ist; [Play Feature Delivery](https://developer.android.com/guide/playcore/feature-delivery) lädt bestimmte Module erst auf Abruf herunter. Bei einem Update sendet Google Play nur einen Patch zwischen der installierten und der neuen Version. Seit dem 2016 eingeführten dateiweisen Patch ist ein Update im Durchschnitt **65 % kleiner** als die vollständige App, gegenüber 47 % mit bsdiff ([Google](https://android-developers.googleblog.com/2016/12/saving-data-reducing-the-size-of-app-updates-by-65-percent.html)).
- **iOS**: Apples [„{{< lang en >}}App Thinning{{< /lang >}}“](https://help.apple.com/xcode/mac/current/en.lproj/devbbdc5ce4f.html) liefert jedem Gerät nur die Ressourcen für seine Konfiguration (Bildschirmauflösung, Architektur) statt eines universellen Binaries. Die **On-Demand Resources**, die bestimmte Inhalte erst dann herunterluden, wenn sie gebraucht wurden, wurden auf der WWDC 2025 als auslaufend erklärt, zugunsten von [Background Assets](https://developer.apple.com/videos/play/wwdc2025/325/), das demselben Prinzip folgt.

In beiden Fällen ist das Prinzip dasselbe, das das Kriterium verlangt: Je feiner das Binary vorab aufgeteilt ist, desto eher kann sich ein späteres Update auf die tatsächlich geänderten Einheiten beschränken.

{{% /tab %}}

{{% tab tabName="Softwareupdates (Browser, Desktop)" id="Mises à jour logicielles (navigateurs, desktop)" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Bei auf dem Desktop installierter Software ist der am besten dokumentierte Fall die **binäre Differenz** (Binary Diffing): ein Patch, der nur die zwischen zwei Versionen einer ausführbaren Datei geänderten Bytes enthält statt des vollständigen Binaries.

[**Courgette**](https://www.chromium.org/developers/design-documents/software-updates-courgette/), der von Google für die Chrome-Updates entwickelte Algorithmus, verbessert den allgemeinen Algorithmus [bsdiff](https://www.daemonology.net/bsdiff/): Er disassembliert zunächst den ausführbaren Code, um die relativen Adressen zu normalisieren, und berechnet dann die Differenz. Im Beispiel, das [der Chromium-Blog](https://blog.chromium.org/2009/07/smaller-is-faster-and-safer-too.html) dokumentiert, sank der Patch von **6,7 % der Größe des vollständigen Binaries mit bsdiff allein auf 0,76 % mit Courgette**, ist also etwa 9-mal kleiner. Der Chromium-Code enthält heute den Nachfolger [Zucchini](https://chromium.googlesource.com/chromium/src/+/HEAD/components/zucchini/README.md), der für denselben Zweck entwickelt wurde.

Dieser Mechanismus entspricht direkt der ersten in der [„Umsetzung“](#rgesn-mise-en-oeuvre) des Kriteriums genannten Option: „inkrementelle Updates“, bei denen „nur die geänderten Daten übertragen werden“, im Gegensatz zur Aufteilung des Binaries in unabhängige Module (diesen Ansatz zeigt [„App-Updates (mobil)“](#complement-mises-a-jour-applicatives-mobile)).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) haben kein eigenes Blatt zu Updatemechanismen, aber die Empfehlung [**„{{< lang en >}}Modularize bandwidth-heavy components{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#modularize-bandwidth-heavy-components) deckt sich mit dem Grundprinzip des Kriteriums: „{{< lang en >}}Split large or bandwidth-heavy components into smaller modules that load only when needed. Avoid excessive splitting, as it can increase overhead, reduce caching efficiency, and make code harder to maintain.{{< /lang >}}“

Das W3C zielt auf das erste Laden, Kriterium 3.6 auf die Updates, doch die Aufteilung dient beidem: Bei Code, der in unabhängige Module aufgeteilt ist, werden nur die geänderten Module erneut übertragen, wie bei Android App Bundle oder iOS App Thinning ([„App-Updates (mobil)“](#complement-mises-a-jour-applicatives-mobile)). Die Warnung vor übermäßiger Aufteilung gilt auch für Updates: Jedes Modul bringt eine Anfrage und eine zu verfolgende Version mit sich.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht anwendbar“**, ohne weitere Begründung. Das Feld „Anwendbarkeit“ schließt jedoch nur Dienste ohne Updates aus. FACE ist eine Single-Page-Webanwendung, geschrieben mit Angular ([Kriterium 3.1](../3-1_architecture-composants/#plus-loin-retours-dexperience)): Bei jedem Deployment laden die Browser der Nutzenden die geänderten Dateien neu herunter, was der Webfall aus Schritt 1 der [„Umsetzung“](#complement-mise-en-oeuvre) ist. Die Erklärung hätte angeben können, ob diese Dateien einen Hash ihres Inhalts tragen, was den erneuten Download auf die geänderten Dateien beschränkt.

Drei andere Webdienste zeigen, dass Erklärung und tatsächliches Verhalten nicht immer übereinstimmen. Feststellungen vom 13. Dezember 2026:

- [Les e-novateurs](https://les-enovateurs.com/eco-conception) (auf Französisch) meinen, das Kriterium „richte sich nicht an einen Webdienst“, und führen es als „Nicht anwendbar“. Next.js benennt ihre Dateien jedoch nach deren Inhalt (`/_next/static/css/bde73138bb0390cb.css`) und liefert sie mit `Cache-Control: public, max-age=31536000, immutable` aus: Wer die Website liest, lädt nur das neu herunter, was sich geändert hat.
- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) behandelt das Kriterium nicht, obwohl seine Dateien demselben Prinzip folgen (`/build/app.69ef393d.css`, ein Jahr im Cache).
- Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als erfüllt, da seine Updates „wie bei den meisten Websites“ inkrementell seien. Seine Dateien tragen jedoch nur eine Versionsnummer (`jquery.min.js?ver=3.7.1`) und kommen ohne `Cache-Control` oder `Expires` an: Der Browser muss raten, wie lange er sie behalten soll. Die Erklärung räumt das bei [Kriterium 6.2](../../frontend/6-2_cache-navigateur/) ein: „Der clientseitige Cache ist nicht eingerichtet.“

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur, Qualitätsmanagement

- [Kriterium 3.5](../3-5_dissociation-mises-a-jour/) (Trennung der Updates): die **Art** des Updates, Korrektur oder Weiterentwicklung, während es bei 3.6 um die übertragene **Menge** geht;
- [Kriterium 6.2](../../frontend/6-2_cache-navigateur/) (Browser-Cache): Dateien im Cache, nach ihrem Inhalt benannt, damit bei einem Deployment nur die geänderten neu heruntergeladen werden;
- [Kriterium 3.4](../3-4_mises-a-jour-correctives/) (Korrekturupdates der Geräte): Patches während der gesamten Lebensdauer des Geräts, die durch inkrementelle Updates kleiner werden.

{{% /tab %}}
{{< /tabs >}}
