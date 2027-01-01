---
weight: 300
title: "Ökodesign-Erklärung"
description: "Ökodesign-Erklärung von sudo-less.dev nach dem RGESN 2024: Fortschrittsgrad, Ergebnis jedes Kriteriums und Fortschrittsplan."
icon: "fact_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

Diese Seite ist die eigene Ökodesign-Erklärung von **sudo-less.dev**, verfasst nach dem [RGESN](../../rgesn/). Sie möchten lieber Ihre eigene verfassen? Siehe den [vollständigen Leitfaden](../../declaration/) (Pflichtinhalt, offizielle Vorlagen, Formel für den Fortschrittsgrad).

*Diese Seite wurde aus dem Französischen übersetzt. Die Messungen vor Dezember 2026 betreffen nur die französischen Seiten.*

| | |
|---|---|
| **Bewerteter Dienst** | sudo-less.dev, veröffentlicht unter der Adresse [https://sudo-less.dev](https://sudo-less.dev/) |
| **Datum der Abfassung** | 31. Oktober 2026 |
| **Letzte Aktualisierung** | 1. Januar 2027 |
| **Angewandter Referenzrahmen** | RGESN, Fassung von 2024 |
| **Methode** | Selbstbewertung durch die für die Pflege der Website zuständige Person, mit Messungen in Chromium 155 und 159 und einer Bewertung des Fußabdrucks mit der API von Boavizta |
| **Kontakt für Ökodesign** | Die für die Pflege der Website zuständige Person, über die [Issues des GitHub-Repositorys](https://github.com/nicolasbordier/sudo-less/issues) |

---

## Fortschrittsgrad {id="score-davancement"}

| Aktueller Grad | Vorheriger Grad | Angestrebter Grad (Oktober 2028) |
|---|---|---|
| **76 %** | Keiner, erste Erklärung | 80 % |

**42 von 54 anwendbaren Kriterien erfüllt**; 24 Kriterien sind auf die Website nicht anwendbar. Der Grad gewichtet jedes Kriterium nach seiner Priorität:

| Priorität | Gewichtung | Anwendbare Kriterien | Erfüllte Kriterien |
|---|---:|---:|---:|
| Vorrangig | 1,5 | 20 | 14 |
| Empfohlen | 1,25 | 24 | 18 |
| Moderat | 1 | 10 | 10 |

Grad = (14 × 1,5 + 18 × 1,25 + 10 × 1) / (20 × 1,5 + 24 × 1,25 + 10 × 1) = 53,5 / 70 = **76 %**.

Bis zum 31. Dezember 2026 lag er bei 77 %. Seit die Illustration der Startseite entfernt wurde, zeigt die Website keine Rasterbilder mehr an: Die Kriterien 5.1 und 5.2, die erfüllt waren, sind nicht mehr anwendbar und zählen daher nicht mehr für den Fortschrittsgrad.

Am 1. Januar 2027 ist die Website von GitHub Pages zu OVHcloud umgezogen. Der Fortschrittsgrad berücksichtigt das noch nicht: Die Kriterien 2.8 und 8.1 bis 8.7 werden neu bewertet, sobald das Rechenzentrum der Website bekannt ist.

Dieser Grad misst den Fortschritt im Referenzrahmen, nicht die Umweltauswirkungen der Website. Der angestrebte Grad setzt voraus, dass die Maßnahmen 1 bis 3 des Fortschrittsplans umgesetzt sind; die Hosting-Kriterien, die noch neu zu bewerten sind, sind darin nicht enthalten.

---

## Nutzen des Dienstes {id="utilité-du-service"}

Teams, die mit Ökodesign beginnen, wissen nicht, wo sie anfangen sollen. Die Referenzrahmen (RGESN, GR491, RWEB, W3C …) überschneiden sich, jeder mit eigener Struktur und eigenem Vokabular, und beschreiben häufiger das erwartete Ergebnis als den Weg dorthin. sudo-less geht vom RGESN aus und versammelt zu jedem Kriterium, was die anderen Referenzrahmen dazu sagen, mit Umsetzungsbeispielen zum Kopieren und Anpassen. Dieser Bedarf wurde bei den Zielgruppen erhoben (siehe [Zielgruppen und Bedürfnisse](#publics-visés-et-besoins)).

**Ziele für nachhaltige Entwicklung.** Die Website vermittelt das für nachhaltige Entwicklung nötige Wissen, was drei Zielvorgaben der [Ziele für nachhaltige Entwicklung](https://sdgs.un.org/goals) anstreben:

- **4.7**: allen Lernenden die Kenntnisse und Kompetenzen vermitteln, die zur Förderung nachhaltiger Entwicklung nötig sind;
- **12.8**: allen die Informationen und Kenntnisse geben, die für nachhaltige Entwicklung nötig sind;
- **13.3**: die Bildung, die Sensibilisierung und die personellen und institutionellen Kapazitäten zur Abschwächung des Klimawandels verbessern.

**Bestehende Lösungen**, erfasst auf der Seite [Andere Referenzrahmen](../../autres-referentiels/):

| Lösung | Grenze für diesen Bedarf |
|---|---|
| Das RGESN allein, online oder als PDF (131 Seiten) | Es beschreibt das erwartete Ergebnis und wie es zu prüfen ist, selten die Konfiguration, mit der es erreicht wird. |
| Die anderen Referenzrahmen, einer nach dem anderen: GR491, RWEB, Web Sustainability Guidelines, Leitfaden der Designers Éthiques … | Einige geben ihre Zuordnung zum RGESN an (RWEB, RIA, REIPRO), aber keiner der erfassten versammelt Kriterium für Kriterium, was die anderen sagen. |
| Schulungen und Begleitung | Sie beantworten Fragen direkt, erreichen aber nur die Teilnehmenden, solange die Schulung dauert. Fragen zur Umsetzung stellen sich oft erst danach, im Projekt. |
| Gedruckte Bücher und Leitfäden | Auf dem Stand ihres Erscheinens festgeschrieben, während sich Referenzrahmen, Werkzeuge und Serverversionen weiterentwickeln. |

**Antworten auf die Fragen der Prüfmethode zu Kriterium 1.1:**

1. **Ist der Einsatz digitaler Technik notwendig?** Ja. Die Zielgruppen konzipieren digitale Dienste, und was sie suchen, lässt sich kopieren: Konfigurationen, Befehle, Links zu Quellen und Werkzeugen. Eine Webseite lässt sich bei jeder neuen Version eines Referenzrahmens oder Werkzeugs korrigieren und bleibt für alle kostenlos.
2. **Gibt es andere, nicht digitale Lösungen?** Schulungen und Bücher (Tabelle oben). Die Website ersetzt die Schulung nicht: Sie setzt sie fort, wenn sich im Projekt Fragen zur Umsetzung stellen.
3. **Welche tatsächlichen Bedürfnisse rechtfertigen die Schaffung des Dienstes?** Die passenden bewährten Verfahren in sich überschneidenden Referenzrahmen finden, wissen, wie sie umzusetzen sind, und die Messung automatisieren. Siehe [Zielgruppen und Bedürfnisse](#publics-visés-et-besoins).
4. **Rechtfertigt der Mehrwert des Dienstes die eingesetzten Ressourcen?** Die Ressourcen sind bekannt: 1,6 bis 1,8 g CO2e pro Lektüre eines Merkblatts, 16 bis 18 kg CO2e pro Jahr bei angenommenen 10 000 Lektüren und die Zeit für die Pflege. Der Mehrwert wird nicht gemessen: Er wird bei jedem jährlichen Review eingeschätzt, anhand der [Besuchsstatistiken](#statistiques-de-visite), der Rückmeldungen der Schulungsteilnehmenden, der Issues und der vorgeschlagenen Praxisbeispiele. Wird die Website nicht mehr genutzt, ist ihr [Lebensende](#maintenance-et-fin-de-vie) geplant.
5. **Wird mehr Wert geschaffen als zerstört?** Wahrscheinlich, ohne dass es sich belegen lässt: Der Gewinn hängt davon ab, was die Teams danach in ihren eigenen Diensten anwenden, und das wird nicht verfolgt. Die negativen Folgen, einschließlich der Rebound-Effekte, sind im [Wirkungsbaum](../revue-conception/#arbre-des-conséquences) beschrieben.
6. **Ist jede einzelne Funktion wirklich notwendig?** Das [Design-Review](../revue-conception/) untersucht acht Funktionen. Alle bleiben erhalten; die Startseite wurde verkleinert, und die Suche lädt erst bei der ersten Eingabe.
7. **Was würde passieren, wenn es ihn nicht gäbe?** Die Teams gingen von der PDF-Datei des RGESN aus, suchten die ergänzenden Referenzrahmen selbst, Website für Website, und fänden die Konfiguration allein, oft durch Versuch und Irrtum. Das ist das [Referenzszenario](../revue-conception/#scénario-de-référence) des Design-Reviews.

---

## Zielgruppen und Bedürfnisse {id="publics-visés-et-besoins"}

**Erhebung.** Die für die Pflege der Website zuständige Person schult und begleitet seit 2020 Teams beim Ökodesign digitaler Dienste: rund 1000 Teilnehmende in Organisationen aller Größen, vom multinationalen Konzern bis zum KMU, und aus verschiedenen Branchen: Versicherung, Bank, Energie, Verkehr, Luxusgüter, Fernsehen, Luft- und Raumfahrt, IT-Dienstleister, Webagenturen. Diese Schulungen sind nach Qualiopi zertifiziert: Jede beginnt mit der Erhebung der Erwartungen aller Teilnehmenden, und der Austausch während der Schulung bringt die offen gebliebenen Fragen zutage.

**Zielgruppen:**

- **primäre**: Teams, die mit Ökodesign beginnen, also Projektleitung, UX-Design, Frontend-, Backend- und mobile Entwicklung, Ops und Architektur. Sie stellen den größten Teil der Schulungsteilnehmenden. Der Bereich [Erste Schritte](../../getting-started/) führt sie nach Rolle;
- **sekundäre**: die Leitung CSR/digitale Nachhaltigkeit, die den Ansatz steuert, Menschen, die schulen und begleiten und die Inhalte unter der Lizenz CC BY-SA wiederverwenden können, und Teams, die auf Grundlage der [Markdown-Fassung der Merkblätter](../contribuer/#agents-ia) einen KI-Agenten für Ökodesign entwickeln. Diese letzte Zielgruppe ist eine Annahme der für die Pflege zuständigen Person und in den Schulungen zu überprüfen.

**Geäußerte Bedürfnisse und Entscheidungen der Website:**

| Wiederkehrende Frage in Schulungen | Antwort der Website |
|---|---|
| Wo finden sich die passendsten bewährten Verfahren, obwohl sich zahlreiche Referenzrahmen überschneiden? | Das RGESN ist der rote Faden: Jedes Merkblatt versammelt, was die anderen Referenzrahmen zum selben Kriterium sagen, und die Seite [Andere Referenzrahmen](../../autres-referentiels/) stellt sie nach Bereichen vor. Der Bereich Erste Schritte zeigt, womit man beginnt, nach Rolle und nach Projektphase. |
| Wie lassen sie sich umsetzen? Die Referenzrahmen beschreiben das erwartete Ergebnis, zum Beispiel Anfragen mindestens über HTTP/2, selten die Konfiguration, mit der es erreicht wird. | Tabs zur technischen Umsetzung, zum Kopieren und Anpassen: zum Beispiel „HTTP/2 und HTTP/3 aktivieren“ für Nginx und Apache im Merkblatt [3.3](../../rgesn/architecture/3-3_evolution-protocoles/). Die [Praxisbeispiele](../../retours-experience/) zeigen, was reale Dienste getan haben. |
| Wie lässt sich die Messung des Fußabdrucks automatisieren und eine Version blockieren, die einen Schwellenwert überschreitet? | Die Merkblätter [1.4](../../rgesn/strategie/1-4_revue-ecoconception/) und [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/) automatisieren die Audits und blockieren eine Version, die das Budget überschreitet, mit Lighthouse CI in GitHub Actions. Das Merkblatt [1.5](../../rgesn/strategie/1-5_objectifs-environnementaux/) bewertet den Fußabdruck, und die Seite [Werkzeuge](../../outils/) erfasst die Werkzeuge nach Rolle und Phase. |

**Grenzen.** Die Bedürfnisse wurden während der Schulungen von der für die Pflege zuständigen Person erhoben, nicht in eigenen Interviews. Die Teilnehmenden sind Menschen, deren Organisation sie bereits in den Ansatz eingebunden hat: Wer nie geschult wurde, ist weniger vertreten. Die Bedürfnisse werden bei jedem jährlichen Review im Oktober neu geprüft, anhand der in Schulungen gestellten Fragen, der Issues des Repositorys und der [Besuchsstatistiken](#statistiques-de-visite).

---

## Besuchsstatistiken {id="statistiques-de-visite"}

Seit dem 1. Januar 2027 verfolgt die für die Pflege der Website zuständige Person die Besuche mit den im Hosting enthaltenen Statistiken, OVHcloud Web Statistics. Sie stammen aus den Serverprotokollen: Den Seiten wird kein Skript, kein Cookie und keine Anfrage hinzugefügt. OVHcloud [anonymisiert und aggregiert diese Daten](https://docs.ovhcloud.com/de/guides/web-cloud/web-hosting/hosting-technical-specificities) und ordnet die Besuche höchstens einer Region zu.

Nur vier Kennzahlen werden erfasst, weil jede von ihnen eine Entscheidung ändern kann:

| Frage | Kennzahl | Davon abhängige Entscheidung |
|---|---|---|
| Wird die Website genutzt? | Zahl der Seitenaufrufe | Die Website weiterführen oder ihr [Lebensende](#maintenance-et-fin-de-vie) vorbereiten; die Annahme von 10 000 Lektüren pro Jahr ersetzen |
| In welchen Sprachen wird sie gelesen? | Seitenaufrufe pro Sprache, anhand der Adresse (`/en/`, `/es/`, `/de/`) | Eine Übersetzung behalten, verbessern oder entfernen |
| Welche Inhalte sind nützlich? | Meistaufgerufene Seiten, nicht gefundene Seiten | Die meistgelesenen Merkblätter zuerst überprüfen; defekte Links korrigieren |
| Woher kommen die Besuche? | Länder und Regionen | Prüfen, ob die angebotenen Sprachen zu den Lesenden passen |

**Nutzungsregeln.** Die Kennzahlen werden einmal pro Quartal erfasst und dann beim jährlichen Review im Oktober ausgewertet. Nur Summen werden notiert, ohne Verfolgung einzelner Personen. Die Rohprotokolle, die die IP-Adressen enthalten, dienen nur der Sicherheit und der Fehlersuche. Eine Kennzahl, die ein Jahr lang keine Entscheidung gestützt hat, wird nicht mehr erfasst.

**Grenzen.** Eine aufgerufene Seite wird nicht unbedingt gelesen. Eine erneut aus dem Browser-Cache angezeigte Seite wird nicht gezählt, Bots dagegen möglicherweise schon.

---

## Bewertete kritische Pfade und funktionelle Einheiten {id="chemins-critiques-et-unités-fonctionnelles-évalués"}

Vier Nutzungswege wurden am 29. Dezember 2026 in Chromium 159 getestet, auf Französisch, Englisch, Spanisch und Deutsch, auf drei Bildschirmen: 1366 × 768, 1200 × 720 und 390 × 844 Pixel. Alle funktionieren. Der erste wurde am 31. Dezember 2026 mit der neuen Startseite erneut getestet.

1. Auf der Startseite ankommen.
2. Ein RGESN-Merkblatt aus dem Menü öffnen und von einem Tab zum nächsten wechseln.
3. Einen Begriff suchen, hier „Cache“, und ein Ergebnis öffnen.
4. Die Übersichtsseiten „Praxisbeispiele“ und „Andere Referenzrahmen“ aufrufen.

Gewicht der französischen Seiten, Cache deaktiviert und Seite vollständig gescrollt, auf das nächste KB aufgerundet. Die erzeugte Website wurde lokal ausgeliefert, mit gzip komprimiert; die von OVHcloud gesendeten Dateien wiegen gleich viel, mit einer Abweichung von höchstens 2 %. Die entsprechenden Seiten auf Englisch, Spanisch und Deutsch wiegen gleich viel, mit einer Abweichung von höchstens 1 KB.

| Seite | Anfragen | Übertragenes Gewicht |
|---|---:|---:|
| Startseite | 6 | 30 KB |
| Übersicht der Dokumentation | 7 | 62 KB |
| Merkblatt [6.5](../../rgesn/frontend/6-5_chargement-ressources/) | 7 | 74 KB |
| Praxisbeispiele | 7 | 72 KB |
| Andere Referenzrahmen | 7 | 73 KB |

Bei einem Merkblatt verteilt sich dieses Gewicht auf 21 KB HTML, 15 KB CSS, 24 KB JavaScript (Bootstrap 19 KB, Theme 5 KB) und 12,7 KB für die Icon-Schrift. Die erste Eingabe in der Suche lädt zusätzlich die Bibliothek FlexSearch und den Suchindex herunter: 434 KB komprimiert, rund 1,3 MB nach dem Entpacken (425 KB und 1,3 MB auf Französisch).

---

## Ökologischer Fußabdruck und Budget pro Seite {id="empreinte-environnementale-et-budget-par-page"}

Im Einzelnen beschrieben auf der Seite [Ökologischer Fußabdruck der Website](../empreinte-environnementale/), bewertet am 1. November 2026 und aktualisiert am 29. Dezember 2026:

- **Fußabdruck**: Ein Merkblatt zu lesen verursacht 1,6 bis 1,8 g CO2e, zu mehr als 95 % durch die Herstellung des Endgeräts der lesenden Person; 16 bis 18 kg CO2e pro Jahr bei angenommenen 10 000 Lektüren.
- **Ziele**: höchstens 1,8 g CO2e pro Lektüre bis 2030; −50 % pro Veröffentlichung bis Oktober 2027. Das erste wurde am 26. Dezember 2026 um 13 % angehoben, weil die Merkblätter länger geworden sind. Der Fußabdruck einer Veröffentlichung ist kaum gesunken ([Einzelheiten](../empreinte-environnementale/#objectifs)).
- **Budget pro Seite**, bei jeder Veröffentlichung geprüft: höchstens 100 KB Übertragung, 10 Anfragen und 1500 DOM-Elemente.

---

## Wartung und Lebensende {id="maintenance-et-fin-de-vie"}

Bestandsliste der Funktionen, Komponenten und Umgebungen der Website zum 31. Oktober 2026; Inhalte und Skripte aktualisiert am 31. Dezember 2026, Build-Werkzeuge und Hosting am 1. Januar 2027. Sie wird jedes Jahr im Oktober zusammen mit dieser Erklärung überprüft; der Build der Website meldet diese Seite, wenn sie seit 12 Monaten nicht aktualisiert wurde.

| Element | Nutzungsstand | Wartung |
|---|---|---|
| Funktionen des [Design-Reviews](../revue-conception/): Merkblätter, Suche, Übersichtsseiten, Erklärung, Startseite, Dunkelmodus, Markdown-Fassung der Merkblätter | Genutzt, außer der Markdown-Fassung, die dafür noch zu neu ist. Ihre Nutzung wird bei jedem Review anhand der [Besuchsstatistiken](#statistiques-de-visite), der Nutzertests in Schulungen, der Issues und der eingegangenen Rückmeldungen geschätzt. | Eine entfernte Funktion durchläuft das Design-Review; ihr Code und ihre Dateien werden gelöscht. |
| Inhalte | 136 Seiten in jeder der vier Sprachen, 50 MB nach dem Build der Website | Lebensdauer beschrieben auf der Seite [Mitwirken](../contribuer/#durée-de-vie-des-contenus). |
| Produktion: OVHcloud, kostenloses Webhosting mit 100 MB | Genutzt seit dem 1. Januar 2027. GitHub Pages leitet nur noch die alte Adresse weiter. | Siehe Themenbereich 8. Hosting. |
| Build: GitHub Actions | Bei jeder Veröffentlichung genutzt | Das Deployment-Archiv läuft nach 1 Tag ab, der Cache nach 7 Tagen ohne Nutzung, die Protokolle nach 30 Tagen. |
| Entwicklung: `hugo server` auf dem Rechner der für die Pflege zuständigen Person | Genutzt | Keine Vorproduktionsumgebung. |
| Build-Werkzeuge: Hugo 0.171, Go, Dart Sass 1.108, Python und 9 Skripte | Genutzt | Im Build festgelegte Versionen, bei jedem Review aktualisiert. |
| Theme Lotus Docs 0.3.0 und Bootstrap 5.3 | Genutzt. Die letzte Version des Themes stammt vom April 2026; es verwendet Funktionen, die Hugo als veraltet eingestuft hat, und Bootstrap 5 verwendet Sass-Regeln, die Dart Sass 3 entfernen wird. | Bei jedem Review ihre Kompatibilität mit Hugo und Dart Sass prüfen. Wird das Theme nicht mehr gepflegt, es im Repository einfrieren oder ersetzen. |

Am 31. Oktober 2026 entfernt, weil ungenutzt: die GitLab-Sicherheitsanalyse (das Repository liegt nur auf GitHub), die Installation von Node.js im Build (keine JavaScript-Abhängigkeit), LibSass, ersetzt durch Dart Sass, das installiert war, ohne genutzt zu werden, die nutzlos veröffentlichten Source Maps des CSS (1,7 MB) und das Bootstrap-JavaScript auf der Startseite, die keine Tabs hat. Die Illustration der Startseite wurde am 31. Dezember 2026 entfernt.

**Lebensende des Dienstes.** Wenn die Website 12 Monate lang keine Veröffentlichung erhält, wenn ihre Pflege eingestellt wird oder wenn das RGESN ersetzt wird:

1. gibt ein Banner auf jeder Seite an, dass die Website nicht mehr gepflegt wird und seit wann;
2. wird das GitHub-Repository schreibgeschützt archiviert und eine Kopie bei [Software Heritage](https://www.softwareheritage.org/) hinterlegt;
3. wird die Website 12 Monate später vom Netz genommen.

Code (MIT) und Inhalte (CC BY-SA 4.0) bleiben so wiederverwendbar, auch um das Projekt zu übernehmen. Die Website besitzt keine personenbezogenen Daten, und kein Gerät ist ihr allein zugeordnet: Es gibt nichts aufzubereiten.

---

## Ergebnisse nach Kriterium {id="résultats-par-critère"}

{{< tabs tabTotal="9">}}

{{% tab tabName="1. Strategie" id="1. Stratégie" %}}

| Kriterium | Status | Begründung |
|---|---|---|
| [1.1](../../rgesn/strategie/1-1_evaluation-utilite/) Bewertung des Nutzens | Erfüllt | Nutzenstudie im Abschnitt [Nutzen des Dienstes](#utilité-du-service): Ziele für nachhaltige Entwicklung 4.7, 12.8 und 13.3, bestehende Lösungen, Antworten auf die Fragen der Prüfmethode. Der Wirkungsbaum steht im [Design-Review](../revue-conception/). Der Gewinn der Website für die Dienste ihrer Leserschaft wird nicht gemessen. |
| [1.2](../../rgesn/strategie/1-2_cibles-utilisatrices/) Zielgruppen | Erfüllt | Primäre und sekundäre Zielgruppen, Bedürfnisse, die seit 2020 bei rund 1000 Schulungsteilnehmenden erhoben wurden, und Entscheidungen der Website, die darauf antworten: Abschnitt [Zielgruppen und Bedürfnisse](#publics-visés-et-besoins). Die Bedürfnisse wurden nicht in eigenen Interviews erhoben. |
| [1.3](../../rgesn/strategie/1-3_referent-ecoconception/) Ansprechperson für Ökodesign | Erfüllt | Kontakt: die für die Pflege der Website zuständige Person, über die Issues des GitHub-Repositorys. |
| [1.4](../../rgesn/strategie/1-4_revue-ecoconception/) Ökodesign-Review | Nicht erfüllt | Diese Erklärung ist die erste Selbstbewertung. Die nächste erfolgt bei jeder wichtigen Weiterentwicklung der Website, spätestens im Oktober 2027. Es fehlen noch regelmäßige Performance-Audits; Lasttests wären bei einer statischen Website auf einem gemeinsam genutzten Hosting nicht sinnvoll. |
| [1.5](../../rgesn/strategie/1-5_objectifs-environnementaux/) Umweltziele | Erfüllt | Fußabdruck anhand der vier vorrangigen Indikatoren bewertet, pro Merkblatt-Lektüre, pro Veröffentlichung und pro Jahr (16 bis 18 kg CO2e bei 10 000 Lektüren, einer Annahme), nach dem Referenzrahmen der ADEME und mit der API von Boavizta. Ziele: höchstens 1,8 g CO2e pro Lektüre bis 2030 (Obergrenze im Dezember 2026 angehoben), −50 % pro Veröffentlichung bis Oktober 2027. Neubewertung jedes Jahr im Oktober. Siehe die Seite [Ökologischer Fußabdruck der Website](../empreinte-environnementale/). Das Wasser umfasst nur den Strom, mangels offener Daten zur Herstellung der Endgeräte. |
| [1.6](../../rgesn/strategie/1-6_collecte-donnees/) Datenerhebung | Erfüllt | Die Website setzt keine Cookies, lädt kein Skript zur Reichweitenmessung und hat weder Formular noch Konto. Wie jeder Webserver protokolliert der von OVHcloud die Besuche: [IP-Adresse, aufgerufene Seite, Browser](https://docs.ovhcloud.com/de/guides/web-cloud/web-hosting/hosting-technical-specificities). Die für die Pflege zuständige Person nutzt nur die anonymisierten Statistiken, die OVHcloud daraus erstellt: vier Kennzahlen, einmal pro Quartal erfasst, deren Nutzung im Abschnitt [Besuchsstatistiken](#statistiques-de-visite) beschrieben ist. |
| [1.7](../../rgesn/strategie/1-7_niveau-chiffrement/) Verschlüsselungsniveau | Nicht anwendbar | Keine Verschlüsselung über HTTPS hinaus. |
| [1.8](../../rgesn/strategie/1-8_efforts-open-source/) Open-Source-Bemühungen | Erfüllt | Code unter der Lizenz MIT und Inhalte unter CC BY-SA 4.0, in einem [öffentlichen Repository](https://github.com/nicolasbordier/sudo-less). Die Website beruht selbst auf freier Software: Hugo, dem Theme Lotus Docs, Bootstrap und FlexSearch. |
| [1.9](../../rgesn/strategie/1-9_technologies-standard/) Standardtechnologien | Erfüllt | Statische Website in Standard-HTML, -CSS und -JavaScript, mit derselben Oberfläche auf allen Endgeräten. |
| [1.10](../../rgesn/strategie/1-10_api-materiel/) Offene APIs für Hardware | Nicht anwendbar | Kein vernetztes Objekt. |

{{% /tab %}}

{{% tab tabName="2. Spezifikationen" id="2. Spécifications" %}}

| Kriterium | Status | Begründung |
|---|---|---|
| [2.1](../../rgesn/specifications/2-1_profils-materiels/) Hardwareprofile | Erfüllt | Mindestprofil durch Analyse des ausgelieferten Codes ermittelt: jedes Endgerät mit Chrome oder Edge 88 (Januar 2021), Firefox 89 (Juni 2021) oder Safari 15.4 (März 2022), Versionen, die sich aus der CSS-Eigenschaft `aspect-ratio` und bei Safari aus `:focus-visible` ergeben, das das mit der Tastatur ausgewählte Element anzeigt. Die Suche funktioniert ab Chrome 85, Firefox 79 und Safari 14 (2020), wegen des Operators `??=`. Auf dem iPhone ist Safari 15.4 ab dem iPhone 6s (2015) verfügbar. Eine Änderung ist nicht vorgesehen. |
| [2.2](../../rgesn/specifications/2-2_anciens-terminaux/) Alte Endgeräte | Erfüllt | Getestet am 31. Oktober 2026 auf einem Desktop-Computer mit einem Prozessor Intel Core i5760 (2010), unter Linux Mint 22.3 mit Firefox 158: Die wesentlichen Nutzungswege funktionieren. |
| [2.3](../../rgesn/specifications/2-3_connexion-bas-debit/) Langsame Verbindung | Erfüllt | Gemessen am 29. Dezember 2026 auf der Website im Netz, damals von GitHub Pages gehostet, auf Französisch, mit in Chromium begrenzter Datenrate. Bei 512 kbit/s (Latenz 100 ms) erscheint ein Merkblatt in 0,8 s, und die Suche liefert ihre Ergebnisse 7,3 s nach dem Öffnen. Bei 400 kbit/s (Latenz 400 ms) 1,3 s und 9,5 s. Getestete Mindestdatenrate: 400 kbit/s. |
| [2.4](../../rgesn/specifications/2-4_anciennes-versions-os/) Alte OS- und Browserversionen | Erfüllt | Getestet am 31. Oktober 2026 mit Chrome 120 (Dezember 2023) und Firefox 115 ESR (Juli 2023), in Versionen ohne automatische Updates: Die wesentlichen Nutzungswege funktionieren. Safari wurde noch nicht getestet. Die Mindestversionen von Kriterium 2.1 bleiben durch Codeanalyse geschätzt. |
| [2.5](../../rgesn/specifications/2-5_terminaux-affichage/) Anzeigegeräte | Erfüllt | Getestet am 29. Dezember 2026 auf den 552 Seiten der Website, auf Französisch, Englisch, Spanisch und Deutsch, bei 1200, 768 und 390 Pixeln Breite: Keine Seite läuft über, breite Tabellen scrollen in ihrem eigenen Rahmen. Das Seitenmenü öffnet sich über eine Schaltfläche, und seine Bereiche sind Links: Es lässt sich mit der Tastatur ebenso nutzen wie mit der Maus oder dem Finger. |
| [2.6](../../rgesn/specifications/2-6_revue-conception-code/) Design- und Code-Review | Erfüllt | Design-Review: der [Wirkungsbaum](../revue-conception/) jeder Funktion, nach Stufe 1 der Methode Empreinte Projet der ADEME (31. Oktober 2026). Code-Review: Die für die Pflege zuständige Person prüft jeden Commit, ob Code oder Inhalt, und jeden externen Beitrag vor der Übernahme, nach den auf der Seite [Mitwirken](../contribuer/) beschriebenen Punkten. |
| [2.7](../../rgesn/specifications/2-7_maintenance-decommissionnement/) Wartung und Stilllegung | Erfüllt | Bestandsliste und Strategie im Abschnitt [Wartung und Lebensende](#maintenance-et-fin-de-vie): Review jedes Jahr im Oktober, mit automatischer Erinnerung; fünf ungenutzte Elemente am 31. Oktober 2026 entfernt; am Lebensende Repository archiviert und Website 12 Monate später vom Netz genommen. |
| [2.8](../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) Anbieter | Nicht erfüllt | Zwei Anbieter. OVHcloud (Hosting und Domainname) wurde am 1. Januar 2027 nach einem Vergleich mehrerer Hosting-Anbieter anhand der Kriterien des Themenbereichs 8 gewählt; die Wahl ist zu bestätigen, sobald das Rechenzentrum bekannt ist. GitHub (Repository und Build der Website) wurde ohne dokumentiertes Umweltkriterium gewählt. |
| [2.9](../../rgesn/specifications/2-9_composants-interface/) Gebrauchsfertige Oberflächenkomponenten | Erfüllt | Das Theme Lotus Docs bringt Bootstrap 5 mit, das beim Build der Website verkleinert wird. Seit dem 31. Oktober 2026 ist das CSS auf die Regeln beschränkt, die auf die Seiten zutreffen: 15 KB komprimiert auf einem Merkblatt statt 43 KB. Das Bootstrap-JavaScript (19 KB) beschränkt sich auf fünf Komponenten, von denen nur eine auf keiner Seite gebraucht wird: der Tooltip. Die Icon-Schrift ist auf die verwendeten Icons beschränkt (12,7 KB), und der Suchindex wird nur bei Bedarf heruntergeladen. |
| [2.10](../../rgesn/specifications/2-10_services-tiers/) Drittanbieterdienste | Nicht erfüllt | Zwei Drittanbieterdienste: OVHcloud (Hosting) und GitHub Actions (Build der Website). Ihr Fortschritt bei den Kriterien 1.4 und 1.5 wurde nicht geprüft. |

{{% /tab %}}

{{% tab tabName="3. Architektur" id="3. Architecture" %}}

| Kriterium | Status | Begründung |
|---|---|---|
| [3.1](../../rgesn/architecture/3-1_architecture-composants/) Architektur und Komponenten | Erfüllt | Mit Hugo erzeugte statische Website: Beim Aufruf wird nichts auf einem Server ausgeführt, und der Browser führt nur 24 KB JavaScript aus. Diese Entscheidung wird im [Design-Review](../revue-conception/#comparaison-darchitecture) mit einem anderen statischen Generator, einem Generator, der ein JavaScript-Framework hydratisiert, einem CMS und einer gehosteten Plattform verglichen, und jede Komponente (Theme, Suche, Icons, Hosting) mit ihren Alternativen. Kein energieintensiver Baustein. Kriterium 2.9 ist erfüllt; 2.10 ist es nicht, weil der Fortschritt der Drittanbieterdienste nicht geprüft wurde. |
| [3.2](../../rgesn/architecture/3-2_architecture-elastique/) Elastische Architektur | Erfüllt | Für die Website ist keine Serverressource reserviert: Ihre statischen Dateien werden vom gemeinsam genutzten Webhosting von OVHcloud ausgeliefert. |
| [3.3](../../rgesn/architecture/3-3_evolution-protocoles/) Weiterentwicklung der Protokolle | Erfüllt | Die Website antwortet über HTTPS (HTTP wird umgeleitet), mit TLS 1.3, HTTP/2 und IPv6, für statische Dateien geeigneten Protokollen. Seit dem 31. Oktober 2026 lädt die Startseite das Ecoindex-Abzeichen nicht mehr, das von einem Server ohne IPv6 kam: Keine Ressource stammt mehr von einem Drittanbieterdienst. |
| [3.4](../../rgesn/architecture/3-4_mises-a-jour-correctives/) Korrekturupdates für Geräte | Nicht anwendbar | Kein mit dem Dienst verkauftes Endgerät. |
| [3.5](../../rgesn/architecture/3-5_dissociation-mises-a-jour/) Trennung der Updates | Nicht anwendbar | Website ohne zu installierende Updates. |
| [3.6](../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) Inkrementelle Updates | Nicht anwendbar | Website ohne zu installierende Updates. |
| [3.7](../../rgesn/architecture/3-7_environnements-developpement-test/) Entwicklungsumgebungen | Erfüllt | Lokale Entwicklung mit `hugo server`, ohne Vorproduktionsumgebung. GitHub Actions erzeugt die Website nur bei jeder Veröffentlichung, auf einer kurzlebigen Maschine. |

{{% /tab %}}

{{% tab tabName="4. UX/UI" id="4. UX/UI" %}}

| Kriterium | Status | Begründung |
|---|---|---|
| [4.1](../../rgesn/ux-ui/4-1_lecture-automatique/) Autoplay | Erfüllt | Kein Autoplay, keine Animation von mehr als 4 Sekunden. |
| [4.2](../../rgesn/ux-ui/4-2_defilement-infini/) Endlos-Scrollen | Erfüllt | Jede Seite wird vollständig angezeigt; die Suche begrenzt ihre Ergebnisse auf 10. |
| [4.3](../../rgesn/ux-ui/4-3_parcours-navigation/) Nutzungswege | Nicht erfüllt | Die Besuchsstatistiken (Kriterium 1.6) zeigen die aufgerufenen Seiten, nicht die Nutzungswege. Diese werden mit Teilnehmenden der Schulungen getestet, die die für die Pflege zuständige Person gibt, nach dem [Protokoll](../revue-conception/#tests-utilisateurs) des Design-Reviews, und diese Tests werden die Nutzungsstatistiken liefern. Die technischen Indikatoren der Nutzungswege sind vorhanden: bei jeder Veröffentlichung geprüftes Budget, Anzeigezeit bei langsamer Verbindung (Kriterium 2.3). Das Kriterium gilt nach der ersten Testreihe als erfüllt. |
| [4.4](../../rgesn/ux-ui/4-4_activation-service-tiers/) Aktivierung eines Drittanbieterdienstes | Erfüllt | Kein Drittanbieterdienst wird ohne Aktion der Nutzenden geladen: Seit dem 31. Oktober 2026 ist das Ecoindex-Abzeichen der Startseite durch einen einfachen Link zum Ergebnis ersetzt. |
| [4.5](../../rgesn/ux-ui/4-5_composants-natifs/) Native Komponenten | Erfüllt | Links, Schaltflächen, Listen, Tabellen und Überschriften sind natives HTML. Auf JavaScript beruhen die Suche (FlexSearch) und, mit Bootstrap, die Tabs der Merkblätter, das Suchfeld, das Sprachmenü und das Inhaltsverzeichnis der Seite auf kleinen Bildschirmen. Das native Attribut `popover` könnte diese beiden Menüs ersetzen, aber die Browser des Mindestprofils (Kriterium 2.1) kennen es nicht. |
| [4.6](../../rgesn/ux-ui/4-6_contenu-porteur-information/) Informative Inhalte | Erfüllt | Weder Video noch Ton noch dekorative Animation. |
| [4.7](../../rgesn/ux-ui/4-7_choix-sobre-format/) Sparsamstes Format | Erfüllt | Textinhalte, ohne Video, Ton oder Animation. |
| [4.8](../../rgesn/ux-ui/4-8_polices-caracteres/) Schriftarten | Erfüllt | Eine einzige heruntergeladene Schrift, die der Icons (12,7 KB). Der Text verwendet die Systemschriften. |
| [4.9](../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) Anfragen bei der Eingabe | Erfüllt | Die Suche läuft im Browser: keine Anfrage an den Server während der Eingabe und ein einziger Download des Index pro Seite. |
| [4.10](../../rgesn/ux-ui/4-10_format-saisie/) Eingabeformat | Nicht anwendbar | Kein an den Server gesendetes Formular; das Suchfeld bleibt lokal. |
| [4.11](../../rgesn/ux-ui/4-11_poids-formats-fichiers/) Dateigrößen und -formate | Nicht anwendbar | Kein Hoch- oder Herunterladen von Dateien. |
| [4.12](../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) Funktionen mit hohen Umweltauswirkungen | Erfüllt | Die schwerste Funktion, die Suche, kündigt ihr Gewicht schon beim Öffnen an: „Die Suche lädt bei der ersten Eingabe den Index der Website herunter: 434 KB.“ (425 KB auf Französisch). Vor dieser Eingabe wird nichts heruntergeladen. Dieses Gewicht, rund sechsmal das einer Seite, wird bei jeder Veröffentlichung neu berechnet. |
| [4.13](../../rgesn/ux-ui/4-13_notifications/) Benachrichtigungen | Erfüllt | Keine Benachrichtigungen. |
| [4.14](../../rgesn/ux-ui/4-14_dark-patterns/) Dark Patterns | Erfüllt | Oberfläche anhand der Beispiele in Artikel 25 des DSA geprüft: weder Countdown noch vorausgewähltes Kästchen, Einwilligungsbanner oder Aufforderung zur Anmeldung. |
| [4.15](../../rgesn/ux-ui/4-15_controle-usages/) Kontrolle der Nutzung und sparsamer Modus | Erfüllt | **Information**: Seit dem 1. November 2026 zeigt jedes Merkblatt unter seinem Titel den Fußabdruck seiner Lektüre an, mit 0,23 g CO2e pro Minute nach der Methode der Seite [Ökologischer Fußabdruck der Website](../empreinte-environnementale/); jede Seite zeigt in der Fußzeile ihr Gewicht und die Zahl ihrer Anfragen an. **Standardmäßig sparsamer Modus**: Die Website hat keinen eigenen Modus, denn sie ist für alle Lesenden sparsam. Ihre Parameter: ein bei jeder Veröffentlichung geprüftes Budget von 100 KB und 10 Anfragen pro Seite; kein Video; eine Suche, die erst bei der ersten Eingabe heruntergeladen wird und ihr Gewicht schon beim Öffnen ankündigt. **Gewinne**: Eine ohne Suche aufgerufene Seite vermeidet 434 KB, also höchstens 0,005 g CO2e, 0,3 % einer Lektüre im Mobilfunknetz. Kein Modus würde den Fußabdruck einer Lektüre spürbar verringern: Mehr als 95 % stammen aus der Herstellung des Endgeräts, im Verhältnis zur Lesezeit, die die Seite [Mitwirken](../contribuer/) auf 10 Minuten pro Merkblatt begrenzt. Der Dunkelmodus zählt nicht als sparsamer Modus: Er verringert das Gewicht der Seiten nicht und spart Bildschirmenergie nur auf einem OLED-Smartphone, 39 bis 47 % bei voller Helligkeit und 3 bis 9 % zwischen 30 und 50 %, laut einer [Studie der Purdue University](https://www.purdue.edu/research/features/stories/dark-mode-may-not-save-your-phones-battery-life-as-much-as-you-think-but-there-are-a-few-silver-linings) (2021). |

{{% /tab %}}

{{% tab tabName="5. Inhalte" id="5. Contenus" %}}

| Kriterium | Status | Begründung |
|---|---|---|
| [5.1](../../rgesn/contenus/5-1_format-images/) Format der Bilder | Nicht anwendbar | Seit dem 31. Dezember 2026 zeigen die Seiten keine Rasterbilder mehr an: Logos und Flaggen sind in SVG oder CSS gezeichnet, und die Icons stammen aus einer Schriftart. Zwei Verwendungen außerhalb der Seiten bleiben: das Icon des Browser-Tabs, als SVG mit PNG- und ICO-Versionen für alte Browser, und ein PNG-Bild für die Linkvorschau in sozialen Netzwerken. |
| [5.2](../../rgesn/contenus/5-2_compression-images/) Komprimierung der Bilder | Nicht anwendbar | Keine Rasterbilder auf den Seiten (Kriterium 5.1). |
| [5.3](../../rgesn/contenus/5-3_definition-videos/) Videoauflösung | Nicht anwendbar | Kein Video. |
| [5.4](../../rgesn/contenus/5-4_compression-videos/) Videokomprimierung | Nicht anwendbar | Kein Video. |
| [5.5](../../rgesn/contenus/5-5_ecoute-seule/) Modus „nur anhören“ | Nicht anwendbar | Kein Video. |
| [5.6](../../rgesn/contenus/5-6_compression-audio/) Audiokomprimierung | Nicht anwendbar | Keine Audioinhalte. |
| [5.7](../../rgesn/contenus/5-7_format-documents/) Format der Dokumente | Nicht anwendbar | Kein Dokument zum Herunterladen. |
| [5.8](../../rgesn/contenus/5-8_archivage-suppression/) Archivierung und Löschung | Erfüllt | Strategie beschrieben auf der Seite [Mitwirken](../contribuer/#durée-de-vie-des-contenus): Jede Seite wird spätestens 12 Monate nach ihrer letzten Aktualisierung überprüft und dann aktualisiert, zusammengelegt oder entfernt, und jedes Merkblatt folgt der geltenden Fassung des RGESN. Der Build der Website meldet automatisch die zu überprüfenden Seiten. Entfernte Seiten bleiben in der Historie des Repositorys. |

{{% /tab %}}

{{% tab tabName="6. Frontend" id="6. Frontend" %}}

| Kriterium | Status | Begründung |
|---|---|---|
| [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/) Gewicht und Anfragen pro Bildschirm | Erfüllt | Budget pro Seite, im Einzelnen beschrieben auf der Seite [Ökologischer Fußabdruck der Website](../empreinte-environnementale/#budget-par-page): höchstens 100 KB Übertragung, 10 Anfragen und 1500 Elemente beim Laden der Seite, ohne die Suche. Alle Seiten halten es ein: höchstens 79 KB, 7 Anfragen und 1179 Elemente. Es wird bei jeder Veröffentlichung geprüft: Überschreitet eine Seite das Budget, geht die Website nicht online. |
| [6.2](../../rgesn/frontend/6-2_cache-navigateur/) Caching auf Seiten der Nutzenden | Erfüllt | Die Cache-Dauer ist je nach Datei eingestellt: 1 Jahr für CSS, JavaScript und den Suchindex, deren Name sich mit ihrem Inhalt ändert; 1 Tag für die Icon-Schriftart und die Icons der Website; 1 Stunde für die Seiten. Innerhalb dieser Stunde erfordert der erneute Aufruf eines Merkblatts keinen Download. Danach wird nur die Seite noch einmal heruntergeladen, höchstens 24 KB: Das Hosting sendet ihr Änderungsdatum nicht, mit dem sie sich erneut validieren ließe. Die übrigen Dateien werden erneut validiert, ohne heruntergeladen zu werden (Antwort 304). |
| [6.3](../../rgesn/frontend/6-3_compression-ressources/) Komprimierung der Ressourcen | Erfüllt | Alle Textdateien kommen mit gzip komprimiert an. Der Server von OVHcloud bietet Brotli nicht an. |
| [6.4](../../rgesn/frontend/6-4_dimensions-images/) Bildabmessungen | Erfüllt | Alle Bilder der Seiten sind Vektorbilder: die erste der drei nach der Prüfmethode zulässigen Kategorien. Über die Website lassen sich keine Bilder hinzufügen. |
| [6.5](../../rgesn/frontend/6-5_chargement-ressources/) Nützliche Ressourcen | Erfüllt | Seit dem 31. Oktober 2026 wird jede geladene Ressource auf der Seite gebraucht: Die Suchbibliothek und ihr Index werden erst bei der ersten Eingabe heruntergeladen, die Startseite lädt das Bootstrap-JavaScript nicht mehr, das CSS ist auf die verwendeten Regeln und die Icon-Schrift auf die verwendeten Icons beschränkt. Nur das Tooltip-Modul von Bootstrap bleibt ungenutzt, in einer Datei, die ansonsten gebraucht wird (Kriterium 2.9). |
| [6.6](../../rgesn/frontend/6-6_capteurs-terminaux/) Sensoren | Nicht anwendbar | Keine Sensoren. |
| [6.7](../../rgesn/frontend/6-7_domaine-unique/) Statische Ressourcen auf einer einzigen Domain | Erfüllt | Alle Ressourcen der Website stammen von ihrer eigenen Domain, über HTTP/2. |

{{% /tab %}}

{{% tab tabName="7. Backend" id="7. Backend" %}}

| Kriterium | Status | Begründung |
|---|---|---|
| [7.1](../../rgesn/backend/7-1_cache-serveur/) Server-Cache | Erfüllt | Statische Website: Jede Seite wird nur einmal beim Build berechnet und dann unverändert ausgeliefert. Der Server muss also nichts neu berechnen, und jede Veröffentlichung ersetzt die geänderten Dateien. |
| [7.2](../../rgesn/backend/7-2_durees-conservation/) Aufbewahrungsfristen | Erfüllt | Die Website selbst speichert keine Daten von Besuchenden. OVHcloud bewahrt die Zugriffsprotokolle (Kriterium 1.6) auf; wie lange, gibt die herangezogene Dokumentation nicht an. Die Inhalte werden spätestens 12 Monate nach ihrer letzten Aktualisierung überprüft (Kriterium 5.8). Bei GitHub läuft das Archiv jedes Deployments nach 1 Tag ab, der Build-Cache nach 7 Tagen ohne Nutzung und die Build-Protokolle nach 30 Tagen. Am 31. Dezember 2026 wiegt die erzeugte Website 50 MB, davon 5,0 MB für die Suchindizes der vier Sprachen und 4,9 MB für die Markdown-Fassung der Merkblätter und ihren Index; dieses Gewicht wird bei jeder Aktualisierung dieser Erklärung erfasst. |
| [7.3](../../rgesn/backend/7-3_traitement-arriere-plan/) Information über eine laufende Verarbeitung | Erfüllt | Einzige lange Verarbeitung: das Laden des Suchindex. Die Meldung „Suchindex wird geladen …“ erscheint, und eine Eingabe während des Ladens startet den Download nicht erneut. |
| [7.4](../../rgesn/backend/7-4_mecanisme-consensus/) Konsensmechanismus | Nicht anwendbar | Keine Blockchain. |

{{% /tab %}}

{{% tab tabName="8. Hosting" id="8. Hébergement" %}}

Seit dem 1. Januar 2027 wird die Website von OVHcloud gehostet, in einem kostenlosen, gemeinsam genutzten Webhosting-Angebot mit 100 MB, ohne CDN. OVHcloud veröffentlicht [Kennzahlen pro Rechenzentrum](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf), aber die Dokumentation dieses Angebots nennt nicht, welches die Website beherbergt. Die Kriterien 8.1 bis 8.7 bleiben daher nicht erfüllt, bis diese Angabe vorliegt.

| Kriterium | Status | Begründung |
|---|---|---|
| [8.1](../../rgesn/hebergement/8-1_demarche-hebergeur/) Ansatz des Hosting-Anbieters | Nicht erfüllt | OVHcloud veröffentlicht seine Umweltkennzahlen und [beteiligt sich am europäischen Verhaltenskodex](https://corporate.ovhcloud.com/de/sustainability/environment/) für Rechenzentren. Für das Rechenzentrum der Website noch zu prüfen. |
| [8.2](../../rgesn/hebergement/8-2_gestion-equipements/) Verwaltung der Geräte | Nicht erfüllt | OVHcloud [gibt an](https://corporate.ovhcloud.com/de/sustainability/environment/), aufbereitete Komponenten wiederzuverwenden, und nennt eine durchschnittliche Lebensdauer seiner Server von 4,5 Jahren, höchstens 9 Jahre. Neu zu bewerten. |
| [8.3](../../rgesn/hebergement/8-3_pue/) PUE | Nicht erfüllt | Für das Geschäftsjahr 2025 veröffentlichter PUE: 1,30 in Roubaix, 1,21 in Gravelines, 1,19 in Straßburg. Rechenzentrum der Website noch zu bestätigen. |
| [8.4](../../rgesn/hebergement/8-4_wue/) WUE | Nicht erfüllt | Für das Geschäftsjahr 2025 veröffentlichter WUE: 0,29 L/kWh in Roubaix, 0,20 in Gravelines, 0,39 in Straßburg. Rechenzentrum der Website noch zu bestätigen. |
| [8.5](../../rgesn/hebergement/8-5_electricite-renouvelable/) Strom aus erneuerbaren Quellen | Nicht erfüllt | OVHcloud veröffentlicht für alle Rechenzentren seiner Liste einen Anteil erneuerbarer Energien von 100 % (Geschäftsjahr 2025). Die Herkunft dieses Stroms, langfristige Verträge oder Herkunftsnachweise, wurde nicht gefunden. |
| [8.6](../../rgesn/hebergement/8-6_localisation/) Standort | Nicht erfüllt | Die IP-Adresse der Website ist die [französische Adresse](https://docs.ovhcloud.com/de/guides/web-cloud/web-hosting/clusters-and-shared-hosting-ip) ihres gemeinsam genutzten Servers. OVHcloud bietet sie zur Geolokalisierung an: Sie belegt nicht den Standort des Servers, der noch zu bestätigen ist. |
| [8.7](../../rgesn/hebergement/8-7_chaleur-fatale/) Abwärme | Nicht erfüllt | Mit dem Rechenzentrum der Website neu zu bewerten: Ohne Abwärmenutzung verlangt das Kriterium einen PUE unter 1,3. |
| [8.8](../../rgesn/hebergement/8-8_donnees-chaudes-froides/) Heiße und kalte Daten | Nicht anwendbar | Die erzeugte Website wiegt 50 MB, weit unter dem Schwellenwert von 10 TB. |
| [8.9](../../rgesn/hebergement/8-9_duplication-donnees/) Duplizierung der Daten | Nicht erfüllt | Kein Service-Level festgelegt: Die Redundanz ist die von OVHcloud. Die Website lässt sich jederzeit aus ihrem Repository neu erzeugen. |
| [8.10](../../rgesn/hebergement/8-10_decalage-asynchrone/) Asynchrone Berechnungen | Nicht anwendbar | Keine asynchrone Berechnung oder Übertragung. Der Build der Website startet bei jeder Veröffentlichung. |

{{% /tab %}}

{{% tab tabName="9. Algorithmik" id="9. Algorithmie" %}}

| Kriterium | Status | Begründung |
|---|---|---|
| [9.1](../../rgesn/algorithmie/9-1_necessite-entrainement/) Notwendigkeit eines Trainings | Erfüllt | Kein maschinelles Lernen: Die Suche verwendet einen Volltextindex. |
| [9.2](../../rgesn/algorithmie/9-2_methode-apprentissage/) bis [9.7](../../rgesn/algorithmie/9-7_strategie-inference/) | Nicht anwendbar | Weder Training noch Inferenz eines Modells. |

{{% /tab %}}

{{< /tabs >}}

---

## Fortschrittsplan {id="plan-davancement"}

Die Maßnahmen sind von der einfachsten zur langwierigsten geordnet.

| Maßnahme | Kriterien |
|---|---|
| 1. Die Nutzungswege auf einem mehr als zwei Jahre alten Safari testen, um Kriterium 2.4 zu vervollständigen | 2.4 |
| 2. Die Nutzungswege mit mindestens fünf Teilnehmenden einer Schulung testen, nach dem Protokoll des Design-Reviews | 4.3 |
| 3. Diese Bewertung bei jeder wichtigen Weiterentwicklung wiederholen, spätestens im Oktober 2027 | 1.4 |
| 4. OVHcloud fragen, welches Rechenzentrum die Website beherbergt und wie es seinen Strom aus erneuerbaren Quellen einkauft, und dann die betreffenden Kriterien neu bewerten; das Service-Level der Website festlegen | 2.8, 2.10, 8.1 bis 8.9 |
