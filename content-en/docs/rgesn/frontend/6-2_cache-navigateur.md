---
weight: 200
title: "6.2 - User-side caching"
description: "RGESN criterion 6.2: set cache headers according to the type of resource (versioned files, pages, data), check the behaviour beyond the immediate visit and document your caching strategy."
icon: "cached"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use caching mechanisms for all of the transferred content that it controls?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Frontend |
| **Criterion** | 6.2 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service is not based on the use of a server |
| **Occupations concerned** | Systems administrator, Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The aim is to reduce the amount of data traffic travelling over the network. Part of digital services’ energy footprint of is tied to the volume of data exchanged over networks, especially when data is transmitted over radio networks (e.g. mobile networks). Reducing the volume of data exchanged on networks for a given application is therefore an important aspect of ecodesign. In most cases, this reduction can be done without degrading the user experience.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

The caching strategy should be adapted to the application context, the type of content (images, CSS files, JavaScript, etc.) that are frequently transferred from the server to the client, and the usage scenario. Set up a caching mechanism on the user side, on the frontend (e.g. HTTP cache). “Offline mode” management can sometimes be highly relevant, sometimes not.

When the same piece of information is likely to be requested multiple times, use temporary local storage to avoid unnecessary network traffic. For example, it is possible to store often used data on the web browser, to limit exchanges with the server.

Check that none of the data intended to be exchanged is superfluous and that the information transmitted is not redundant.

Criterion 6.2 deals with client-side cache. The server-side cache is addressed in criterion 7.1.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate this criterion, a user-side caching mechanism is set up, when the solution is appropriate. In terms of testing methods, access repeatedly and check that the content is retrieved from the cache rather than the server.

Explain the frontend cache strategy in the service's Ecodesign declaration of conformity, including its optimisation with regard to the type of content, the application context and the usage scenarios.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Systems administrator

**1. Version static files.** Build tools add a fingerprint to file names (Webpack, Vite, Hugo with `fingerprint`, Symfony AssetMapper…). The name changes when the content changes: the file can then be cached for a year, without the risk of an outdated version.

**2. Set the headers by type of resource.** With Nginx, if versioned files are stored in a dedicated directory:

```nginx
# Files versioned by the build tool: one year, without revalidation
location /build/ {
    add_header Cache-Control "public, max-age=31536000, immutable";
}

# HTML pages: stored, but revalidated at each visit (304 if unchanged)
location / {
    add_header Cache-Control "no-cache";
}

# Logged-in area: nothing cached
location /account/ {
    add_header Cache-Control "private, no-store";
}
```

Beware of one Nginx rule: according to its [documentation](https://nginx.org/en/docs/http/ngx_http_headers_module.html), the `add_header` directives of a higher level only apply “if and only if there are no add_header directives defined on the current level”. An `add_header` in a `location` block therefore removes the security headers defined at `server` level, unless they are repeated (or `add_header_inherit` is used, since Nginx 1.29.3).

**3. Cache stable API responses** (RWEB factsheets 0072 and 0021). The simplest way is to send a `Cache-Control` from the API itself: `fetch()` uses the browser's HTTP cache, without any extra code.

```http
GET /api/municipalities?department=44

HTTP/2 200
Cache-Control: public, max-age=86400
ETag: "municipalities-44-2026-10"
```

Local storage (`localStorage`, IndexedDB) is only justified for data that the HTTP cache does not cover, for example to work offline. It must not contain personal data on a shared computer.

**4. Decide on offline mode case by case.** A service worker that keeps the essential screens is very useful to staff working in the field, in areas with poor coverage (see [criterion 2.3](../../specifications/2-3_connexion-bas-debit/)). For a content site viewed occasionally, it often downloads more than it saves.

**5. Test beyond the immediate visit.** The RGESN's test, returning to the service and checking that content comes from the cache, is passed by almost all sites when users return within a minute: even a file without `Cache-Control` is reused, for a period that the browser infers from its modification date (see the [“What the HTTP headers say”](#complement-ce-que-disent-les-en-tetes-http) tab). To judge a strategy:
- in the developer tools, **Network** tab, add the `Cache-Control` column (right-click on the column headers, “Response headers”) and check the value for each type of resource;
- return to the service the next day, or after a release: the “Size” column flags a file reused from the cache with the words “disk cache”, and status 304 a revalidation;
- on the command line, `curl -sI https://example.com/build/app.css | grep -i cache-control`.

**6. Document** the strategy in the ecodesign declaration. For example: “Versioned static files (CSS, JavaScript, fonts, interface images): one year (`immutable`). HTML pages: revalidated at each visit (`no-cache`). Logged-in area: no cache (`no-store`). List of municipalities: one day. No offline mode, as the service is used occasionally.”

{{% /tab %}}

{{% tab tabName="What the HTTP headers say" id="Ce que disent les en-têtes HTTP" %}}

Occupation(s) concerned: Developer, Systems administrator

The browser cache obeys the headers sent by the server, defined by the [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111) standard and documented by [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching). Four directives are enough in most cases:

| Header | Effect | For what |
|---|---|---|
| `Cache-Control: public, max-age=31536000, immutable` | Reused for a year without contacting the server | Versioned files (`app.7a0495ae.css`) |
| `Cache-Control: max-age=3600` + `ETag` | Reused for an hour, then revalidated | Non-versioned files (`/css/style.css`) |
| `Cache-Control: no-cache` + `ETag` | Stored, but revalidated at each use: 304 without content if it has not changed | HTML pages |
| `Cache-Control: private, no-store` | Never stored | Personal pages and data |

**Without a header, the browser guesses.** In the absence of an explicit duration, RFC 9111 allows a “heuristic” duration, calculated from the age of the file (`Last-Modified`): “A typical setting of this fraction might be 10%”. [Chromium's source code](https://chromium.googlesource.com/chromium/src/+/main/net/http/http_response_headers.cc) applies exactly this rule. A file modified 30 days ago is kept for 3 days; a file without `Last-Modified` is never reused without going back to the server. The cache therefore often works without a header, but depending on chance modification dates, which is not a strategy.

**Revalidation costs a request, not a download.** Thanks to the `ETag` or `Last-Modified`, the browser asks “has this file changed?” and receives a 304 response of a few hundred bytes. This saves on volume, but each revalidation is still a round trip, which counts in the request budget of [criterion 6.1](../6-1_poids-requetes-ecran/).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Software architect

The [GR491](https://gr491.isit-europe.org/en/) (INR) covers the cache in [recommendation 3 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=3), with **High** priority: [“Do you use caching mechanisms to limit exchanges?”](https://gr491.isit-europe.org/en/crit.php?id=3-frontend-the-reduction-of-the-volumes-of-exchanges-c558db) Its test mentions three checkpoints: “no no-cache directive, browser cache, API cache”. It also explains where to place the cache: “The closer the cache is to the requester it has to serve, the smaller the volume of data in transit and the length of the path taken by the data.” The browser cache is as close as it gets, and this is what 6.2 is about.

The “no no-cache directive” test needs qualifying. `no-cache` does not disable the cache: the response is stored, but revalidated at each use, and the server replies “304” without sending the content again if it has not changed. It is the right directive for an HTML page (see the [“What the HTTP headers say”](#complement-ce-que-disent-les-en-tetes-http) tab). The directive to track down is `no-store`, which prohibits any storage.

The criterion [“Are the browser caches not being blocked by the framework or technology used?”](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-use-of-certain-frameworks-in-particular-24658e), also with **High** priority, targets single-page applications, which “make it difficult to manage the cache on the user device”.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, Systems administrator

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link six factsheets to criterion 6.2. The three main ones cover the three levels of user-side caching.

**Files.** [**RWEB 0075 — “Add Expires or Cache-Control headers”**](https://rweb.greenit.fr/en/fiches/RWEB_0075-add-expires-or-cache-control-headers) asks for the lifetime of CSS, scripts and images to be as long as possible, so that the browser does not request them from the server again. Its Nginx example applies `expires max` to a long list of extensions. According to the [Nginx documentation](https://nginx.org/en/docs/http/ngx_http_headers_module.html), `max` sets an expiry date of 31 December 2037 and a `Cache-Control` of 10 years. This is safe for a file whose name changes each time it is modified, but not for a file that keeps the same name: a modified `/css/style.css` would continue to be served in its old version for years. The factsheet's validation rule, **no** missing `Expires` or `Cache-Control` header, remains right.

**API responses.** [**RWEB 0072 — “Caching Ajax responses”**](https://rweb.greenit.fr/en/fiches/RWEB_0072-caching-ajax-responses) targets responses that will not change in the near future, such as a list of cities, with a threshold of 10% of uncached responses at most. [**RWEB 0021 — “Limit HTTP API calls”**](https://rweb.greenit.fr/en/fiches/RWEB_0021-limit-http-api-calls), linked to criteria 6.2 and [7.1](../../backend/7-1_cache-serveur/), gives durations to be adapted: one call per day for customer reviews, one per hour for a social media feed displayed on the site.

**Data.** [**RWEB 0064 — “Store static data locally”**](https://rweb.greenit.fr/en/fiches/RWEB_0064-store-static-data-locally) mentions the browser's storage mechanisms (IndexedDB, Web Storage, Cache Storage) to avoid round trips to the server.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Systems administrator

The guideline [**“Optimize caching and support offline access”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) sets out the “Client-side caching” success criterion in more detail than the RGESN:
- “use cache-friendly approaches such as versioned filenames for resources that change over time”: **versioned** file names, the condition for a long cache without risk;
- “Verify caching behavior using both initial and repeat visits to ensure that resources are reused where intended without causing stale or inconsistent content or broken functionality”: the RGESN's test, supplemented by the opposite risk, outdated content;
- “Ensure any content with authorization-based access restrictions does not remain accessible after logout”: a **security** requirement that the RGESN does not state.

Its “Offline access” criterion (“Keep essential content and functionality available during network interruptions”) ties in with the RGESN's sentence on offline mode, “sometimes […] highly relevant, sometimes not”. The important word is **essential**: an offline mode that preloads the whole site on the first visit downloads pages that the user may never visit.

The guideline [**“Use Content Delivery Networks (CDNs) when beneficial”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) recalls a less well-known limitation: browser caches are now **partitioned** by site (“cache partitioning”). A library loaded from a public CDN is no longer shared between the sites that use it; it is downloaded once per site.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) validates criteria 6.2 and [7.1](../../backend/7-1_cache-serveur/) together, with, on the device side, the “caching of static files by the browser”.

Four sites were analysed on 20 October 2026 in Chromium 155: a first visit, then a second one in a new tab. On the second visit, they all serve more than 90% of their resources from the cache. The RGESN's test, applied as it stands, therefore validates them all. To go further, the headers of each resource were recorded and Chromium's rule applied, to estimate what would still be cached **one day later**, without any release in the meantime:

| Site | Strategy observed | After one day |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Versioned files (`/build/app.7a0495ae.css`) kept for a year; HTML page revalidated | 32 resources out of 36 cached |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | Most files without `Cache-Control`: duration guessed by the browser | 47 out of 52 cached, 4 to be revalidated |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Most files without `Cache-Control`; HTML page `no-store` | 28 out of 45 cached, 16 to be revalidated |
| [RGESN site](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (GitHub Pages) | All files at 10 minutes (`max-age=600`) | 0 out of 29 cached, 28 to be revalidated |

**DiaLog** applies the strategy in the [“Implementation”](#complement-mise-en-oeuvre) tab: its home page goes from 1,042 KB on the first visit to 7 KB on the second. The sites without `Cache-Control` work correctly, but depending on the age of their files. Musée d'arts de Nantes (Nantes Métropole) in fact marks the criterion **“Validation in progress”** in its [ecodesign declaration](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/): “Client-side caching is not in place.”

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Software architect

- [criterion 6.1](../6-1_poids-requetes-ecran/) (maximum weight and request limit per screen): the cache is the first lever of this budget; on the second visit, a well-configured cache brings the weight of a screen down from nearly 1 MB to a few kilobytes (see the case studies);
- [criterion 2.3](../../specifications/2-3_connexion-bas-debit/) (low-speed connection or offline): for the question of offline mode;
- [criterion 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (requests during input): a cached list of suggestions avoids requesting the same results again at each keystroke;
- [criterion 2.10](../../specifications/2-10_services-tiers/) (third-party services): since the cache has been partitioned by site, a third-party resource is no longer shared between sites, which is an argument for hosting your resources yourself;
- [criterion 6.3](../6-3_compression-ressources/) (compression): a file precompressed at deployment is cached like any other, provided that the `Vary: Accept-Encoding` header is sent;
- [criterion 7.1](../../backend/7-1_cache-serveur/) (server cache for the most frequently used data): it complements the browser cache on the server side, in the Backend family;
- [criterion 6.7](../6-7_domaine-unique/) (static resources on a single domain): it complements this one: resources served from your own domain keep the cache headers you have chosen.

{{% /tab %}}
{{< /tabs >}}
