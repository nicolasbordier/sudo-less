---
weight: 300
title: "Implementierung: Kriterien des RGESN"
linkTitle: "Implementierung"
description: "Die Kriterien des RGESN, die in der Implementierungsphase eines digitalen Projekts anzuwenden sind."
icon: "code_blocks"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

Das RGESN ordnet der **Implementierungsphase** kein Kriterium zu, abgesehen von den Kriterien 1.3, 1.4 und 1.8, die für alle Phasen gelten: Fast alle übrigen ordnet es der Konzeption zu, in der über sie entschieden wird. Viele werden jedoch im Laufe der Entwicklung umgesetzt und geprüft. Diese Seite fasst sie zusammen und gibt an, was in dieser Phase zu tun ist; die offizielle Phase jedes Kriteriums steht weiterhin in seinem Merkblatt.

## 1. Strategie {id="1-stratégie"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/): Ansprechperson für Ökodesign | Projektleitung, Leitung CSR/digitale Nachhaltigkeit | Sicherstellen, dass die Ansprechperson für Ökodesign an den Entscheidungen zur Implementierung beteiligt bleibt, nicht nur an der anfänglichen Planung. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/): Ökodesign-Review | Leitung CSR/digitale Nachhaltigkeit, IT-Leitung, Entwicklung | Die Verringerung der Umweltauswirkungen fortlaufend als Kriterium in das Code-Review aufnehmen. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/): Open-Source-Bemühungen | Projektleitung, Leitung Entwicklung, Leitung Recht | Den Code im Laufe der Entwicklung veröffentlichen statt auf einmal am Ende. |

## 2. Spezifikationen {id="2-spécifications"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/): Alte Endgeräte | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung | Die kritischen Funktionen vor jeder wichtigen Version auf einem alten Endgerät testen. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/): Langsame Verbindung oder offline | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung | Jede Version in 3G und mit 512 kbit/s testen, mit der Drosselung des Browsers oder des Emulators. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/): Alte OS- und Browserversionen | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung | Den angestrebten Bereich von Browsern und Betriebssystemen in der Continuous Integration durchsetzen (zum Beispiel mit Browserslist). |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/): Design- und Code-Review | Softwarearchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit | Die Umweltauswirkungen zu einem Kriterium jedes Code-Reviews machen. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/): Gebrauchsfertige Oberflächenkomponenten | Design, Entwicklung, IT-Leitung | Nur die verwendeten Komponenten importieren und ungenutztes CSS und JavaScript entfernen. |

## 4. UX/UI

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/): Deaktivierung von Autoplay | Entwicklung, UX/UI-Design, Qualitätsmanagement | Das Autoplay von Videos, Ton und Animationen abschalten. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/): Kein Endlos-Scrollen | Entwicklung, Design, UX/UI-Design | Das Endlos-Scrollen durch eine Seitennummerierung oder eine Schaltfläche „Mehr anzeigen“ ersetzen. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/): Entscheidung der Nutzenden über die Aktivierung eines Drittanbieterdienstes | Entwicklung, Qualitätsmanagement, Leitung Datenschutz | Einbindungen Dritter (Video, Karte, soziales Netzwerk) durch eine Fassade ersetzen, die beim Klick lädt. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/): Native Funktionskomponenten | Entwicklung, Softwarearchitektur | Native Komponenten des Browsers, des Systems oder der Programmiersprache zusätzlichen Bibliotheken vorziehen. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/): Begrenzung der heruntergeladenen Schriftarten | Entwicklung, Softwarearchitektur | Die Zahl der heruntergeladenen Schriften begrenzen oder die Systemschriften verwenden. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/): Begrenzung der Serveranfragen bei der Eingabe | Entwicklung, Softwarearchitektur | Anfragen der Autovervollständigung verzögern (Wartezeit, Mindestzahl von Zeichen) und ihre Antworten in den Cache legen. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/): Information über das erwartete Eingabeformat | UX/UI-Design, Entwicklung | Formulare vor dem Absenden im Browser prüfen (HTML-Attribute). |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/): Information über erwartete Dateigrößen und -formate | UX/UI-Design, Entwicklung, Softwarearchitektur | Größe und Format der Dateien vor der Übertragung im Browser prüfen. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/): Begrenzung der Benachrichtigungen | UX/UI-Design, Entwicklung | Benachrichtigungen auf das Nötige begrenzen und den Nutzenden erlauben, sie zu deaktivieren. |

## 5. Inhalte {id="5-contenus"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/): Passendes Dateiformat für jedes Bild | Entwicklung, Softwarearchitektur | Jedes Bild in das passende Format umwandeln, vorzugsweise automatisch bei der Veröffentlichung. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/): Angepasste Komprimierungsstufe für jedes Bild | Entwicklung, Softwarearchitektur | Die Komprimierung jedes Bildes einstellen und in der Veröffentlichungskette automatisieren. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/): An Inhalt und Endgerät angepasste Videoauflösung | Entwicklung, Softwarearchitektur, Projektleitung | Jedes Video in den nützlichen Auflösungen erzeugen, nicht über das hinaus, was der Inhalt verlangt. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/): Effiziente und angepasste Videokomprimierung | Entwicklung, Softwarearchitektur | Videos mit variabler Bitrate und einem effizienten Codec (AV1, VP9 oder HEVC) kodieren, mit H.264 als Ausweichformat. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/): Angepasste Komprimierung von Audioinhalten | Entwicklung, IT-Leitung | Audioinhalte nach ihrer Art komprimieren: Sprache oder Musik. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/): Passendes Dateiformat für jedes Dokument | Entwicklung, IT-Leitung | Dokumente an der Quelle komprimieren, ohne ihre Barrierefreiheit zu verlieren. |

## 6. Frontend

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/): Maximales Gewicht und Anfragelimit pro Bildschirm | Entwicklung, UX/UI-Design, Produktmanagement | Das Budget für Gewicht und Anfragen jedes Bildschirms in der Continuous Integration prüfen. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/): Caching auf Seiten der Nutzenden | Systemadministration, Entwicklung, Softwarearchitektur | Das Caching der Ressourcen konfigurieren: Cache-Control-Header, versionierte Dateinamen. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/): Komprimierung der übertragenen Ressourcen | Entwicklung, Systemadministration, Softwarearchitektur | Prüfen, dass Textressourcen komprimiert (gzip, Brotli) ausgeliefert werden. |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/): An die Anzeige angepasste Bildabmessungen | Entwicklung, UX/UI-Design | Bilder in ihren Anzeigeabmessungen ausliefern, mit den Attributen srcset und sizes. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/): Nur nützliche Ressourcen laden | Entwicklung, UX/UI-Design | Bilder, Skripte und Inhalte bei Bedarf laden, wenn sie außerhalb des Bildschirms liegen oder zu einer Interaktion gehören. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/): Nutzung der Sensoren auf den Bedarf des Dienstes begrenzt | Entwicklung, UX/UI-Design | Sensoren (Standortbestimmung, Kamera, Beschleunigungssensor …) nur dann und nur so oft beanspruchen, wie der Dienst sie braucht. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/): Statische Ressourcen auf einer einzigen Domain | Systemadministration, Entwicklung, Softwarearchitektur | Schriften, Skripte und Stile auf der Domain des Dienstes statt auf CDNs Dritter hosten. |

## 7. Backend

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/): Server-Cache für die am häufigsten verwendeten Daten | Systemadministration, Entwicklung, Softwarearchitektur | Die am häufigsten angefragten Daten serverseitig in den Cache legen. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/): Information über eine laufende Verarbeitung | Entwicklung, Produktmanagement | Den Stand langer Verarbeitungen anzeigen, damit die Nutzenden ihre Anfrage nicht wiederholen. |

## 9. Algorithmik {id="9-algorithmie"}

| Kriterium | Betroffene Rollen | Was zu tun ist |
|---|---|---|
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/): Die Trainingsmenge begrenzen | Projektleitung, Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Die Trainingsmenge begrenzen, möglichst ausgehend von einem vortrainierten Modell. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/): Trainingsdaten auf das Nötige begrenzt | Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit, Leitung Datenschutz, Entwicklung | Die Trainingsdaten auf das strikt Nötige begrenzen. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/): Komprimierung der Modelle | Data Science, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit | Die Modelle komprimieren: Quantisierung, Pruning, Destillation. |

---

Die Seite [Implementierung: Werkzeuge](../../../outils/par-phase-projet/implementation/) stellt die konkreten Werkzeuge vor, die für diese Phase bereits dokumentiert sind (laufende Messung der Auswirkungen, Performance-Budgets in der CI).
