---
weight: 100
title: "6.1 - Maximales Gewicht und Anfragelimit pro Bildschirm"
description: "Kriterium 6.1 des RGESN: aus der angestrebten Verbindung ein Budget für Gewicht und Anfragen berechnen, es messen, ohne Worker und iframes zu vergessen, es in der Continuous Integration automatisieren und in der Ökodesign-Erklärung veröffentlichen."
icon: "speed"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verpflichtet sich der digitale Dienst zu einem maximalen Gewicht und einem Anfragelimit pro Bildschirm?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Frontend |
| **Kriterium** | 6.1 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf der Nutzung eines Bildschirms beruht |
| **Betroffene Rollen** | Entwicklung, UX/UI-Design, Produktmanagement |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.1/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die heruntergeladenen Daten verringern oder begrenzen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Mit Bildschirm ist hier ein „virtueller“ und kein physischer Bildschirm gemeint. Ist der digitale Dienst eine Website, bezeichnet Bildschirm die Seite, bei einer API die Antwort des Servers.

Folgende Indikatoren festlegen und verfolgen:

- Maximales Gewicht pro Bildschirm unter Berücksichtigung aller heruntergeladenen Ressourcen (Oberflächenkomponenten, Daten, Inhalte, Skripte, Stylesheets …). Bei einer Webseite (mit allen geladenen Ressourcen), die 2 MB groß ist, wäre das Ziel zum Beispiel, auf 1 MB zu kommen. Je nach Kontext kann dieses Ziel deutlich niedriger sein.
- Maximale Zahl der Client-Server-Anfragen pro Bildschirm unter Berücksichtigung aller heruntergeladenen Ressourcen (Oberflächenkomponenten, Daten, Inhalte, Skripte, Stylesheets …). Bei einer Website wäre es zum Beispiel sinnvoll, weniger als 30 Anfragen pro Seite statt 100 zu haben.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

In der Ökodesign-Erklärung angeben:

- Das festgelegte und verhältnismäßige maximale Gewicht pro Bildschirm, und diese Grenze einhalten;
- Die festgelegte maximale Zahl der Anfragen pro Bildschirm, mit der Angabe, ob sich die Begrenzung nur auf das Laden der Webseite oder auch auf ihre Nutzung bezieht (zum Beispiel: Enthält eine Webseite ein Eingabeformular, zählen dann die Anfragen zur Kontrolle der Felder mit?).

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung

**1. Einen Bildschirm von Hand messen.** In den Entwicklerwerkzeugen des Browsers, Tab **Netzwerk**:

- **Cache deaktivieren** ankreuzen, um ein erstes Laden zu messen;
- die Seite neu laden und unten im Panel ablesen: Zahl der Anfragen, **übertragene** Bytes (das Netzgewicht, um das es im Kriterium geht) und Größe der Ressourcen nach dem Entpacken;
- die Seite scrollen und ihre Funktionen benutzen: Die bei Bedarf geladenen Ressourcen (verzögert geladene Bilder, Karte, Suche) kommen zum Zähler hinzu.

**2. Nichts vergessen.** Das RGESN verlangt, „alle heruntergeladenen Ressourcen“ zu zählen. Drei Fallen, die beim Messen der Websites aus den Praxisbeispielen aufgetreten sind:

- **die Worker**: Eine MapLibre-Karte lädt ihre Kacheln aus einem Web Worker. Ein Werkzeug, das nur die Seite selbst beobachtet, übersieht sie. Bei der Karte von DiaLog steigt die Messung so von 36 auf 57 Anfragen, sobald die Worker berücksichtigt werden;
- **iframes einer anderen Domain** (eingebettetes Video, Karte, Formular): Das sind eigenständige Seiten mit eigenen Anfragen, die zum Bildschirm zählen (siehe [Kriterium 2.10](../../specifications/2-10_services-tiers/) zu Drittanbieterdiensten);
- **Schutzmaßnahmen gegen Bots**: Ein automatisiertes Werkzeug erhält unter Umständen eine Prüfseite statt der Website. Bei den Messungen für die Praxisbeispiele hat eine der Websites eine Prüfseite von mehr als 1 MB zurückgegeben: Das Ergebnis sagte nichts über die Website selbst aus.

**3. Die Kontrolle** in der Continuous Integration **automatisieren**. Die Datei `budget.json` von Lighthouse wurde in dessen Version 12 entfernt; die Assertions von [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md) auf das Audit `resource-summary` sind weiterhin verfügbar:

```json
{
  "ci": {
    "collect": {
      "url": ["http://localhost:8080/", "http://localhost:8080/karte"]
    },
    "assert": {
      "assertions": {
        "resource-summary:total:size": ["error", {"maxNumericValue": 900000}],
        "resource-summary:total:count": ["error", {"maxNumericValue": 40}]
      }
    }
  }
}
```

Das Gewicht wird hier in **Byte** angegeben. Die Kontrolle schlägt fehl, sobald ein Bildschirm das Budget überschreitet, noch vor dem Release. Aufzuführen sind die schwersten Bildschirme, nicht nur die Startseite, und einmal ist von Hand im Tab Netzwerk zu prüfen, dass das Werkzeug die Worker und iframes dieser Bildschirme mitzählt. Die übrigen Messwerkzeuge sind auf der Seite [Werkzeuge für die Frontend-Entwicklung](../../../outils/par-metier/dev-front/) zusammengestellt.

**4. Bei einer API** ist der „Bildschirm“ die Antwort des Servers. Das Budget betrifft dann die Größe der Antworten: Seitennummerierung mit einer angemessenen Standardgröße, Auswahl der nützlichen Felder, Komprimierung ([Kriterium 6.3](../6-3_compression-ressources/)).

**5. Den Umfang angeben**, wie es die Prüfmethode verlangt: Gilt das Budget nur für das Laden oder auch für die Nutzung des Bildschirms? Bei einem Formular senden die Feldkontrollen Anfragen (siehe [Kriterium 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/)); bei einer Karte lädt jede Verschiebung neue Kacheln.

**6. In der Ökodesign-Erklärung dokumentieren.** Zum Beispiel: „Budget pro Bildschirm, gemessen beim ersten Laden, Cache deaktiviert, ohne Interaktion: höchstens 900 KB übertragen und 40 Anfragen, Worker und iframes eingeschlossen. Anfragen zur Kontrolle von Formularfeldern werden nicht gezählt. Automatische Kontrolle bei jedem Merge mit Lighthouse CI auf den 5 schwersten Bildschirmen.“

{{% /tab %}}

{{% tab tabName="Das Budget berechnen" id="Calculer son budget" %}}

Betroffene Rollen: Produktmanagement, UX/UI-Design

Das RGESN verlangt ein „verhältnismäßiges“ maximales Gewicht. Die Designers Éthiques schlagen vor, von der angestrebten Anzeigezeit auszugehen (siehe den Tab [„Designers Éthiques“](#sources-designers-ethiques)); die Rechnung ist einfach: Das Gewicht, das eine Verbindung in einer bestimmten Zeit überträgt, ist **Bandbreite × Dauer ÷ 8**. Nicht berücksichtigt ist dabei die Latenz, die bei jedem Hin und Her eine Verzögerung hinzufügt:

| Bandbreite der Verbindung | In 3 s | In 5 s | In 10 s |
|---|---:|---:|---:|
| 512 kbit/s (langsame Festnetzverbindung aus [Kriterium 2.3](../../specifications/2-3_connexion-bas-debit/)) | 192 KB | 320 KB | 640 KB |
| 750 kbit/s („Regular 3G“) | 281 KB | 469 KB | 938 KB |
| 1,5 Mbit/s | 563 KB | 938 KB | 1875 KB |

Die umgekehrte Rechnung ist ebenso aufschlussreich: Bei 512 kbit/s braucht eine Seite von 1 MB fast **16 Sekunden**.

Zur Einordnung dieser Werte: Das [HTTP Archive](https://httparchive.org/reports/page-weight) misst jeden Monat Millionen von Seiten. Im November 2026 ist die Medianseite auf Mobilgeräten etwa **2,6 MB groß bei 69 Anfragen** (3 MB und 74 Anfragen auf dem Computer). Ein Viertel der mobilen Seiten ist kleiner als etwa 1,2 MB, ein Zehntel kleiner als 510 KB. Die Beispiele des RGESN (1 MB, 30 Anfragen) ordnen eine Seite also unter die leichtesten des Webs ein, etwa im leichtesten Fünftel.

Mit der Rechnung lässt sich auch prüfen, ob ein veröffentlichtes Budget hält, was es verspricht. Die Erklärung von [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (auf Französisch) strebt einen Dienst an, der „für das Niveau ‚Regular 3G‘, also 750 kbps, komfortabel nutzbar“ ist, und legt dafür 2 MB pro Seite fest. Bei 750 kbit/s brauchen 2 MB mehr als **21 Sekunden**. Das Budget wird eingehalten (siehe die Praxisbeispiele), garantiert aber nicht den angekündigten Komfort: Für eine Anzeige in 5 Sekunden müssten etwa 470 KB angestrebt werden.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

Das [GR491](https://gr491.isit-europe.org/en/) (INR) stellt die Frage nach dem Gewicht in der [Empfehlung Nr. 10 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=10), mit Priorität **High**: [„Ist das auf dem Gerät der Nutzenden vorhandene Datenvolumen begrenzt?“](https://gr491.isit-europe.org/en/crit.php?id=10-frontend-all-items-transfered-to-user-device-have-6a7990) Sein Test ist fast der des RGESN: „Ist ein maximales Volumen der auf das Gerät der Nutzenden übertragenen Komponenten festgelegt?“ Es erinnert daran, dass diese Elemente doppelt ins Gewicht fallen: bei den Netzübertragungen und „bei den Verarbeitungen, die nötig sind, um sie auf dem Endgerät zu handhaben“.

Bei den Anfragen wechselt der Ratschlag [„Wird die Zahl der Anfragen verfolgt?“](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-operations-carried-out-on-the-front-27449c) in der [Empfehlung Nr. 6](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) den Maßstab: „Wie viele Anfragen werden für einen Nutzungsweg verwendet?“ Ein leichter Bildschirm kann Teil eines schweren Weges sein, wenn zehn Bildschirme nötig sind, um eine Aufgabe zu erledigen. Das ist die Verbindung zu [Kriterium 4.3](../../ux-ui/4-3_parcours-navigation/) (Nutzungswege).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet Kriterium 6.1 fünf Blätter zu, aber keines zum Gewicht der Seiten. Drei betreffen die Anfragen:

- [**RWEB 0047 – „Die Zahl der HTTP-Anfragen begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0047-limit-the-number-of-http-requests), den Kriterien 6.1 und [4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) zugeordnet, legt einen bezifferten Schwellenwert fest: höchstens **40 HTTP-Anfragen** pro Seite. Das RGESN nennt als Beispiel weniger als 30. Das Blatt begründet diesen Schwellenwert mit dem Server: „Je höher die Zahl der Anfragen pro Seite, desto weniger Seiten können Sie pro Server ausliefern“. Seine Techniken (JS- und CSS-Dateien zusammenfügen, Icons bündeln, Bilder bei Bedarf laden) stammen teilweise aus der Zeit vor HTTP/2, das mehrere Anfragen über dieselbe Verbindung leitet. Die Kosten einer Anfrage sind im Netz gesunken, aber jede bleibt ein Austausch, den der Server verarbeiten muss.
- [**RWEB 0112 – „Weiterleitungen vermeiden“**](https://rweb.greenit.fr/en/fiches/RWEB_0112-avoir-redirections): Jede Weiterleitung ist eine zusätzliche Anfrage ohne nützlichen Inhalt. Validierungsprinzip: höchstens **eine** Weiterleitung.
- [**RWEB 0062 – „Die Größe der Cookies optimieren“**](https://rweb.greenit.fr/en/fiches/RWEB_0062-optimise-cookie-size) erinnert daran, dass ein Cookie „in jeder HTTP-Anfrage enthalten ist“: Sein Gewicht vervielfacht sich mit der Zahl der Anfragen des Bildschirms.

Die beiden anderen betreffen statische Fehlerseiten ([RWEB 0020](https://rweb.greenit.fr/en/fiches/RWEB_0020-display-static-error-pages)) und zu lange JavaScript-Verarbeitungen ([RWEB 0053](https://rweb.greenit.fr/en/fiches/RWEB_0053-avoid-blocking-times-caused-by-long-running-javascript-processes)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Produktmanagement

Der [Leitfaden für das Ökodesign digitaler Dienste](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) der Designers Éthiques nennt Kriterium 6.1 **ausdrücklich** in seinem Abschnitt [**3. Bewerten und messen**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/3-assessing-and-measuring), Rubrik „Ein Umweltbudget festlegen“.

Er schlägt vor, umgekehrt zu denken: „Statt seine Seite zu gestalten und dann zu messen“, sich fragen, „welches Höchstgewicht meine Seite haben darf, um unabhängig von den Bedingungen (Netz, Gerät) schnell angezeigt zu werden“. Sein Beispiel ist eine Website mit Zugfahrplänen, die mit einem Smartphone im Zug aufgerufen wird, „mit möglicherweise schwachem Netz“, und in weniger als 3 Sekunden erscheinen muss. Das Höchstgewicht ergibt sich aus diesen Bedingungen (siehe den Tab [„Das Budget berechnen“](#complement-calculer-son-budget)).

Unter den Fragen, die zu stellen sind, trifft die letzte den Sinn des Kriteriums: „Wen schließe ich derzeit aus, wenn mein Dienst die Übertragung von X MB Daten erfordert?“

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) beteiligt auch das Design an der Wahl des Anfragelimits, denn „alles, was im Entwurf hinzukommt, wirkt sich auf diese Zahl aus: Schriftvarianten, Bilder, Plugins …“.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

Das Blatt [**„{{< lang en >}}Set goals based on performance and energy impact{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#set-goals-based-on-performance-and-energy-impact) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangt in seinem Erfolgskriterium „Performance goals“: „{{< lang en >}}Set clear performance and environmental goals for the project, including limits on requests, elements rendered, or other measurable resource use{{< /lang >}}“.

Das W3C übernimmt dieselben Grenzen wie das RGESN (Anfragen, verbrauchte Ressourcen) und ergänzt eine: die Zahl der **angezeigten Elemente**. Eine Seite kann leicht zu übertragen sein und das Endgerät trotzdem viel kosten, wenn sie Tausende von Elementen enthält, deren Layout zu berechnen ist. Das zweite Kriterium des Blatts, „{{< lang en >}}Energy intensity{{< /lang >}}“, geht in dieselbe Richtung: Komplexe Darstellungen mit vielen Skripten und Medien „{{< lang en >}}increase the computational complexity of rendering{{< /lang >}}“.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Drei öffentliche Dienste haben ein Budget pro Bildschirm veröffentlicht, das [Kriterium 1.5](../../strategie/1-5_objectifs-environnementaux/) vorstellt. Ihre Seiten wurden am 20. Oktober 2026 gemessen: erstes Laden in Chromium 155, Cache deaktiviert, ohne Scrollen oder Interaktion, Worker und iframes eingeschlossen, auf einem Computerbildschirm (1366 × 768 Pixel).

| Dienst und angegebenes Budget | Gemessener Bildschirm | Anfragen | Übertragenes Gewicht |
|---|---|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (auf Französisch): 40 Anfragen, 900 KB | Startseite | 36 | 1034 KB |
| | Karte der Beschränkungen | 57 | 2041 KB |
| | Liste der Anordnungen | 31 | 821 KB |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch): 30 Anfragen, 750 KB | Startseite | 53 | 1472 KB |
| [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (auf Französisch): 120 Anfragen, 2 MB, 5 Domains | Startseite | 46 (2 Domains) | 1039 KB |

Auf einem Smartphone-Bildschirm (390 × 844) sind die Ergebnisse ähnlich: 37 Anfragen und 1034 KB für die Startseite von DiaLog, 52 Anfragen und 1265 KB für die des Kunstmuseums Nantes, 46 Anfragen und 1030 KB für SPOTE.

- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt das Kriterium im Übrigen als **„Nicht erfüllt“**: „Dieses Kriterium kann derzeit wegen des Ladens der Karte, das mehr Anfragen erfordert, nicht erfüllt werden.“ Die Messung bestätigt das. Die Karte überschreitet das Budget bei Anfragen wie beim Gewicht, und die Startseite überschreitet das vorgesehene Gewicht leicht. Die Liste der Anordnungen hält es ein.
- Das **Kunstmuseum Nantes** gibt in seiner Erklärung „nicht mehr als 750 KB übertragene Daten beim ersten Laden jeder Seite“ und „nicht mehr als 30 Anfragen“ an und führt das Kriterium als **„Erfüllt“**. Seine Startseite überschreitet jedoch beide Grenzen, beim Gewicht etwa um das Doppelte, obwohl die Prüfmethode verlangt, „diese Grenze einzuhalten“.
- **SPOTE** hält sein Budget deutlich ein, aber dieses Budget ist gemessen an der angestrebten Verbindung großzügig (siehe den Tab [„Das Budget berechnen“](#complement-calculer-son-budget)).
- [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt das Kriterium als **„Nicht erfüllt“**: „Keine Grenze für Gewicht oder Anfragen pro Bildschirm ermittelt.“ Der Dienst, der nur nach Anmeldung zugänglich ist, wurde nicht gemessen.

Ein Budget ist nur dann etwas wert, wenn es dauerhaft gemessen wird: Das ist der Nutzen der automatischen Kontrolle aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Produktmanagement

- [Kriterium 1.5](../../strategie/1-5_objectifs-environnementaux/) (Umweltziele): Technische Budgets werden dort als häufigste Form eines bezifferten Ziels vorgestellt, mit den von DiaLog, SPOTE, dem Kunstmuseum Nantes und Alt Impact veröffentlichten Budgets;
- [Kriterium 2.3](../../specifications/2-3_connexion-bas-debit/) (langsame Verbindung): Es liefert die Referenzbandbreite, um das Budget zu berechnen;
- [Kriterium 4.3](../../ux-ui/4-3_parcours-navigation/) (Nutzungswege): Es weitet die Überlegung vom Bildschirm auf den gesamten Weg aus und stellt ebenfalls Lighthouse CI vor;
- die Kriterien [5.1](../../contenus/5-1_format-images/) bis [5.4](../../contenus/5-4_compression-videos/) (Bilder und Videos): Sie behandeln die Ressourcen, die am meisten wiegen;
- [Kriterium 2.10](../../specifications/2-10_services-tiers/) (Drittanbieterdienste): Ihre Ressourcen zählen zum Budget des Bildschirms;
- [Kriterium 6.2](../6-2_cache-navigateur/) (Browser-Cache): technischer Hebel des Budgets, er vermeidet, Ressourcen von einem Bildschirm zum nächsten erneut herunterzuladen;
- [Kriterium 6.3](../6-3_compression-ressources/) (Komprimierung der übertragenen Ressourcen): technischer Hebel des Budgets, sie verringert das übertragene Gewicht der Textressourcen;
- [Kriterium 6.4](../6-4_dimensions-images/) (an die Anzeige angepasste Bildabmessungen): technischer Hebel des Budgets, er vermeidet, Pixel zu übertragen, die nicht angezeigt werden;
- [Kriterium 6.5](../6-5_chargement-ressources/) (nur nützliche Ressourcen laden): technischer Hebel des Budgets, er entfernt alles vom Bildschirm, was dort nicht gebraucht wird.

{{% /tab %}}
{{< /tabs >}}
