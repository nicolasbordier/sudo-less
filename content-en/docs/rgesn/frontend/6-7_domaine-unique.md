---
weight: 700
title: "6.7 - Static resources on a single domain"
description: "RGESN criterion 6.7: serve all resources over HTTP/2 or HTTP/3, group static resources under a single domain name and check the protocol and domains of each page."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service host all of the transferred static resources that it transmits over the same domain?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Frontend |
| **Criterion** | 6.7 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not use HTTP |
| **Occupations concerned** | Systems administrator, Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.7/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce the size of exchanges and requests by using HTTP/2 or HTTP/3 instead of HTTP/1.1 and by limiting the number of different domains for the resources used. The aim is to optimise the use of servers.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Enable HTTP/2 or HTTP/3 and limit the number of different domains for the resources used to take advantage of the multiplexing offered by HTTP/2 or HTTP/3.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if (cumulative conditions):

- all of its resources support HTTP/2 or HTTP/3;
- all static resources, excluding third-party services, are transferred via a single domain name at a given point in time.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Systems administrator, Developer

**1. Record the protocol and domains of each type of page.** In the **Network** tab of the developer tools, display the **Protocol** (`h2`, `h3` or `http/1.1`) and **Domain** columns. Or paste this script into the console, after loading:

```js
const hosts = {};
for (const r of [...performance.getEntriesByType('navigation'), ...performance.getEntriesByType('resource')]) {
  const { host } = new URL(r.name);
  if (!host) continue;
  const h = (hosts[host] ??= { requests: 0, protocols: new Set() });
  h.requests++;
  h.protocols.add(r.nextHopProtocol || 'unknown');
}
console.table(Object.fromEntries(Object.entries(hosts).map(([host, h]) => [host, { requests: h.requests, protocols: [...h.protocols].join(', ') }])));
```

Tested on 30 October 2026 in Chromium 155. The protocol of a third-party domain is displayed as `unknown`: the browser only discloses it with a `Timing-Allow-Origin` header ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/nextHopProtocol)). For a specific domain, curl answers directly:

```sh
curl -sI --http2 -o /dev/null -w 'HTTP/%{http_version}\n' https://example.com/
```

**2. Enable HTTP/2 everywhere**: on the main domain, but also on those of the API, the media or the CDN. With Nginx 1.25.1 and later, one `http2 on;` line in the `server` block is enough. The Nginx and Apache configurations, including HTTP/3, are detailed under [criterion 3.3](../../architecture/3-3_evolution-protocoles/).

**3. Group static resources on a single domain**, preferably that of the pages: the connection already open for the HTML is also used for styles, scripts, images and fonts.
- Host libraries and fonts yourself rather than loading them from a public CDN (see [criterion 4.8](../../ux-ui/4-8_polices-caracteres/)).
- For a map, serve the icons and fonts of the style from the service's domain; a provider's tiles are still a third-party service.
- The testing method does not require this domain to be that of the pages. A separate static domain, such as `static.example.com`, is still compliant if it is the only one, but it costs one more connection.

**4. Remove `preconnect` and `dns-prefetch`** to domains that are no longer used (see [criterion 6.5](../6-5_chargement-ressources/)).

**5. Document** in the ecodesign declaration. For example: “All resources served over HTTP/2. Styles, scripts, images and fonts hosted on example.com. Third-party services: audience measurement.”

{{% /tab %}}

{{% tab tabName="Why a single domain" id="Pourquoi un seul domaine" %}}

Occupation(s) concerned: Systems administrator, Developer

**Each domain costs a connection.** Before the first byte, the browser resolves the name (DNS), opens a TCP connection and negotiates TLS encryption. Recorded on 30 October 2026 in Chromium 155, on a fibre connection, on the sites in the case studies: from 17 to 84 ms for the connection and encryption, plus up to 38 ms of DNS, for each new domain. On a mobile network, each exchange with the server takes longer.

**HTTP/1.1 multiplies connections.** With HTTP/1.1, a connection only carries one request at a time: the browser opens several per domain, six in the Musée d'arts de Nantes analysis. With HTTP/2, a single connection carries all the requests in parallel (multiplexing) and compresses the headers.

**“Domain sharding” has become harmful.** Spreading resources over several domains worked around the HTTP/1.1 limit. According to [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Connection_management_in_HTTP_1.x), with HTTP/2, “domain sharding is no longer useful” and “is even detrimental to performance”.

**HTTP/3 is not mandatory.** The RGESN accepts HTTP/2 or HTTP/3. The browser only uses HTTP/3 once it has been announced, usually by the `Alt-Svc` header of a first response over HTTP/2. According to the [Web Almanac 2024](https://almanac.httparchive.org/en/2024/http), 21 to 22% of home pages are still served over HTTP/1.1, and up to 29% of requests that do not go through a CDN.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Software architect

In [recommendation 6 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) of the [GR491](https://gr491.isit-europe.org/en/) (INR), the criterion [“How many different domains are used?”](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-caching-mechanisms-and-the-implementation-of-06b0b8), with **Low** priority, asks: “Do you use more than 5 different domains? Is it really justified?” Its details: “Using many domains is inefficient from both a performance and a sustainable IT point of view”, whereas caching and access to resources are made easier “when the number of sources is reduced”.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Systems administrator, Software architect

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link three factsheets to criterion 6.7:
- [**RWEB 0083 — “HTTP/2 over HTTP/1”**](https://rweb.greenit.fr/en/fiches/RWEB_0083-http2-over-http1) (rated **4/5** for environmental impact and **5/5** for priority) presents multiplexing, prioritisation and header compression. Its validation rule: **no** request over HTTP/1. It also mentions “server push”, which should no longer be used: Chrome [disabled](https://developer.chrome.com/blog/removing-push) it in 2022, in version 106, in favour of the `103 Early Hints` response;
- [**RWEB 0082 — “Limit the number of domains serving resources”**](https://rweb.greenit.fr/en/fiches/RWEB_0082-limit-the-number-of-domains-serving-resources): each domain requires one more connection. Its threshold of **five** domains is the same as the GR491's; the RGESN is stricter for static resources, with **a single** domain, excluding third-party services. Its only exception is a separate domain for static resources: its example separates the application server, `www.domain.tld`, from the “cookie-less” media server, `media.domain.tld`, so as not to send a cookie with each image. This practice was designed for HTTP/1.1: HTTP/2 compresses repeated headers ([HPACK, RFC 7541](https://www.rfc-editor.org/rfc/rfc7541)), whereas one more domain still costs one more connection;
- [**RWEB 0081 — “Host static resources on a cookie-free domain”**](https://rweb.greenit.fr/en/fiches/RWEB_0081-host-static-resources-on-a-cookie-free-domain) starts from storage: to avoid multiplying domains, the simplest solution is to group all static resources in a single online storage service, such as Amazon's S3. Its validation rule ties in with the RGESN: **at most one** domain serving static resources with a cookie.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Systems administrator, Software architect

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover the criterion's two conditions:
- the “Protocol efficiency” success criterion of the guideline [**“Assess the impact and requirements of data processing”**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing), also mentioned under [criterion 3.3](../../architecture/3-3_evolution-protocoles/), asks to “adopt modern standards like HTTP/2 or HTTP/3 for better performance and lower network overhead”;
- the guideline [**“Use Content Delivery Networks (CDNs) when beneficial”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) is relevant to the second one, because a CDN often serves static resources from a separate domain. The W3C only recommends it “only where it provides clear benefits” and, for a purely local audience, advises to “prefer geographically close hosting instead”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The home pages were recorded on 30 October 2026 in Chromium 155, on first load then after scrolling all the way down. The site's protocol was checked with curl.

| Site | Site protocol | Domains of the site's static resources | Third-party domains | Connections opened |
|---|---|---:|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/), home page | HTTP/2 | 1 | 1 | 2 |
| [DiaLog](https://dialog.beta.gouv.fr/carte), map | HTTP/2 | 1 | 4 | 6 |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | **HTTP/1.1** | 1 | 3 | 9, including 6 to the site |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | HTTP/2 | 1 | 1 | 2 |
| [RGESN site](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | HTTP/2 | 1 | 1 | 2 |

**They all group their static resources on their own domain.** None announces HTTP/3 for this domain, which is not required.

**Musée d'arts de Nantes** (Nantes Métropole) marks the criterion **“Validated”** in its [ecodesign declaration](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/): “Static resources are indeed grouped on a single domain (but cookies should not be used for them).” The grouping is confirmed, but the site responds over **HTTP/1.1**, to the browser as well as to curl: the first condition is not met. The browser opens six encrypted connections to the site, and each request carries its full headers, including cookies. As the server is Nginx, enabling HTTP/2 takes one line and would also settle the question of cookies.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks the criterion **“Validated”**: the hosted resources are “distributed via HTTP2 from our own domain”. This is true for the home page, whose audience measurement comes from a third-party service, stats.beta.gouv.fr. The map page also loads the icons and fonts of the map style from openmaptiles.github.io and openmaptiles.geo.data.gouv.fr, the latter over HTTP/1.1. Hosted on dialog.beta.gouv.fr, they would go through the connection already open. The tiles from the IGN, the French national mapping agency (data.geopf.fr), are still a third-party service.

**SPOTE** sends a cookie of about fifty bytes with each of its 34 static resources: less than 2 KB in all, over HTTP/2. A cookie-free domain, as suggested by the example in RWEB 0082, would bring almost nothing.

**The RGESN site**, hosted on GitHub Pages, serves everything over HTTP/2 from its own domain; only its audience measurement comes from stats.data.gouv.fr. [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks the criterion “Validated”: “All resources are hosted on face.din.developpement-durable.gouv.fr”, and its server also responds over HTTP/2.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Software architect

- [criterion 3.3](../../architecture/3-3_evolution-protocoles/) (evolution of protocols): the configuration of HTTP/2 and HTTP/3;
- [criterion 6.1](../6-1_poids-requetes-ecran/) (weight and requests): HTTP/2 reduces the cost of each request, not their number;
- [criterion 6.3](../6-3_compression-ressources/) (compression): HTTP/2 compresses the headers, 6.3 the content;
- [criterion 4.8](../../ux-ui/4-8_polices-caracteres/) (fonts): fonts hosted on the service's domain;
- [criterion 2.10](../../specifications/2-10_services-tiers/) (third-party services): excluded from the second condition, yet they each add a domain.

{{% /tab %}}
{{< /tabs >}}
