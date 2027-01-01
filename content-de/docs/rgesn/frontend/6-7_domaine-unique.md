---
weight: 700
title: "6.7 - Statische Ressourcen auf einer einzigen Domain"
description: "Kriterium 6.7 des RGESN: alle Ressourcen über HTTP/2 oder HTTP/3 ausliefern, die statischen Ressourcen auf einem einzigen Domainnamen bündeln und Protokoll und Domains jeder Seite prüfen."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Hostet der digitale Dienst alle übertragenen statischen Ressourcen, die er selbst ausliefert, auf einer einzigen Domain?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Frontend |
| **Kriterium** | 6.7 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst das HTTP-Protokoll nicht verwendet |
| **Betroffene Rollen** | Systemadministration, Entwicklung, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.7/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Den Umfang des Austauschs und der Anfragen verringern, indem HTTP/2 oder HTTP/3 anstelle von HTTP/1.1 verwendet und die Zahl der verschiedenen Domains für die genutzten Ressourcen begrenzt wird. So wird die Beanspruchung der Server optimiert.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

HTTP/2 oder HTTP/3 aktivieren und die Zahl der verschiedenen Domains für die genutzten Ressourcen begrenzen, insbesondere um vom Multiplexing von HTTP/2 oder HTTP/3 zu profitieren.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn (kumulative Bedingungen):

- alle seine Ressourcen HTTP/2 oder HTTP/3 unterstützen;
- die statischen Ressourcen, ausgenommen Drittanbieterdienste, zu einem Zeitpunkt „t“ über einen einzigen Domainnamen übertragen werden.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Systemadministration, Entwicklung

**1. Protokoll und Domains jeder Art von Seite erfassen.** Im Tab **Netzwerk** der Entwicklerwerkzeuge die Spalten **Protokoll** (`h2`, `h3` oder `http/1.1`) und **Domain** einblenden. Oder dieses Skript nach dem Laden in die Konsole einfügen:

```js
const hosts = {};
for (const r of [...performance.getEntriesByType('navigation'), ...performance.getEntriesByType('resource')]) {
  const { host } = new URL(r.name);
  if (!host) continue;
  const h = (hosts[host] ??= { anfragen: 0, protokolle: new Set() });
  h.anfragen++;
  h.protokolle.add(r.nextHopProtocol || 'unbekannt');
}
console.table(Object.fromEntries(Object.entries(hosts).map(([name, h]) => [name, { anfragen: h.anfragen, protokolle: [...h.protokolle].join(', ') }])));
```

Getestet am 30. Oktober 2026 in Chromium 155. Das Protokoll einer Drittdomain erscheint als `unbekannt`: Der Browser teilt es nur mit, wenn ein Header `Timing-Allow-Origin` gesetzt ist ([MDN](https://developer.mozilla.org/de/docs/Web/API/PerformanceResourceTiming/nextHopProtocol)). Für eine bestimmte Domain antwortet curl direkt:

```sh
curl -sI --http2 -o /dev/null -w 'HTTP/%{http_version}\n' https://beispiel.de/
```

**2. HTTP/2 überall aktivieren**: auf der Hauptdomain, aber auch auf denen der API, der Medien oder des CDN. Ab Nginx 1.25.1 genügt eine Zeile `http2 on;` im Block `server`. Die Konfigurationen von Nginx und Apache, HTTP/3 eingeschlossen, stehen ausführlich in [Kriterium 3.3](../../architecture/3-3_evolution-protocoles/).

**3. Die statischen Ressourcen auf einer einzigen Domain bündeln**, vorzugsweise der der Seiten: Die für das HTML bereits offene Verbindung dient auch für Stile, Skripte, Bilder und Schriften.

- Bibliotheken und Schriften selbst hosten, statt sie von einem öffentlichen CDN zu laden (siehe [Kriterium 4.8](../../ux-ui/4-8_polices-caracteres/)).
- Bei einer Karte die Icons und Schriften des Kartenstils von der Domain des Dienstes ausliefern; die Kacheln eines Anbieters bleiben ein Drittanbieterdienst.
- Die Prüfmethode verlangt nicht, dass diese Domain die der Seiten ist. Eine eigene statische Domain wie `static.beispiel.de` bleibt konform, wenn sie die einzige ist, kostet aber eine zusätzliche Verbindung.

**4. Die `preconnect` und `dns-prefetch`** zu aufgegebenen Domains **entfernen** (siehe [Kriterium 6.5](../6-5_chargement-ressources/)).

**5. In der Ökodesign-Erklärung dokumentieren.** Zum Beispiel: „Alle Ressourcen über HTTP/2 ausgeliefert. Stile, Skripte, Bilder und Schriften auf beispiel.de gehostet. Drittanbieterdienste: Reichweitenmessung.“

{{% /tab %}}

{{% tab tabName="Warum eine einzige Domain" id="Pourquoi un seul domaine" %}}

Betroffene Rollen: Systemadministration, Entwicklung

**Jede Domain kostet eine Verbindung.** Vor dem ersten Byte löst der Browser den Namen auf (DNS), öffnet eine TCP-Verbindung und handelt die TLS-Verschlüsselung aus. Am 30. Oktober 2026 in Chromium 155 über eine Glasfaserverbindung auf den Websites der Praxisbeispiele erfasst: 17 bis 84 ms für Verbindung und Verschlüsselung, dazu bis zu 38 ms DNS, für jede neue Domain. In einem Mobilfunknetz dauert jeder Austausch mit dem Server länger.

**HTTP/1.1 vervielfacht die Verbindungen.** Bei HTTP/1.1 überträgt eine Verbindung nur eine Anfrage gleichzeitig: Der Browser öffnet mehrere pro Domain, sechs bei der Erfassung des Kunstmuseums Nantes. Bei HTTP/2 überträgt eine einzige Verbindung alle Anfragen parallel (das Multiplexing) und komprimiert die Header.

**Das „{{< lang en >}}domain sharding{{< /lang >}}“ ist schädlich geworden.** Die Ressourcen auf mehrere Domains zu verteilen, umging die Grenze von HTTP/1.1. Laut [MDN](https://developer.mozilla.org/de/docs/Web/HTTP/Guides/Connection_management_in_HTTP_1.x) gilt bei HTTP/2: „{{< lang en >}}domain sharding is no longer useful{{< /lang >}}“ und es „{{< lang en >}}is even detrimental to performance{{< /lang >}}“.

**HTTP/3 ist nicht verpflichtend.** Das RGESN akzeptiert HTTP/2 oder HTTP/3. Der Browser verwendet HTTP/3 erst nach einer Ankündigung, meist durch den Header `Alt-Svc` einer ersten HTTP/2-Antwort. Laut dem [Web Almanac 2024](https://almanac.httparchive.org/en/2024/http) werden 21 bis 22 % der Startseiten noch über HTTP/1.1 ausgeliefert und bis zu 29 % der Anfragen, die nicht über ein CDN laufen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

In der [Empfehlung Nr. 6 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) des [GR491](https://gr491.isit-europe.org/en/) (INR) fragt das Kriterium [„Wie viele verschiedene Domains werden verwendet?“](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-caching-mechanisms-and-the-implementation-of-06b0b8), mit Priorität **Low**: „Verwenden Sie mehr als 5 verschiedene Domains? Ist das wirklich gerechtfertigt?“ Seine Erläuterungen: „Die Verwendung zahlreicher Domains ist sowohl aus Sicht der Leistung als auch der verantwortungsvollen Digitalisierung ineffizient“, während Cache und Zugriff auf die Ressourcen einfacher werden, „wenn die Zahl der Quellen verringert wird“.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Systemadministration, Softwarearchitektur

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet Kriterium 6.7 drei Blätter zu:

- [**RWEB 0083 – „HTTP/2 gegenüber HTTP/1 bevorzugen“**](https://rweb.greenit.fr/en/fiches/RWEB_0083-http2-over-http1) (mit **4/5** bei den Umweltauswirkungen und **5/5** bei der Priorität bewertet) stellt Multiplexing, Priorisierung und Header-Komprimierung vor. Sein Validierungsprinzip: **keine** Anfrage über HTTP/1. Es nennt auch den „Server Push“, der nicht mehr zu verwenden ist: Chrome hat ihn 2022 in Version 106 [deaktiviert](https://developer.chrome.com/blog/removing-push), zugunsten der Antwort `103 Early Hints`;
- [**RWEB 0082 – „Die Zahl der Domains begrenzen, die Ressourcen ausliefern“**](https://rweb.greenit.fr/en/fiches/RWEB_0082-limit-the-number-of-domains-serving-resources): Jede Domain verlangt eine zusätzliche Verbindung. Sein Schwellenwert von **fünf** Domains ist der des GR491; das RGESN ist bei statischen Ressourcen strenger, mit **einer einzigen** Domain, ausgenommen Drittanbieterdienste. Seine einzige Ausnahme ist eine getrennte Domain für statische Ressourcen: Sein Beispiel trennt den Anwendungsserver, `www.domain.tld`, vom „cookie-less“ Medienserver, `media.domain.tld`, um nicht mit jedem Bild ein Cookie zu senden. Diese Praxis war für HTTP/1.1 gedacht: HTTP/2 komprimiert wiederholte Header ([HPACK, RFC 7541](https://www.rfc-editor.org/rfc/rfc7541)), während eine zusätzliche Domain immer eine zusätzliche Verbindung kostet;
- [**RWEB 0081 – „Statische Ressourcen auf einer Domain ohne Cookie hosten“**](https://rweb.greenit.fr/en/fiches/RWEB_0081-host-static-resources-on-a-cookie-free-domain) geht von der Speicherung aus: Um die Domains nicht zu vervielfachen, „ist es am einfachsten, alle statischen Ressourcen bei einem einzigen Onlinespeicherdienst zu bündeln“, etwa dem Dienst S3 von Amazon. Sein Validierungsprinzip entspricht dem RGESN: **höchstens eine** Domain, die statische Ressourcen mit einem Cookie ausliefert.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Systemadministration, Softwarearchitektur

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken beide Bedingungen des Kriteriums ab:

- Das Erfolgskriterium „{{< lang en >}}Protocol efficiency{{< /lang >}}“ des Blatts [**„{{< lang en >}}Assess the impact and requirements of data processing{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing), das auch [Kriterium 3.3](../../architecture/3-3_evolution-protocoles/) nennt, verlangt „{{< lang en >}}adopt modern standards like HTTP/2 or HTTP/3 for better performance and lower network overhead{{< /lang >}}“;
- das Blatt [**„{{< lang en >}}Use Content Delivery Networks (CDNs) when beneficial{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) berührt die zweite, denn ein CDN liefert statische Ressourcen oft von einer eigenen Domain aus. Das W3C empfiehlt es „{{< lang en >}}only where it provides clear benefits{{< /lang >}}“ und rät bei einem rein lokalen Publikum: „{{< lang en >}}prefer geographically close hosting instead{{< /lang >}}“.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Startseiten wurden am 30. Oktober 2026 in Chromium 155 beim ersten Laden und nach vollständigem Scrollen erfasst. Das Protokoll der Website wurde mit curl geprüft.

| Website | Protokoll der Website | Domains der statischen Ressourcen der Website | Drittdomains | Geöffnete Verbindungen |
|---|---|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch), Startseite | HTTP/2 | 1 | 1 | 2 |
| [DiaLog](https://dialog.beta.gouv.fr/carte) (auf Französisch), Karte | HTTP/2 | 1 | 4 | 6 |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/) (auf Französisch) | **HTTP/1.1** | 1 | 3 | 9, davon 6 zur Website |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | HTTP/2 | 1 | 1 | 2 |
| [Website des RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (auf Französisch) | HTTP/2 | 1 | 1 | 2 |

**Alle bündeln ihre statischen Ressourcen auf ihrer eigenen Domain.** Keine kündigt HTTP/3 für diese Domain an, was nicht verlangt ist.

**Das Kunstmuseum Nantes** führt das Kriterium in seiner [Ökodesign-Erklärung](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) als **„Erfüllt“**: „Die statischen Ressourcen sind auf derselben Domain gebündelt (aber für diese sollten keine Cookies verwendet werden).“ Die Bündelung bestätigt sich, aber die Website antwortet über **HTTP/1.1**, dem Browser wie curl: Die erste Bedingung ist nicht erfüllt. Der Browser öffnet sechs verschlüsselte Verbindungen zur Website, und jede Anfrage trägt ihre Header vollständig, Cookies eingeschlossen. Da der Server Nginx ist, lässt sich HTTP/2 mit einer Zeile aktivieren, was auch die Frage der Cookies lösen würde.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt das Kriterium als **„Erfüllt“**: Die gehosteten Ressourcen werden „über HTTP2 von unserer eigenen Domain ausgeliefert“. Das stimmt für die Startseite, deren Reichweitenmessung von einem Drittanbieterdienst kommt, stats.beta.gouv.fr. Die Kartenseite lädt zusätzlich die Icons und Schriften des Kartenstils von openmaptiles.github.io und openmaptiles.geo.data.gouv.fr, Letzteres über HTTP/1.1. Auf dialog.beta.gouv.fr gehostet, würden sie über die bereits offene Verbindung laufen. Die Kacheln des IGN (französisches Geoinformationsinstitut, data.geopf.fr) bleiben ein Drittanbieterdienst.

**SPOTE** sendet mit jeder seiner 34 statischen Ressourcen ein Cookie von etwa fünfzig Byte: insgesamt weniger als 2 KB über HTTP/2. Eine Domain ohne Cookie, wie sie das Beispiel von RWEB 0082 vorschlägt, brächte fast nichts.

**Die Website des RGESN**, auf GitHub Pages gehostet, liefert alles über HTTP/2 von ihrer eigenen Domain aus; nur ihre Reichweitenmessung kommt von stats.data.gouv.fr. [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt das Kriterium als „Erfüllt“: „Alle Ressourcen werden auf face.din.developpement-durable.gouv.fr gehostet“, und auch sein Server antwortet über HTTP/2.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Softwarearchitektur

- [Kriterium 3.3](../../architecture/3-3_evolution-protocoles/) (Weiterentwicklung der Protokolle): die Konfiguration von HTTP/2 und HTTP/3;
- [Kriterium 6.1](../6-1_poids-requetes-ecran/) (Gewicht und Anfragen): HTTP/2 senkt die Kosten jeder Anfrage, nicht ihre Zahl;
- [Kriterium 6.3](../6-3_compression-ressources/) (Komprimierung): HTTP/2 komprimiert die Header, 6.3 den Inhalt;
- [Kriterium 4.8](../../ux-ui/4-8_polices-caracteres/) (Schriftarten): auf der Domain des Dienstes gehostete Schriften;
- [Kriterium 2.10](../../specifications/2-10_services-tiers/) (Drittanbieterdienste): Sie sind von der zweiten Bedingung ausgenommen, fügen aber jeweils eine Domain hinzu.

{{% /tab %}}
{{< /tabs >}}
