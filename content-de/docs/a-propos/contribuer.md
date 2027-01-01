---
weight: 100
title: "Mitwirken"
description: "So tragen Sie zu sudo-less.dev bei: einen Fehler melden, ein Praxisbeispiel oder ein Werkzeug vorschlagen, ein Merkblatt verbessern."
icon: "handshake"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
source_lastmod: "2027-01-01"
draft: false
toc: true
---

**sudo-less.dev** ist ein Open-Source-Projekt, und Beiträge sind willkommen. Sie können:

- **Einen Fehler, einen defekten Link oder ein Problem der Barrierefreiheit melden**, über ein Issue: Die Seite [Ein Problem melden](../signaler-un-probleme/) erklärt, wie das geht.
- **Ein Praxisbeispiel oder ein fehlendes Werkzeug vorschlagen**, über einen [Pull Request](https://github.com/nicolasbordier/sudo-less/pulls).
- **Ein bestehendes Merkblatt verbessern**: eine Umsetzung präzisieren, eine Quelle korrigieren, ein echtes Beispiel ergänzen.

---

## Prüfung der Beiträge {id="relecture-des-contributions"}

Jeder Beitrag wird von der für die Pflege zuständigen Person geprüft, bevor er übernommen wird, ebenso wie jeder ihrer eigenen Commits. Geprüft wird insbesondere:

- **der Inhalt**: Die Quellen sind genannt und datiert; jede Messung gibt Datum, Werkzeug und Bedingungen an; die gemessenen Beispiele betreffen externe Dienste, nicht diese Website; ein Merkblatt lässt sich in höchstens 10 Minuten lesen;
- **der Code**: kein neuer Drittanbieterdienst, keine neue Schrift und keine neue Bibliothek ohne Begründung; Gewicht und Zahl der Anfragen der betroffenen Seiten werden vor und nach der Änderung verglichen; eine Ressource wird nur geladen, wenn sie gebraucht wird;
- **die Barrierefreiheit**: Zitate stehen in Anführungszeichen, die bei der Veröffentlichung als HTML-Zitate ausgezeichnet werden; auf den französischen Seiten werden englische Passagen, Zitate eingeschlossen, mit dem Shortcode `{{</* lang en */>}}…{{</* /lang */>}}` umschlossen, damit ein Screenreader sie englisch ausspricht; Eigennamen, etwa die von Werkzeugen, brauchen ihn nicht. In einer übersetzten Seite werden Titel, die auf Französisch bleiben, mit `{{</* lang fr */>}}…{{</* /lang */>}}` umschlossen. Die nummerierten Schritte eines Merkblatts beginnen mit `**1. …**`, `**2. …**`: Bei der Veröffentlichung wird daraus eine Liste. Die erste Spalte einer Tabelle benennt, was jede Zeile beschreibt, denn sie dient als Zeilenüberschrift.

Eine neue Funktion durchläuft auch das [Design-Review](../revue-conception/), das ihre Folgen für die Umwelt vor ihrer Entwicklung beschreibt.

---

## Ein Werkzeug hinzufügen oder korrigieren {id="ajouter-ou-corriger-un-outil"}

Die Tabellen des Bereichs [Werkzeuge](../../outils/) stehen nicht in den Seiten: Sie werden aus Datendateien erzeugt.

- `data/outils/catalogue.yaml` beschreibt jedes Werkzeug nur einmal: Name, Adresse, Anbieter, Kategorie, ob es kostenlos ist, und gegebenenfalls seinen Zustand (archiviertes oder eingestelltes Projekt).
- `data/outils/par-metier/` und `data/outils/par-phase-projet/` enthalten eine Datei pro Seite. Jede Datei führt die vorrangigen und dann die ergänzenden Werkzeuge der Seite auf und verweist dabei auf die Kennungen des Katalogs, mit dem, was jedes Werkzeug beiträgt, und dem RGESN-Kriterium, dem es dient.

Um ein Werkzeug hinzuzufügen, tragen Sie es in den Katalog ein und ergänzen dann eine Zeile auf jeder betroffenen Seite. Eine Korrektur im Katalog, etwa eine neue Adresse, gilt für alle Seiten, die das Werkzeug nennen. Die Seite [Alle Werkzeuge](../../outils/tous-les-outils/) aktualisiert sich von selbst. Eine Kennung, die im Katalog fehlt, bricht den Build der Website ab: Ein falsch referenziertes Werkzeug kann nicht veröffentlicht werden. Vorzugsweise wird das Werkzeug auch im Merkblatt des Kriteriums vorgestellt, dem es dient.

---

## Eine Seite übersetzen {id="traduire-une-page"}

Die französischen Seiten liegen in `content/`, ihre englische Übersetzung in `content-en/`, ihre spanische in `content-es/` und ihre deutsche in `content-de/`. Eine noch nicht übersetzte Seite bleibt erreichbar: Die Links der übersetzten Seiten führen dann zur französischen Fassung, mit dem Hinweis „{{< lang en >}}in French{{< /lang >}}“, „{{< lang es >}}en francés{{< /lang >}}“ oder „auf Französisch“.

- **Ablageort**: Die Übersetzung behält Pfad und Dateinamen der französischen Seite. Die Adresse ist also dieselbe, mit vorangestelltem `/en/`, `/es/` oder `/de/`.
- **Datum**: Die Kopfdaten übernehmen in `source_lastmod` das Datum `lastmod` der übersetzten französischen Fassung, zum Beispiel `source_lastmod: "2026-12-26"`. Bei jeder Veröffentlichung listet der Build der Website die Übersetzungen auf, deren französische Seite sich seitdem geändert hat.
- **Tabs**: Jeder übersetzte Tab erhält in `id` den Namen des französischen Tabs, zum Beispiel `{{%/* tab tabName="Implementation" id="Mise en œuvre" */%}}`. Ein Link auf einen Tab gilt so in allen Sprachen.
- **Offizieller Text**: Die Tabs „RGESN-Merkblatt“ übernehmen auf Englisch wörtlich die [englische Übersetzung der Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf). Wenn deren Sinn vom französischen Text abweicht, weist eine Anmerkung darauf hin, die mit „{{< lang en >}}Editor's note{{< /lang >}}“ beginnt. Eine offizielle spanische oder deutsche Fassung gibt es nicht: Diese Tabs werden aus dem Französischen übersetzt, und jedes Merkblatt gibt an, dass diese Übersetzung nicht amtlich ist.
- **Zitate**: Sie stehen auf Englisch in englischen Anführungszeichen (`“ ”`), auf Spanisch in Guillemets ohne Leerzeichen (`«»`) und auf Deutsch in deutschen Anführungszeichen (`„ “`); auf Französisch belassene Passagen werden mit dem Shortcode `{{</* lang fr */>}}…{{</* /lang */>}}` umschlossen.

Die Texte der Oberfläche liegen in `i18n/`, die der Startseite in `data/accueil/` und die der Werkzeugtabellen in `data/outils-en/`, `data/outils-es/` und `data/outils-de/`. Letztere folgen den französischen Dateien: Der Katalog enthält nur die übersetzten Felder, und jede Seite behält dieselben Zeilen in derselben Reihenfolge. Bei jeder Veröffentlichung meldet der Build der Website die Tabellen, deren Zeilen sich auf Französisch geändert haben.

---

## Lebensdauer der Inhalte {id="durée-de-vie-des-contenus"}

Überholte Inhalte führen in die Irre und machen die Website schwerer: Jede Seite kommt zum Suchindex und zum Menü aller anderen hinzu. Jedes Merkblatt zeigt Version und Datum des amtlichen Textes, den es behandelt, sowie das Datum seiner eigenen Aktualisierung. Zwischen zwei Überprüfungen werden die Seiten laufend um Neues ergänzt: Werkzeuge, Praxisbeispiele, Quellen.

| Inhalt | Bleibt erhalten, solange … | Danach |
|---|---|---|
| RGESN-Merkblatt | das Kriterium in der geltenden Fassung des RGESN besteht | Wenn sich das RGESN ändert, wird das Merkblatt innerhalb von 3 Monaten aktualisiert. Entfällt das Kriterium, wird das Merkblatt entfernt und leitet zum nächstliegenden Kriterium weiter; werden Kriterien zusammengelegt, gilt das auch für ihre Merkblätter. |
| Jede Seite | ihre letzte Aktualisierung weniger als 12 Monate zurückliegt | Die Seite wird überprüft: Text des Kriteriums, Links, Werkzeuge und Praxisbeispiele. Sie wird dann aktualisiert, mit einer anderen zusammengelegt oder entfernt. |
| Genanntes Werkzeug | seine Website erreichbar ist und das Werkzeug gepflegt wird | Das Werkzeug wird bei der Überprüfung entfernt, wenn seine Website verschwunden ist. Ist es archiviert oder seit 2 Jahren ohne neue Version, wird es entfernt, es sei denn, es gibt keine gepflegte Entsprechung: Dann bleibt es unter den ergänzenden Werkzeugen, mit seinem Zustand vor der Beschreibung. |
| Praxisbeispiel | seine Quelle online ist | Die Quelle wird durch ihre Kopie im [Web Archive](https://web.archive.org/) ersetzt, sofern vorhanden; andernfalls wird das Beispiel entfernt. Das gilt auch, wenn ein neueres Beispiel derselben Organisation es ersetzt. |
| Datierte Messung | sie weniger als 2 Jahre alt ist | Die Messung wird wiederholt oder entfernt. |

- **Aktualisierungsdatum**: Das Datum `lastmod` im Kopfbereich der Datei ändert sich nur, wenn sich der Inhalt ändert: Text, Quelle, Messung, Werkzeug oder Beispiel. Ein korrigierter Tippfehler, eine andere Formatierung oder eine Änderung am Menü ändert es nicht. Oben auf einem Merkblatt folgt auf dieses Datum ein Link zur Historie der Datei, in der sich der an einem bestimmten Datum veröffentlichte Text wiederfinden lässt.
- **Automatische Meldung**: Bei jeder Veröffentlichung listet der Build der Website die Seiten auf, deren letzte Aktualisierung mehr als 12 Monate zurückliegt. Die für die Pflege zuständige Person entscheidet für jede: Aktualisierung, Zusammenlegung oder Entfernung.
- **Archivierung**: Die Website veröffentlicht nur die geltende Fassung jeder Seite. Frühere Fassungen und entfernte Seiten bleiben in der [Historie des Repositorys](https://github.com/nicolasbordier/sudo-less/commits/main/), ohne weitere Kopie im Netz.
- **Technische Daten**: Die Website speichert keine Daten von Besuchenden. Bei GitHub läuft das Archiv jedes Deployments nach 1 Tag ab, der Build-Cache wird nach 7 Tagen ohne Nutzung gelöscht, und die Build-Protokolle nach 30 Tagen.
- **Verfolgung**: Bei jeder Aktualisierung der [Ökodesign-Erklärung](../declaration-ecoconception/) werden darin das Gewicht der erzeugten Website und das des Suchindex erfasst.

---

## Die Merkblätter mit einem KI-Agenten nutzen {#agents-ia}

Die 78 RGESN-Merkblätter gibt es auch in Formaten für Programme: KI-Agent, interner Assistent, Wissensdatenbank. Diese Dateien entstehen bei jeder Veröffentlichung aus denselben Texten wie die Seiten, in allen vier Sprachen.

| Datei | Adresse | Inhalt |
|---|---|---|
| **Index der Kriterien** | <a href="../../rgesn/index.json">de/docs/rgesn/index.json</a> | Für jedes Kriterium: Frage, Themenbereich, Phase, Priorität, Schwierigkeit, Rollen, Datum der letzten Aktualisierung und Adresse der Markdown-Fassung des Merkblatts. Ein Kriterium pro Zeile, damit sich der Index in Teilen lesen lässt |
| **Merkblatt in Markdown** | Die des Merkblatts, gefolgt von `index.md`, zum Beispiel für das <a href="../../rgesn/ux-ui/4-1_lecture-automatique/index.md">Merkblatt 4.1</a> | Der vollständige Text einschließlich der Tabs, davor dieselben Daten, die Adresse des Merkblatts und die Lizenz |

- **Mit einem KI-Agenten**: Geben Sie ihm die Adresse des Index. Er wählt dort die passenden Kriterien aus und liest dann nur die betreffenden Merkblätter. Zum Beispiel: „Lies den Index der RGESN-Kriterien [Adresse des Index]. Wähle diejenigen aus, die bei der Prüfung eines Formulars helfen, höchstens zehn, und lies die Markdown-Fassung ihrer Merkblätter. Prüfe dann den Code meines Formulars. Nenne zu jeder Anmerkung die Nummer des Kriteriums und die Adresse des Merkblatts.“
- **In einer Wissensdatenbank**: Kopieren Sie die Dateien einmal und rufen Sie danach nur diejenigen ab, deren Datum `updated` sich geändert hat, statt sie bei jeder Frage herunterzuladen.
- **In jedem Fall**: Eine KI kann verfälschen, was sie liest. Behalten Sie die Adresse des Merkblatts in ihren Antworten, damit sich der Text und seine Quellen prüfen lassen.

---

## Lizenzen {id="licences"}

Dieses Projekt verwendet eine doppelte Lizenz:

| Geltungsbereich | Lizenz | Datei |
|---|---|---|
| **Code** (Templates, Konfiguration, technische Assets und für die Merkblätter geschriebene Codebeispiele) | [MIT](https://opensource.org/licenses/MIT) | [LICENSE](https://github.com/nicolasbordier/sudo-less/blob/main/LICENSE) |
| **Redaktionelle Inhalte** (Merkblätter, Texte, Analysen in `content/`, `content-en/`, `content-es/` und `content-de/`, ohne Codebeispiele) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de) | [LICENSE-CONTENT](https://github.com/nicolasbordier/sudo-less/blob/main/LICENSE-CONTENT) |

Kurz gesagt: Sie dürfen Code und Inhalte frei wiederverwenden, verändern und weitergeben, auch zu kommerziellen Zwecken, sofern Sie sudo-less.dev nennen und Ihre Änderungen an den redaktionellen Inhalten unter derselben Lizenz CC BY-SA 4.0 teilen. Ein Codebeispiel dürfen Sie in jede Software kopieren, auch in proprietäre, ohne deren Code veröffentlichen zu müssen.

**Zitierte Texte.** Auszüge aus anderen Quellen, auch Code, behalten ihre ursprüngliche Lizenz, auf den Seiten wie in den Markdown-Fassungen. Lizenzen geprüft am 31. Dezember 2026:

| Quelle | Lizenz |
|---|---|
| RGESN, französischer Text | [{{< lang fr >}}Licence Ouverte{{< /lang >}} 2.0](https://github.com/etalab/licence-ouverte/blob/master/LO.md) (offene Lizenz des französischen Staates) |
| RGESN, englische Übersetzung der Arcep | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.de) |
| GR491 (INR) | [{{< lang fr >}}Licence Ouverte{{< /lang >}} 2.0](https://gr491.isit-europe.org/mentions-legales) |
| Ökodesign-Leitfaden der Designers Éthiques | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de) |
| {{< lang en >}}Web Sustainability Guidelines{{< /lang >}} (W3C) | [W3C-Lizenz für Software und Dokumente](https://www.w3.org/copyright/software-license-2023/) |
| RWEB und RIA (GreenIT) | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.de): keine Änderungen, keine kommerzielle Nutzung |

Bei jeder anderen Quelle ist die Lizenz auf deren Website zu prüfen.
