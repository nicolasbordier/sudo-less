---
weight: 200
title: "Konzeption: Kriterien des RGESN"
linkTitle: "Konzeption"
description: "Die Kriterien des RGESN, die in der Konzeptionsphase eines digitalen Projekts anzuwenden sind."
icon: "draw"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Das RGESN ordnet 69 seiner 78 Kriterien der **Konzeptionsphase** zu: Hier entscheiden sich Architektur, Oberfläche, Inhalte und Hosting. Sie sind unten nach Themenbereichen gruppiert. Die Kriterien 1.3, 1.4 und 1.8 gelten für alle Phasen. Viele werden danach während der [Implementierung](../implementation/) umgesetzt und im [Betrieb](../run/) geprüft.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/): Ansprechperson für Ökodesign | Projektleitung, Leitung CSR/digitale Nachhaltigkeit | Prüfen, dass die Ansprechperson für Ökodesign an den technischen Entscheidungen dieser Phase beteiligt ist. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Ökodesign-Review | Leitung CSR/digitale Nachhaltigkeit, IT-Leitung, Entwicklung | Die Verringerung der Umweltauswirkungen als Kriterium in das Design-Review aufnehmen. |
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/): Datenerhebung | Data Science, Leitung Recht | Nur die Daten erheben, die für den Betrieb des Dienstes unbedingt nötig sind. |
| [1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/): Verschlüsselungsniveau | IT-Sicherheit, Leitung Datenschutz | Die Verschlüsselung genau auf das erforderliche Sicherheitsniveau auslegen, weder zu schwach noch zu stark. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/): Open-Source-Bemühungen | Projektleitung, Leitung Entwicklung, Leitung Recht | Eine passende Open-Source-Lizenz wählen, bevor der Code bereits geschrieben ist. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/): Standardisierte und interoperable Technologien | IT-Leitung, Entwicklung | Interoperable Standardtechnologien proprietären oder geschlossenen Lösungen vorziehen. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/): Offene APIs für Hardware | IT-Leitung, Entwicklung, Systemarchitektur | Dokumentierte und offene APIs für jede vom Dienst gesteuerte Hardware entwerfen. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/): Alte Endgeräte | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung | Die kritischen Funktionen auf einem alten Endgerät testen: ein 7 Jahre altes Gerät bei einer nativen App, ein Endgerät mit einem 10 Jahre alten Prozessor bei einem Webdienst. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Langsame Verbindung oder offline | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung | Den Dienst in 3G und mit 512 kbit/s testen und, wenn möglich, einen Offline-Modus vorsehen. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/): Alte OS- und Browserversionen | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung | Die kritischen Nutzungswege auf 2 Jahre alten Browsern und 5 Jahre alten Betriebssystemen lauffähig machen. |
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/): Anzeigegeräte | Entwicklung, IT-Leitung, Design | Ein Responsive Design nach dem Mobile-First-Prinzip umsetzen, statt die Oberfläche pro Endgerät zu duplizieren. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Design- und Code-Review | Softwarearchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit | Die Verringerung der Auswirkungen jeder Funktion in die Ziele der Design- und Code-Reviews aufnehmen. |
| [2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/): Anbieter und Umweltauswirkungen | Leitung Partnerschaften, Leitung CSR/digitale Nachhaltigkeit, Projektleitung | Von den Anbietern im Einkauf und in den Verträgen einen dokumentierten Ansatz zur Verringerung ihrer Auswirkungen verlangen. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/): Gebrauchsfertige Oberflächenkomponenten | Design, Entwicklung, IT-Leitung | Das Gewicht der Bibliotheken für Oberflächenkomponenten bewerten und nur die verwendeten Elemente laden. |
| [2.10](../../../rgesn/specifications/2-10_services-tiers/): Umweltauswirkungen von Drittanbieterdiensten | Leitung Partnerschaften, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Die Auswirkungen der Drittanbieterdienste (Video, Karte, Reichweitenmessung …) vor der Einbindung bewerten und deren Ansatz prüfen (Kriterien 1.4 und 1.5). |

## 3. Architektur {id="3-architecture"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/): Architektur, Ressourcen und Komponenten mit Ökodesign | Systemarchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit | Frameworks und Komponenten durch Vergleich ihres Fußabdrucks wählen und diese Wahl in der Erklärung dokumentieren. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/): Elastische Architektur und Anpassung der Ressourcen | Systemarchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit | Die Ressourcen automatisch an die tatsächliche Last anpassen: Skalierung, Abschaltung bei Nichtnutzung. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/): Technische Weiterentwicklung der Protokolle | Systemarchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit | Aktuelle Protokolle unterstützen (HTTPS mit TLS 1.3, HTTP/2 oder HTTP/3, IPv6) und sie ohne Neuentwicklung wechseln können. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/): Korrekturupdates für Geräte | Projektleitung, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Korrekturupdates während der gesamten vorgesehenen Lebensdauer der mit dem Dienst verbundenen Geräte und Software gewährleisten. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/): Trennung von Korrektur- und Funktionsupdates | Softwarearchitektur, Projektleitung, Qualitätsmanagement | Patches getrennt von Funktionsupdates ausliefern, damit die Nutzenden ihr Endgerät absichern können, ohne es stärker zu belasten. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/): Inkrementelle Updates | Softwarearchitektur, Projektleitung, Qualitätsmanagement, Leitung CSR/digitale Nachhaltigkeit | Inkrementelle Updates verteilen, statt bei jeder Version den gesamten Code zu ersetzen. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/): Optimierung der Entwicklungs-, Vorproduktions- und Testumgebungen | Systemarchitektur, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Entwicklungs-, Vorproduktions- und Testumgebungen nach Bedarf dimensionieren und abschalten, wenn sie nicht gebraucht werden. |

## 4. UX/UI

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Deaktivierung von Autoplay | Entwicklung, UX/UI-Design, Qualitätsmanagement | Das Autoplay von Videos, Ton und Animationen abschalten. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Kein Endlos-Scrollen | Entwicklung, Design, UX/UI-Design | Das Endlos-Scrollen durch eine Seitennummerierung oder eine Schaltfläche „Mehr anzeigen“ ersetzen. |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/): Optimierung der Nutzungswege | Entwicklung, UX/UI-Design, Qualitätsmanagement | Den Nutzungsweg jeder Hauptfunktion anhand von Nutzertests und Nutzungsstatistiken verkürzen. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/): Entscheidung der Nutzenden über die Aktivierung eines Drittanbieterdienstes | Entwicklung, Qualitätsmanagement, Leitung Datenschutz | Einen Drittanbieterdienst (Video, Karte, soziales Netzwerk …) erst nach einer Aktion der Nutzenden laden. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Native Funktionskomponenten | Entwicklung, Softwarearchitektur | Native Komponenten des Browsers, des Systems oder der Programmiersprache zusätzlichen Bibliotheken vorziehen. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/): Informative Video-, Audio- und animierte Inhalte | Entwicklung, Design | Nur Videos, Töne und Animationen behalten, die eine Information vermitteln. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/): Wahl des sparsamsten Formats | Entwicklung, Design, Qualitätsmanagement | Das sparsamste Format wählen, das den Bedarf deckt: Text statt Bild, Bild statt Video. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/): Begrenzung der heruntergeladenen Schriftarten | Entwicklung, Softwarearchitektur | Die Zahl der heruntergeladenen Schriften begrenzen oder die Systemschriften verwenden. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/): Begrenzung der Serveranfragen bei der Eingabe | Entwicklung, Softwarearchitektur | Die während der Eingabe gesendeten Anfragen begrenzen (Autovervollständigung, Prüfung): Wartezeit, Mindestzahl von Zeichen. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/): Information über das erwartete Eingabeformat | UX/UI-Design, Entwicklung | Das erwartete Eingabeformat angeben und das Formular im Browser prüfen, bevor es abgesendet wird. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Information über erwartete Dateigrößen und -formate | UX/UI-Design, Entwicklung, Softwarearchitektur | Die zulässigen Dateigrößen und -formate vor der Übertragung angeben und im Browser prüfen. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/): Information über Funktionen mit hohen Umweltauswirkungen | UX/UI-Design, Entwicklung, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Die Nutzenden vor der Nutzung auf Funktionen mit hohen Umweltauswirkungen hinweisen. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Begrenzung der Benachrichtigungen | UX/UI-Design, Entwicklung | Benachrichtigungen auf das Nötige begrenzen und den Nutzenden erlauben, sie zu deaktivieren. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/): Keine manipulativen Verfahren (Dark Patterns) | UX/UI-Design, Entwicklung, Leitung Marketing | Manipulative Verfahren entfernen, die zu mehr Konsum drängen: automatisch folgende Wiedergabe, Erinnerungen, falsche Countdowns. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/): Kontrolle der Nutzung und sparsamer Modus | UX/UI-Design, Entwicklung, Leitung CSR/digitale Nachhaltigkeit | Den Nutzenden eine Möglichkeit geben, ihre Nutzung zu verfolgen und zu verringern, zum Beispiel einen sparsamen Modus. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Passendes Dateiformat für jedes Bild | Entwicklung, Softwarearchitektur | Für jedes Bild das passende Format wählen: SVG für Vektorillustrationen, AVIF oder WebP für Fotos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Angepasste Komprimierungsstufe für jedes Bild | Entwicklung, Softwarearchitektur | Die Komprimierung jedes Bildes nach seinem Inhalt und seinem Anzeigekontext einstellen. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): An Inhalt und Endgerät angepasste Videoauflösung | Entwicklung, Softwarearchitektur, Projektleitung | Die Auflösung jedes Videos an seinen Inhalt und an das Endgerät anpassen, das es abspielt. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/): Effiziente und angepasste Videokomprimierung | Entwicklung, Softwarearchitektur | Videos mit variabler Bitrate und einem effizienten Codec (AV1, VP9 oder HEVC) kodieren, mit H.264 als Ausweichformat. |
| [5.5](../../../rgesn/contenus/5-5_ecoute-seule/): Modus „nur anhören“ für Videos | Entwicklung, IT-Leitung | Einen Modus „nur anhören“ anbieten, der nur die Tonspur herunterlädt. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/): Angepasste Komprimierung von Audioinhalten | Entwicklung, IT-Leitung | Audioinhalte nach ihrer Art komprimieren: Sprache oder Musik. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/): Passendes Dateiformat für jedes Dokument | Entwicklung, IT-Leitung | Für jedes Dokument das zur Nutzung passende Format wählen (HTML zum Lesen im Web) und es komprimieren, ohne seine Barrierefreiheit zu verlieren. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/): Archivierung und Löschung veralteter Inhalte | Softwarearchitektur, Data Science, Leitung IT-Sicherheit, Leitung Recht | Eine Strategie für die automatische oder manuelle Archivierung und Löschung veralteter Inhalte festlegen. |

## 6. Frontend

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Maximales Gewicht und Anfragelimit pro Bildschirm | Entwicklung, UX/UI-Design, Produktmanagement | Ein Budget für Gewicht und Anfragen pro Bildschirm festlegen und bei jeder Version prüfen. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Caching auf Seiten der Nutzenden | Systemadministration, Entwicklung, Softwarearchitektur | Alle Inhalte, über die der Dienst die Kontrolle hat, im Browser-Cache ablegen. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Komprimierung der übertragenen Ressourcen | Entwicklung, Systemadministration, Softwarearchitektur | Übertragene Textressourcen komprimieren (gzip, Brotli). |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): An die Anzeige angepasste Bildabmessungen | Entwicklung, UX/UI-Design | Bilder in ihren Anzeigeabmessungen ausliefern, mit mehreren Größen je nach Bildschirm. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Nur nützliche Ressourcen laden | Entwicklung, UX/UI-Design | Nur die für die angezeigte Funktion nützlichen Ressourcen laden und die übrigen verzögern. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Nutzung der Sensoren auf den Bedarf des Dienstes begrenzt | Entwicklung, UX/UI-Design | Sensoren (Standortbestimmung, Kamera, Beschleunigungssensor …) nur dann und nur so oft beanspruchen, wie der Dienst sie braucht. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Statische Ressourcen auf einer einzigen Domain | Systemadministration, Entwicklung, Softwarearchitektur | Statische Ressourcen von der Domain des Dienstes statt von mehreren Drittdomains ausliefern. |

## 7. Backend

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Server-Cache für die am häufigsten verwendeten Daten | Systemadministration, Entwicklung, Softwarearchitektur | Die am häufigsten angefragten Daten serverseitig in den Cache legen. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/): Aufbewahrungsfristen der Daten | Systemadministration, Entwicklung, Produktmanagement, Softwarearchitektur | Für jede Art von Daten eine Aufbewahrungsfrist festlegen und sie danach löschen oder archivieren. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Information über eine laufende Verarbeitung | Entwicklung, Produktmanagement | Die Nutzenden über eine im Hintergrund laufende Verarbeitung informieren, damit sie diese nicht erneut starten. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/): Sparsamer Konsensmechanismus | Entwicklung, Systemadministration, Softwarearchitektur | Bei einer Blockchain einen sparsamen Konsensmechanismus statt Proof of Work wählen. |

## 8. Hosting {id="8-hébergement"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/): Hosting-Anbieter, der sich für die Verringerung seines Fußabdrucks engagiert | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf, Systemadministration | Einen Hosting-Anbieter wählen, der seine Umweltkennzahlen veröffentlicht und sich zu deren Verringerung verpflichtet. |
| [8.2](../../../rgesn/hebergement/8-2_gestion-equipements/): Nachhaltige Verwaltung der Geräte des Hosting-Anbieters | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf | Prüfen, dass der Hosting-Anbieter Regeln für eine nachhaltige Verwaltung seiner Geräte hat: Lebensdauer, Wiederverwendung, Lebensende. |
| [8.3](../../../rgesn/hebergement/8-3_pue/): PUE des Hostings | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf | Ein Hosting wählen, dessen tatsächlicher PUE unter 1,5 liegt. |
| [8.4](../../../rgesn/hebergement/8-4_wue/): WUE des Hostings | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf | Ein Hosting wählen, das seinen Wasserverbrauch verfolgt und verringert (WUE, Ziel von 0,4 L/kWh). |
| [8.5](../../../rgesn/hebergement/8-5_electricite-renouvelable/): Strom aus erneuerbaren Quellen | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf | Prüfen, dass der Strom des Hosting-Anbieters dokumentiert und überwiegend erneuerbar ist, mit Nachweisen. |
| [8.6](../../../rgesn/hebergement/8-6_localisation/): Standort des Hostings | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Logistik | Den Dienst in einem Land hosten, dessen Strom weniger als 100 g CO2e/kWh verursacht, passend zum Standort seiner Nutzenden. |
| [8.7](../../../rgesn/hebergement/8-7_chaleur-fatale/): Behandlung der von den Servern erzeugten Wärme | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit | Einen Hosting-Anbieter bevorzugen, der die Wärme seiner Server zurückgewinnt oder dessen tatsächlicher PUE unter 1,3 liegt. |
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/): Heiße und kalte Daten getrennt gehostet | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Datenbankarchitektur | Ab 10 TB die laufenden Daten von Archiven und Backups trennen, auf einem Cold Storage. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/): Duplizierung der Daten nach Bedarf | Leitung Hosting, Speichertechnik, Leitung IT-Sicherheit, Systemarchitektur/-technik | Daten nur entsprechend einem an den Bedarf angepassten Service-Level (SLA) duplizieren. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/): Asynchrone Berechnungen und Übertragungen zum richtigen Zeitpunkt | Leitung Programmierung, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Asynchrone Berechnungen und Übertragungen in die Stunden verschieben, in denen der Strom am CO2-ärmsten und die Netze am wenigsten ausgelastet sind. |

## 9. Algorithmik {id="9-algorithmie"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/): Sparsamste Lernmethode | Projektleitung, Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Die am wenigsten komplexe Lernmethode wählen, die für die tatsächliche Nutzung genügt. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Die Trainingsmenge begrenzen | Projektleitung, Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Die Trainingsmenge begrenzen, möglichst ausgehend von einem vortrainierten Modell. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Trainingsdaten auf das Nötige begrenzt | Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit, Leitung Datenschutz, Entwicklung | Die Trainingsdaten auf das strikt Nötige begrenzen. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/): Häufigkeit des erneuten Trainings der Modelle | Projektleitung, Data Science, Produktmarketing | Die Modelle so oft erneut trainieren, wie es der Bedarf rechtfertigt, nicht aus Gewohnheit. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/): Komprimierung der Modelle | Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Die Modelle komprimieren: Quantisierung, Pruning, Destillation. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/): Sparsame Inferenzstrategie | Projektleitung, Data Science, Entwicklung | Die Inferenz optimieren: das kleinste Modell, das genügt, Cache der Antworten. |

---

Die Seite [Konzeption: Werkzeuge](../../../outils/par-phase-projet/conception/) stellt die konkreten Werkzeuge vor, die sich in dieser Phase nutzen lassen.
