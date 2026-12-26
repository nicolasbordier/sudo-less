---
weight: 500
title: "Architektur: Kriterien des RGESN"
linkTitle: "Architektur"
description: "Die Rolle und die konkreten Maßnahmen in der Softwarearchitektur in einem digitalen Ökodesign-Ansatz."
icon: "account_tree"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Die Architektur legt die technischen Grundlagen (Wahl der Komponenten, Dimensionierung, Offenheit der Schnittstellen), die alle späteren Entscheidungen des Entwicklungsteams bestimmen: Sie nachträglich zu korrigieren, ist weit teurer, als sie von Anfang an richtig festzulegen.

Die Kriterien sind nach den Themenbereichen des RGESN geordnet. Beginnen Sie mit den **vorrangigen** Kriterien: Sie wiegen beim [Fortschrittsgrad](../../../declaration/#onglets-0-calculer-le-score-davancement) am schwersten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Standardisierte und interoperable Technologien | Vorrangig | Interoperable Standardtechnologien statt proprietärer oder geschlossener Lösungen wählen. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/): Offene APIs für Hardware | Empfohlen | Dokumentierte und offene APIs für jede vom Dienst gesteuerte Hardware entwerfen. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Design- und Code-Review | Empfohlen | Die Verringerung der Auswirkungen jeder Funktion in die Ziele der Design-Reviews aufnehmen. |
| [2.7](../../../rgesn/specifications/2-7_maintenance-decommissionnement/): Wartung und Stilllegung | Vorrangig | Schon bei der Konzeption Wartung und Stilllegung des Dienstes vorsehen: Bestandsliste, regelmäßiges Review, Entfernen dessen, was nicht mehr gebraucht wird. |
| [2.10](../../../rgesn/specifications/2-10_services-tiers/): Umweltauswirkungen von Drittanbieterdiensten | Vorrangig | Die Auswirkungen der Drittanbieterdienste (Video, Karte, Reichweitenmessung …) vor der Einbindung bewerten und deren Ansatz prüfen (Kriterien 1.4 und 1.5). |

## 3. Architektur {id="3-architecture"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/): Architektur, Ressourcen und Komponenten mit Ökodesign | Vorrangig | Frameworks und Komponenten durch Vergleich ihres Fußabdrucks wählen und diese Wahl in der Erklärung dokumentieren. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Elastische Architektur und Anpassung der Ressourcen | Empfohlen | Die Ressourcen automatisch an die tatsächliche Last anpassen: Skalierung, Abschaltung bei Nichtnutzung. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/): Technische Weiterentwicklung der Protokolle | Moderat | Aktuelle Protokolle unterstützen (HTTPS mit TLS 1.3, HTTP/2 oder HTTP/3, IPv6) und sie ohne Neuentwicklung wechseln können. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Korrekturupdates für Geräte | Vorrangig | Korrekturupdates während der gesamten vorgesehenen Lebensdauer der mit dem Dienst verbundenen Geräte und Software gewährleisten. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Trennung von Korrektur- und Funktionsupdates | Moderat | Patches getrennt von Funktionsupdates ausliefern, damit die Nutzenden ihr Endgerät absichern können, ohne es stärker zu belasten. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Inkrementelle Updates | Moderat | Inkrementelle Updates verteilen, statt bei jeder Version den gesamten Code zu ersetzen. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/): Optimierung der Entwicklungs-, Vorproduktions- und Testumgebungen | Moderat | Entwicklungs-, Vorproduktions- und Testumgebungen nach Bedarf dimensionieren und abschalten, wenn sie nicht gebraucht werden. |

## 4. UX/UI

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Native Funktionskomponenten | Moderat | Native Komponenten des Browsers, des Systems oder der Programmiersprache zusätzlichen Bibliotheken vorziehen. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/): Begrenzung der heruntergeladenen Schriftarten | Moderat | Die heruntergeladenen Schriften auf höchstens zwei Familien und vier Varianten begrenzen oder bei den Systemschriften bleiben. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/): Begrenzung der Serveranfragen bei der Eingabe | Moderat | Die Eingabe so gestalten, dass sie die Anfragen an den Server begrenzt: eingeschränkte Autovervollständigung, Prüfungen im Browser, wenn möglich. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Information über erwartete Dateigrößen und -formate | Moderat | Die Prüfung von Größe und Format der Dateien im Browser vor der Übertragung vorsehen, zusätzlich zur serverseitigen Grenze. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/): Information über Funktionen mit hohen Umweltauswirkungen | Empfohlen | Funktionen mit hohen Auswirkungen ermitteln (Export, Video in hoher Qualität, lange Verarbeitung) und die Information der Nutzenden vor der Nutzung vorsehen. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Passendes Dateiformat für jedes Bild | Empfohlen | Eine Veröffentlichungskette vorsehen, die jedes Bild in das passende Format umwandelt (SVG, AVIF oder WebP). |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Angepasste Komprimierungsstufe für jedes Bild | Empfohlen | In der Veröffentlichungskette für jedes Bild eine Komprimierung vorsehen, die zu seinem Inhalt passt. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): An Inhalt und Endgerät angepasste Videoauflösung | Vorrangig | Für jedes Video mehrere Auflösungen, eine Standardauflösung in Standardqualität und einen sparsamen Modus vorsehen. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/): Effiziente und angepasste Videokomprimierung | Vorrangig | Eine Videokodierung mit variabler Bitrate und einem effizienten Codec (AV1, VP9 oder HEVC) wählen, mit H.264 als Ausweichformat. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivierung und Löschung veralteter Inhalte | Empfohlen | Eine Strategie für die automatische oder manuelle Archivierung und Löschung veralteter Inhalte festlegen. |

## 6. Frontend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Caching auf Seiten der Nutzenden | Empfohlen | Die Cache-Strategie (Browser, CDN) für alle Ressourcen entwerfen, über die der Dienst die Kontrolle hat. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Komprimierung der übertragenen Ressourcen | Moderat | Die Komprimierung der Textressourcen (gzip, Brotli) und die Minifizierung der Skripte in der Auslieferungskette vorsehen. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Statische Ressourcen auf einer einzigen Domain | Moderat | Statische Ressourcen von der Domain des Dienstes statt von mehreren Drittdomains ausliefern. |

## 7. Backend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Server-Cache für die am häufigsten verwendeten Daten | Empfohlen | Die am häufigsten angefragten Daten serverseitig in den Cache legen. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Aufbewahrungsfristen der Daten | Empfohlen | Für jede Art von Daten eine Aufbewahrungsfrist festlegen und sie danach löschen oder archivieren. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/): Sparsamer Konsensmechanismus | Vorrangig | Bei einer Blockchain einen sparsamen Konsensmechanismus statt Proof of Work wählen. |

## 8. Hosting {id="8-hébergement"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/): Heiße und kalte Daten getrennt gehostet | Moderat | Ab 10 TB die laufenden Daten von Archiven und Backups trennen, auf einem Cold Storage. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/): Duplizierung der Daten nach Bedarf | Empfohlen | Daten nur entsprechend einem an den Bedarf angepassten Service-Level (SLA) duplizieren. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Asynchrone Berechnungen und Übertragungen zum richtigen Zeitpunkt | Empfohlen | Asynchrone Berechnungen und Übertragungen in die Stunden verschieben, in denen der Strom am CO2-ärmsten und die Netze am wenigsten ausgelastet sind. |

## 9. Algorithmik {id="9-algorithmie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/): Sparsamste Lernmethode | Vorrangig | Die am wenigsten komplexe Lernmethode wählen, die für die tatsächliche Nutzung genügt. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Die Trainingsmenge begrenzen | Vorrangig | Die Trainingsmenge begrenzen, möglichst ausgehend von einem vortrainierten Modell. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Trainingsdaten auf das Nötige begrenzt | Vorrangig | Vorhandene Daten vor jeder neuen Erhebung wiederverwenden und den Speicher der Trainingsdaten auf das strikt Nötige auslegen. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/): Komprimierung der Modelle | Empfohlen | Die Modelle komprimieren: Quantisierung, Pruning, Destillation. |

---

Die Seite [Architektur: Werkzeuge](../../../outils/par-metier/architecte/) stellt die konkreten Werkzeuge vor, mit denen sich jeder dieser Punkte messen und prüfen lässt.
