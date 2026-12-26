---
weight: 200
title: "Backend-Entwicklung: Kriterien des RGESN"
linkTitle: "Backend-Entwicklung"
description: "Die Rolle und die konkreten Maßnahmen in der Backend-Entwicklung in einem digitalen Ökodesign-Ansatz."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Die Backend-Entwicklung trifft die Entscheidungen, die das Volumen der ausgetauschten und gespeicherten Daten, die Dimensionierung der Serverressourcen und das angewandte Verschlüsselungsniveau bestimmen: Entscheidungen, die sich nur mit hohem Aufwand ändern lassen, sobald der Dienst im Produktivbetrieb ist.

Die Kriterien sind nach den Themenbereichen des RGESN geordnet. Beginnen Sie mit den **vorrangigen** Kriterien: Sie wiegen beim [Fortschrittsgrad](../../../declaration/#onglets-0-calculer-le-score-davancement) am schwersten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Ökodesign-Review | Vorrangig | Die Verringerung der Umweltauswirkungen als Kriterium in das Code-Review aufnehmen. |
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/): Datenerhebung | Empfohlen | Nur die Daten erheben, die für den Betrieb des Dienstes unbedingt nötig sind. |
| [1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/): Verschlüsselungsniveau | Moderat | Die Verschlüsselung (Schlüssellänge, Algorithmen) genau auf das erforderliche Sicherheitsniveau auslegen, weder zu schwach noch zu stark. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Standardisierte und interoperable Technologien | Vorrangig | Interoperable Standardtechnologien proprietären oder geschlossenen Lösungen vorziehen. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Langsame Verbindung oder offline | Empfohlen | Die ausgetauschten Datenmengen begrenzen (Komprimierung, Seitennummerierung, Cache), statt den Aufwand allein dem Frontend zu überlassen. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Design- und Code-Review | Empfohlen | Die Umweltauswirkungen in die Kriterien des Code-Reviews aufnehmen: Datenbankabfragen, Datenvolumen, externe Aufrufe. |

## 3. Architektur {id="3-architecture"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/): Architektur, Ressourcen und Komponenten mit Ökodesign | Vorrangig | Frameworks und Serverkomponenten nach ihrem Verbrauch vergleichen und die Wahl dokumentieren. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Elastische Architektur und Anpassung der Ressourcen | Empfohlen | Dienste entwerfen, die sich an die Last anpassen: automatische Skalierung, Ruhezustand bei Nichtnutzung. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/): Technische Weiterentwicklung der Protokolle | Moderat | Aktuelle Protokolle unterstützen (HTTPS mit TLS 1.3, HTTP/2 oder HTTP/3, IPv6) und sie ohne Neuentwicklung wechseln können. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [5.4](../../../rgesn/contenus/5-4_compression-videos/): Effiziente und angepasste Videokomprimierung | Vorrangig | Videos mit variabler Bitrate und einem effizienten Codec (AV1, VP9 oder HEVC) kodieren, mit H.264 als Ausweichformat. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/): Angepasste Komprimierung von Audioinhalten | Moderat | Audioinhalte mit passendem Codec und passender Bitrate kodieren: Sprache oder Musik. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/): Passendes Dateiformat für jedes Dokument | Moderat | Dokumente in einem passenden, komprimierten Format erzeugen, ohne ihre Barrierefreiheit zu verlieren. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivierung und Löschung veralteter Inhalte | Empfohlen | Die Archivierung und Löschung veralteter Inhalte automatisieren. |

## 6. Frontend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Caching auf Seiten der Nutzenden | Empfohlen | Cache-Header senden, die zu jeder Art von Ressource passen. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Komprimierung der übertragenen Ressourcen | Moderat | Die Komprimierung der Textantworten (gzip, Brotli) aktivieren. |

## 7. Backend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Server-Cache für die am häufigsten verwendeten Daten | Empfohlen | Die am häufigsten angefragten Daten serverseitig in den Cache legen. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Aufbewahrungsfristen der Daten | Empfohlen | Die Aufbewahrungsfristen umsetzen: automatische Löschung oder Archivierung nach Ablauf der Frist. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Information über eine laufende Verarbeitung | Moderat | Den Stand langer Verarbeitungen bereitstellen, damit die Oberfläche die Nutzenden informiert, statt die Anfrage zu wiederholen. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/): Sparsamer Konsensmechanismus | Vorrangig | Bei einer Blockchain einen sparsamen Konsensmechanismus statt Proof of Work wählen. |

## 8. Hosting {id="8-hébergement"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/): Heiße und kalte Daten getrennt gehostet | Moderat | Ab 10 TB die laufenden Daten von Archiven und Backups trennen, auf einem Cold Storage. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Asynchrone Berechnungen und Übertragungen zum richtigen Zeitpunkt | Empfohlen | Asynchrone Verarbeitungen in die Stunden legen, in denen der Strom am CO2-ärmsten ist. |

## 9. Algorithmik {id="9-algorithmie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Trainingsdaten auf das Nötige begrenzt | Vorrangig | Die Trainingsdaten auf das strikt Nötige begrenzen. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Sparsame Inferenzstrategie | Vorrangig | Die Inferenz optimieren: das kleinste Modell, das genügt, Cache der Antworten. |

---

Die Seite [Backend-Entwicklung: Werkzeuge](../../../outils/par-metier/dev-back/) stellt die konkreten Werkzeuge vor, mit denen sich jeder dieser Punkte messen und prüfen lässt.
