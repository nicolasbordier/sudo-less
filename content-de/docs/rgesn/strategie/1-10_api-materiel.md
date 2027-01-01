---
weight: 1000
title: "1.10 - Offene APIs für Hardware"
description: "Kriterium 1.10 des RGESN: warum die APIs vernetzter Objekte und Peripheriegeräte dokumentiert und offen sein sollten, damit funktionsfähige Hardware nicht unbrauchbar wird, wenn die Software aufgegeben wird."
icon: "api"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Beruht der digitale Dienst auf dokumentierten und offenen APIs, um mit der Hardware zu interagieren?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.10/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Strategie |
| **Kriterium** | 1.10 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf einem vernetzten Objekt oder einem Peripheriegerät beruht |
| **Betroffene Rollen** | IT-Leitung, Entwicklung, Systemarchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.10/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ein vernetztes Objekt oder ein Peripheriegerät interagiert mit seiner Umgebung über **APIs** (Zugriffsschnittstellen für Programme), die in der Regel über ein Programm („Treiber“ oder „**Driver**“) oder eine App auf einem Smartphone aufgerufen werden.

- Sind diese APIs **nicht offen**, lässt sich die Lebensdauer des Objekts oft nicht über die der ursprünglich dafür entwickelten App oder des Treibers hinaus verlängern: Wird diese Software **aufgegeben**, wird ein einwandfrei funktionierendes Objekt oder Peripheriegerät **unbrauchbar**.
- Sind die APIs **offen** (dokumentiert und frei nutzbar), können Dritte eine **alternative Anwendung** entwickeln und das Leben des Objekts oder Peripheriegeräts verlängern.

Freie Software kann dieser Obsoleszenz abhelfen, sofern die APIs und Formate dokumentiert und offen sind; nur so können Dritte Alternativen entwickeln, damit diese Objekte oder Peripheriegeräte auf Dauer nutzbar bleiben. So lässt sich das vernetzte Objekt oder Peripheriegerät auch auf Betriebssystemen betreiben, die der Hersteller der Hardware nicht unterstützt.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Gehört die Software oder der Treiber zu einem Gerät, Endgerät oder Peripheriegerät, muss der Hersteller **offene und dokumentierte APIs** bereitstellen, damit bei einem **Mangel oder der Aufgabe der Software** andere, alternative digitale Dienste auf dem Gerät genutzt werden können und so das Leben des Objekts oder Peripheriegeräts **verlängert** wird.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Beruht der digitale Dienst auf der Nutzung eines Endgeräts oder eines anderen Geräts, muss der Anbieter die **für den Betrieb** des vernetzten Objekts **erforderlichen APIs** bereitstellen. Die APIs des Peripheriegeräts müssen **dokumentiert und frei nutzbar** sein, damit ein alternatives Programm oder ein alternativer Treiber entwickelt werden kann, um die Lebensdauer des Objekts oder Peripheriegeräts zu verlängern.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Systemarchitektur

**1. Eine lokale API anbieten**, im Netz der Nutzenden und zusätzlich zur Cloud des Herstellers: Das Objekt bleibt nutzbar, wenn die Server abgeschaltet werden. Ein Beispiel sind die SoundTouch-Lautsprecher von Bose: Sie antworten auf HTTP-Befehle auf Port 8090, und die App steuert sie seit dem Ende der Cloud am 6. Mai 2026 lokal ([Bose](https://www.bose.com/soundtouch-end-of-life)).

**2. Das Objekt im Netz bekannt machen**, mit einem standardisierten Erkennungsprotokoll, mDNS und DNS-SD, statt mit einem herstellereigenen Mechanismus. Software von Dritten findet es dann ohne Konfiguration; zur Überprüfung unter Linux:

```sh
avahi-browse -rt _http._tcp
```

Die erste API-Dokumentation von Bose, veröffentlicht am 7. Januar 2026, beschrieb nicht, wie die Lautsprecher gefunden werden. Version 1.1 vom 1. April hat das ergänzt ([SoundTouch Web API](https://assets.bosecreative.com/m/496577402d128874/original/SoundTouch-Web-API.pdf)).

**3. Die API in einem Standardformat beschreiben.** Eine Datei im Format [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0.html), lesbar für Menschen und Werkzeuge, genügt, um Dokumentation und Clients zu erzeugen. Beispiel für einen Thermostat:

```yaml
openapi: 3.1.0
info:
  title: Lokale API des Thermostats
  version: 1.0.0
  license: { name: Licence Ouverte 2.0, identifier: etalab-2.0 }
servers:
  - url: http://thermostat.local:8080/api/v1
paths:
  /consigne:
    get:
      summary: Solltemperatur abrufen
      responses:
        "200":
          description: Sollwert in Grad Celsius
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Consigne" }
    put:
      summary: Sollwert ändern
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/Consigne" }
      responses:
        "204": { description: Sollwert gespeichert }
  /mesures:
    get:
      summary: Messverlauf exportieren
      responses:
        "200":
          description: Eine Zeile pro Messwert
          content:
            text/csv:
              schema: { type: string }
components:
  schemas:
    Consigne:
      type: object
      required: [celsius]
      properties:
        celsius: { type: number, minimum: 5, maximum: 30 }
```

Unter einer offenen Lizenz lässt sich diese Beschreibung frei übernehmen, zum Beispiel um einen Client zu erzeugen. Der CSV-Export erfüllt die Vorgabe der Datenverordnung nach einem strukturierten, gängigen und maschinenlesbaren Format (Tab [„Datenverordnung (EU)“](#sources-data-act-ue)).

**4. Das Ende des Supports von Anfang an einplanen** (siehe [Kriterium 3.4](../../architecture/3-4_mises-a-jour-correctives/)): eine letzte Softwareversion, die den lokalen Modus aktiviert und möglichst die Installation einer freien Firmware erlaubt. Bose hat vor der Abschaltung seine API veröffentlicht und seine App aktualisiert, doch die Lautsprecher erhalten keine Sicherheitsupdates mehr.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die Adresse der API-Dokumentation, ihre Lizenz, was ohne die Cloud des Herstellers funktioniert, und den Plan für das Ende des Supports.

{{% /tab %}}

{{% tab tabName="Werkzeuge und konkrete Fälle" id="Outils & cas concrets" %}}

Betroffene Rollen: Entwicklung, Systemarchitektur

Bietet der Hersteller keine offene API an, lässt sich die Kontrolle manchmal mit **freier Firmware** zurückgewinnen: [**Tasmota**](https://tasmota.github.io/docs/) (entwickelt von Theo Arends) ist eine Open-Source-Firmware, die die proprietäre Firmware Tausender vernetzter WLAN-Steckdosen und -Schalter (oft auf Basis von Tuya-Chips) ersetzt, damit sie **lokal** kommunizieren, ohne von der Cloud des Herstellers abzuhängen. [**Home Assistant**](https://www.home-assistant.io/), eine Open-Source-Zentrale für das Smart Home, führt diese Geräte dann (über Tasmota, [ESPHome](https://esphome.io/) oder Integrationen von Dritten) in einer einzigen, dauerhaften Oberfläche zusammen.

Einschränkend gilt jedoch: Seit 2022 haben mehrere Hersteller den **ESP8266** durch andere Chips **ersetzt** (Beken BK7231, Realtek RTL8720), die Tasmota nicht unterstützt. Freie Firmware wie OpenBeken kommt damit zurecht, doch der Vorgang ist heikler. Freie Firmware bleibt also eine **Behelfslösung**, kein Ersatz für eine echte Öffnung der APIs von Anfang an, wie sie dieses Kriterium 1.10 anstrebt.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="Datenverordnung (EU)" id="Data Act (UE)" %}}

Betroffene Rollen: IT-Leitung, Systemarchitektur

Bei vernetzten Objekten deckt sich dieses Kriterium teilweise mit einer **europäischen gesetzlichen Pflicht**: Der Data Act betrifft den Datenzugang, nicht die Öffnung der Steuerungs-APIs oder der Treiber. Die [europäische Datenverordnung (Data Act)](https://digital-strategy.ec.europa.eu/de/policies/data-act), die seit dem **12. September 2025** gilt, verpflichtet Hersteller und Anbieter verbundener Dienste, die von einem vernetzten Objekt erzeugten Daten den Nutzenden und Dritten **direkt zugänglich** zu machen, in einem **strukturierten, gängigen und maschinenlesbaren Format** (zum Beispiel JSON, XML oder CSV), was oft über eine **dokumentierte API** geschieht.

Vernetzte Objekte und verbundene Dienste, die seit dem **12. September 2026** in Verkehr gebracht werden, müssen außerdem so gestaltet sein, dass diese Daten standardmäßig zugänglich sind (Artikel 3 der Verordnung): eine Pflicht, die Hersteller vernetzter Objekte, Softwareanbieter und Integratoren direkt betrifft. Sie bezieht sich auf die Daten, die Nutzenden und Dritten bereitgestellt werden, **nicht** auf die internen Formate des Produkts.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Der Smart-Home-Markt liefert leider reichlich Belege für das Szenario, das dieses Kriterium vermeiden will – **technisch funktionsfähige** Objekte, die durch die Abschaltung einer proprietären API oder eines Cloud-Dienstes **unbrauchbar werden** ([How-To Geek](https://www.howtogeek.com/smart-home-brands-that-bricked-products/)):

- **Revolv**: 2014 von Google/Nest übernommen; die Smart-Home-Zentrale – verkauft mit dem Versprechen „lebenslanger“ Nutzung – verliert schon 2016 ihre Server, wodurch alle Geräte von einem Tag auf den anderen funktionslos werden.
- **Insteon**: Mitte April 2022 schaltete das Unternehmen seine Cloud-Server ab, ohne seine Kundschaft vorzuwarnen, die teils mehrere Hundert oder sogar Tausend Dollar in ihre Anlage investiert hatte. Eine Gruppe von Nutzenden kaufte das Unternehmen im Juni und stellte den Dienst im Oktober 2022 wieder her ([Wikipedia](https://en.wikipedia.org/wiki/Insteon)).
- **Wink**: 2020 Umstellung auf ein kostenpflichtiges Monatsabo, um Funktionen (darunter die API) weiter nutzen zu können, die zuvor kostenlos enthalten waren – der Dienst wird nicht eingestellt, ist aber für alle unzugänglich, die nicht zahlen wollen.

Eine rechtzeitig installierte freie Firmware hält diese Geräte dagegen auch ohne die Cloud des Herstellers nutzbar (siehe [„Werkzeuge und konkrete Fälle“](#complement-outils-cas-concrets)).

Dieses Risiko beschränkt sich nicht auf das Smart Home – zwei Beispiele aus anderen Gerätekategorien:

- **Virtual-Reality-Headsets**: Mit dem Update Windows 11 24H2 (2024) hat Microsoft das **Portal für Windows Mixed Reality aus dem System entfernt** und damit alle darauf beruhenden Headsets lahmgelegt – darunter das **HP Reverb G2** –, sofern man nicht bei einer älteren Windows-Version bleibt. Ein inoffizieller Treiber, [**Oasis**](https://www.heise.de/en/news/HP-Reverb-G2-Co-New-driver-makes-Windows-VR-glasses-usable-again-10511180.html), entwickelt von einem früheren Mitglied des Mixed-Reality-Teams von Microsoft, setzt direkt auf SteamVR auf (ohne das entfernte Portal) und haucht diesen Headsets neues Leben ein. Er funktioniert mit Nvidia-Grafikkarten und unter Windows 11 24H2 oder neuer mit neueren AMD-Karten (RX 5000 und höher); für Intel-Karten gibt es weiterhin keine Lösung ([Steam-Seite von Oasis](https://store.steampowered.com/app/3824490/Oasis_Driver_for_Windows_Mixed_Reality)).
- **Vernetzte Lautsprecher**: Bis März 2020 gab Sonos 30 % Rabatt auf ein neues Modell, wenn man auf dem alten Lautsprecher einen [„{{< lang en >}}Recycle Mode{{< /lang >}}“](https://www.digitalmusicnews.com/2020/03/06/sonos-scraps-recycle-mode/) aktivierte, der ihn nach 30 Tagen unbrauchbar machte. Nach öffentlicher Kritik schaffte die Marke ihn ab: ein Fall von Obsoleszenz, die der Hersteller selbst herbeigeführt statt nur hingenommen hat.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

- [Kriterium 1.9](../1-9_technologies-standard/) (Standardtechnologien): Standardschnittstellen, die andere Software nutzen kann;
- [Kriterium 3.4](../../architecture/3-4_mises-a-jour-correctives/) (Korrekturupdates der Geräte): Dokumentierte Hardware kann weiter aktualisiert werden;
- [Kriterium 2.2](../../specifications/2-2_anciens-terminaux/) (alte Endgeräte): derselbe Wille, das Leben der Hardware zu verlängern;
- [Kriterium 1.8](../1-8_efforts-open-source/) (Open Source): Der Code, der die Hardware steuert, kann veröffentlicht werden.

{{% /tab %}}
{{< /tabs >}}
