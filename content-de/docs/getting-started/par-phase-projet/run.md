---
weight: 400
title: "Betrieb: Kriterien des RGESN"
linkTitle: "Betrieb"
description: "Die Kriterien des RGESN, die in der Betriebsphase (Run) eines digitalen Projekts anzuwenden sind."
icon: "play_circle"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Das RGESN ordnet der **Betriebsphase** (Run) kein Kriterium zu, abgesehen von den Kriterien 1.3, 1.4 und 1.8, die für alle Phasen gelten. Sobald der Dienst im Produktivbetrieb ist, werden mehrere in der Konzeption entschiedene Kriterien jedoch dauerhaft geprüft: Nur in dieser Phase lassen sich die tatsächliche Nutzung und der tatsächliche Verbrauch statt einer Schätzung beobachten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/): Ansprechperson für Ökodesign | Projektleitung, Leitung CSR/digitale Nachhaltigkeit | Während der gesamten Lebensdauer des Dienstes eine Ansprechperson für Ökodesign behalten, nicht nur während des Projekts. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Ökodesign-Review | Leitung CSR/digitale Nachhaltigkeit, IT-Leitung, Entwicklung | Den tatsächlichen Verbrauch des Dienstes im Produktivbetrieb beobachten und eine übermäßige oder veraltete Dimensionierung korrigieren, statt ein einzelnes punktuelles Audit durchzuführen. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/): Open-Source-Bemühungen | Projektleitung, Leitung Entwicklung, Leitung Recht | Die Weiterentwicklungen des offenen Codes veröffentlichen und zu den freien Projekten beitragen, die der Dienst nutzt. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/): Wartung und Stilllegung | IT-Leitung, Softwarearchitektur | Die Bestandsliste der Funktionen und Komponenten regelmäßig überprüfen und entfernen, was nicht mehr gebraucht wird. |

## 3. Architektur {id="3-architecture"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Elastische Architektur und Anpassung der Ressourcen | Systemarchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit | Die tatsächliche Last beobachten und die Ressourcen anpassen, auch nach unten. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Korrekturupdates für Geräte | Projektleitung, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Sicherheitspatches während der gesamten angekündigten Lebensdauer veröffentlichen. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Trennung von Korrektur- und Funktionsupdates | Softwarearchitektur, Projektleitung, Qualitätsmanagement | Patches getrennt von Funktionsupdates ausliefern. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Inkrementelle Updates | Softwarearchitektur, Projektleitung, Qualitätsmanagement, Leitung CSR/digitale Nachhaltigkeit | Updates inkrementell verteilen. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/): Optimierung der Entwicklungs-, Vorproduktions- und Testumgebungen | Systemarchitektur, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Die Umgebungen außerhalb der Produktion abschalten, wenn sie nicht gebraucht werden. |

## 4. UX/UI

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/): Optimierung der Nutzungswege | Entwicklung, UX/UI-Design, Qualitätsmanagement | Die Nutzung beobachten (Nutzertests, datenschutzfreundliche Statistiken) und die Nutzungswege verkürzen. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivierung und Löschung veralteter Inhalte | Softwarearchitektur, Data Science, Leitung IT-Sicherheit, Leitung Recht | Veraltete Inhalte regelmäßig archivieren oder löschen. |

## 6. Frontend

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Maximales Gewicht und Anfragelimit pro Bildschirm | Entwicklung, UX/UI-Design, Produktmanagement | Überwachen, dass neue Inhalte das Gewicht der Bildschirme nicht anwachsen lassen. |

## 7. Backend

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Aufbewahrungsfristen der Daten | Systemadministration, Entwicklung, Produktmanagement, Softwarearchitektur | Die Aufbewahrungsfristen anwenden: automatische Löschungen, Backups eingeschlossen. |

## 8. Hosting {id="8-hébergement"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/): Hosting-Anbieter, der sich für die Verringerung seines Fußabdrucks engagiert | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf, Systemadministration | Die vom Hosting-Anbieter veröffentlichten Kennzahlen (PUE, WUE, Strom), die sich von Geschäftsjahr zu Geschäftsjahr ändern, jedes Jahr neu bewerten. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/): Duplizierung der Daten nach Bedarf | Leitung Hosting, Speichertechnik, Leitung IT-Sicherheit, Systemarchitektur/-technik | Prüfen, dass die Zahl der Kopien und Backups weiter zum Service-Level passt. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Asynchrone Berechnungen und Übertragungen zum richtigen Zeitpunkt | Leitung Programmierung, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Asynchrone Verarbeitungen in die Stunden legen, in denen der Strom am CO2-ärmsten ist. |

## 9. Algorithmik {id="9-algorithmie"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/): Häufigkeit des erneuten Trainings der Modelle | Projektleitung, Data Science, Produktmarketing | Die Modelle erneut trainieren, wenn sich Daten oder Bedarf wirklich ändern, nicht aus Gewohnheit zu festen Terminen. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Sparsame Inferenzstrategie | Projektleitung, Data Science, Entwicklung | Den Verbrauch der Inferenz verfolgen und häufige Antworten in den Cache legen. |

---

Die Seite [Betrieb: Werkzeuge](../../../outils/par-phase-projet/run/) stellt die konkreten Werkzeuge zur laufenden Überwachung vor, die auf dieser Website bereits dokumentiert sind (Kepler, Scaphandre, Cloud Carbon Footprint …).
