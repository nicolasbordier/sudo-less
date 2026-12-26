---
weight: 700
title: "Projektleitung: Kriterien des RGESN"
linkTitle: "Projektleitung"
description: "Die Rolle und die konkreten Maßnahmen der Projektleitung in einem digitalen Ökodesign-Ansatz."
icon: "assignment_ind"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Die Projektleitung trifft die Entscheidungen, von denen der ganze weitere Ansatz abhängt: den Nutzen des Dienstes selbst, die angestrebten Umweltziele und die für das Ökodesign vorgesehenen personellen Mittel. Ohne ihr Engagement im Vorfeld bleiben spätere technische Bemühungen vereinzelt und anfällig.

Die Kriterien sind nach den Themenbereichen des RGESN geordnet. Beginnen Sie mit den **vorrangigen** Kriterien: Sie wiegen beim [Fortschrittsgrad](../../../declaration/#onglets-0-calculer-le-score-davancement) am schwersten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [1.1](../../../rgesn/strategie/1-1_evaluation-utilite/): Bewertung des Nutzens | Vorrangig | Den tatsächlichen Nutzen des Dienstes hinterfragen, bevor seine Entwicklung beginnt, und diese Analyse dokumentieren. |
| [1.2](../../../rgesn/strategie/1-2_cibles-utilisatrices/): Zielgruppen | Vorrangig | Die Zielgruppen und ihre tatsächlichen Bedürfnisse bestimmen, passend zum Umfang des Dienstes. |
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/): Ansprechperson für Ökodesign | Empfohlen | Eine Ansprechperson für Ökodesign benennen, mit der nötigen Zeit und den nötigen Befugnissen. |
| [1.5](../../../rgesn/strategie/1-5_objectifs-environnementaux/): Umweltziele | Vorrangig | Bezifferte Ziele zur Verringerung der Auswirkungen festlegen und den Fortschritt über die Zeit verfolgen. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/): Open-Source-Bemühungen | Empfohlen | Über die Offenlegung des Codes entscheiden, einschließlich der rechtlichen Aspekte (Lizenz). |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/): Anbieter und Umweltauswirkungen | Vorrangig | Umweltanforderungen in den Einkauf und in die Verträge mit den Anbietern aufnehmen. |

## 3. Architektur {id="3-architecture"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Korrekturupdates für Geräte | Vorrangig | Sich auf eine Dauer der Korrekturupdates verpflichten, die der Lebensdauer der angestrebten Endgeräte entspricht. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Trennung von Korrektur- und Funktionsupdates | Moderat | Verlangen, dass sich Patches ohne die Funktionsupdates installieren lassen. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Inkrementelle Updates | Moderat | Inkrementelle Updates verteilen, statt bei jeder Version den gesamten Code zu ersetzen. |

## 4. UX/UI

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/): Keine manipulativen Verfahren (Dark Patterns) | Empfohlen | Manipulative Verfahren aus den Marketing- und Produktzielen ausschließen. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): An Inhalt und Endgerät angepasste Videoauflösung | Vorrangig | Die Auflösung der Videos nach ihrem Inhalt festlegen, statt standardmäßig die höchste zu wählen. |

## 6. Frontend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Maximales Gewicht und Anfragelimit pro Bildschirm | Empfohlen | Das Budget für Gewicht und Anfragen pro Bildschirm zu einer Anforderung an das Produkt machen. |

## 7. Backend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Aufbewahrungsfristen der Daten | Empfohlen | Über die Aufbewahrungsfristen jeder Art von Daten entscheiden. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Information über eine laufende Verarbeitung | Moderat | Verlangen, dass die Nutzenden über eine laufende Verarbeitung mit ihrer geschätzten Dauer informiert werden, damit sie ihre Anfrage nicht wiederholen. |

## 9. Algorithmik {id="9-algorithmie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [9.1](../../../rgesn/algorithmie/9-1_necessite-entrainement/): Notwendigkeit einer Trainingsphase | Vorrangig | Prüfen, dass ein zu trainierendes KI-Modell wirklich nötig ist, bevor das Projekt startet. |
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/): Sparsamste Lernmethode | Vorrangig | Sich für die am wenigsten komplexe Lernmethode entscheiden, die für die Nutzung genügt. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Die Trainingsmenge begrenzen | Vorrangig | Die Trainingsmenge begrenzen, möglichst ausgehend von einem vortrainierten Modell. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/): Häufigkeit des erneuten Trainings der Modelle | Vorrangig | Die Häufigkeit des erneuten Trainings nach dem tatsächlichen Bedarf der Nutzenden festlegen. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Sparsame Inferenzstrategie | Vorrangig | Eine der Nutzung angemessene Inferenzstrategie wählen: das kleinste Modell, das genügt, Cache der Antworten. |

---

Die Seite [Projektleitung: Werkzeuge](../../../outils/par-metier/porteur-de-projet/) stellt die Ressourcen und Leitfäden vor, die bei diesen Entscheidungen helfen.
