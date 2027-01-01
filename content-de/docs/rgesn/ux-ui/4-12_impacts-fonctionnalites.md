---
weight: 1200
title: "4.12 - Information über Funktionen mit hohen Umweltauswirkungen"
description: "Kriterium 4.12 des RGESN: wie sich die aufwendigsten Funktionen eines Dienstes (Video in hoher Qualität, Export, großer Download) erkennen lassen und wie die Nutzenden vorab informiert werden, mit belegten Vergleichswerten."
icon: "eco"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Weist der digitale Dienst die Nutzenden darauf hin, dass die Nutzung einer Funktion hohe Umweltauswirkungen hat?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.12/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.12 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Mensch-Maschine-Schnittstelle (HMI) umfasst |
| **Betroffene Rollen** | UX/UI-Design, Entwicklung, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.12/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Den Nutzenden die Umweltauswirkungen der aufwendigsten Aktionen vor Augen führen. Die Nutzenden über die Umweltauswirkungen informieren, bevor sie eine Funktion nutzen, wenn diese aufwendiger ist als der Rest des Dienstes.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Für jede Funktion des Dienstes, die als Funktion mit hohen Umweltauswirkungen gilt, den Nutzenden vorab eine Information anzeigen. Zum Beispiel werden bei jeder herunterladbaren Datei, jedem Video in „hoher Qualität“ oder jedem aufgerufenen ressourcenintensiven Medium oder bei einer langen Verarbeitung, etwa einem Datenexport, vorab die Dateigröße oder die für den Vorgang nötige Zeit angezeigt. Wenn möglich, eine Ersatzfunktion mit geringeren Auswirkungen anbieten (zum Beispiel einen Modus „nur anhören“ statt eines Videos in „hoher Qualität“, siehe Kriterium 5.5).

Lässt sich eine Information über Vergleichswerte zu Umweltauswirkungen ergänzen, sind Quelle und Methodik anzugeben, und ein multikriterieller Ansatz ist zu bevorzugen (nicht nur CO2-Äquivalente). Die in Kriterium 1.5 beschriebene Wirkungsanalyse kann helfen, Funktionen mit erheblicher Umweltlast zu erkennen.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Umsetzung kontrollieren und dabei prüfen, dass Funktionen mit erheblichen Umweltauswirkungen ermittelt und den Nutzenden angezeigt werden. Diese Untersuchung muss dokumentiert und von Dritten auditierbar sein: nach Möglichkeit in der Ökodesign-Erklärung darüber berichten.

Das Kriterium ist erfüllt, wenn der Dienst keine Funktionen mit erheblichen Umweltauswirkungen enthält oder wenn die Informationen über die Umweltauswirkungen bei den Funktionen richtig angezeigt werden, die erkennbar erhebliche Folgen für Bandbreite, Energieverbrauch oder IT-Ressourcen haben. Eine Angabe von Vergleichswerten mit Umweltindikatoren in der Anzeige für die Nutzenden ist nicht nötig, um das Kriterium zu erfüllen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Die betroffenen Funktionen ermitteln.** Die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt, dass diese Untersuchung „dokumentiert und von Dritten auditierbar“ ist. Eine einfache Tabelle genügt, möglichst in der Ökodesign-Erklärung veröffentlicht. Ein Beispiel für einen fiktiven Dienst:

| Funktion | Größenordnung | Angezeigt? | Angebotene Alternative |
|---|---|---|---|
| Aufruf einer Seite | ~1 MB | Nein (Referenz) | — |
| Vortragsvideo in 1080p | in der Größenordnung von einem GB pro Stunde | Ja | Version in 480p, nur Audio, Transkription |
| Vollständiger Datenexport | variabel, bis zu 100 MB | Ja | nach Zeitraum gefilterter Export |

Anzuzeigen sind die Funktionen, die deutlich von der üblichen Nutzung des Dienstes abweichen. Sie lassen sich mit der [Wirkungsanalyse aus Kriterium 1.5](../../strategie/1-5_objectifs-environnementaux/) oder einer einfachen Erhebung im Tab **Netzwerk** der Entwicklerwerkzeuge finden.

**2. Vor der Aktion informieren und eine Alternative anbieten.** Bei einem Video:

```html
<figure>
  <video controls preload="none" poster="vortrag.jpg">
    <source src="vortrag-480p.mp4" type="video/mp4">
  </video>
  <figcaption>
    Eröffnungsvortrag (1 Std. 12) – Video in 480p, etwa 350 MB.
    <a href="vortrag.mp3">Nur anhören (MP3, etwa 70 MB)</a> ·
    <a href="vortrag-transcription.html">Transkription lesen</a>
  </figcaption>
</figure>
```

- **`preload="none"`**: Es wird nichts heruntergeladen, bevor die Wiedergabe gestartet wird, die angezeigte Information kommt also wirklich vor der Übertragung.
- **Geschätzte Größe**: Bei einer Video- oder Audiodatei gilt Größe ≈ Bitrate × Dauer. Ein mit etwa 650 kbit/s kodiertes Video ist bei 1 Std. 12 etwa 350 MB groß; ein MP3 mit 128 kbit/s etwa 70 MB.
- **Alternativen**: der vom RGESN genannte Modus „nur anhören“ und die Transkription, die auch eine Anforderung der Barrierefreiheit ist und deren Größenabstand zum Video [Kriterium 4.7](../4-7_choix-sobre-format/) nennt.

Bei einem Export:

```html
<button type="button" aria-describedby="export-info">
  Alle Daten exportieren (CSV)
</button>
<p id="export-info">
  Datei von etwa 85 MB, geschätzte Vorbereitungszeit 2 Minuten.
  Für eine kleinere Datei zuerst den zu exportierenden Zeitraum filtern.
</p>
```

Die angegebene Größe lässt sich aus der Zahl der zu exportierenden Zeilen berechnen oder, wie es die [Designers Éthiques](#sources-designers-ethiques) vorschlagen, aus dem Durchschnitt früherer Exporte. Durch das Attribut `aria-describedby` lesen Screenreader die Information vor, bevor die Schaltfläche aktiviert wird.

**3. In der Erklärung dokumentieren**: die Tabelle aus Schritt 1 und die für jede Funktion angezeigte Information. Zum Beispiel: „Zwei Funktionen werden angezeigt: das Vortragsvideo (Größe angegeben, Audio- und Textversion angeboten) und der vollständige Export (Größe geschätzt, gefilterter Export angeboten). Untersuchung bei jeder neuen Funktion wiederholt.“

{{% /tab %}}

{{% tab tabName="Vergleichswerte: Quellen und Methodik" id="Équivalences : sources et méthodologie" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit, UX/UI-Design

Einen ökologischen Vergleichswert anzuzeigen („dieses Video anzusehen, entspricht X km mit dem Auto“), ist **freiwillig**, um das Kriterium zu erfüllen. Wer es tut, muss nach dem RGESN zwei Anforderungen beachten: **Quelle und Methodik** angeben und einen **multikriteriellen Ansatz** bevorzugen, nicht nur CO2-Äquivalente.

**Warum Quelle und Methodik zählen.** Videostreaming liefert dafür ein bekanntes Beispiel. 2019 wurde eine Zahl aus einem Bericht des Shift Project in den Medien vielfach zitiert: 1,6 kg CO2 für eine halbe Stunde Netflix. In [einer im Dezember 2020 veröffentlichten Analyse](https://www.iea.org/commentaries/the-carbon-footprint-of-streaming-video-fact-checking-the-headlines) schätzt die Internationale Energieagentur (IEA) die Stunde Streaming für 2019 auf etwa **36 g CO2**, die ursprüngliche Zahl war also **etwa 90-mal zu hoch**. Die IEA merkt auch an, dass das Shift Project selbst im Juni 2020 einen Umrechnungsfehler zwischen Bit und Byte berichtigt hatte, wodurch seine Schätzung auf ein Achtel sank. Bei einer Zahl ohne Quelle und Methodik lässt sich eine solche Abweichung nicht erkennen.

**Eine öffentliche französische Quelle.** Die ADEME bietet auf [Impact CO2](https://impactco2.fr/outils/usagenumerique) (auf Französisch) einen Rechner für die Auswirkungen digitaler Nutzungen (Streaming, Videokonferenz, E-Mails) an, der seine Quelle nennt, die [Base Empreinte](https://base-empreinte.ademe.fr/) (auf Französisch) der ADEME. Er erfüllt damit die erste Anforderung. Die zweite erfüllt er nicht: Er zeigt nur einen einzigen Indikator an, die Emissionen in CO2e.

**Ein multikriterieller Ansatz.** [Kriterium 1.5](../../strategie/1-5_objectifs-environnementaux/) nennt die vorrangig zu berücksichtigenden Indikatoren: Primärenergieverbrauch, Treibhausgasemissionen, Verbrauch von blauem Wasser und Erschöpfung abiotischer Ressourcen (Metalle und Mineralien). In der Digitalisierung stammt der größte Teil der Auswirkungen oft aus der Herstellung der Endgeräte. Eine Anzeige, die sich auf das CO2 der Nutzung beschränkt, kann daher ein sehr unvollständiges Bild ergeben.

In der Praxis bleiben die **Größe** einer Datei und die **Dauer** einer Verarbeitung die verlässlichsten Angaben. Sie lassen sich direkt messen, die Nutzenden können sie nachprüfen, und sie hängen von keinem Emissionsfaktor ab. Ein Vergleichswert ist nur sinnvoll, wenn er auf einer öffentlichen und genannten Methodik beruht.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: UX/UI-Design, Leitung CSR/digitale Nachhaltigkeit

Kriterium 4.12 entspricht der [Empfehlung Nr. 2 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=2) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Interne und externe Beteiligte für verantwortungsvolle Digitalisierung sensibilisieren“. Zwei ihrer Kriterien, eingestuft als „Ratschlag“, betreffen die Information der Nutzenden:

- [„Haben Sie ein System eingerichtet, das die Verfolgung der Umweltauswirkungen für den Betrieb des Dienstes und für alle einzelnen Nutzenden darstellt?“](https://gr491.isit-europe.org/en/crit.php?id=2-uxui-user-engagement-will-encourage-yielding-to-the-0eee66). Einer seiner Tests übernimmt fast wörtlich das Beispiel des RGESN: „Wird die Größe herunterzuladender Dateien stets angegeben, um für die Auswirkungen der Funktion zu sensibilisieren?“
- [„Haben die Nutzenden Zugang zu Hinweisen, die sie zu verantwortungsvollen digitalen Praktiken einladen, damit sie ihre Auswirkungen aktiv verringern können?“](https://gr491.isit-europe.org/en/crit.php?id=2-uxui-users-posture-remains-one-of-the-points-1d7f84). Seine Tests fragen: „Ermöglichen verantwortungsvolle Alternativlösungen, die Entscheidungen der Nutzenden zu priorisieren?“, die Entsprechung der „Ersatzfunktion“ des RGESN.

Die Erläuterungen dieses zweiten Kriteriums zeigen, warum die Information der Nutzenden zählt: „Die Praxis der Nutzenden kann die positiven Effekte entweder vervielfachen oder in erheblichem Maße verringern“.

Das GR491 schlägt auch ehrgeizigere Vorrichtungen vor als das RGESN: einen „Ökozähler“, einen „Zähler für den Stromverbrauch [...] pro Sitzung“. Sie sind mit Vorsicht einzusetzen. Ein ständiger Zähler ist selbst eine Funktion, die Ressourcen verbraucht. Und ein Stromverbrauch, der einer Sitzung zugeordnet wird, beruht zwangsläufig auf einer Schätzung, deren Quelle und Methodik anzugeben sind (siehe den Tab [„Vergleichswerte“](#complement-equivalences-sources-et-methodologie)). Das RGESN beschränkt sich bewusst auf Funktionen, die **deutlich aufwendiger** sind als der Rest des Dienstes.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Die Ressource der Designers Éthiques [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), die auch die Kriterien [4.9](../4-9_requetes-saisie-utilisateur/) bis [4.11](../4-11_poids-formats-fichiers/) nennen, führt in ihrer Rubrik **Interaktionen** drei konkrete Beispiele betroffener Funktionen auf: „Die Nutzenden darauf hinweisen, wenn eine Funktion hohe Umweltauswirkungen hat (z. B. Ansehen eines Videos in hoher Auflösung, Export einer großen Datenmenge, Suche in einer großen Datenbank …). Werden zum Beispiel Vergleichswerte zu Umweltauswirkungen genannt, Quellen und Berechnungsmethodik angeben.“

Das dritte Beispiel, die Suche in einer großen Datenbank, nennt das RGESN nicht. Es erinnert daran, dass eine aufwendige Funktion nicht unbedingt viele Daten überträgt: Ihre Kosten können auf dem Server liegen, in der Verarbeitung, ohne dass am Gewicht der Seite etwas zu sehen ist.

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) nennt Kriterium 4.12 in seinem Abschnitt [**7.9 Dokumente**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-9-documents-a-telecharger) **ausdrücklich** im Zusammenhang mit Exporten: „Ist die für den Export nötige Leistung hoch oder wird die daraus entstehende Datei groß sein, die Nutzenden im Voraus darauf hinweisen, dass die Nutzung dieser Funktion eine vergleichsweise nicht zu vernachlässigende Umweltauswirkung haben wird“. Bei einem erzeugten Dokument, dessen Größe nicht im Voraus bekannt ist, schlägt er vor, „eine ungefähre Größe anzugeben (zum Beispiel den Durchschnitt der Exporte)“.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken den häufigsten Fall, den der Medien, im Blatt [**„{{< lang en >}}Optimize media to reduce resource use{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) ab, das auch die Kriterien [4.6](../4-6_contenu-porteur-information/) und [4.7](../4-7_choix-sobre-format/) nennen. Sein Erfolgskriterium „{{< lang en >}}User-controlled media{{< /lang >}}“ verlangt:

- „{{< lang en >}}Inform users about media length, format, and expected data use.{{< /lang >}}“
- „{{< lang en >}}Provide the option to disable data-intensive media or offer lower-bandwidth alternatives.{{< /lang >}}“

Diese beiden Sätze entsprechen den beiden Teilen der [„Umsetzung“](#rgesn-mise-en-oeuvre) des RGESN: vor der Nutzung informieren (Dauer, Format, Datenmenge) und dann eine sparsamere Alternative anbieten. Das W3C spricht von der Datenmenge („{{< lang en >}}expected data use{{< /lang >}}“) statt von Umweltauswirkungen. Das ist die Angabe, die sich am einfachsten berechnen und prüfen lässt, und zugleich die, die das RGESN als erste nennt („die Dateigröße“).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt dieses Kriterium auf dem ersten in der Prüfmethode vorgesehenen Weg als **„Erfüllt“**, da es keine betroffene Funktion gibt: „Der Dienst enthält im Vergleich zu anderen keine Funktion mit erheblichen Umweltauswirkungen: kein Video oder andere ressourcenintensive Medien und keine Downloads mit großem Gewicht.“ Die Begründung nennt die untersuchten Kategorien (Video, Medien, Downloads) und argumentiert vergleichend, was sie für Dritte überprüfbar macht.

Auch [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt es als **„Erfüllt“**: „Es wurde keine Funktion mit erheblichen Umweltauswirkungen festgestellt, abgesehen von den Batches, die ohne Zusammenhang mit der Nutzung des Produkts ausgeführt [werden].“ Die Untersuchung hat einen aufwendigen Posten gefunden, die Stapelverarbeitungen, ihn aber ausgeschlossen, weil keine Nutzenden sie auslösen. Das passt zu 4.12, bei dem es um die Information **vor der Nutzung** einer Funktion geht; es zu erwähnen, macht die Untersuchung transparenter.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als **„Nicht anwendbar“**: „Da wir keine Funktionen mit hohen Umweltauswirkungen haben, ist dieses Kriterium nicht anwendbar“ (Bewertung vom 28. Mai 2024). Das Kriterium ist jedoch nur bei einem Dienst ohne Oberfläche „N/A“: Gibt es keine betroffene Funktion, ist es nach der Prüfmethode als **„Erfüllt“** zu führen, wie bei DiaLog.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„In Prüfung“**: „Diese Informationen sind noch nicht eingebunden.“ Die Erklärung sagt nicht, welche Funktionen betroffen sind; ihre eingebetteten YouTube-Videos kommen dafür infrage.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

- [Kriterium 4.11](../4-11_poids-formats-fichiers/) (erwartete Dateigrößen und -formate): 4.11 verlangt die Größe aller Dateien über 10 MB, 4.12 eine Information vor jeder aufwendigen **Funktion**, auch ohne Datei (Video, lange Verarbeitung). Bei einer großen Datei genügt eine einzige Angabe, die Größe, für beide;
- [Kriterium 1.5](../../strategie/1-5_objectifs-environnementaux/) (Umweltziele), dessen Wirkungsanalyse „helfen kann, Funktionen mit erheblicher Umweltlast zu erkennen“;
- [Kriterium 5.5](../../contenus/5-5_ecoute-seule/) (Modus „nur anhören“ für Videos), das typische Beispiel einer „Ersatzfunktion“;
- [Kriterium 4.15](../4-15_controle-usages/) (Kontrolle der Nutzung): eine Information über den gesamten Dienst und ein sparsamer Modus, der überall gilt, statt im Einzelfall.

{{% /tab %}}
{{< /tabs >}}
