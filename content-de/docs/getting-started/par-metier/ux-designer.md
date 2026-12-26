---
weight: 400
title: "UX-Design: Kriterien des RGESN"
linkTitle: "UX-Design"
description: "Die Rolle und die konkreten Maßnahmen im UX-Design in einem digitalen Ökodesign-Ansatz."
icon: "palette"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Ein großer Teil der Umweltauswirkungen eines digitalen Dienstes entscheidet sich vor der ersten Codezeile: wenn das UX-Design den Bedarf hinterfragt, den Funktionsumfang absteckt und die ersten Entscheidungen zur Oberfläche trifft. In dieser Phase kostet eine Vereinfachung am wenigsten.

Die Kriterien sind nach den Themenbereichen des RGESN geordnet. Beginnen Sie mit den **vorrangigen** Kriterien: Sie wiegen beim [Fortschrittsgrad](../../../declaration/#onglets-0-calculer-le-score-davancement) am schwersten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [1.1](../../../rgesn/strategie/1-1_evaluation-utilite/): Bewertung des Nutzens | Vorrangig | Den tatsächlichen Nutzen des Dienstes und jeder Funktion hinterfragen, bevor eine Lösung entworfen wird. |
| [1.2](../../../rgesn/strategie/1-2_cibles-utilisatrices/): Zielgruppen | Vorrangig | Die Zielgruppen, ihre tatsächlichen Bedürfnisse und die Geräte bestimmen, die sie wirklich verwenden. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/): Anzeigegeräte | Vorrangig | Nach dem Mobile-First-Prinzip gestalten, mit einer responsiven Oberfläche statt einer Variante pro Endgerät. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/): Gebrauchsfertige Oberflächenkomponenten | Moderat | Ein leichtes Designsystem wählen oder entwerfen und nur dessen nötige Komponenten verwenden. |

## 4. UX/UI

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Deaktivierung von Autoplay | Vorrangig | Das Autoplay von Videos, Ton und Animationen abschalten. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Kein Endlos-Scrollen | Vorrangig | Das Endlos-Scrollen durch eine Seitennummerierung oder eine Schaltfläche „Mehr anzeigen“ ersetzen. |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/): Optimierung der Nutzungswege | Empfohlen | Den Nutzungsweg jeder Hauptfunktion anhand von Nutzertests verkürzen. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/): Entscheidung der Nutzenden über die Aktivierung eines Drittanbieterdienstes | Empfohlen | Einen Drittanbieterdienst (Video, Karte, soziales Netzwerk …) erst nach einer Aktion der Nutzenden laden. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/): Informative Video-, Audio- und animierte Inhalte | Empfohlen | Nur Videos, Töne und Animationen behalten, die eine Information vermitteln. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/): Wahl des sparsamsten Formats | Moderat | Das sparsamste Format wählen, das den Bedarf deckt: Text statt Bild, Bild statt Video. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/): Information über das erwartete Eingabeformat | Moderat | Das erwartete Eingabeformat angeben und das Formular im Browser prüfen, bevor es abgesendet wird. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Information über erwartete Dateigrößen und -formate | Moderat | Die zulässigen Dateigrößen und -formate vor der Übertragung angeben und im Browser prüfen. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/): Information über Funktionen mit hohen Umweltauswirkungen | Empfohlen | Die Nutzenden vor der Nutzung auf Funktionen mit hohen Umweltauswirkungen hinweisen. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Begrenzung der Benachrichtigungen | Vorrangig | Benachrichtigungen auf das Nötige begrenzen und den Nutzenden erlauben, sie zu deaktivieren. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/): Keine manipulativen Verfahren (Dark Patterns) | Empfohlen | Manipulative Verfahren entfernen, die zu mehr Konsum drängen: automatisch folgende Wiedergabe, Erinnerungen, falsche Countdowns. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/): Kontrolle der Nutzung und sparsamer Modus | Empfohlen | Den Nutzenden eine Möglichkeit geben, ihre Nutzung zu verfolgen und zu verringern, zum Beispiel einen sparsamen Modus. |

## 6. Frontend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Maximales Gewicht und Anfragelimit pro Bildschirm | Empfohlen | Schon beim Mockup ein Budget für Gewicht und Anfragen pro Bildschirm festlegen. |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): An die Anzeige angepasste Bildabmessungen | Empfohlen | Die Anzeigeabmessungen der Bilder vorsehen, damit sie in der richtigen Größe erzeugt werden. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Nur nützliche Ressourcen laden | Empfohlen | Bildschirme entwerfen, die nur das Nützliche anzeigen, und den Rest bei Bedarf. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Nutzung der Sensoren auf den Bedarf des Dienstes begrenzt | Moderat | Den Zugriff auf die Sensoren erst dann anfragen, wenn die Funktion ihn braucht. |

---

Die Seite [UX-Design: Werkzeuge](../../../outils/par-metier/ux-designer/) stellt die konkreten Werkzeuge vor, die diese Entscheidungen schon in der Konzeptionsphase unterstützen.
