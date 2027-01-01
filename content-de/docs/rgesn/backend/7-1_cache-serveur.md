---
weight: 100
title: "7.1 - Server-Cache für die am häufigsten verwendeten Daten"
description: "Kriterium 7.1 des RGESN: die teuersten und am meisten angefragten Antworten ermitteln, sie serverseitig mit einer zu jeder Art von Inhalt passenden Dauer in den Cache legen, ihre Auffrischung vorsehen und prüfen, dass der Cache wirklich genutzt wird."
icon: "memory"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst ein Server-Cache-System für die am häufigsten verwendeten Daten?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Backend |
| **Kriterium** | 7.1 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst auf Anfragen beruht, die sich nicht cachen lassen, oder nicht auf die Antwort eines Servers angewiesen ist |
| **Betroffene Rollen** | Systemadministration, Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.1/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Den Verbrauch von IT-Ressourcen begrenzen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Die am häufigsten verwendeten Daten, API-Endpunkte und Ressourcen ermitteln, die in den Cache gelegt werden sollen, um sie nicht erneut erzeugen zu müssen. Eine Ablaufdauer konfigurieren, um sie aufzufrischen, zum Beispiel indem der Cache nach einer bestimmten Dauer automatisch ungültig wird oder indem er bei einer Aktualisierung der Daten geleert wird.

Kriterium 7.1 betrifft den serverseitigen Cache, nicht zu verwechseln mit Kriterium 6.2, das den clientseitigen Cache behandelt.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen:

- Die Konfiguration der verwendeten Server-Cache-Systeme prüfen und sicherstellen, dass die am häufigsten verwendeten Ressourcen im Cache liegen;
- Das Vorhandensein und die Ablaufregeln untersuchen, die entsprechend den Eigenschaften jeder Funktion richtig eingestellt sein müssen;
- Sicherstellen, dass es einen Mechanismus zum Auffrischen des Caches gibt.

Die Strategie zur Verwaltung des serverseitigen Caches in der Ökodesign-Erklärung des Dienstes erläutern.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Systemadministration, Entwicklung

**1. Die teuersten Antworten ermitteln.** Dem Nginx-Protokoll die Dauer jeder Anfrage hinzufügen:

```nginx
log_format zeiten '$request_time $upstream_response_time "$request"';
access_log /var/log/nginx/zeiten.log zeiten;
```

Nach einigen Tagen die Adressen nach summierter Antwortzeit sortieren:

```sh
awk '{split($4, u, "?"); t[u[1]] += $1; n[u[1]]++} END {for (k in t) printf "%8.1f s %6d %s\n", t[k], n[k], k}' /var/log/nginx/zeiten.log | sort -rn | head -20
```

**2. Die öffentlichen Seiten vor der Anwendung in den Cache legen**, hier mit Nginx:

```nginx
# Block http
proxy_cache_path /var/cache/nginx/seiten levels=1:2 keys_zone=seiten:10m max_size=1g inactive=1h;

# Block server
location / {
    proxy_pass http://anwendung;
    proxy_cache seiten;
    proxy_cache_valid 200 10m;
    proxy_cache_use_stale error timeout updating;
    proxy_cache_background_update on;
    proxy_cache_lock on;
    proxy_cache_bypass $cookie_PHPSESSID;
    proxy_no_cache $cookie_PHPSESSID;
    add_header X-Cache-Status $upstream_cache_status always;
}
```

Die Direktiven `proxy_cache_bypass` und `proxy_no_cache` nehmen angemeldete Besuchende aus. Der Header `Cache-Control` der Anwendung hat Vorrang vor `proxy_cache_valid`, und eine Antwort, die ein Cookie setzt, wird nicht gespeichert ([Dokumentation](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache_valid)). Die Anwendung muss also bei teilbaren Seiten `Cache-Control: public, s-maxage=…` ohne Cookie senden. Bei einem CMS erledigt die Cache-Erweiterung dieselbe Arbeit.

Die freie Version von Nginx kann ihren Cache nicht gezielt leeren: Die Direktive `proxy_cache_purge` ist dem kommerziellen Angebot vorbehalten ([Dokumentation](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache_purge)). Die Seiten werden also bei Ablauf aufgefrischt, hier nach 10 Minuten. Um bei der Veröffentlichung zu leeren, braucht es einen Cache, der das erlaubt, etwa Varnish, oder die Cache-Erweiterung des CMS.

**3. Aufwendige Berechnungen in der Anwendung in den Cache legen**, mit einem Ablauf und einer Invalidierung bei Änderungen. Mit Symfony:

```php
public function __construct(private TagAwareCacheInterface $cache) {}

public function anzahlInhalte(int $kategorie): int
{
    return $this->cache->get("kategorie_{$kategorie}_anzahl", function (ItemInterface $item) use ($kategorie) {
        $item->expiresAfter(3600);
        $item->tag("kategorie_{$kategorie}");
        return $this->repository->zaehleNachKategorie($kategorie);
    });
}

// Bei jeder Änderung eines Inhalts der Kategorie:
$this->cache->invalidateTags(["kategorie_{$kategorie}"]);
```

Mit WordPress leistet die [Transients API](https://developer.wordpress.org/apis/transients/) dasselbe (RWP 4.01, dessen Beispiel die Bedingung verkehrt herum prüft):

```php
$neueste = get_transient( 'neueste_artikel' );
if ( false === $neueste ) {
    $neueste = get_posts( array( 'numberposts' => 5 ) );
    set_transient( 'neueste_artikel', $neueste, HOUR_IN_SECONDS );
}

// Bei jedem Speichern eines Artikels:
add_action( 'save_post_post', function () {
    delete_transient( 'neueste_artikel' );
} );
```

Für ein von allen verwendetes Ergebnis, etwa einen vollständigen Export, kann eine geplante Aufgabe es jede Nacht neu erzeugen.

**4. Den Cache im Arbeitsspeicher halten** (Redis, Memcached, APCu), wie es RWEB 0073 vorschlägt, und den Opcode-Cache der Programmiersprache aktivieren (OPcache bei PHP).

**5. Prüfen, dass der Cache wirklich genutzt wird.** Dieselbe Seite mehrmals aufrufen und die Zeit bis zum ersten Byte vergleichen:

```sh
for i in 1 2 3; do curl -s -o /dev/null -w '%{time_appconnect} %{time_starttransfer}\n' https://beispiel.de/; done
```

Die erste Zahl misst den Verbindungsaufbau, der in der zweiten enthalten ist. Der Header `X-Cache-Status: HIT` aus Schritt 2 bestätigt eine aus dem Cache ausgelieferte Antwort.

**6. In der Ökodesign-Erklärung dokumentieren**: die Strategie. Zum Beispiel: „Öffentliche Seiten im Nginx-Cache, nach 10 Minuten aufgefrischt. Kartenkacheln 5 Minuten im Cache. Vollständiger Export jede Nacht neu erzeugt. Kein gemeinsamer Cache für die Seiten angemeldeter Nutzender.“

{{% /tab %}}

{{% tab tabName="Was gehört in den Cache?" id="Que mettre en cache ?" %}}

Betroffene Rollen: Softwarearchitektur, Entwicklung

Die Prüfmethode verlangt an jede Funktion angepasste Ablaufregeln. Ein Beispiel, zum Anpassen:

| Antwort | Cache | Dauer | Auffrischung |
|---|---|---|---|
| Öffentliche Seiten (Nachrichten, Detailseiten) | Ganze Seite, durch den Reverse Proxy oder das CMS | 10 Min. bis 24 Std. | Leeren bei der Veröffentlichung |
| Aufwendige gemeinsame Berechnungen (Zählungen, Kartenkacheln, Exporte) | In der Anwendung, im Arbeitsspeicher oder als Datei | Aktualisierungsrhythmus der Daten | Geplante Neuerzeugung oder Invalidierung bei Änderung |
| Antworten einer Dritt-API (Geokodierung, Referenzdaten) | In der Anwendung | Nach ihrem Header `Cache-Control` und ihren Nutzungsbedingungen | Ablauf |
| Echtzeitdaten | Keiner oder in der Anwendung | Eine bis wenige Sekunden | Ablauf |
| Seiten angemeldeter Nutzender | Kein gemeinsamer Cache | — | — |

**Die am häufigsten verwendeten zuerst.** Eine Seite, die tausendmal am Tag in 1 s ausgeliefert wird, kostet mehr als eine, die zehnmal in 5 s ausgeliefert wird. Die Antworten werden daher nach Gesamtzeit sortiert, also nach ihren Kosten multipliziert mit ihrer Häufigkeit (Schritt 1 im Tab [„Umsetzung“](#complement-mise-en-oeuvre)).

**Eine statische Website** (Hugo, Jekyll, Eleventy) treibt diesen Cache auf die Spitze: Jede Seite wird nur einmal berechnet, beim Deployment. Das Kriterium betrifft dann den Rest, etwa eine Suche oder eine API.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Softwarearchitektur, Entwicklung

In der [Empfehlung Nr. 2 des Themenbereichs Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) des [GR491](https://gr491.isit-europe.org/en/) (INR) verlangt das Kriterium [„Profitieren die Interaktionen zwischen den Komponenten von Cache-Systemen?“](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-reduction-of-the-volumes-of-exchanges-8e0b4f), mit Priorität **High**, eine technische Dokumentation, die „die Caches und die für jede Art von Datenstrom verwendete Cache-Strategie“ aufführt. Es erläutert die Abwägung: „Je näher der Cache am Anfragenden liegt […], desto geringer ist das Volumen der übertragenen Daten“; je näher er an der Quelle liegt, „desto stärker kann er gemeinsam genutzt werden“.

In der [Empfehlung Nr. 1](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1) schlägt das Kriterium [„Sind häufig abgerufene Daten im RAM verfügbar?“](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-consumption-of-processing-resources-is-higher-048895) (Priorität **Medium**) einen Indikator vor: den „Anteil der physischen Zugriffe auf die Daten“.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Systemadministration, Entwicklung

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet Kriterium 7.1 fünf Blätter zu:

- [**RWEB 0071 – „Alle Cache-Ebenen des Anwendungsservers / CMS nutzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0071-use-all-application-server-cms-cache-levels) nennt die Cache-Erweiterungen von WordPress (WP Super Cache, W3 Total Cache …). Es rät auch, „das Caching von SQL-Abfragen zu aktivieren“: MySQL hat diesen Cache in Version 8.0 [entfernt](https://dev.mysql.com/doc/refman/8.0/en/mysql-nutshell.html). Das Ergebnis einer aufwendigen Abfrage wird inzwischen in der Anwendung zwischengespeichert;
- [**RWEB 0073 – „Caches vollständig im RAM halten“**](https://rweb.greenit.fr/en/fiches/RWEB_0073-put-caches-entirely-in-ram): Memcached, Varnish oder APCu vermeiden Lesezugriffe auf die Festplatte;
- [**RWEB 0016 – „Häufig verwendete berechnete Daten in den Cache legen“**](https://rweb.greenit.fr/en/fiches/RWEB_0016-cache-frequently-used-calculated-data), den Kriterien [6.2](../../frontend/6-2_cache-navigateur/) und 7.1 zugeordnet, nimmt als Beispiel die Zahl der Inhalte einer Kategorie, die bei jeder Anzeige neu berechnet wird, obwohl sie sich selten ändert;
- [**RWEB 0021 – „Die Zahl der Aufrufe von HTTP-APIs begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0021-limit-http-api-calls), das auch Kriterium [6.2](../../frontend/6-2_cache-navigateur/) nennt, verlangt, die Antworten einer API im Cache zu behalten: einmal pro Tag bei Kundenbewertungen, zwei Sekunden bei „Echtzeit“-Daten, die Tausenden von Besuchenden angezeigt werden;
- [**RWEB 0024 – „Die Zahl der Verbindungen zu Datenbanken begrenzen“**](https://rweb.greenit.fr/en/fiches/RWEB_0024-avoid-opening-database-connections-when-not-necessary), das auch Kriterium [3.2](../../architecture/3-2_architecture-elastique/) nennt, rät zu einem Verbindungspool und dazu, den Zugriff auf die Datenbank zu vermeiden, „wann immer die Anwendung“ es kann, was ein Cache ermöglicht.

[**RWEB 0074 – „Einen HTTP-Cache verwenden“**](https://rweb.greenit.fr/en/fiches/RWEB_0074-use-http-cache) ist keinem Kriterium zugeordnet, gehört aber zu 7.1: Ein Reverse Proxy (Varnish, Nginx) liefert bereits berechnete Seiten aus, ohne die Anwendung zu beanspruchen.

Die WordPress-Variante von RWEB, das [RWP](https://rwp.greenit.fr/) (auf Französisch), greift beide Ebenen auf: [**RWP 7.02 – „Ein Cache-System verwenden“**](https://rwp.greenit.fr/fr/fiches/RWP_7.02-utiliser-un-systeme-de-cache) (auf Französisch) für die Seiten, über eine Erweiterung, und [**RWP 4.01 – „Daten in den Cache legen“**](https://rwp.greenit.fr/fr/fiches/RWP_4.01-mettre-des-donnees-en-cache) (auf Französisch) für die Berechnungen (Schritt 3 der [„Umsetzung“](#complement-mise-en-oeuvre)). Anders als RWP 7.02 angibt, aktiviert `define('WP_CACHE', true)` keinen Cache: Die Konstante lädt nur die Datei `advanced-cache.php`, die die Erweiterung bereitstellt ([Dokumentation](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/)).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Softwarearchitektur, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) haben ein Erfolgskriterium „{{< lang en >}}Server-side caching{{< /lang >}}“ im Blatt [**„{{< lang en >}}Optimize caching and support offline access{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access). Es greift 7.1 auf („{{< lang en >}}Ensure cached content is invalidated and/or refreshed when the underlying content changes{{< /lang >}}“) und macht zwei Einschränkungen:

- den Cache nur dort anwenden, wo er „{{< lang en >}}a clear benefit{{< /lang >}}“ bringt, denn ein Cache will gepflegt werden;
- wenn eine Kopie von den Rechten der Nutzenden abhängt, sie den berechtigten Personen vorbehalten, und nur, solange sie es sind.

Im Blatt [**„{{< lang en >}}Reduce the number and complexity of database queries{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-number-and-complexity-of-database-queries) gilt das Kriterium „{{< lang en >}}Reuse of retrieved data{{< /lang >}}“ im Maßstab einer einzigen Anfrage: Daten einmal lesen und wiederverwenden, statt die Abfrage zu wiederholen.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Seiten wurden am 30. Oktober 2026 mit curl mehrmals hintereinander aufgerufen. Die angegebene Zeit reicht bis zum ersten Byte der Antwort, Verbindungsaufbau eingeschlossen.

| Website | Erklärung | Festgestellter Server-Cache | Erster Aufruf | Weitere Aufrufe |
|---|---|---|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch), Startseite | Erfüllt | Keiner auf der Seite | 0,11 s | 0,07 bis 0,08 s |
| [DiaLog](https://dialog.beta.gouv.fr/carte) (auf Französisch), Kartenkachel | Erfüllt | Keiner | 0,75 s | 0,24 bis 0,28 s |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/) (auf Französisch) | In Prüfung | WP Super Cache | 0,06 s | 0,06 bis 0,08 s |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | Nicht im Einzelnen angegeben | Cache von SPIP, 24 Std. | 0,93 s | 0,14 bis 0,17 s |
| [Website des RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (auf Französisch) | Konform (RGESN 2022) | Statische Website und CDN von GitHub Pages | 0,16 s | 0,04 s |

**Das Kunstmuseum Nantes** führt das Kriterium in seiner [Ökodesign-Erklärung](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) als **„In Prüfung“**, mit der Begründung: „Mit dem Kunden zu klären.“ Die Website hat jedoch einen Server-Cache, den ihre Startseite in einem Kommentar angibt: „{{< lang en >}}Dynamic page generated in 1.040 seconds{{< /lang >}}“, dann „{{< lang en >}}Cached page generated by WP-Super-Cache{{< /lang >}}“. WordPress berechnet die Seite in etwa einer Sekunde, und der Cache liefert sie in 60 bis 80 ms aus. Es fehlen also die Prüfung und die schriftliche Strategie, nicht der Cache.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt das Kriterium mit einem „serverseitigen Cache, um die Zahl der Anfragen zu begrenzen“ als **„Erfüllt“**. Sein am 30. Oktober und dann am 13. Dezember 2026 eingesehener [Quellcode](https://github.com/MTES-MCT/dialog) enthält vier davon:

- den Abfrage-Cache von Doctrine, der die Übersetzung der DQL-Abfragen in SQL speichert, nicht aber ihre Ergebnisse. Der Ergebnis-Cache ist konfiguriert, aber keine Abfrage verwendet ihn;
- die Liste der Straßenbaulastträger, einen Tag lang gespeichert;
- den vollständigen CSV-Export der Datenbank, jede Nacht um 3 Uhr neu erzeugt. Der gefilterte Export wird bei jeder Anfrage berechnet;
- die Kartenbilder des Word-Exports, von einem Browser ohne Oberfläche gezeichnet und dann im Dateispeicher aufbewahrt. Ihr Schlüssel enthält den Streckenverlauf: Eine Änderung erzeugt ein neues Bild, ohne Leeren des Caches.

Dieselbe Erklärung gibt an: „Kein Anwendungs-Cache (kein Bedarf)“. Die Liste der Baulastträger und die Kartenbilder sind jedoch zwei davon.

Die Kacheln der Karte werden bei jedem Aufruf neu berechnet. Ihr Header `Cache-Control: max-age=300, public, s-maxage=300, stale-while-revalidate=300` erlaubt sie in einem gemeinsamen Cache, aber vor der Anwendung steht keiner: Die Antworten tragen weder einen Header `Age` noch `X-Cache`. Ein Nginx-Cache wie in Schritt 2 würde dieselbe Kachel fünf Minuten lang an alle Besuchenden ausliefern.

**SPOTE**, mit SPIP erstellt, kündigt seinen Cache mit dem Header `X-Spip-Cache: 86400` an, also 24 Stunden. Laut der [Dokumentation von SPIP](https://programmer.spip.net/Configuring-the-cache) wird der Cache ungültig, „{{< lang en >}}when changes have been made to any content{{< /lang >}}“. Die Erklärung von SPOTE geht nicht auf die einzelnen Kriterien ein.

**Die Website des RGESN** wird im Voraus erzeugt und vom CDN von GitHub Pages ausgeliefert (`X-Cache: HIT`). Ihre am 28. Februar 2023 zur Fassung 2022 des Referenzrahmens veröffentlichte [Ökodesign-Erklärung](https://ecoresponsable.numerique.gouv.fr/declaration-ecoconception/) (auf Französisch) bewertet das Kriterium in ihrer [Diagnosetabelle](https://ecoresponsable.numerique.gouv.fr/docs/2023/NumEcoDiag-site-ecoresponsable-numerique-gouv-fr-2023-02-28.ods) (auf Französisch) als „konform“: „Alle Seiten sind vorab erzeugt“.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt das Kriterium als **„Nicht erfüllt“**: „Keine serverseitige Caching-Strategie umgesetzt.“

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

- [Kriterium 6.2](../../frontend/6-2_cache-navigateur/) (Browser-Cache): Der Header `Cache-Control` steuert beide Caches zugleich, `max-age` für den Browser, `s-maxage` für die gemeinsamen Caches;
- [Kriterium 3.2](../../architecture/3-2_architecture-elastique/) (elastische Architektur): Ein Cache fängt Besuchsspitzen ab, ohne einen Server hinzuzufügen;
- [Kriterium 2.10](../../specifications/2-10_services-tiers/) (Drittanbieterdienste): Die Antworten einer Dritt-API im Cache zu behalten, erspart ihr wiederholte Aufrufe;
- [Kriterium 7.3](../7-3_traitement-arriere-plan/) (Hintergrundverarbeitung): Eine für einen Cache zu lange Berechnung gehört oft in eine asynchrone Aufgabe.

{{% /tab %}}
{{< /tabs >}}
