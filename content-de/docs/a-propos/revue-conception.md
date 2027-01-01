---
weight: 350
title: "Design-Review der Website"
description: "Design-Review von sudo-less.dev: der Wirkungsbaum jeder Funktion nach Stufe 1 der Methode Empreinte Projet der ADEME (RGESN-Kriterium 2.6), der Vergleich der Architektur mit den anderen möglichen Optionen (Kriterium 3.1) und das Protokoll der Nutzertests zu den Nutzungswegen (Kriterium 4.3)."
icon: "rate_review"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

Diese Seite ist das Design-Review von **sudo-less.dev**, das Kriterium [2.6](../../rgesn/specifications/2-6_revue-conception-code/) des RGESN verlangt. Für jede Funktion beschreibt sie die ökologischen Folgen der Website gegenüber einem Szenario ohne die Website und dann die getroffene Entscheidung. Sie folgt der qualitativen Stufe 1 der Methode [Empreinte Projet](https://base-empreinte.ademe.fr/empreinte-projet) der ADEME (auf Französisch). Danach vergleicht sie die Architektur und die Komponenten der Website mit den anderen möglichen Optionen, wie es Kriterium [3.1](../../rgesn/architecture/3-1_architecture-composants/) verlangt, und beschreibt schließlich, wie die Nutzungswege mit Nutzenden getestet werden (Kriterium [4.3](../../rgesn/ux-ui/4-3_parcours-navigation/)).

| | |
|---|---|
| **Datum** | 31. Oktober 2026; Architekturvergleich und Protokoll der Nutzertests am 1. November 2026; Startseite und Dunkelmodus am 31. Dezember 2026 überarbeitet, Markdown-Fassung der Merkblätter am selben Tag hinzugefügt |
| **Durchgeführt von** | Der für die Pflege der Website zuständigen Person |
| **Nächstes Review** | Bei jeder neuen Funktion, spätestens im Oktober 2027 |

Der Baum ist als Liste statt als Diagramm dargestellt: Ein Diagramm würde eine weitere JavaScript-Bibliothek erfordern.

---

## Referenzszenario {id="scénario-de-référence"}

Ohne sudo-less geht ein Team, das das RGESN anwendet, von der PDF-Datei des Referenzrahmens (131 Seiten, 4,18 MB) oder von seinen Seiten zu den einzelnen Kriterien aus. Danach sucht es selbst, Website für Website, die ergänzenden Referenzrahmen (GR491, RWEB, W3C …), die Werkzeuge und echte Beispiele.

---

## Wirkungsbaum {id="arbre-des-conséquences"}

### 1. RGESN-Merkblätter {id="1-fiches-rgesn"}

- **Direkte Folgen**
  - Jedes Merkblatt überträgt rund 100 KB (HTML, CSS, JavaScript und Icon-Schrift), ausgeliefert von einem CDN, ohne Berechnung auf einem Server.
  - Jede Veröffentlichung erzeugt die Website auf GitHub Actions neu.
- **Indirekte Folgen**
  - (+) Die Teams wenden das RGESN mit getesteten Umsetzungen und echten Beispielen an, was den Fußabdruck ihrer eigenen Dienste verringern kann. Das ist der Daseinszweck der Website, aber dieser Gewinn wird nicht gemessen.
  - (+) Zu jedem Kriterium versammelt ein Merkblatt, was mehrere Referenzrahmen sagen: Niemand muss sie einzeln durchsuchen.
  - (−) Für die veröffentlichten Messungen müssen die untersuchten Websites beim Verfassen mehrmals in automatisierten Browsern geladen werden.
  - (−) Möglicher Rebound-Effekt: Ein Merkblatt kann dazu anregen, Audits und Messwerkzeuge zu vervielfachen, die ihrerseits verbrauchen.
- **Entscheidung**: behalten. Jedes Merkblatt liest sich in höchstens 10 Minuten, und jede Messung wird einmal durchgeführt, datiert und dann zitiert statt wiederholt.

### 2. Suche {id="2-recherche"}

- **Direkte Folgen**
  - Die erste Eingabe lädt die Suchbibliothek FlexSearch und den Index herunter: 425 KB komprimiert; danach geschieht alles im Browser, ohne Anfrage an den Server.
  - Das Öffnen der Suche lädt nichts herunter: Ihr Gewicht wird vor der ersten Eingabe angekündigt.
- **Indirekte Folgen**
  - (+) Wer direkt das richtige Merkblatt findet, muss nicht mehrere öffnen.
  - (−) Für eine einzige Suche wiegt der Index mehr als viermal so viel wie eine Seite.
- **Entscheidung**: behalten, wobei Bibliothek und Index erst bei der ersten Eingabe geladen werden und ihr Gewicht schon beim Öffnen der Suche angekündigt wird; das ist seit dem 31. Oktober 2026 der Fall.

### 3. Übersichtsseiten: Erste Schritte, Werkzeuge, Praxisbeispiele, Andere Referenzrahmen {id="3-pages-de-synthèse--bien-débuter-outils-retours-dexpérience-autres-référentiels"}

- **Direkte Folgen**
  - Rund 100 KB pro Seite, wie ein Merkblatt.
- **Indirekte Folgen**
  - (+) Sie führen je nach Rolle oder Projektphase zu den nützlichen Merkblättern.
  - (−) Die Seite Werkzeuge stellt Messwerkzeuge vor, deren wiederholte Nutzung ebenfalls einen Aufwand verursacht.
- **Entscheidung**: behalten.

### 4. „Meine Erklärung verfassen“ und die Erklärung der Website {id="4--rédiger-ma-déclaration--et-la-déclaration-du-site"}

- **Direkte Folgen**
  - Zwei Textseiten.
- **Indirekte Folgen**
  - (+) Sie regen dazu an, eine Erklärung zu veröffentlichen, einschließlich nicht erfüllter Kriterien.
  - (−) Eine Erklärung kann eher der Außendarstellung als dem Ansatz dienen. Die Website begrenzt dieses Risiko, indem sie echte Erklärungen mit ihren nicht erfüllten Kriterien zitiert.
- **Entscheidung**: behalten.

### 5. Startseite {id="5-page-daccueil"}

- **Direkte Folgen**
  - Die Illustration wog 45 KB, mit einer Breite von 1600 Pixeln bei 522 auf einem Computer angezeigten.
  - Das Ecoindex-Abzeichen wurde von einem Drittanbieterdienst ohne IPv6 geladen, dem es die IP-Adresse aller Besuchenden übermittelte.
  - Die neun Vorstellungskarten beschrieben die Website, ohne zur Rubrik Erste Schritte zu führen.
- **Indirekte Folge**
  - (+) Eine Seite, die gleich bei der Ankunft Orientierung gibt, kann das Laden von Zwischenseiten vermeiden. Dieser Gewinn ist nicht gemessen.
- **Entscheidung**: verkleinern, in zwei Schritten.
  - Am 31. Oktober 2026 wurde das Abzeichen durch einen einfachen Link zum Ergebnis ersetzt und die Illustration in vier Breiten angeboten.
  - Am 31. Dezember 2026 wurde die Illustration entfernt. Direkte Links zu den Rollen, den Projektphasen und den Themenbereichen ersetzen die Karten. Die Seite schrumpft von 47 auf 30 KB. Zwei Nachtblautöne ersetzen den schwarzen Kopfbereich und den weißen Hauptteil, deren Kontrast zu stark war. Ein Beispiel-Merkblatt ohne Bild steht an der Stelle der Illustration. Aufgabe 1 der [Nutzertests](#tests-utilisateurs) wird zeigen, ob sie besser orientiert.

### 6. Dunkelmodus {id="6-mode-sombre"}

- **Direkte Folgen**
  - Ein kleines Skript auf jeder Seite der Dokumentation. Der mit der Schaltfläche in der Kopfzeile gewählte Modus wird im Browser gespeichert und nicht übertragen.
- **Indirekte Folgen**
  - (+) Auf einem OLED-Bildschirm verbraucht ein dunkler Hintergrund weniger Energie. Auf einem LCD-Bildschirm, dessen Hintergrundbeleuchtung eingeschaltet bleibt, ist der Gewinn fast null.
  - (−) Heller Text auf dunklem Hintergrund kann manche Lesenden ermüden, vor allem bei langen Texten.
- **Entscheidung**: behalten und seit dem 31. Dezember 2026 standardmäßig anzeigen.
  - Das ist eine gestalterische Entscheidung: Die Startseite ist dunkel, und ein hell geöffnetes Merkblatt erzeugte einen starken Kontrast von einer Seite zur nächsten. Eine Energieeinsparung wird nicht angerechnet.
  - Die Schaltfläche in der Kopfzeile zeigt die Dokumentation hell an. Gedruckt wird immer hell, um Tinte zu sparen und den Text lesbar zu halten.

### 7. Hosting und Veröffentlichung {id="7-hébergement-et-publication"}

- **Direkte Folgen**
  - Statische Website, seit dem 1. Januar 2027 von OVHcloud in einem gemeinsam genutzten Angebot gehostet, zuvor von GitHub Pages; Build auf GitHub Actions bei jeder Veröffentlichung.
- **Indirekte Folgen**
  - (+) Anders als bei einem CMS laufen weder ein Anwendungsserver noch eine Datenbank dauerhaft.
  - (+) Der Hosting-Anbieter veröffentlicht Umweltkennzahlen pro Rechenzentrum, und die Cache-Dauer lässt sich einstellen: 1 Jahr für Styles und Skripte, 1 Stunde für die Seiten.
  - (−) Das Rechenzentrum der Website ist noch nicht bekannt.
- **Entscheidung**: OVHcloud behalten und die Hosting-Kriterien neu bewerten, sobald dieses Rechenzentrum bekannt ist (Maßnahme 4 des [Fortschrittsplans](../declaration-ecoconception/#plan-davancement)).

### 8. Markdown-Fassung der Merkblätter und Index für KI-Agenten {id="8-version-markdown-des-fiches-et-index-pour-les-agents-ia"}

- **Direkte Folgen**
  - 312 Markdown-Dateien und 4 JSON-Indizes, also 4,9 MB zusätzlich zu einer erzeugten Website von 45 MB. Die Seiten erhalten nur eine zusätzliche Zeile im Kopfbereich.
  - Ein Merkblatt in Markdown wiegt komprimiert rund 6 KB und der Index 7 KB, gegenüber 73 KB für die Seite eines Merkblatts beim ersten Besuch.
- **Indirekte Folgen**
  - (+) Ein KI-Agent, der vom Index ausgeht, liest nur die passenden Merkblätter und stützt sich auf einen datierten Text, dessen Quellen angegeben sind.
  - (−) Möglicher Rebound-Effekt: Die Frage an eine KI kann das Lesen eines Merkblatts ersetzen, mit zusätzlichem Rechenaufwand. Dieser Effekt wird nicht gemessen.
  - (−) Eine KI kann ein Merkblatt verfälschen. Die Seite [Mitwirken](../contribuer/#agents-ia) bittet darum, die Adresse des Merkblatts in ihren Antworten zu behalten.
- **Entscheidung**: am 31. Dezember 2026 hinzufügen, in Form statischer Dateien.
  - Ein MCP-Server, der einen KI-Agenten mit Daten verbindet, oder eine gehostete Suche würde dauerhaft einen Server in Betrieb halten. Unternehmen können diese Dateien an ihre eigenen Werkzeuge anbinden.
  - Beim nächsten Review wird der Export entfernt, wenn niemand angibt, ihn zu nutzen.

---

## Architekturvergleich {id="comparaison-darchitecture"}

Verfasst am 1. November 2026, nach der Onlinestellung der Website im Juli 2026: Er stellt die getroffenen Entscheidungen den anderen möglichen Optionen gegenüber. Jede Option wird danach beurteilt, was bei jedem Aufruf auf dem Server und im Browser ausgeführt wird, und dann danach, was Veröffentlichung und Wartung erfordern.

### Art der Website {id="type-de-site"}

| Option | Bei jedem Aufruf | Veröffentlichung und Wartung | Entscheidung |
|---|---|---|---|
| **Mit Hugo erzeugte statische Website** | Der Server liefert bereits erzeugte Dateien ohne Berechnung aus. Der Browser führt nur 24 KB JavaScript aus: Tabs, Menü und Dunkelmodus. | Ein Build pro Veröffentlichung: 0,8 s für Hugo auf dem Rechner der für die Pflege zuständigen Person. Hugo ist eine einzige ausführbare Datei; Go dient dazu, das Theme zu holen. | Gewählt. |
| Anderer statischer Generator ohne Framework im Browser: Jekyll, Eleventy, MkDocs | Identisch. | Nur der Build unterscheidet sich, und er dauert mit Hugo bereits weniger als eine Sekunde. | Gleichwertig: kein Gewinn durch einen Wechsel. |
| Statischer Generator, der ein JavaScript-Framework hydratisiert: Docusaurus (React), VitePress (Vue) | Die Seiten werden vorab erzeugt, aber der Browser lädt das Framework herunter und führt es aus, um sie interaktiv zu machen. | Node.js und npm-Pakete, die bei jedem Build zu installieren sind. | Verworfen: Das Framework würde jede Seite schwerer machen, ohne einer Dokumentation etwas zu bringen. |
| Dynamisches CMS: WordPress, Drupal | Der Server führt PHP aus und fragt die Datenbank für jede Seite ab, die nicht im Cache liegt. | Ein Anwendungsserver und eine Datenbank laufen dauerhaft; Sicherheitsupdates des CMS und seiner Erweiterungen. | Verworfen. |
| Gehostete Plattform: GitBook, Notion, Wiki | Eine JavaScript-Anwendung des Anbieters, deren Gewicht und Drittanbieterskripte sich nicht beeinflussen lassen (Kriterien 1.6, 2.10 und 6.1). | Kein Build, aber Inhalte und Darstellung hängen vom Anbieter ab. | Verworfen. |

### Komponenten {id="composants"}

| Komponente | Verglichene Optionen | Entscheidung und Begründung |
|---|---|---|
| Theme Lotus Docs 0.3.0 mit Bootstrap 5.3: Layout, Menü, Tabs | Eigens geschriebenes Theme; anderes Hugo-Theme für Dokumentationen | Behalten und beim Build verkleinert (Kriterium [2.9](../../rgesn/specifications/2-9_composants-interface/)): CSS auf die verwendeten Regeln beschränkt, 15 KB komprimiert auf einem Merkblatt; 19 KB Bootstrap-JavaScript für fünf Komponenten. Ein eigenes Theme wäre leichter, müsste aber von einer einzigen Person gepflegt werden. Seine letzte Version stammt vom April 2026: siehe [Wartung und Lebensende](../declaration-ecoconception/#maintenance-et-fin-de-vie). |
| Suche mit FlexSearch, im Theme enthalten | Drittanbieterdienst wie Algolia DocSearch; [Pagefind](https://pagefind.app/); keine Suche | Behalten, bei der ersten Eingabe geladen: 425 KB mit dem Index. Ein Drittanbieterdienst würde jede Suchanfrage erhalten (Kriterium 1.6). Pagefind teilt seinen Index auf und lädt nur die für die Anfrage nützlichen Teile herunter; seine Website nennt rund 100 KB für die meisten Websites. Es könnte dieses Gewicht also verringern: beim nächsten Review zu messen. |
| Icon-Schrift Material Symbols | In jede Seite eingebettete SVG-Icons | Behalten, auf die verwendeten Icons beschränkt: 12,7 KB, vom Browser in den Cache gelegt. Eingebettete SVGs würden dem DOM jeder Seite Elemente hinzufügen, dem Punkt, an dem die Website ihrem Budget am nächsten kommt. |
| Textschriften | Webschrift | Systemschriften: Es wird keine Textschrift heruntergeladen. |
| Gemeinsam genutztes Hosting von OVHcloud; Build auf GitHub Actions | GitHub Pages mit dem CDN Fastly, genutzt bis zum 1. Januar 2027; selbst gehosteter Server | OVHcloud wurde wegen seiner pro Rechenzentrum veröffentlichten Kennzahlen und der einstellbaren Cache-Dauer gewählt. Die Wahl der Anbieter ist noch zu begründen (Kriterien [2.8](../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) und [2.10](../../rgesn/specifications/2-10_services-tiers/) nicht erfüllt, Maßnahme 4 des [Fortschrittsplans](../declaration-ecoconception/#plan-davancement)). |
| Kontrollen beim Build: Dart Sass, Python-Skripte, Chromium zur Prüfung des Budgets jeder Seite | Das Budget nicht prüfen | Behalten. Die Budgetprüfung ist der längste Schritt der Veröffentlichung, im Durchschnitt 143 von 193 s: Sie zu verkürzen, ist das Ziel pro Veröffentlichung auf der Seite [Ökologischer Fußabdruck](../empreinte-environnementale/#objectifs). Seit dem 26. Dezember 2026 teilen sich mehrere Chrome-Instanzen die Seiten, und jede Seite wird nur noch in einer Bildschirmgröße gemessen. |

Die Website stützt sich auf keinen besonders energieintensiven Baustein: weder maschinelles Lernen noch Blockchain, virtuelle oder erweiterte Realität.

**Einschränkung.** Nur die Website selbst wurde gemessen. Die anderen Optionen werden anhand ihrer Funktionsweise verglichen: Sie wurden nicht gebaut, um gemessen zu werden.

---

## Nutzertests {id="tests-utilisateurs"}

Die [Besuchsstatistiken](../declaration-ecoconception/#statistiques-de-visite) zeigen die aufgerufenen Seiten, nicht die Nutzungswege. Diese werden daher mit Teilnehmenden der Schulungen getestet, die die für die Pflege zuständige Person gibt und die zu den Zielgruppen gehören: Diese Tests liefern die Nutzungsstatistiken. Die technischen Indikatoren der Nutzungswege sind die des [Budgets pro Seite](../empreinte-environnementale/#budget-par-page), das bei jeder Veröffentlichung geprüft wird.

### Protokoll {id="protocole"}

- **Wann**: während einer Schulung, in rund 15 Minuten. Eine Testreihe umfasst mindestens fünf Teilnehmende, möglichst mit unterschiedlichen Rollen. Sie findet mindestens einmal im Jahr statt, vor dem Review im Oktober.
- **Bedingungen**: am eigenen Rechner der Teilnehmenden, ausgehend von der Startseite, ohne Hilfe. Die Teilnehmenden sagen laut, was sie suchen.
- **Erfassung** für jede Aufgabe: Erfolg (allein, mit Hilfe oder gescheitert), Zeit, gewählter Weg (Menü, Suche, Link) und Stelle, an der es hakt. Notiert wird nur die Rolle der Teilnehmenden, nicht ihr Name.
- **Handlungsschwelle**: Eine Aufgabe, die bei mindestens zwei von fünf Teilnehmenden scheitert oder nur mit Hilfe gelingt, wird vor der nächsten Testreihe korrigiert, die die Korrektur überprüft.

| Aufgabe | Getesteter Bedarf | Erwarteter Weg |
|---|---|---|
| 1. „Sie arbeiten in der Frontend-Entwicklung und stehen beim Ökodesign am Anfang: Womit beginnen Sie?“ | Wissen, womit man beginnt | [Erste Schritte](../../getting-started/), nach Rolle |
| 2. „Finden Sie heraus, wie sich HTTP/2 auf einem Nginx-Server aktivieren lässt.“ | Wissen, wie die Umsetzung geht | Merkblatt [3.3](../../rgesn/architecture/3-3_evolution-protocoles/), Tab „HTTP/2 und HTTP/3 aktivieren“, über die Suche oder das Menü |
| 3. „Finden Sie heraus, wie sich in der Continuous Integration eine Version blockieren lässt, deren Seiten ein bestimmtes Gewicht überschreiten.“ | Die Messung automatisieren | Merkblatt [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/#complement-mise-en-oeuvre) oder [1.4](../../rgesn/strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre), Tab „Umsetzung“ |
| 4. „Finden Sie heraus, was das GR491 dem RGESN hinzufügt, um den Nutzen eines Dienstes zu bewerten.“ | Überblick über die Referenzrahmen | Merkblatt [1.1](../../rgesn/strategie/1-1_evaluation-utilite/), Tab „INR - GR491“ |

**Bewertung am Ende der Schulung.** Die Bewertung für die Qualiopi-Zertifizierung stellt zwei Fragen zur Website: „Haben Sie auf sudo-less gefunden, was Sie gesucht haben? (ja, teilweise, nein)“ und „Was hat Ihnen gefehlt?“. Sieht die Schulung eine spätere Bewertung vor, fragt sie auch: „Haben Sie sudo-less seit der Schulung in einem Projekt genutzt? Welches Merkblatt?“

### Ergebnisse {id="résultats"}

Die erste Testreihe findet bei der nächsten Schulung statt. Ihre Ergebnisse und die beschlossenen Korrekturen werden hier veröffentlicht.
