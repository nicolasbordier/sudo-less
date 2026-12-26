---
weight: 600
title: "Ops: Kriterien des RGESN"
linkTitle: "Ops"
description: "Die Rolle und die konkreten Maßnahmen des Betriebsteams (Ops) in einem digitalen Ökodesign-Ansatz."
icon: "monitoring"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Das Betriebsteam (Ops) überwacht den Dienst im Produktivbetrieb: Nur in dieser Phase lässt sich der tatsächliche Verbrauch statt einer Schätzung beobachten und eine übermäßige oder veraltete Dimensionierung korrigieren, ohne auf die nächste Version zu warten.

Die Kriterien sind nach den Themenbereichen des RGESN geordnet. Beginnen Sie mit den **vorrangigen** Kriterien: Sie wiegen beim [Fortschrittsgrad](../../../declaration/#onglets-0-calculer-le-score-davancement) am schwersten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Ökodesign-Review | Vorrangig | Ein regelmäßiges Review statt eines einzelnen punktuellen Audits einführen und Indikatoren über die Zeit verfolgen. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/): Wartung und Stilllegung | Vorrangig | Die Bestandsliste der Komponenten und Umgebungen führen und entfernen, was nicht mehr gebraucht wird. |

## 3. Architektur {id="3-architecture"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Elastische Architektur und Anpassung der Ressourcen | Empfohlen | Die Ressourcen an die tatsächliche Last anpassen: automatische Skalierung, Abschaltung bei Nichtnutzung. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/): Technische Weiterentwicklung der Protokolle | Moderat | Die Protokolle serverseitig aktuell halten: TLS 1.3, HTTP/2 oder HTTP/3, IPv6. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/): Optimierung der Entwicklungs-, Vorproduktions- und Testumgebungen | Moderat | Entwicklungs-, Vorproduktions- und Testumgebungen nach Bedarf dimensionieren und abschalten, wenn sie nicht gebraucht werden. |

## 6. Frontend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Caching auf Seiten der Nutzenden | Empfohlen | Die Cache-Header des Servers oder des CDN konfigurieren. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Komprimierung der übertragenen Ressourcen | Moderat | Die Komprimierung mit gzip oder Brotli auf dem Server aktivieren. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Statische Ressourcen auf einer einzigen Domain | Moderat | Statische Ressourcen von der Domain des Dienstes statt von mehreren Drittdomains ausliefern. |

## 7. Backend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Server-Cache für die am häufigsten verwendeten Daten | Empfohlen | Den Server-Cache (Reverse Proxy, Anwendungs-Cache) für die am häufigsten angefragten Daten einrichten. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Aufbewahrungsfristen der Daten | Empfohlen | Die Aufbewahrungsfristen anwenden, auch auf Protokolle und Backups. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/): Sparsamer Konsensmechanismus | Vorrangig | Bei einer Blockchain Knoten mit einem sparsamen Konsensmechanismus (Proof of Stake oder Proof of Authority) betreiben, nicht mit Proof of Work. |

## 8. Hosting {id="8-hébergement"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/): Hosting-Anbieter, der sich für die Verringerung seines Fußabdrucks engagiert | Vorrangig | Einen Hosting-Anbieter wählen, der seine Umweltkennzahlen veröffentlicht und sich zu deren Verringerung verpflichtet. |
| [8.2](../../../rgesn/hebergement/8-2_gestion-equipements/): Nachhaltige Verwaltung der Geräte des Hosting-Anbieters | Vorrangig | Prüfen, dass der Hosting-Anbieter Regeln für eine nachhaltige Verwaltung seiner Geräte hat: Lebensdauer, Wiederverwendung, Lebensende. |
| [8.3](../../../rgesn/hebergement/8-3_pue/): PUE des Hostings | Vorrangig | Ein Hosting wählen, dessen tatsächlicher PUE unter 1,5 liegt. |
| [8.4](../../../rgesn/hebergement/8-4_wue/): WUE des Hostings | Empfohlen | Ein Hosting wählen, das seinen Wasserverbrauch verfolgt und verringert (WUE, Ziel von 0,4 L/kWh). |
| [8.5](../../../rgesn/hebergement/8-5_electricite-renouvelable/): Strom aus erneuerbaren Quellen | Empfohlen | Prüfen, dass der Strom des Hosting-Anbieters dokumentiert und überwiegend erneuerbar ist, mit Nachweisen. |
| [8.6](../../../rgesn/hebergement/8-6_localisation/): Standort des Hostings | Empfohlen | Den Dienst in einem Land hosten, dessen Strom weniger als 100 g CO2e/kWh verursacht, passend zum Standort seiner Nutzenden. |
| [8.7](../../../rgesn/hebergement/8-7_chaleur-fatale/): Behandlung der von den Servern erzeugten Wärme | Empfohlen | Einen Hosting-Anbieter bevorzugen, der die Wärme seiner Server zurückgewinnt oder dessen tatsächlicher PUE unter 1,3 liegt. |
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/): Heiße und kalte Daten getrennt gehostet | Moderat | Ab 10 TB die laufenden Daten von Archiven und Backups trennen, auf einem Cold Storage. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/): Duplizierung der Daten nach Bedarf | Empfohlen | Daten nur entsprechend einem an den Bedarf angepassten Service-Level (SLA) duplizieren. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Asynchrone Berechnungen und Übertragungen zum richtigen Zeitpunkt | Empfohlen | Asynchrone Berechnungen und Übertragungen in die Stunden verschieben, in denen der Strom am CO2-ärmsten und die Netze am wenigsten ausgelastet sind. |

---

Die Seite [Ops: Werkzeuge](../../../outils/par-metier/ops/) stellt die konkreten Werkzeuge vor, mit denen sich jeder dieser Punkte messen und prüfen lässt.
