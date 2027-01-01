---
weight: 100
title: "7.1 - Server cache for the most popular data"
description: "RGESN criterion 7.1: identify the most expensive and most requested responses, cache them on the server side for a period suited to each type of content, plan how they are refreshed and check that the cache is really used."
icon: "memory"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service use a cache server system for the most popular data?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Backend |
| **Criterion** | 7.1 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service is based on requests that cannot be cached, or does not rely on server response |
| **Occupations concerned** | Systems administrator, Developer, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.1/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Limit the consumption of IT resources.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Identify the most popular data, API entries, resources to cache to avoid regenerating them. Configure an expiration time to refresh them, for instance, by automatically invalidating the cache after a set amount of time, or by using cache purge mechanisms when a data refresh is performed.

Criterion 7.1 relates to the server-side cache. Not to be confused with criterion 6.2 which deals with client-side cache.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate this criterion:

- Verify the configuration of the server caching systems used and ensure that the most used resources are cached.
- Examine the presence and expiration rules that must be correctly set up according to the characteristics of each feature (static resources, dynamic content, real-time data, personalised information, etc.).
- Make sure there is a cache refresh mechanism.

Explain the server-side cache management strategy in the service's Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Systems administrator, Developer

**1. Identify the most expensive responses.** Add the duration of each request to the Nginx log:

```nginx
log_format timing '$request_time $upstream_response_time "$request"';
access_log /var/log/nginx/timing.log timing;
```

After a few days, rank the addresses by cumulative response time:

```sh
awk '{split($4, u, "?"); t[u[1]] += $1; n[u[1]]++} END {for (k in t) printf "%8.1f s %6d %s\n", t[k], n[k], k}' /var/log/nginx/timing.log | sort -rn | head -20
```

**2. Cache public pages in front of the application**, here with Nginx:

```nginx
# http block
proxy_cache_path /var/cache/nginx/pages levels=1:2 keys_zone=pages:10m max_size=1g inactive=1h;

# server block
location / {
    proxy_pass http://application;
    proxy_cache pages;
    proxy_cache_valid 200 10m;
    proxy_cache_use_stale error timeout updating;
    proxy_cache_background_update on;
    proxy_cache_lock on;
    proxy_cache_bypass $cookie_PHPSESSID;
    proxy_no_cache $cookie_PHPSESSID;
    add_header X-Cache-Status $upstream_cache_status always;
}
```

The `proxy_cache_bypass` and `proxy_no_cache` directives exclude logged-in visitors. The application's `Cache-Control` header takes precedence over `proxy_cache_valid`, and a response that sets a cookie is not stored ([documentation](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache_valid)). The application must therefore send `Cache-Control: public, s-maxage=…`, without a cookie, on pages that can be shared. On a CMS, the cache extension does the same job.

The open source version of Nginx cannot purge its cache: the `proxy_cache_purge` directive is reserved for the commercial offer ([documentation](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache_purge)). Pages are therefore refreshed when they expire, here after 10 minutes. To purge on publication, you need a cache that allows it, such as Varnish, or the CMS's cache extension.

**3. Cache expensive computations in the application**, with an expiration time and invalidation on modification. With Symfony:

```php
public function __construct(private TagAwareCacheInterface $cache) {}

public function countContents(int $category): int
{
    return $this->cache->get("category_{$category}_count", function (ItemInterface $item) use ($category) {
        $item->expiresAfter(3600);
        $item->tag("category_{$category}");
        return $this->repository->countByCategory($category);
    });
}

// Each time a piece of content in the category is modified:
$this->cache->invalidateTags(["category_{$category}"]);
```

With WordPress, the [Transients API](https://developer.wordpress.org/apis/transients/) does the same (RWP 4.01, whose example tests the condition the wrong way round):

```php
$latest = get_transient( 'latest_posts' );
if ( false === $latest ) {
    $latest = get_posts( array( 'numberposts' => 5 ) );
    set_transient( 'latest_posts', $latest, HOUR_IN_SECONDS );
}

// Each time a post is saved:
add_action( 'save_post_post', function () {
    delete_transient( 'latest_posts' );
} );
```

For a result used by everyone, such as a full export, a scheduled task can regenerate it every night.

**4. Keep the cache in memory** (Redis, Memcached, APCu), as RWEB 0073 suggests, and enable the language's opcode cache (OPcache for PHP).

**5. Check that the cache is really used.** Call the same page several times and compare the time to first byte:

```sh
for i in 1 2 3; do curl -s -o /dev/null -w '%{time_appconnect} %{time_starttransfer}\n' https://example.com/; done
```

The first number measures the opening of the connection, which is included in the second. The `X-Cache-Status: HIT` header from step 2 confirms a response served from the cache.

**6. Document** the strategy in the ecodesign declaration. For example: “Public pages cached by Nginx, refreshed after 10 minutes. Map tiles cached for 5 minutes. Full export regenerated every night. No shared cache for logged-in users' pages.”

{{% /tab %}}

{{% tab tabName="What should be cached?" id="Que mettre en cache ?" %}}

Occupation(s) concerned: Software architect, Developer

The testing methods ask for expiration rules suited to each feature. An example, to be adapted:

| Response | Cache | Duration | Refresh |
|---|---|---|---|
| Public pages (news, factsheets) | Full page, by the reverse proxy or the CMS | 10 min to 24 h | Purge on publication |
| Expensive shared computations (counts, map tiles, exports) | Application cache, in memory or in a file | Update rate of the data | Scheduled regeneration or invalidation on modification |
| Responses from a third-party API (geocoding, reference data) | Application cache | According to its `Cache-Control` header and its terms of use | Expiration |
| Real-time data | None, or application cache | One to a few seconds | Expiration |
| Pages of a logged-in user | No shared cache | — | — |

**The most used first.** A page served a thousand times a day in 1 s costs more than a page served ten times in 5 s. Responses are therefore ranked by total time, i.e. their cost multiplied by their frequency (step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab).

**A static site** (Hugo, Jekyll, Eleventy) takes this cache to the extreme: each page is computed only once, at deployment. The criterion then applies to the rest, such as a search function or an API.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Software architect, Developer

In [recommendation 2 of the Backend family](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) of the [GR491](https://gr491.isit-europe.org/en/) (INR), the criterion [“Do interactions between components benefit from caching mechanisms?”](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-reduction-of-the-volumes-of-exchanges-8e0b4f), with **High** priority, asks for a technical file that identifies “the caches and the caching strategy used for each type of flow”. It specifies the trade-off: “The closer the cache is to the requester […], the lower the volume of data in transit”; the closer it is to the source, “the more it can be shared”.

In [recommendation 1](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1), the criterion [“Is frequently accessed data available in RAM?”](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-consumption-of-processing-resources-is-higher-048895) (**Medium** priority) suggests an indicator: the “rate of physical access to data”.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Systems administrator, Developer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link five factsheets to criterion 7.1:
- [**RWEB 0071 — “Use all application server / CMS cache levels”**](https://rweb.greenit.fr/en/fiches/RWEB_0071-use-all-application-server-cms-cache-levels) mentions WordPress cache extensions (WP Super Cache, W3 Total Cache…). It also advises enabling the caching of SQL queries: MySQL [removed](https://dev.mysql.com/doc/refman/8.0/en/mysql-nutshell.html) this cache in version 8.0. The result of an expensive query is now cached in the application;
- [**RWEB 0073 — “Put caches entirely in RAM”**](https://rweb.greenit.fr/en/fiches/RWEB_0073-put-caches-entirely-in-ram): Memcached, Varnish or APCu avoid disk reads;
- [**RWEB 0016 — “Cache frequently used calculated data”**](https://rweb.greenit.fr/en/fiches/RWEB_0016-cache-frequently-used-calculated-data), linked to criteria [6.2](../../frontend/6-2_cache-navigateur/) and 7.1, takes the example of the number of items in a category, recalculated at each display although it rarely changes;
- [**RWEB 0021 — “Limit HTTP API calls”**](https://rweb.greenit.fr/en/fiches/RWEB_0021-limit-http-api-calls), also mentioned under criterion [6.2](../../frontend/6-2_cache-navigateur/), asks for API responses to be kept in a cache: once a day for customer reviews, two seconds for “real-time” data displayed to thousands of visitors;
- [**RWEB 0024 — “Avoid opening database connections when not necessary”**](https://rweb.greenit.fr/en/fiches/RWEB_0024-avoid-opening-database-connections-when-not-necessary), also mentioned under criterion [3.2](../../architecture/3-2_architecture-elastique/), advises using a connection pool and avoiding access to the database whenever the application can, which a cache makes possible.

[**RWEB 0074 — “Use HTTP cache”**](https://rweb.greenit.fr/en/fiches/RWEB_0074-use-http-cache) is not linked to any criterion, but comes under 7.1: a reverse proxy (Varnish, Nginx) serves pages that have already been computed without calling on the application.

The WordPress version of RWEB, the [RWP](https://rwp.greenit.fr/) (in French), covers both levels: [**RWP 7.02 — on using a cache system**](https://rwp.greenit.fr/fr/fiches/RWP_7.02-utiliser-un-systeme-de-cache) for pages, through an extension, and [**RWP 4.01 — on caching data**](https://rwp.greenit.fr/fr/fiches/RWP_4.01-mettre-des-donnees-en-cache) for computations (step 3 of the [“Implementation”](#complement-mise-en-oeuvre) tab). Contrary to what RWP 7.02 says, `define('WP_CACHE', true)` does not enable any cache: the constant only loads the `advanced-cache.php` file provided by the extension ([documentation](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/)).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Software architect, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) have a “Server-side caching” success criterion in the guideline [**“Optimize caching and support offline access”**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access). It covers 7.1 (“Ensure cached content is invalidated and/or refreshed when the underlying content changes”) and adds two reservations:
- only apply caching where it brings “a clear benefit”, because a cache has to be maintained;
- when a copy depends on the user's rights, restrict it to authorised people, and only for as long as they remain so.

In the guideline [**“Reduce the number and complexity of database queries”**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-number-and-complexity-of-database-queries), the “Reuse of retrieved data” criterion applies at the scale of a single request: read a piece of data once and reuse it, instead of repeating the query.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The pages were called on 30 October 2026 with curl, several times in a row. The time given is up to the first byte of the response, including the opening of the connection.

| Site | Declaration | Server cache observed | First call | Following calls |
|---|---|---|---:|---:|
| [DiaLog](https://dialog.beta.gouv.fr/), home page | Validated | None on the page | 0.11 s | 0.07 to 0.08 s |
| [DiaLog](https://dialog.beta.gouv.fr/carte), map tile | Validated | None | 0.75 s | 0.24 to 0.28 s |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | Validation in progress | WP Super Cache | 0.06 s | 0.06 to 0.08 s |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Not detailed | SPIP cache, 24 h | 0.93 s | 0.14 to 0.17 s |
| [RGESN website](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | Compliant (RGESN 2022) | Static site and GitHub Pages CDN | 0.16 s | 0.04 s |

**The Musée d'arts de Nantes** marks the criterion **“Validation in progress”** in its [ecodesign declaration](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/), with the justification: “To be discussed with the client.” Yet the site does have a server cache, which its home page mentions in a comment: “Dynamic page generated in 1.040 seconds”, then “Cached page generated by WP-Super-Cache”. WordPress computes the page in about one second, and the cache serves it in 60 to 80 ms. What is missing is therefore the check and the written strategy, not the cache.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks the criterion **“Validated”**, with a “Server-side cache to limit the number of requests”. Its [source code](https://github.com/MTES-MCT/dialog), consulted on 30 October and then on 13 December 2026, contains four:
- Doctrine's query cache, which keeps the translation of DQL queries into SQL, but not their results. The result cache is configured, but no query uses it;
- the list of road authorities, kept for one day;
- the full CSV export of the database, regenerated every night at 3 am. The filtered export is computed on each request;
- the map images in the Word export, drawn by a headless browser and then kept in file storage. Their key contains the route: a modification produces a new image, without a purge.

The same declaration states “No application cache (not the usage)”. Yet the list of authorities and the map images are two of them.

The map tiles are recomputed on each call. Their header `Cache-Control: max-age=300, public, s-maxage=300, stale-while-revalidate=300` allows them in a shared cache, but none is placed in front of the application: the responses carry neither an `Age` nor an `X-Cache` header. An Nginx cache, as in step 2, would serve the same tile to all visitors for five minutes.

**SPOTE**, built with SPIP, announces its cache through the `X-Spip-Cache: 86400` header, i.e. 24 hours. According to the [SPIP documentation](https://programmer.spip.net/Configuring-the-cache), the cache is invalidated “when changes have been made to any content”. SPOTE's declaration does not detail the criteria.

**The RGESN website** is generated in advance and served by the GitHub Pages CDN (`X-Cache: HIT`). Its [ecodesign declaration](https://ecoresponsable.numerique.gouv.fr/declaration-ecoconception/), published on 28 February 2023 and based on the 2022 version of the framework, rates the criterion “compliant” in its [diagnostic table](https://ecoresponsable.numerique.gouv.fr/docs/2023/NumEcoDiag-site-ecoresponsable-numerique-gouv-fr-2023-02-28.ods): “All pages are pre-generated”.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks the criterion **“Not validated”**: “No server-side caching strategy implemented.”

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Software architect

- [criterion 6.2](../../frontend/6-2_cache-navigateur/) (browser cache): the `Cache-Control` header controls both caches at once, `max-age` for the browser, `s-maxage` for shared caches;
- [criterion 3.2](../../architecture/3-2_architecture-elastique/) (elastic architecture): a cache absorbs peaks in visits without adding servers;
- [criterion 2.10](../../specifications/2-10_services-tiers/) (third-party services): caching the responses of a third-party API spares it repeated calls;
- [criterion 7.3](../7-3_traitement-arriere-plan/) (background processing): a computation that is too long for a cache is often better handled by an asynchronous task.

{{% /tab %}}
{{< /tabs >}}
