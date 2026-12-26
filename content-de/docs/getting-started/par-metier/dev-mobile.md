---
weight: 300
title: "Mobile Entwicklung: Kriterien des RGESN"
linkTitle: "Mobile Entwicklung"
description: "Die Rolle und die konkreten Maßnahmen in der mobilen Entwicklung in einem digitalen Ökodesign-Ansatz."
icon: "smartphone"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Die mobile Entwicklung ist unmittelbar für die Nutzungsdauer der Smartphones und Tablets verantwortlich, auf die der Dienst ausgerichtet ist: Kompatibilität mit alten OS-Versionen, Umgang mit dem Akku und ein Offline-Modus, damit die App bei schlechter Verbindung nicht unbenutzbar wird.

Die Kriterien sind nach den Themenbereichen des RGESN geordnet. Beginnen Sie mit den **vorrangigen** Kriterien: Sie wiegen beim [Fortschrittsgrad](../../../declaration/#onglets-0-calculer-le-score-davancement) am schwersten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Standardisierte und interoperable Technologien | Vorrangig | Eine (leichtere und abwärtskompatible) PWA prüfen, bevor eine native App gewählt wird. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/): Offene APIs für Hardware | Empfohlen | Die APIs der gesteuerten Hardware dokumentieren und öffnen, damit sie sich über das Lebensende des Dienstes hinaus wiederverwenden lässt. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [2.1](../../../rgesn/specifications/2-1_profils-materiels/): Hardwareprofile | Vorrangig | Mit dem Team die Profile der unterstützten Smartphones und Tablets festlegen, die so alt wie möglich sind, und für sie entwickeln. |
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/): Alte Endgeräte | Vorrangig | Die kritischen Funktionen einer nativen App auf einem echten Gerät testen, das vor mindestens 7 Jahren auf den Markt kam, mit der neuesten OS-Version, die es erhält. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Langsame Verbindung oder offline | Empfohlen | Bei den Funktionen, die es erlauben, einen Offline-Modus vorsehen (lokaler Speicher, Warteschlange für die Synchronisierung). |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/): Alte OS- und Browserversionen | Vorrangig | Die Kompatibilität mit 5 Jahre alten Versionen mobiler Betriebssysteme erhalten. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Design- und Code-Review | Empfohlen | Die Umweltauswirkungen in die Kriterien des Code-Reviews aufnehmen: Größe der App, Anfragen, Akku. |

## 3. Architektur {id="3-architecture"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Korrekturupdates für Geräte | Vorrangig | Sicherheitspatches während der gesamten angekündigten Lebensdauer der unterstützten Endgeräte veröffentlichen. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Trennung von Korrektur- und Funktionsupdates | Moderat | Patches getrennt von Funktionsupdates ausliefern, um keine schwerere Version aufzuzwingen. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Inkrementelle Updates | Moderat | Inkrementelle Updates statt der gesamten App verteilen. |

## 4. UX/UI

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Deaktivierung von Autoplay | Vorrangig | Das Autoplay von Videos, Ton und Animationen abschalten. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Kein Endlos-Scrollen | Vorrangig | Das Endlos-Scrollen durch eine Seitennummerierung oder eine Schaltfläche „Mehr anzeigen“ ersetzen. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Native Funktionskomponenten | Moderat | Die nativen Komponenten des Systems statt zusätzlicher Oberflächenbibliotheken verwenden. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Begrenzung der Benachrichtigungen | Vorrangig | Push-Benachrichtigungen auf das Nötige begrenzen und den Nutzenden erlauben, sie zu deaktivieren. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/): Kontrolle der Nutzung und sparsamer Modus | Empfohlen | Den Nutzenden eine Möglichkeit geben, ihre Nutzung zu verfolgen und zu verringern, zum Beispiel einen sparsamen Modus. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Passendes Dateiformat für jedes Bild | Empfohlen | Das Format jedes Bildes wählen: Vektorformat für Icons, AVIF oder WebP für Fotos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Angepasste Komprimierungsstufe für jedes Bild | Empfohlen | Die Komprimierung jedes Bildes nach seinem Inhalt und seinem Anzeigekontext einstellen. |

## 6. Frontend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Maximales Gewicht und Anfragelimit pro Bildschirm | Empfohlen | Ein Budget für Gewicht und Anfragen pro Bildschirm festlegen und bei jeder Version messen. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Caching auf Seiten der Nutzenden | Empfohlen | Antworten und Bilder in der App in den Cache legen. |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): An die Anzeige angepasste Bildabmessungen | Empfohlen | Bilder in den Abmessungen des Bildschirms des Endgeräts herunterladen. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Nur nützliche Ressourcen laden | Empfohlen | Nur die Daten und Ressourcen des angezeigten Bildschirms laden. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Nutzung der Sensoren auf den Bedarf des Dienstes begrenzt | Moderat | GPS, Kamera oder Beschleunigungssensor nur im nötigen Moment und in der nötigen Häufigkeit beanspruchen. |

---

Die Seite [Mobile Entwicklung: Werkzeuge](../../../outils/par-metier/dev-mobile/) stellt die konkreten Werkzeuge vor, mit denen sich jeder dieser Punkte messen und prüfen lässt.
