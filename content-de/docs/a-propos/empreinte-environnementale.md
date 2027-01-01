---
weight: 320
title: "Ökologischer Fußabdruck der Website"
description: "Ökologischer Fußabdruck von sudo-less.dev: Methode, Ergebnisse pro Lektüre und pro Jahr, Annahmen, Grenzen, Minderungsziele und Budget pro Seite."
icon: "footprint"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

Diese Seite beschreibt den ökologischen Fußabdruck von **sudo-less.dev**, seine Ziele und sein Budget pro Seite im Einzelnen. Sie ergänzt die [Ökodesign-Erklärung](../declaration-ecoconception/) zu den Kriterien 1.5, 4.15 und 6.1.

## Methode {id="méthode"}

Bewertet am 1. November 2026 und aktualisiert am 29. Dezember 2026, für Kriterium 1.5. Es handelt sich um eine vereinfachte Bewertung, nicht um eine vollständige Ökobilanz: Sie beruht auf generischen Daten, auch für das Hosting. Sie folgt den [PCR für digitale Dienste](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) der ADEME (Version 2, Juni 2026, auf Französisch), am 12. Dezember 2026 erneut gelesen, ohne Änderung der Berechnungen. Der Anteil eines Endgeräts wird nach der Nutzungszeit zugerechnet, der des Netzes nach dem übertragenen Datenvolumen: Das sind nachrangige Regeln der PCR, begründet in den [Grenzen](#limites). Die Auswirkungen der Herstellung der Endgeräte stammen aus der Base IMPACTS der ADEME, über die [API von Boavizta](https://api.boavizta.org/) 3.0.0, und nicht aus den Erklärungen der Hersteller, deren Bilanzgrenzen sich unterscheiden. Lebensdauer, Verbrauch und Netz stammen aus der [Studie von ADEME und Arcep](https://www.arcep.fr/uploads/tx_gspublication/etude-numerique-environnement-ademe-arcep-volet02-synthese_janv2022.pdf) von 2022. Das Skript [`scripts/estimate-footprint.py`](https://github.com/nicolasbordier/sudo-less/blob/main/scripts/estimate-footprint.py) führt die gesamte Berechnung erneut aus.

**Funktionelle Einheit: ein RGESN-Merkblatt vollständig lesen**, in Frankreich, auf einem Laptop mit Heimrouter oder auf einem Smartphone mit 4G. Ein Merkblatt liest sich im Durchschnitt in 7,6 Minuten (78 Merkblätter auf Französisch, Lesezeit unter dem Titel angezeigt). Die Berechnung setzt 100 KB Übertragung an: das [Budget pro Seite](#budget-par-page).

## Pro Lektüre eines Merkblatts {id="par-lecture-dune-fiche"}

| Pro Lektüre eines Merkblatts | Laptop | Smartphone |
|---|---:|---:|
| Treibhausgasemissionen | 1,8 g CO2e | 1,6 g CO2e |
| Primärenergie | 39 kJ | 24 kJ |
| Abiotische Ressourcen (Mineralien und Metalle) | 83 µg Sb-Äq. | 39 µg Sb-Äq. |
| Blaues Wasser, nur für den Strom | 1,3 mL | 0,19 mL |

Die Herstellung des Endgeräts macht 96 % der Emissionen einer Lektüre auf dem Laptop und 99 % auf dem Smartphone aus. Der Rest stammt fast vollständig aus dem Strom des Endgeräts: Das Netz trägt weniger als 0,1 % bei, das Hosting weniger als 0,01 %. Der Fußabdruck einer Lektüre hängt also von ihrer Dauer ab, nicht vom Gewicht der Seite. Ein Merkblatt von 10 Minuten, der längsten zulässigen Dauer, verursacht 2,4 g CO2e auf dem Laptop. Jedes Merkblatt zeigt unter seinem Titel neben der Lesezeit den Fußabdruck seiner Lektüre an: 0,23 g CO2e pro Minute, der Durchschnitt von Laptop und Smartphone (Kriterium 4.15).

## Jährliche Hochrechnung {id="projection-annuelle"}

Die Besuche werden erst seit dem 1. Januar 2027 verfolgt ([Besuchsstatistiken](../declaration-ecoconception/#statistiques-de-visite)): Die Hochrechnung geht von 10 000 Merkblatt-Lektüren pro Jahr aus, die beim Review im Oktober 2027 durch einen beobachteten Wert ersetzt werden.

| Pro Jahr | Treibhausgase | Primärenergie | Abiotische Ressourcen | Wasser, nur Strom |
|---|---:|---:|---:|---:|
| 10 000 Lektüren, alle auf dem Laptop | 18 kg CO2e | 390 MJ | 827 mg Sb-Äq. | 13 L |
| 10 000 Lektüren, alle auf dem Smartphone | 16 kg CO2e | 237 MJ | 394 mg Sb-Äq. | 1,9 L |
| Build und Veröffentlichung der Website: 153 Veröffentlichungen in 12 Monaten, seit dem 1. Juli 2026 | 0,027 kg CO2e | 0,7 MJ | 0,12 mg Sb-Äq. | Nicht bewertet |

Je nach Anteil der Smartphones würde die Website also 16 bis 18 kg CO2e pro Jahr verursachen, rund 4 % des jährlichen digitalen Fußabdrucks einer in Frankreich lebenden Person (434 kg CO2e im Jahr 2022, laut der im Januar 2025 veröffentlichten [Aktualisierung der Studie von ADEME und Arcep](https://ecoresponsable.numerique.gouv.fr/docs/2024/etude-ademe-impacts-environnementaux-numerique.pdf), auf Französisch). Die Veröffentlichungen machen davon weniger als 0,2 % aus. Eine Veröffentlichung auf GitHub Actions dauert 193 Sekunden und verursacht 0,29 g CO2e, 8,0 kJ und 1,3 µg Sb-Äq. Die Prüfung des Budgets pro Seite nimmt davon 143 Sekunden ein. Diese am 29. Dezember 2026, vor dem Wechsel des Hosting-Anbieters, erfassten Werte sind der Durchschnitt der vier Veröffentlichungen der Website in ihren vier Sprachen, die 182 bis 207 Sekunden dauerten (siehe die [Ziele](#objectifs)).

## Annahmen {id="hypothèses"}

| Element | Annahme | Quelle |
|---|---|---|
| Laptop | 181 kg CO2e bei der Herstellung, 5 Jahre Lebensdauer, 29,1 kWh pro Jahr | Base IMPACTS der ADEME über die API von Boavizta, ADEME-Arcep |
| Smartphone | 84 kg CO2e bei der Herstellung, 2,5 Jahre Lebensdauer, 3,9 kWh pro Jahr | Base IMPACTS der ADEME über die API von Boavizta, ADEME-Arcep |
| Nutzung eines Endgeräts | 7,2 Stunden pro Tag. Einer Lektüre wird ein Teil der Herstellung und des Verbrauchs im Verhältnis zu ihrer Dauer zugerechnet. | Boavizta (Standardwert), PCR der ADEME (Zeitkriterium) |
| Strom in Frankreich | Pro kWh: 46 g CO2e, für den durchschnittlichen Verbrauchsmix von 2025, den die PCR vorschreiben, einschließlich der Vorkette der Brennstoffe und des Baus der Kraftwerke; 11,3 MJ Primärenergie; 0,9 L Wasser, also das Kühlwasser der Kraftwerke (12 % der 4,1 Milliarden m³ Süßwasser, die jedes Jahr in Frankreich verbraucht werden), bezogen auf die von 2010 bis 2018 pro Jahr erzeugten 542 TWh | Base Empreinte der ADEME, [übernommen von Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone) (Treibhausgase, auf Französisch); Boavizta (Primärenergie); [SDES](https://www.statistiques.developpement-durable.gouv.fr/leau-en-france-ressource-et-utilisation-synthese-des-connaissances-en-2021) (auf Französisch) und RTE (Wasser) |
| Netz | 0,034 kWh pro GB im Festnetz, ohne Router; 0,24 kWh pro GB im Mobilfunknetz | ADEME-Arcep |
| Hosting | Obergrenze: ein ganzer Server, der die Seite mit 1 Gbit/s sendet | Boavizta (Standardserver) |
| Build | GitHub-Actions-Maschine mit 4 Prozessoren und 16 GB Arbeitsspeicher, halb ausgelastet, in den USA | Boavizta (Azure-Instanz d4ads_v5) |
| Reichweite | 10 000 Merkblatt-Lektüren pro Jahr | Annahme, bis zum Review im Oktober 2027 |

## Grenzen {id="limites"}

- **Primärenergie**: Die API berechnet sie nicht für die Herstellung der Endgeräte. Der Indikator „fossile Ressourcen“ (`adpf`), der Uran einschließt, ersetzt sie. In der Studie von ADEME und Arcep unterscheiden sich die beiden Indikatoren für die gesamte französische Digitaltechnik um 3 %.
- **Wasser**: Gezählt wird nur das Wasser, das für die Stromerzeugung in Frankreich verbraucht wird. Keine offene Quelle nennt den Wasserverbrauch der Herstellung der Endgeräte: Der Wert der Base IMPACTS, den Boavizta liefert, ist negativ, und die Studie von ADEME und Arcep misst das Wasser nicht. Der veröffentlichte Wert ist daher ein Mindestwert, der vermutlich weit unter der Realität liegt. Die PCR zählen diesen Wasserverbrauch zu den freiwilligen Flussindikatoren; ihr Wirkungsindikator zum Wasser, die Erschöpfung der Ressource, wird hier nicht berechnet. Das Wasser für den Build in den USA wird nicht bewertet.
- **Nutzungszeit**: Die PCR geben einem physikalischen Kriterium den Vorrang, nämlich dem Speicher und der Rechenleistung, die eine Lektüre auf dem Endgerät beansprucht; die Website misst sie nicht. Mit 3,6 statt 7,2 Stunden pro Tag verdoppelt sich der einer Lektüre zugerechnete Anteil der Herstellung.
- **Netz**: Der feste Anteil des dauernd eingeschalteten Routers wird nicht gezählt: Die PCR erlauben es, ihn zu vernachlässigen, wenn der Anschluss für viele Dienste genutzt wird. Auch die Herstellung des Netzes wird nicht gezählt. Selbst verzehnfacht bliebe der Anteil des Netzes unter 1 %.
- **Auslastung**: Die PCR verlangen, sie zu berücksichtigen. Die Obergrenze für das Hosting setzt einen Server voraus, der während des Sendens voll ausgelastet ist; bei einem zu 10 % ausgelasteten Server wäre der Anteil des Hostings zehnmal so hoch und bliebe unter 0,1 %.

## Ziele {id="objectifs"}

| Ziel | Indikatoren | Ausgangswert (November 2026) | Zielwert | Mittel |
|---|---|---|---|---|
| Die Lektüre eines Merkblatts nicht belastender machen | Alle vier | Laptop: 1,6 g CO2e, 34 kJ, 73 µg Sb-Äq., 1,1 mL. Smartphone: 1,4 g CO2e, 21 kJ, 35 µg Sb-Äq., 0,17 mL | Bis 2030, bei gleichen Annahmen, nicht mehr als die Werte vom Dezember 2026: 1,8 g CO2e auf dem Laptop und 1,6 g auf dem Smartphone | Durchschnittliche Lesezeit der Merkblätter von höchstens 7,6 Minuten, höchstens 10 Minuten für jedes (Seite [Mitwirken](../contribuer/)); Budget pro Seite bei jeder Veröffentlichung geprüft |
| Den Fußabdruck einer Veröffentlichung verringern | Treibhausgase, Primärenergie, abiotische Ressourcen | 0,37 g CO2e, 10 kJ, 1,6 µg Sb-Äq. | −50 % bis Oktober 2027 | Die Prüfung des Budgets pro Seite beschleunigen |

**Das Ziel für die Lektüre wurde am 26. Dezember 2026 angehoben.** Die erste, im November festgelegte Obergrenze lag bei durchschnittlich 6,7 Minuten. Sie wurde nicht eingehalten: Die im Dezember ergänzten Inhalte, darunter ein Tab „Umsetzung“ in 66 Merkblättern, haben den Durchschnitt auf 7,6 Minuten erhöht, und der Fußabdruck einer Lektüre ist entsprechend um 13 % gestiegen. Diese Inhalte helfen, die Kriterien anzuwenden: Sie bleiben erhalten, und die Obergrenze steigt auf 7,6 Minuten. Die Grenze von 10 Minuten pro Merkblatt ändert sich nicht, und alle Merkblätter halten sie ein.

**Der Fußabdruck einer Veröffentlichung ist kaum gesunken.** Unter der Annahme einer halb ausgelasteten Maschine beträgt er 0,29 g CO2e gegenüber 0,37 g zu Beginn. Die Prozessoren sind während der Budgetprüfung nun aber voll ausgelastet: Berücksichtigt man das, beträgt er 0,35 g, 6 % weniger als zu Beginn. Seit dem 26. Dezember 2026 teilen sich mehrere Chrome-Instanzen die Seiten während dieser Prüfung, und jede Seite wird nur noch in einer Bildschirmgröße gemessen. Die Übersetzungen haben den größten Teil des Gewinns aufgezehrt: Die Website hat rund viermal so viele Seiten wie im November, und jede wird geprüft. Vor den Seiten auf Deutsch dauerte eine Veröffentlichung 161 Sekunden und verursachte nach derselben Berechnung 0,28 g. Lokal, mit 4 Prozessoren wie bei GitHub, dauern die 552 Seiten der vier Sprachen 141 Sekunden, gegenüber rund 13 Minuten nacheinander in beiden Größen.

Bei der Lektüre ist das Ziel eine Begrenzung, keine Verringerung. Ein Rückgang um 6 % pro Jahr nach ITU-T L.1470 würde dazu zwingen, die Merkblätter jedes Jahr zu kürzen: Die Herstellung des Endgeräts macht mehr als 90 % des Fußabdrucks aus und hängt nicht von der Website ab. Die Website wirkt dennoch darauf ein, indem sie auf alten Geräten nutzbar bleibt (Kriterien 2.2 und 2.4), was deren Lebensdauer verlängert; diesen Effekt misst die Berechnung nicht.

Die Bewertung wird jedes Jahr im Oktober wiederholt, zusammen mit der Ökodesign-Erklärung: Das Skript liefert die neuen Werte, die durchschnittliche Lesezeit, die durchschnittliche Dauer der letzten Veröffentlichungen und den Fußabdruck pro Minute, der unter dem Titel der Merkblätter steht.

## Budget pro Seite {id="budget-par-page"}

Jede Seite der Website muss dieses Budget beim ersten Laden einhalten: Cache deaktiviert, Seite vollständig gescrollt, ohne Interaktion.

| | Budget | Gemessenes Maximum | Schwerste Seite |
|---|---:|---:|---|
| Übertragenes Gewicht | 100 KB | 78 KB | [Ökodesign-Erklärung](../declaration-ecoconception/), deutsche Version |
| Anfragen | 10 | 7 | Alle Seiten außer den Start- und Fehlerseiten |
| DOM-Elemente | 1500 | 1179 | [Merkblatt 6.5](../../rgesn/frontend/6-5_chargement-ressources/), deutsche Version |

Gemessen am 31. Dezember 2026 in Chromium 159 auf den 552 Seiten der Website, auf Französisch, Englisch, Spanisch und Deutsch, einschließlich der Fehlerseiten, bei 1366 × 768 und 390 × 844 Pixeln: Alle halten das Budget ein. Das DOM zählt alle Tags der Seite, einschließlich derer der SVG-Bilder.

Das Budget wird bei jeder Veröffentlichung vor der Onlinestellung geprüft: Die erzeugte Website wird lokal ausgeliefert, mit gzip komprimiert, und jede Seite wird in Chrome bei 1366 × 768 Pixeln geladen. Eine Seite lädt in jeder Bildschirmgröße dieselben Dateien: Die Messung bei 390 × 844 Pixeln, die dies überprüft, wird jedes Jahr im Oktober wiederholt (Option `--all-sizes` des Skripts `check-budget.py`). Überschreitet eine Seite das Budget, schlägt die Veröffentlichung fehl. Jede Seite zeigt in der Fußzeile ihr eigenes Gewicht und die Zahl ihrer Anfragen an, aus dieser Messung und auf das nächste KB aufgerundet.

Bei 512 kbit/s, der für Kriterium 2.3 getesteten Datenrate, werden 100 KB in rund 1,6 Sekunden übertragen.

Das Budget betrifft das Laden der Seite. Die Suche ist darin nicht enthalten: Bei der ersten Eingabe lädt sie ihre Bibliothek und ihren Index herunter, mit 2 Anfragen und 434 KB (425 KB auf Französisch); dieses Gewicht wird schon beim Öffnen angekündigt (Kriterium 4.12).

Mit dem Cache lädt der Wechsel von einer Seite zur nächsten nur das HTML herunter: 1 Anfrage und höchstens 24 KB. Eine innerhalb einer Stunde erneut aufgerufene Seite erfordert keinen Download; danach wird nur ihr HTML noch einmal heruntergeladen (Kriterium 6.2).
