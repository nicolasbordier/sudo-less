---
weight: 200
title: "6.2 - Caching auf Seiten der Nutzenden"
description: "Kriterium 6.2 des RGESN: die Cache-Header je nach Art der Ressource einstellen (versionierte Dateien, Seiten, Daten), das Verhalten über den unmittelbaren Besuch hinaus prüfen und die eigene Cache-Strategie dokumentieren."
icon: "cached"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst Caching-Mechanismen für alle übertragenen Inhalte, die er unter seiner Kontrolle hat?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Frontend |
| **Kriterium** | 6.2 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf der Nutzung eines Servers beruht |
| **Betroffene Rollen** | Systemadministration, Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.2/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ziel ist es, das Gewicht der ausgetauschten Daten zu verringern. Ein Teil des Energiefußabdrucks digitaler Dienste hängt mit der Menge der über die Netze ausgetauschten Daten zusammen, insbesondere wenn die Daten über Funknetze (zum Beispiel Mobilfunknetze) übertragen werden. Die Verringerung der für eine bestimmte Anwendung über die Netze ausgetauschten Datenmenge ist daher ein wichtiger Ansatz des Ökodesigns. In den meisten Fällen ist diese Verringerung ohne Einbußen bei der User Experience möglich.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die Cache-Strategie muss an den Anwendungskontext, an die Art der Inhalte (Bilder, CSS-Dateien, JavaScript usw.), die häufig vom Server zum Client übertragen werden, und an das Nutzungsszenario angepasst sein. Einen Cache-Mechanismus auf Seiten der Nutzenden einrichten, im Frontend (zum Beispiel HTTP-Cache). Die Unterstützung eines Offline-Modus ist manchmal sehr sinnvoll, manchmal nicht.

Wenn dieselbe Information voraussichtlich mehrmals abgefragt wird, eine lokale Zwischenspeicherung bevorzugen, um unnötigen Netzverkehr zu vermeiden. Zum Beispiel lassen sich häufig verwendete Daten im Webbrowser speichern, um den Austausch mit dem Server zu begrenzen.

Prüfen, dass keine der zum Austausch bestimmten Daten überflüssig sind und dass die übermittelten Informationen nicht redundant sind.

Kriterium 6.2 behandelt den clientseitigen Cache. Der serverseitige Cache wird in Kriterium 7.1 behandelt.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen, wird ein Cache-Mechanismus auf Seiten der Nutzenden eingerichtet, wenn diese Lösung sinnvoll ist. Als Prüfmethode den Dienst mehrmals aufrufen und prüfen, ob die Inhalte aus dem Cache statt vom Server abgerufen werden.

In der Ökodesign-Erklärung des Dienstes die Cache-Strategie des Frontends erläutern, einschließlich ihrer Optimierung im Hinblick auf Art des Inhalts, Anwendungskontext und Nutzungsszenarien.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Systemadministration

**1. Die statischen Dateien versionieren.** Build-Werkzeuge fügen dem Dateinamen einen Fingerabdruck hinzu (Webpack, Vite, Hugo mit `fingerprint`, Symfony AssetMapper …). Der Name ändert sich, wenn sich der Inhalt ändert: Die Datei kann dann ein Jahr im Cache bleiben, ohne dass eine veraltete Version droht.

**2. Die Header nach Art der Ressource einstellen.** Mit Nginx, wenn die versionierten Dateien in einem eigenen Verzeichnis liegen:

```nginx
# Vom Build-Werkzeug versionierte Dateien: ein Jahr, ohne Revalidierung
location /build/ {
    add_header Cache-Control "public, max-age=31536000, immutable";
}

# HTML-Seiten: gespeichert, aber bei jedem Besuch revalidiert (304, wenn unverändert)
location / {
    add_header Cache-Control "no-cache";
}

# Angemeldeter Bereich: nichts im Cache
location /konto/ {
    add_header Cache-Control "private, no-store";
}
```

Dabei ist eine Regel von Nginx zu beachten: Laut seiner [Dokumentation](https://nginx.org/en/docs/http/ngx_http_headers_module.html) gelten die Direktiven `add_header` einer höheren Ebene nur „{{< lang en >}}if and only if there are no add_header directives defined on the current level{{< /lang >}}“. Ein `add_header` in einem `location`-Block lässt also die auf der Ebene `server` definierten Sicherheitsheader verschwinden, es sei denn, sie werden wiederholt (oder `add_header_inherit` wird verwendet, seit Nginx 1.29.3).

**3. Stabile API-Antworten in den Cache legen** (Blätter RWEB 0072 und 0021). Am einfachsten ist es, einen `Cache-Control` von der API selbst zu senden: `fetch()` nutzt den HTTP-Cache des Browsers, ohne zusätzlichen Code.

```http
GET /api/gemeinden?departement=44

HTTP/2 200
Cache-Control: public, max-age=86400
ETag: "gemeinden-44-2026-10"
```

Lokaler Speicher (`localStorage`, IndexedDB) ist nur für Daten gerechtfertigt, die der HTTP-Cache nicht abdeckt, zum Beispiel für eine Offline-Nutzung. Auf einem gemeinsam genutzten Gerät darf er keine personenbezogenen Daten enthalten.

**4. Den Offline-Modus von Fall zu Fall wählen.** Ein Service Worker, der die wesentlichen Bildschirme bereithält, ist für Beschäftigte im Außendienst mit schlechter Netzabdeckung sehr nützlich (siehe [Kriterium 2.3](../../specifications/2-3_connexion-bas-debit/)). Bei einer gelegentlich aufgerufenen Inhalte-Website lässt er oft mehr herunterladen, als er einspart.

**5. Über den unmittelbaren Besuch hinaus testen.** Den Test des RGESN, den Dienst erneut aufrufen und prüfen, dass die Inhalte aus dem Cache kommen, bestehen fast alle Websites, wenn man innerhalb einer Minute zurückkehrt: Selbst eine Datei ohne `Cache-Control` wird wiederverwendet, für eine Dauer, die der Browser aus ihrem Änderungsdatum ableitet (siehe den Tab [„Was die HTTP-Header verraten“](#complement-ce-que-disent-les-en-tetes-http)). Um eine Strategie zu beurteilen:

- in den Entwicklerwerkzeugen, Tab **Netzwerk**, die Spalte `Cache-Control` hinzufügen (Rechtsklick auf die Spaltenüberschriften, „Antwortheader“) und den Wert jeder Art von Ressource prüfen;
- den Dienst am nächsten Tag oder nach einem Release erneut aufrufen: Die Spalte „Größe“ weist eine aus dem Cache wiederverwendete Datei mit „Festplatten-Cache“ aus („{{< lang en >}}disk cache{{< /lang >}}“ auf Englisch) und der Status 304 eine Revalidierung;
- auf der Kommandozeile: `curl -sI https://beispiel.de/build/app.css | grep -i cache-control`.

**6. In der Ökodesign-Erklärung dokumentieren**: die Strategie. Zum Beispiel: „Versionierte statische Dateien (CSS, JavaScript, Schriften, Bilder der Oberfläche): ein Jahr (`immutable`). HTML-Seiten: Revalidierung bei jedem Besuch (`no-cache`). Angemeldeter Bereich: kein Cache (`no-store`). Liste der Gemeinden: ein Tag. Kein Offline-Modus, da der Dienst gelegentlich aufgerufen wird.“

{{% /tab %}}

{{% tab tabName="Was die HTTP-Header verraten" id="Ce que disent les en-têtes HTTP" %}}

Betroffene Rollen: Entwicklung, Systemadministration

Der Browser-Cache folgt den vom Server gesendeten Headern, festgelegt in der Norm [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111) und dokumentiert von [MDN](https://developer.mozilla.org/de/docs/Web/HTTP/Guides/Caching). Vier Direktiven genügen in den meisten Fällen:

| Header | Wirkung | Wofür |
|---|---|---|
| `Cache-Control: public, max-age=31536000, immutable` | Ein Jahr wiederverwendet, ohne den Server zu kontaktieren | Versionierte Dateien (`app.7a0495ae.css`) |
| `Cache-Control: max-age=3600` + `ETag` | Eine Stunde wiederverwendet, dann revalidiert | Nicht versionierte Dateien (`/css/style.css`) |
| `Cache-Control: no-cache` + `ETag` | Gespeichert, aber bei jeder Verwendung revalidiert: 304 ohne Inhalt, wenn unverändert | HTML-Seiten |
| `Cache-Control: private, no-store` | Nie gespeichert | Personenbezogene Seiten und Daten |

**Ohne Header rät der Browser.** Fehlt eine ausdrückliche Dauer, erlaubt RFC 9111 eine „heuristische“ Dauer, berechnet nach dem Alter der Datei (`Last-Modified`): „{{< lang en >}}A typical setting of this fraction might be 10%{{< /lang >}}“. Der [Quellcode von Chromium](https://chromium.googlesource.com/chromium/src/+/main/net/http/http_response_headers.cc) wendet genau diese Regel an. Eine vor 30 Tagen geänderte Datei wird 3 Tage behalten; eine Datei ohne `Last-Modified` wird nie ohne Rückfrage beim Server wiederverwendet. Der Cache funktioniert also oft auch ohne Header, aber abhängig vom Zufall der Änderungsdaten, was keine Strategie ist.

**Die Revalidierung kostet eine Anfrage, keinen Download.** Durch `ETag` oder `Last-Modified` fragt der Browser „Hat sich diese Datei geändert?“ und erhält eine 304-Antwort von einigen Hundert Byte. Das spart Volumen, aber jede Revalidierung bleibt ein Hin und Her, das zum Anfragebudget aus [Kriterium 6.1](../6-1_poids-requetes-ecran/) zählt.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

Das [GR491](https://gr491.isit-europe.org/en/) (INR) behandelt den Cache in der [Empfehlung Nr. 3 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3), mit Priorität **High**: [„Verwenden Sie Cache-Mechanismen, um den Austausch zu begrenzen?“](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-the-reduction-of-the-volumes-of-exchanges-c558db) Sein Test nennt drei Kontrollpunkte: „keine Direktive no-cache, Browser-Cache, API-Cache“. Es erklärt auch, wo der Cache liegen sollte: „Je näher der Cache an dem Anfragenden liegt, den er bedienen soll, desto geringer sind das Volumen der übertragenen Daten und die Länge des Weges, den die Daten zurücklegen.“ Der Browser-Cache liegt am nächsten, er ist Gegenstand von 6.2.

Der Test „keine Direktive no-cache“ verlangt eine Differenzierung. `no-cache` schaltet den Cache nicht ab: Die Antwort wird gespeichert, aber bei jeder Verwendung revalidiert, und der Server antwortet mit „304“, ohne den Inhalt erneut zu senden, wenn er sich nicht geändert hat. Das ist die richtige Direktive für eine HTML-Seite (siehe den Tab [„Was die HTTP-Header verraten“](#complement-ce-que-disent-les-en-tetes-http)). Aufzuspüren ist die Direktive `no-store`, die jede Speicherung verbietet.

Das Kriterium [„Blockiert das verwendete Framework oder die Technologie die Browser-Caches nicht?“](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-use-of-certain-frameworks-in-particular-24658e), ebenfalls mit Priorität **High**, betrifft Single-Page-Anwendungen, die „die Verwaltung des Caches auf dem Gerät der Nutzenden erschweren“.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Systemadministration

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet Kriterium 6.2 sechs Blätter zu. Die drei wichtigsten decken die drei Ebenen des Caches auf Seiten der Nutzenden ab.

**Die Dateien.** [**RWEB 0075 – „Header Expires oder Cache-Control hinzufügen“**](https://rweb.greenit.fr/en/fiches/RWEB_0075-add-expires-or-cache-control-headers) verlangt, dass die Lebensdauer von CSS, Skripten und Bildern „so lang wie möglich ist, damit der Browser sie nicht erneut beim Server anfordert“. Sein Nginx-Beispiel wendet `expires max` auf eine lange Liste von Dateierweiterungen an. Laut der [Dokumentation von Nginx](https://nginx.org/en/docs/http/ngx_http_headers_module.html) setzt `max` das Ablaufdatum auf den 31. Dezember 2037 und einen `Cache-Control` von 10 Jahren. Das ist ungefährlich bei einer Datei, deren Name sich bei jeder Änderung ändert, nicht aber bei einer Datei, die denselben Namen behält: Eine geänderte `/css/style.css` würde jahrelang in ihrer alten Version ausgeliefert. Das Validierungsprinzip des Blatts, **kein** fehlender Header `Expires` oder `Cache-Control`, bleibt richtig.

**Die Antworten der API.** [**RWEB 0072 – „AJAX-Antworten in den Cache legen“**](https://rweb.greenit.fr/en/fiches/RWEB_0072-caching-ajax-responses) betrifft Antworten, die „in naher Zukunft unverändert“ bleiben, etwa eine Liste von Städten, mit einem Schwellenwert von höchstens 10 % nicht im Cache abgelegter Antworten. [**RWEB 0021 – „Die Zahl der Aufrufe von HTTP-APIs begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0021-limit-http-api-calls), den Kriterien 6.2 und [7.1](../../backend/7-1_cache-serveur/) zugeordnet, nennt anzupassende Zeiträume: ein Aufruf pro Tag für Kundenbewertungen, einer pro Stunde für einen auf der Website angezeigten Feed eines sozialen Netzwerks.

**Die Daten.** [**RWEB 0064 – „Statische Daten lokal speichern“**](https://rweb.greenit.fr/en/fiches/RWEB_0064-store-static-data-locally) nennt die Speichermöglichkeiten des Browsers (IndexedDB, Web Storage, Cache Storage), um das Hin und Her mit dem Server zu vermeiden.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung, Systemadministration

Das Blatt [**„{{< lang en >}}Optimize caching and support offline access{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) erläutert das Erfolgskriterium „{{< lang en >}}Client-side caching{{< /lang >}}“ genauer als das RGESN:

- „{{< lang en >}}use cache-friendly approaches such as versioned filenames for resources that change over time{{< /lang >}}“: **versionierte** Dateinamen, die Voraussetzung für einen langen Cache ohne Risiko;
- „{{< lang en >}}Verify caching behavior using both initial and repeat visits to ensure that resources are reused where intended without causing stale or inconsistent content or broken functionality{{< /lang >}}“: der Test des RGESN, ergänzt um das umgekehrte Risiko, einen veralteten Inhalt;
- „{{< lang en >}}Ensure any content with authorization-based access restrictions does not remain accessible after logout{{< /lang >}}“: eine Anforderung der **Sicherheit**, die das RGESN nicht formuliert.

Sein Kriterium „{{< lang en >}}Offline access{{< /lang >}}“ („{{< lang en >}}Keep essential content and functionality available during network interruptions{{< /lang >}}“) entspricht dem Satz des RGESN zum Offline-Modus, „manchmal sehr sinnvoll, manchmal nicht“. Das wichtige Wort ist **essential**: Ein Offline-Modus, der beim ersten Besuch die ganze Website vorab lädt, lässt Seiten herunterladen, die vielleicht nie besucht werden.

Das Blatt [**„{{< lang en >}}Use Content Delivery Networks (CDNs) when beneficial{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) erinnert an eine weniger bekannte Grenze: Der Cache der Browser ist inzwischen nach Websites **getrennt** („{{< lang en >}}cache partitioning{{< /lang >}}“). Eine von einem öffentlichen CDN geladene Bibliothek wird nicht mehr zwischen den Websites geteilt, die sie verwenden; sie wird einmal pro Website heruntergeladen.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt die Kriterien 6.2 und [7.1](../../backend/7-1_cache-serveur/) gemeinsam als erfüllt, auf Seiten des Endgeräts mit dem „Caching der statischen Dateien durch den Browser“.

Vier Websites wurden am 20. Oktober 2026 in Chromium 155 untersucht: ein erster Besuch, dann ein zweiter in einem neuen Tab. Beim zweiten Besuch liefern alle mehr als 90 % ihrer Ressourcen aus dem Cache aus. Der Test des RGESN, unverändert angewandt, führt also bei allen zur Erfüllung. Um weiter zu gehen, wurden die Header jeder Ressource notiert und die Regel von Chromium angewandt, um abzuschätzen, was **einen Tag später** ohne zwischenzeitliches Release noch im Cache läge:

| Website | Beobachtete Strategie | Nach einem Tag |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Versionierte Dateien (`/build/app.7a0495ae.css`) ein Jahr behalten; HTML-Seite revalidiert | 32 von 36 Ressourcen im Cache |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/) (auf Französisch) | Die meisten Dateien ohne `Cache-Control`: Dauer vom Browser geraten | 47 von 52 im Cache, 4 zu revalidieren |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | Die meisten Dateien ohne `Cache-Control`; HTML-Seite `no-store` | 28 von 45 im Cache, 16 zu revalidieren |
| [Website des RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (GitHub Pages, auf Französisch) | Alle Dateien mit 10 Minuten (`max-age=600`) | 0 von 29 im Cache, 28 zu revalidieren |

**DiaLog** wendet die Strategie aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre) an: Seine Startseite schrumpft von 1042 KB beim ersten Besuch auf 7 KB beim zweiten. Die Websites ohne `Cache-Control` funktionieren korrekt, aber abhängig vom zufälligen Alter ihrer Dateien. Das Kunstmuseum Nantes führt das Kriterium in seiner [Ökodesign-Erklärung](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) im Übrigen als **„In Prüfung“**: „Der clientseitige Cache ist nicht eingerichtet.“

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

- [Kriterium 6.1](../6-1_poids-requetes-ecran/) (maximales Gewicht und Anfragelimit pro Bildschirm): Der Cache ist der erste Hebel dieses Budgets; beim zweiten Besuch senkt ein gut eingestellter Cache das Gewicht eines Bildschirms von fast 1 MB auf einige Kilobyte (siehe die Praxisbeispiele);
- [Kriterium 2.3](../../specifications/2-3_connexion-bas-debit/) (langsame oder keine Verbindung): zur Frage des Offline-Modus;
- [Kriterium 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (Anfragen bei der Eingabe): Eine Vorschlagsliste im Cache vermeidet, dieselben Ergebnisse bei jedem Tastendruck erneut anzufragen;
- [Kriterium 2.10](../../specifications/2-10_services-tiers/) (Drittanbieterdienste): Seit der Trennung des Caches nach Websites wird eine Ressource eines Drittanbieters nicht mehr zwischen Websites geteilt, was dafür spricht, die eigenen Ressourcen selbst zu hosten;
- [Kriterium 6.3](../6-3_compression-ressources/) (Komprimierung): Eine beim Deployment vorkomprimierte Datei kommt wie die anderen in den Cache, sofern der Header `Vary: Accept-Encoding` gesendet wird;
- [Kriterium 7.1](../../backend/7-1_cache-serveur/) (Server-Cache für die am häufigsten verwendeten Daten): Es ergänzt den Browser-Cache auf der Serverseite, im Themenbereich Backend;
- [Kriterium 6.7](../6-7_domaine-unique/) (statische Ressourcen auf derselben Domain): Es ergänzt dieses Kriterium: Von der eigenen Domain ausgelieferte Ressourcen behalten die selbst gewählten Cache-Header.

{{% /tab %}}
{{< /tabs >}}
