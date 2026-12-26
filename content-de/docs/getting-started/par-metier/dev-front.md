---
weight: 100
title: "Frontend-Entwicklung: Kriterien des RGESN"
linkTitle: "Frontend-Entwicklung"
description: "Die Rolle und die konkreten Maßnahmen in der Frontend-Entwicklung in einem digitalen Ökodesign-Ansatz."
icon: "code"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Die Frontend-Entwicklung setzt die Entscheidungen der Konzeption in Code um: Auf dieser Ebene entscheiden sich die meisten Kriterien zur Kompatibilität (alte Endgeräte, alte Browserversionen, schlechte Verbindungen) und das tatsächliche Gewicht, das an das Endgerät der Nutzenden gesendet wird.

Die Kriterien sind nach den Themenbereichen des RGESN geordnet. Beginnen Sie mit den **vorrangigen** Kriterien: Sie wiegen beim [Fortschrittsgrad](../../../declaration/#onglets-0-calculer-le-score-davancement) am schwersten.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Ökodesign-Review | Vorrangig | Die Verringerung der Umweltauswirkungen als Kriterium in das Code-Review aufnehmen, gleichrangig mit Qualität und Sicherheit. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Standardisierte und interoperable Technologien | Vorrangig | Interoperable Standard-Webtechnologien proprietären oder an eine geschlossene Umgebung gebundenen Lösungen vorziehen. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [2.1](../../../rgesn/specifications/2-1_profils-materiels/): Hardwareprofile | Vorrangig | Für die im Dienst festgelegten Hardwareprofile entwickeln, die so alt wie möglich sind, ohne die Ressourcen der neuesten Generation vorauszusetzen. |
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/): Alte Endgeräte | Vorrangig | Die kritischen Funktionen auf einem Endgerät mit einem Prozessor testen, der vor mindestens 10 Jahren auf den Markt kam. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Langsame Verbindung oder offline | Empfohlen | Das übertragene Gewicht und die Zahl der Anfragen verringern; mit einer auf 512 kbit/s begrenzten Datenrate und in 3G testen. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/): Alte OS- und Browserversionen | Vorrangig | Einen ausdrücklichen Kompatibilitätsbereich angeben (Browserslist) und ihn in der CI durchsetzen. |
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/): Anzeigegeräte | Vorrangig | Ein Responsive Design nach dem Mobile-First-Prinzip umsetzen, statt die Oberfläche pro Endgerät zu duplizieren. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Design- und Code-Review | Empfohlen | Die Umweltauswirkungen in die Kriterien des Code-Reviews aufnehmen: hinzugefügtes Gewicht, Anfragen, Abhängigkeiten. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/): Gebrauchsfertige Oberflächenkomponenten | Moderat | Nur die verwendeten Komponenten der Oberflächenbibliothek importieren und ungenutztes CSS und JavaScript entfernen. |

## 4. UX/UI

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Deaktivierung von Autoplay | Vorrangig | Das Autoplay von Videos, Ton und Animationen abschalten. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Kein Endlos-Scrollen | Vorrangig | Das Endlos-Scrollen durch eine Seitennummerierung oder eine Schaltfläche „Mehr anzeigen“ ersetzen. |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/): Optimierung der Nutzungswege | Empfohlen | Kurze Nutzungswege für die Hauptfunktionen umsetzen und den Code der Funktionen entfernen, die laut Statistik ungenutzt sind. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/): Entscheidung der Nutzenden über die Aktivierung eines Drittanbieterdienstes | Empfohlen | Einbindungen Dritter (Video, Karte, soziales Netzwerk) durch eine Fassade ersetzen, die beim Klick lädt. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Native Funktionskomponenten | Moderat | Native Komponenten des Browsers, des Systems oder der Programmiersprache zusätzlichen Bibliotheken vorziehen. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/): Informative Video-, Audio- und animierte Inhalte | Empfohlen | Keine rein dekorativen Videos, Töne oder Animationen einbinden. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/): Wahl des sparsamsten Formats | Moderat | Das leichteste Format anbieten, das den Bedarf deckt: Text statt Bild, Bild statt Video. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/): Begrenzung der heruntergeladenen Schriftarten | Moderat | Die Zahl der heruntergeladenen Schriften begrenzen oder die Systemschriften verwenden. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/): Begrenzung der Serveranfragen bei der Eingabe | Moderat | Anfragen der Autovervollständigung verzögern (Wartezeit, Mindestzahl von Zeichen) und ihre Antworten in den Cache legen. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/): Information über das erwartete Eingabeformat | Moderat | Das erwartete Format angeben und das Formular vor dem Absenden im Browser prüfen (HTML-Attribute). |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Information über erwartete Dateigrößen und -formate | Moderat | Die zulässige Größe und die zulässigen Formate anzeigen und die Datei vor der Übertragung im Browser prüfen. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/): Information über Funktionen mit hohen Umweltauswirkungen | Empfohlen | Die Nutzenden vor der Nutzung auf Funktionen mit hohen Umweltauswirkungen hinweisen. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Begrenzung der Benachrichtigungen | Vorrangig | Benachrichtigungen auf das Nötige begrenzen und den Nutzenden erlauben, sie zu deaktivieren. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/): Keine manipulativen Verfahren (Dark Patterns) | Empfohlen | Keine manipulativen Verfahren umsetzen (automatisch folgende Wiedergabe, falsche Countdowns, versteckte Abmeldung) und auf verlangte hinweisen. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/): Kontrolle der Nutzung und sparsamer Modus | Empfohlen | Den Nutzenden eine Möglichkeit geben, ihre Nutzung zu verfolgen und zu verringern, zum Beispiel einen sparsamen Modus. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Passendes Dateiformat für jedes Bild | Empfohlen | Für jedes Bild das passende Format wählen: SVG für Vektorillustrationen, AVIF oder WebP für Fotos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Angepasste Komprimierungsstufe für jedes Bild | Empfohlen | Die Komprimierung jedes Bildes nach seinem Inhalt und seinem Anzeigekontext einstellen. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): An Inhalt und Endgerät angepasste Videoauflösung | Vorrangig | Jedes Video in mehreren Auflösungen anbieten und den Player nach Bildschirm und Verbindung wählen lassen. |
| [5.5](../../../rgesn/contenus/5-5_ecoute-seule/): Modus „nur anhören“ für Videos | Vorrangig | Im Player einen Modus „nur anhören“ anbieten, der nur die Tonspur herunterlädt. |

## 6. Frontend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Maximales Gewicht und Anfragelimit pro Bildschirm | Empfohlen | Ein Budget für Gewicht und Anfragen pro Bildschirm festlegen und in der Continuous Integration prüfen. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Caching auf Seiten der Nutzenden | Empfohlen | Das Caching der Ressourcen konfigurieren: Cache-Control-Header, versionierte Dateinamen. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Komprimierung der übertragenen Ressourcen | Moderat | Prüfen, dass Textressourcen komprimiert (gzip, Brotli) ausgeliefert werden. |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): An die Anzeige angepasste Bildabmessungen | Empfohlen | Bilder in ihren Anzeigeabmessungen ausliefern, mit den Attributen srcset und sizes. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Nur nützliche Ressourcen laden | Empfohlen | Bilder, Skripte und Inhalte bei Bedarf laden, wenn sie außerhalb des Bildschirms liegen oder zu einer Interaktion gehören. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Nutzung der Sensoren auf den Bedarf des Dienstes begrenzt | Moderat | Sensoren (Standortbestimmung, Kamera, Beschleunigungssensor …) nur dann und nur so oft beanspruchen, wie der Dienst sie braucht. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Statische Ressourcen auf einer einzigen Domain | Moderat | Schriften, Skripte und Stile auf der Domain des Dienstes statt auf CDNs Dritter hosten. |

## 7. Backend

| Kriterium | Priorität | Was zu tun ist |
|---|---|---|
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Information über eine laufende Verarbeitung | Moderat | Den Stand einer laufenden Verarbeitung anzeigen, damit die Nutzenden ihre Anfrage nicht wiederholen. |

---

Die Seite [Frontend-Entwicklung: Werkzeuge](../../../outils/par-metier/dev-front/) stellt die konkreten Werkzeuge vor, mit denen sich jeder dieser Punkte messen und prüfen lässt.
