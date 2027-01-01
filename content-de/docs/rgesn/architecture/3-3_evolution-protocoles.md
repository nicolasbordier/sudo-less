---
weight: 300
title: "3.3 - Technische Weiterentwicklung der Protokolle"
description: "Kriterium 3.3 des RGESN: warum und wie der Dienst angesichts der Weiterentwicklung der Netzprotokolle (IPv6, HTTPS/TLS, Protokolle für den Datenaustausch) zukunftsfähig bleibt."
icon: "network_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Kann der digitale Dienst mit der technischen Weiterentwicklung der Protokolle Schritt halten?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Architektur |
| **Kriterium** | 3.3 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Internetverbindung nutzt |
| **Betroffene Rollen** | Systemarchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.3/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Wahl der Protokolle, die dem Netzaustausch des entwickelten digitalen Dienstes zugrunde liegen, wirkt sich auf die Beanspruchung der Infrastruktur aus, aber auch auf die Lebensdauer des digitalen Dienstes. Unterstützt der digitale Dienst technische Weiterentwicklungen der Protokolle nicht, können einzelne Module oder Funktionen gestört sein. Diese Obsoleszenzrisiken zu berücksichtigen, um bei den Protokollen die beste Wahl zu treffen, begrenzt die nötigen Updates und Modernisierungen und macht den digitalen Dienst langlebiger und zukunftsfähiger. Ziel ist es also, die Obsoleszenz des Dienstes zu begrenzen, die sich aus der Obsoleszenz der verwendeten Protokolle ergibt, und dabei insbesondere Folgendes zu berücksichtigen:

- **Adressierungsprotokoll**: Angesichts der Knappheit von IPv4 und der Verbreitung von IPv6 (mittelfristig werden manche Internetzugänge keine IPv4-Konnektivität mehr bieten) sichert ein über IPv6 verfügbarer Dienst seine Zukunftsfähigkeit. Diese Wahl begrenzt auch die Zahl der nötigen Plattformen und den damit verbundenen Energieverbrauch bei Netzbetreibern, die IPv4-Adressen auf mehrere Kunden aufteilen. IPv6 muss nicht über die CG-Nat-Plattform laufen, die viel Hardware und Energie kostet ([siehe die Videopräsentation „Adressierung und Umstellung auf IPv6“ vom Dezember 2023](https://www.dailymotion.com/video/x8qpqtz), auf Französisch).
- **Verschlüsselungs-/Authentifizierungsprotokoll**: Die Browser gehen dazu über, das HTTP-Protokoll zu blockieren und HTTPS vorzuschreiben, das damit die zukunftsfähigste Wahl ist. Außerdem muss die TLS-Verschlüsselungsschicht an die Weiterentwicklung dieses Protokolls angepasst werden, da die alten TLS-Versionen (TLS v1.0 und TLS v1.1) von den Webbrowsern nicht mehr unterstützt werden.
- **Protokoll für den Datenaustausch**: sicherstellen, dass das gewählte Protokoll zur Art der ausgetauschten Inhalte passt.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Prüfen, dass die Wahl der dem Dienst zugrunde liegenden Protokolle – für Adressierung, Authentifizierung und Verschlüsselung sowie Datenaustausch – die Zukunftsfähigkeit des Dienstes fördert. Je nach Funktionen des Dienstes insbesondere folgende Maßnahmen erwägen:

- Prüfen, dass der Dienst über IPv6 erreichbar ist, und eine IPv6-Teststrategie festlegen, die Tests von einem Gerät mit deaktivierter IPv4-Konnektivität einschließt. Ziel: Code oder Funktionen aufspüren, die nur mit IPv4 funktionieren und mittelfristig, mit dem Wegfall von IPv4, unbrauchbar werden.
- Das Authentifizierungs- und Verschlüsselungsprotokoll HTTPS verwenden. Greifen Nutzende über ihren Browser auf den digitalen Dienst zu, ist HTTPS statt HTTP meistens Pflicht (ein sicheres Mittel zur Übertragung personenbezogener Daten schreibt Artikel 32 der DSGVO vor).
- Beim Sicherheitsprotokoll muss die verwendete TLS-Version die neueste Version unterstützen (bei Abfassung dieses Referenzrahmens: TLS v1.3). Bei Apache lautet die empfohlene Konfigurationszeile zum Beispiel „`SSLProtocol al -SSLv3 -TLSv1 -TLSv1.1`“; damit werden neue TLS-Versionen aktiviert, sobald sie verfügbar sind, und sicherheitstechnisch problematische TLS-Versionen deaktiviert.
- Bei den Protokollen für den Datenaustausch wird empfohlen, die verfügbaren Protokolle nach Art der Inhalte und gewünschten Funktionen zu vergleichen. Diese Bewertung sollte Kriterien wie die Effizienz der Datenübertragung, die Latenz, die Kompatibilität mit den verwendeten Technologien und die Umweltauswirkungen jedes Protokolls berücksichtigen. Zum Beispiel:
  - Für Video: Multicast, HTTP Live Streaming (HLS), Real-Time Messaging Protocol (RTMP), Web Real-Time Communications (WebRTC) …
  - Für APIs: REST, SOAP, GraphQL, Protocol Buffers …

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Umsetzung prüfen und dabei sicherstellen:

- dass die verschiedenen Komponenten des digitalen Dienstes einwandfrei funktionieren:
  - über IPv6 und ohne Aufruf eines Drittanbieterdienstes, der nur IPv4 unterstützt;
  - über HTTPS und nicht über HTTP;
- dass die neueste TLS-Version (bei Abfassung dieses Referenzrahmens: TLS v1.3) unterstützt wird;
- dass das verwendete Protokoll unter Berücksichtigung seines ökologischen Fußabdrucks zu den übertragenen Inhalten passt, was geschehen kann, indem:
  - die technischen Merkmale des Protokolls im Hinblick auf den Bedarf des Dienstes analysiert oder sogar Testszenarien oder Leistungsvergleiche durchgeführt werden;
  - die Umweltauswirkungen des verwendeten Protokolls berücksichtigt werden, insbesondere der Energieverbrauch und die für seine Nutzung nötigen IT-Ressourcen.

Das Kriterium ist erfüllt, wenn die Wahl der für den Betrieb des Dienstes nötigen Protokolle dessen Zukunftsfähigkeit sichert und je nach seinen Funktionen die genannten Bedingungen einhält. Die verwendeten Protokolle in der Ökodesign-Erklärung dokumentieren.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

**1. Die IPv6-Adressierung jeder Domain prüfen**, auch die der aufgerufenen APIs und Drittanbieterdienste, da die Prüfmethode jeden Drittanbieterdienst ausschließt, der nur IPv4 unterstützt:

```sh
dig +short AAAA exemple.fr
```

Eine leere Antwort weist auf eine Domain hin, die nur über IPv4 erreichbar ist. Das kommt häufig vor: Am 12. Dezember 2026 gaben weder ecoresponsable.numerique.gouv.fr, das das RGESN veröffentlicht, noch github.com oder api.github.com eine IPv6-Adresse an. Bei der ersten Domain liegt die Korrektur in der DNS-Zone: GitHub Pages, wo sie gehostet ist, stellt IPv6-Adressen bereit (`2606:50c0:8000::153` bis `2606:50c0:8003::153`), die als AAAA-Einträge anzugeben sind.

**2. Von einem Rechner ohne IPv4 aus testen**, wie es die Umsetzung verlangt. `curl -6 -sI https://beispiel.de/` prüft eine Domain. Für einen vollständigen Nutzungsweg mit seinen Drittanbieterdiensten IPv4 auf einem Linux-Rechner deaktivieren, den Dienst durchgehen und im Tab **Netzwerk** der Entwicklerwerkzeuge nach fehlgeschlagenen Anfragen suchen:

```sh
nmcli connection modify "<connexion>" ipv4.method disabled
nmcli connection up "<connexion>"
```

Nach dem Test `ipv4.method auto` wiederherstellen. Den Test an einem Festnetzanschluss durchführen: In einem Mobilfunknetz kann die NAT64-Übersetzung des Betreibers einen Dienst verdecken, der nur IPv4 unterstützt.

**3. HTTPS prüfen**: `curl -sI http://beispiel.de/` muss eine dauerhafte Weiterleitung (301 oder 308) auf `https://` zurückgeben und die HTTPS-Antwort den Header `Strict-Transport-Security`, durch den der Browser bei späteren Besuchen direkt HTTPS verwendet.

**4. Die akzeptierten TLS-Versionen prüfen**:

```sh
for v in tls1_3 tls1_2 tls1_1 tls1; do
  printf '%s : ' $v
  openssl s_client -connect exemple.fr:443 -servername exemple.fr -$v -cipher DEFAULT@SECLEVEL=0 </dev/null 2>/dev/null \
    | grep -q 'Cipher is (NONE)' && echo abgelehnt || echo akzeptiert
done
```

Das erwartete Ergebnis: TLS 1.3 und 1.2 akzeptiert, 1.1 und 1.0 abgelehnt. Die Option `-cipher DEFAULT@SECLEVEL=0` ist bei OpenSSL 3 nötig: Ohne sie lehnt der Client TLS 1.1 und 1.0 ab, und der Test zeigt „abgelehnt“ an, selbst wenn der Server sie akzeptiert. Die Apache-Zeile in der Umsetzung enthält einen Tippfehler: Richtig ist `SSLProtocol all -SSLv3 -TLSv1 -TLSv1.1`. Bei Nginx: `ssl_protocols TLSv1.2 TLSv1.3;`. Für ein umfassenderes Audit siehe die [„Testwerkzeuge“](#complement-outils-de-test).

**5. Das Protokoll für den Datenaustausch** jedes Datenstroms **begründen**, mithilfe der Tabs [„Protokolle für den Datenaustausch“](#complement-protocoles-dechange-de-donnees) und [„HTTP/2 und HTTP/3 aktivieren“](#complement-activer-http2-et-http3). Die Spalte **Protokoll** im Tab Netzwerk, die sich mit einem Rechtsklick auf die Spaltenköpfe einblenden lässt, zeigt `h2` oder `h3` für jede Ressource, auch für die der Drittanbieterdienste.

**6. Dokumentieren**, und zwar in der Ökodesign-Erklärung, für jede Domain: IPv6, HTTPS-Weiterleitung und HSTS, akzeptierte TLS-Versionen, HTTP-Version und das gewählte Austauschformat mit seiner Begründung.

{{% /tab %}}

{{% tab tabName="Protokolle für den Datenaustausch" id="Protocoles d'échange de données" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

Das Kriterium nennt REST, SOAP, GraphQL und Protocol Buffers, ohne sich festzulegen: Die Wahl hängt vom Kontext ab.

- [**REST**](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm): am einfachsten umzusetzen und zu debuggen und als einziges der drei in der Lage, dank stabiler Adressen den HTTP-Cache (Browser, CDN) voll zu nutzen;
- [**GraphQL**](https://graphql.org/): Der Client fragt nur die Felder ab, die er braucht, um den Preis einer zusätzlichen Verarbeitung auf dem Server bei jeder Anfrage;
- [**gRPC**](https://grpc.io/) und [**Protocol Buffers**](https://protobuf.dev/): eine binäre Kodierung über HTTP/2, geeignet für den internen Austausch großer Mengen zwischen Diensten.

**Das Kodierungsformat zählt weniger, als oft behauptet wird.** Die häufig genannten Gewinne von 20 bis 50 % bei Binärformaten sind gegenüber unkomprimiertem JSON gemessen. Die Studie [„{{< lang en >}}A Benchmark of JSON-compatible Binary Serialization Specifications{{< /lang >}}“](https://arxiv.org/abs/2201.03051) (Viotti und Kinderkhedia, University of Oxford, 2022) vergleicht sie mit **komprimiertem** JSON (bestes Ergebnis aus GZIP, LZ4 und LZMA) an 27 repräsentativen Dokumenten aus den 480 der Testsuite SchemaStore:

| Format (komprimiert) | Schema | Medianer Gewinn gegenüber komprimiertem JSON | Typische Verwendung |
|---|---|---:|---|
| [Apache Avro](https://avro.apache.org/) | Ja | 52,2 % | Ereignisströme (Kafka), Datenpipelines |
| [Protocol Buffers](https://protobuf.dev/) | Ja | 46,4 % | gRPC, Austausch zwischen Diensten, mobile APIs |
| [CBOR](https://cbor.io/) ([RFC 8949](https://www.rfc-editor.org/rfc/rfc8949)) | Nein | 8,8 % | Vernetzte Geräte (CoAP), WebAuthn |
| [MessagePack](https://msgpack.org/) | Nein | 7,5 % | Echtzeit über WebSocket |

Ist die HTTP-Komprimierung eingerichtet ([Kriterium 6.3](../../frontend/6-3_compression-ressources/)), bringt ein Binärformat **ohne Schema** fast nichts. Der Gewinn kommt von Formaten **mit Schema**, die die Feldnamen nicht in jeder Nachricht mitsenden.

Ein kompaktes Format verringert die Größe der Antwort, eine Antwort aus einem Cache erspart jedoch die Anfrage selbst, was oft der größere Gewinn ist.

{{% /tab %}}

{{% tab tabName="HTTP/2 und HTTP/3 aktivieren" id="Activer HTTP/2 et HTTP/3" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

**Nginx**:

- HTTP/2: Seit Nginx 1.25.1 ersetzt die eigene Direktive `http2 on;` den alten Parameter `listen ... http2`:
  ```nginx
  server {
      listen 443 ssl;
      http2 on;
      ssl_certificate     server.crt;
      ssl_certificate_key server.key;
  }
  ```
- HTTP/3: erfordert das Modul `--with-http_v3_module`, das in manchen Paketen fehlt, und beruht auf QUIC (UDP):
  ```nginx
  server {
      listen 443 quic reuseport;
      listen 443 ssl;
      http3 on;
      ssl_certificate     server.crt;
      ssl_certificate_key server.key;
      add_header Alt-Svc 'h3=":443"; ma=86400';
  }
  ```
  Der Header `Alt-Svc` teilt den Browsern mit, dass HTTP/3 auf demselben Port über UDP verfügbar ist.

**Apache httpd**:

- HTTP/2: `mod_http2` aktivieren und dann die unterstützten Protokolle mit der Direktive `Protocols` angeben:
  ```apache
  LoadModule http2_module modules/mod_http2.so
  Protocols h2 http/1.1
  ```
  Das erste Protokoll der Liste wird bevorzugt.
- HTTP/3: **Apache httpd unterstützt es nicht**, da ein QUIC-Modul fehlt. Einen Reverse Proxy oder ein CDN davorschalten, das es beherrscht (Nginx, Caddy …).

{{% /tab %}}

{{% tab tabName="Testwerkzeuge" id="Outils de test" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

- Der Website-Test von [internet.nl](https://internet.nl/) prüft bei einer öffentlichen Domain die IPv6-Adressierung, die Weiterleitung auf HTTPS, die akzeptierten TLS-Versionen und den HSTS-Header. Er testet nur die eingegebene Domain: Die aufgerufenen Drittanbieterdienste werden mit Schritt 1 der [„Umsetzung“](#complement-mise-en-oeuvre) geprüft.
- [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) auditiert die TLS-Konfiguration eines öffentlichen Servers (unterstützte Versionen, Cipher Suites, Note von A bis F); [testssl.sh](https://testssl.sh/) leistet dasselbe auf der Kommandozeile, was nützlich ist, um es in CI/CD einzubinden oder einen nicht öffentlich erreichbaren Server zu testen.
- Der [Mozilla SSL Configuration Generator](https://ssl-config.mozilla.org/) erzeugt für jeden Server (Apache, Nginx …) eine TLS-Konfiguration ohne veraltete Versionen, wie die Apache-Zeile in der [„Umsetzung“](#rgesn-mise-en-oeuvre) des Kriteriums.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken sich direkt mit diesem Kriterium im Blatt [**„{{< lang en >}}Assess the impact and requirements of data processing{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing): „{{< lang en >}}Choose communication protocols that balance user needs, security, and sustainability... Prioritize secure options like HTTPS and SFTP/SSH, avoid insecure legacy protocols such as HTTP and FTP, and adopt modern standards like HTTP/2 or HTTP/3 for better performance and lower network overhead.{{< /lang >}}“

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“**: „Der digitale Dienst beruht auf dem HTTPS-Protokoll. Die verwendete TLS-Version unterstützt die neueste Version (...): TLS v1.3. Bislang ist der digitale Dienst jedoch nicht über IPv6 erreichbar.“

Die Verschlüsselung (HTTPS, TLS 1.3) ist konform; die Adressierung ist es mangels IPv6 nicht. Der dritte Teil, das Protokoll für den Datenaustausch, ist nicht dokumentiert: Die Erklärung sagt nur, die Protokolle seien „zukunftsfähig und für seine Funktionen geeignet“.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) ist in derselben Lage, HTTPS mit TLS 1.3, aber kein IPv6, und kommt zum umgekehrten Schluss: „Erfüllt“, mit folgender „Einschränkung: IPv6 vom Hosting-Anbieter Scalingo noch nicht unterstützt“. Die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt IPv6: Die Schlussfolgerung von FACE ist die richtige. Am 13. Dezember 2026 gab dialog.beta.gouv.fr weiterhin keine IPv6-Adresse an.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) erfüllt das Kriterium nach eigener Angabe: „Die Website unterstützt das HTTPS-Protokoll (mit einer aktuellen TLS-Version) und ist über IPV6 erreichbar.“ Am 13. Dezember 2026 hatte ihre Domain keinen AAAA-Eintrag, was sich schon mit Schritt 1 der [„Umsetzung“](#complement-mise-en-oeuvre) erkennen lässt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen das Kriterium als erfüllt, ohne auf die Protokolle einzugehen, und verweisen auf die Updates des Debian-Systems ihres Servers. Dank Cloudflare vor der Website bestätigt der Test IPv6 und TLS 1.3. Am 13. Dezember 2026 akzeptierte die Website jedoch noch TLS 1.0 und 1.1, die nach der [„Umsetzung“](#rgesn-mise-en-oeuvre) des Kriteriums zu deaktivieren sind; bei Cloudflare lässt sich eine Mindestversion festlegen.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (Website der ADEME, Audit durch Conserto, auf Französisch) führt das Kriterium mit einem Satz als erfüllt: „Der Hosting-Anbieter Datacampus ist über IPv6 / HTTPS / TLS 1.3 erreichbar.“ Der Datenaustausch wird nicht behandelt, und der Hosting-Anbieter steht nicht für die Drittanbieterdienste ein, die die Prüfmethode einschließt: Dasselbe Audit nennt mindestens zwei, Google Tag Manager und den Rechner von impactco2.fr (siehe [Kriterium 2.10](../../specifications/2-10_services-tiers/#plus-loin-retours-dexperience)).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

- [Kriterium 6.7](../../frontend/6-7_domaine-unique/) (einzige Domain): HTTP/2 und HTTP/3 auf allen Domains des Dienstes;
- [Kriterium 6.3](../../frontend/6-3_compression-ressources/) (Komprimierung der Ressourcen): HTTP/2 komprimiert die Header, 6.3 den Inhalt;
- [Kriterium 1.7](../../strategie/1-7_niveau-chiffrement/) (Verschlüsselungsniveau): die zu unterstützenden TLS-Versionen.

{{% /tab %}}
{{< /tabs >}}
