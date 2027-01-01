---
weight: 1000
title: "8.10 - Asynchrone Berechnungen und Übertragungen zum richtigen Zeitpunkt"
description: "Kriterium 8.10 des RGESN: Backups, Importe und Updates außerhalb der Netzspitzen und dann planen, wenn der Strom am CO2-ärmsten ist, mit den offenen Daten von éCO2mix, und mobile Übertragungen auf das WLAN verschieben."
icon: "schedule"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Berücksichtigt der digitale Dienst äußere Rahmenbedingungen, um die Umweltauswirkungen asynchroner Berechnungen und Datenübertragungen zu minimieren?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.10/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Hosting |
| **Kriterium** | 8.10 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine asynchronen Berechnungen oder Datenübertragungen umfasst |
| **Betroffene Rollen** | Leitung Programmierung, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.10/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Energieintensive asynchrone Berechnungen und Datenübertragungen (Backups, Updates, Training …) außerhalb der täglichen Spitzen des Stromverbrauchs planen, bei verbrauchsintensiven Algorithmen und Verarbeitungen, die sich zeitlich verschieben lassen.

Die zeitliche Lage der asynchronen Berechnungen und Datenübertragungen anpassen, um die Momente zu vermeiden, in denen Server oder Netze am stärksten beansprucht sind, und so den Kauf neuer Geräte zur Bewältigung der „Spitzen“ zu vermeiden. Datenübertragungen eines mobilen Endgeräts bevorzugen, wenn dieses mit dem Festnetz verbunden ist (das bei Ressourcen und Energieverbrauch weniger empfindlich auf die Nutzung reagiert als das Mobilfunknetz).

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die asynchronen Berechnungen und Datenübertragungen unter Berücksichtigung dieser Parameter konfigurieren:

- Energie: Vermeiden, asynchrone Berechnungen oder Datenübertragungen in die Zeit der täglichen Spitzen des Stromverbrauchs zu legen (wenn die Stromerzeugung am CO2-intensivsten ist), bei Vorgängen, die sich zeitlich verschieben lassen (zum Beispiel die von RTE und ADEME entwickelte API Ecowatt nutzen).
- Infrastruktur: Umfangreiche Berechnungen und Updates verschieben, wenn wenig Rechenressourcen verfügbar sind (um den Kauf neuer Geräte zu vermeiden).
- Netz: Es geht darum, umfangreiche Nutzungen zu verschieben und die Nutzung des Internets zwischen 19:00 und 23:00 Uhr zu begrenzen. Ist zum Beispiel ein umfangreiches Update um 18:00 Uhr zur Verteilung bereit, sein Release auf 23:00 Uhr legen. Ergänzend, wenn der mobile Dienst auf einem mobilen Endgerät genutzt wird, das sich mit einem Mobilfunknetz und einem Festnetz verbinden kann: nicht dringende Datenübertragungen (zum Beispiel: nicht kritische Updates, Backups, Übermittlung von Statistiken) auf den Zeitpunkt verschieben, zu dem das Endgerät mit dem Festnetz verbunden ist (insbesondere WLAN).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Der digitale Dienst begründet in der Ökodesign-Erklärung, dass Methoden umgesetzt sind, um asynchrone Berechnungen und Datenübertragungen nach der Verfügbarkeit von Strom (tägliche Spitzen des Stromverbrauchs vermeiden, die einen CO2-intensiveren Strom bedeuten), nach der Auslastung der Internetinfrastruktur und gegebenenfalls nach der Verfügbarkeit von Rechenressourcen zu verschieben, wenn dies sinnvoll ist.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Leitung Programmierung, Softwarearchitektur

**1. Die verschiebbaren Verarbeitungen auflisten**: Backups, Importe, Exporte, Neuindexierungen, Updates, Training von Modellen. Für jede die aktuelle Uhrzeit und die tatsächlich hinnehmbare Verzögerung notieren.

**2. Die Verarbeitung starten, wenn der Strom CO2-arm ist**, spätestens nach einer Frist. Dieses Skript wartet, bis die Intensität unter einen Schwellenwert fällt, und prüft das alle 30 Minuten:

```python
#!/usr/bin/env python3
"""Startet den Befehl, wenn der in Frankreich erzeugte Strom CO2-arm ist,
spätestens nach WARTEZEIT_MAX Stunden."""
import json, subprocess, sys, time, urllib.request

SCHWELLE = 25         # g CO2e/kWh
WARTEZEIT_MAX = 16    # Stunden
URL = ('https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/eco2mix-national-tr/records'
       '?select=date_heure,taux_co2&where=taux_co2%20is%20not%20null&order_by=date_heure%20desc&limit=1')

ende = time.time() + WARTEZEIT_MAX * 3600
while time.time() < ende:
    try:
        messwert = json.load(urllib.request.urlopen(URL, timeout=30))['results'][0]
    except Exception as e:
        print('éCO2mix nicht verfügbar:', e, file=sys.stderr)
        break
    print(f"{messwert['date_heure']}: {messwert['taux_co2']} g CO2e/kWh", file=sys.stderr)
    if messwert['taux_co2'] <= SCHWELLE:
        break
    time.sleep(30 * 60)
sys.exit(subprocess.call(sys.argv[1:]))
```

Getestet am 30. Oktober 2026: sofortiger Start unter dem Schwellenwert, Start bei Ablauf der Frist darüber und sofortiger Start, wenn die API nicht antwortet. Der Exit-Code des Befehls bleibt erhalten. In der Crontab deckt ein Start um 23 Uhr die Nacht und die Mitte des folgenden Tages ab, bis 15 Uhr:

```
0 23 * * * /usr/local/bin/co2-warten.py /usr/local/bin/backup.sh
```

**3. Auf Mobilgeräten auf das WLAN warten.** Unter Android stellt WorkManager eine Aufgabe zurück, bis ihre Bedingungen erfüllt sind:

```kotlin
val bedingungen = Constraints.Builder()
    .setRequiredNetworkType(NetworkType.UNMETERED)
    .setRequiresCharging(true)
    .build()
val versand = OneTimeWorkRequestBuilder<StatistikVersandWorker>()
    .setConstraints(bedingungen)
    .build()
WorkManager.getInstance(context).enqueue(versand)
```

`UNMETERED` bezeichnet ein nicht nach Volumen abgerechnetes Netz, in der Praxis das WLAN, und `setRequiresCharging(true)` wartet, bis das Gerät geladen wird. Unter iOS verhindert `allowsExpensiveNetworkAccess = false` in der Konfiguration von `URLSession` Übertragungen im Mobilfunknetz.

**4. In der Ökodesign-Erklärung dokumentieren**: die verschobenen Verarbeitungen, die angewandte Regel (Schwellenwert, Zeitfenster, maximale Verzögerung) und die Quelle der Daten.

{{% /tab %}}

{{% tab tabName="Wann ist Strom am CO2-ärmsten?" id="Quand l'électricité est-elle la moins carbonée ?" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit, Softwarearchitektur

RTE, der französische Übertragungsnetzbetreiber, veröffentlicht jede Viertelstunde eine Schätzung der Emissionen der französischen Stromerzeugung als offene Daten ([éCO2mix](https://odre.opendatasoft.com/explore/dataset/eco2mix-national-tr/), Feld `taux_co2`). Erfasst vom 24. bis 30. Oktober 2026, in Pariser Zeit:

| Uhrzeit | Mittlere Intensität |
|---|---:|
| 0–9 Uhr | 27 bis 30 g/kWh |
| 10–15 Uhr | 17 bis 24 g/kWh, Minimum zwischen 12 und 14 Uhr |
| 16–23 Uhr | 29 bis 33 g/kWh, Plateau von 17 bis 23 Uhr |

Zwei Erkenntnisse:

- **Die Nacht ist nicht die CO2-ärmste Zeit**, jedenfalls in dieser Woche: Die Solarerzeugung senkt die Intensität in der Mitte des Tages;
- **der Unterschied zwischen den Tagen ist größer als der zwischen den Stunden**: Der Tagesdurchschnitt stieg von 14,5 g am 24. Oktober auf 39,8 g am 29. Oktober.

Eine feste Uhrzeit genügt also nicht. Besser ist es, den aktuellen Wert abzufragen, mit einer maximalen Verzögerung. Das RGESN nennt auch die API Ecowatt von RTE und ADEME, die Tage mit angespannter Netzlage meldet; sie setzt eine Registrierung im Portal von RTE voraus.

Die Spitze des Internets, laut RGESN zwischen 19 und 23 Uhr, und die Lastspitze der Server sind in jedem Fall zu vermeiden.

{{% /tab %}}

{{% tab tabName="Was sich nicht verschieben lässt" id="Ce qui ne se décale pas" %}}

Betroffene Rollen: Softwarearchitektur

Das Kriterium betrifft Verarbeitungen, **die warten können**. Eine Notfallbenachrichtigung, eine Zahlung oder die Antwort auf eine Aktion der Nutzenden lassen sich nicht verschieben.

Das Verschieben verringert auch nicht die Menge der Berechnungen. Es ergänzt eine leichtere Verarbeitung, einen Cache ([Kriterium 7.1](../../backend/7-1_cache-serveur/)) oder ein inkrementelles Backup ([Kriterium 8.9](../8-9_duplication-donnees/)), die verringern, was berechnet oder übertragen wird.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Softwarearchitektur, Leitung Programmierung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet 8.10 zwei Blätter zu, [RWEB 0017](https://rweb.greenit.fr/en/fiches/RWEB_0017-avoid-transferring-large-amounts-of-data-for-processing-tasks) (Daten in der Datenbank verarbeiten, statt sie zu übertragen) und [RWEB 0025](https://rweb.greenit.fr/en/fiches/RWEB_0025-use-request-collapsing-as-much-as-possible) (Aufrufe eines Drittanbieterdienstes bündeln). Sie verringern das Volumen der Übertragungen, sagen aber nichts über deren Zeitpunkt, um den es in 8.10 geht.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Softwarearchitektur, Leitung Programmierung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) machen daraus ein Erfolgskriterium, „{{< lang en >}}Carbon shifting{{< /lang >}}“, im Blatt [**„{{< lang en >}}Assess the impact and requirements of data processing{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing). Es geht darum, Aufgaben „{{< lang en >}}at a time when carbon intensity is lower{{< /lang >}}“ einzuplanen oder zu bündeln, anhand von Echtzeitdaten des Stromnetzes.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 13. Dezember 2026 erneut gelesen und der Quellcode von DiaLog eingesehen.

| Website | Erklärung | Begründung |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht erfüllt | „Die asynchronen Datenimporte finden zu einer festen Zeit statt, montags zwischen 16 und 18 Uhr.“ |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | In Prüfung | Verarbeitungen nachts möglich, zu der vom Kunden gewählten Uhrzeit |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht anwendbar | „Der digitale Dienst umfasst keine asynchronen Berechnungen oder Datenübertragungen.“ |

**DiaLog** hat heute mehr geplante Aufgaben, als seine Erklärung beschreibt. Laut seinem [Quellcode](https://github.com/MTES-MCT/dialog):

- läuft der Import der Anordnungen aus Litteralis montags bis freitags um 16:15 Uhr UTC, also im Winter um 17:15 Uhr in Paris. Das ist eine der CO2-intensivsten Stunden der erfassten Woche, kurz vor der Netzspitze;
- laufen weitere Synchronisierungen tagsüber;
- laufen die Löschung der Token und der vollständige CSV-Export nachts.

Wenn der fachliche Bedarf es zulässt, könnte der Import in die Mitte des Tages verlegt oder von einem Skript wie dem aus Schritt 2 gestartet werden.

**Das Kunstmuseum Nantes** schlägt vor, die Verarbeitungen „nachts“ auszuführen. Nachts sind die Nachfrage im Netz und die Last der Server gering. Beim Strom kann in Frankreich die Mitte des Tages günstiger sein, wie die Erfassung von éCO2mix zeigt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur

- [Kriterium 7.3](../../backend/7-3_traitement-arriere-plan/) (Hintergrundverarbeitung): Eine lange, in den Hintergrund verlegte Verarbeitung lässt sich verschieben;
- [Kriterium 8.6](../8-6_localisation/) (Standort): Der Ort der Berechnung bestimmt die mittlere CO2-Intensität, der Zeitpunkt lässt sie schwanken;
- [Kriterium 8.5](../8-5_electricite-renouvelable/) (erneuerbarer Strom): Zu verbrauchen, wenn das Netz CO2-arm ist, wirkt auf den tatsächlich erzeugten Strom.

{{% /tab %}}
{{< /tabs >}}
