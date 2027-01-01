---
weight: 300
title: "6.3 - Compression of transferred resources"
description: "RGESN criterion 6.3: compress all text files (HTML, CSS, JavaScript, SVG, JSON), choose between gzip, Brotli and Zstandard depending on when compression takes place, minify the code and check the result for each type of file."
icon: "compress"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Has the digital service implemented compression techniques for the transferred resources that it controls?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Frontend |
| **Criterion** | 6.3 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Low |
| **Applicability** | N/A if the digital service does not use an internet connection |
| **Occupations concerned** | Developer, Systems administrator, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/6.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce the amount of resources transferred over the network thanks to data compression.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Set up the compression, minification of script files. Be mindful, however, of not generating resource consumption if computing power is needed to "decompress" the files: systematic compression such as ".tgz" for small files can be counterproductive. This criterion only applies to text files (e.g. HTML, CSS, JavaScript). Implement end-to-end compression (Example: [Mozilla documentation on compression in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression) ). Use flow compression mechanisms to minimise the volume of traffic exchanged. Promote, where possible, the most efficient compression mechanism.

For example, several compression protocols exist for HTTP, such as Brotli and GZIP.

This is not to be confused with criterion 5.2 on image compression (which does not address compression during transfer).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the numeric service queries use a data compression mechanism at the frontend. For HTTP and HTML compression, the Brotli or GZIP compression mechanisms are recommended.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Developer, Systems administrator

**1. List what needs to be compressed**: all text files (HTML, CSS, JavaScript, **SVG**, JSON, XML, WebAssembly), not formats that are already compressed (JPEG, PNG, WebP, AVIF, MP4, WOFF2).

**2. Minify at build time** with [esbuild](https://esbuild.github.io/), [Terser](https://terser.org/), [Lightning CSS](https://lightningcss.dev/) or [cssnano](https://cssnano.github.io/cssnano/); `hugo build --minify` for the HTML of a Hugo site; [SVGO](https://svgo.dev/) for SVGs. Then check that the service still works.

**3. Precompress static files at deployment**, at the maximum level, keeping the original:

```sh
# Text files of 256 bytes and more: .gz (gzip 9) and .br (Brotli 11) next to the original
find public -type f -size +255c \
  \( -name '*.html' -o -name '*.css' -o -name '*.js' -o -name '*.svg' -o -name '*.json' -o -name '*.xml' \) \
  -exec gzip -k -n -9 {} \; -exec brotli -k -q 11 {} \;
```

Some tools do this themselves, such as [Symfony AssetMapper](https://symfony.com/doc/current/frontend/asset_mapper.html) with its `precompress` option.

**4. Configure the server** to serve the precompressed files and compress the rest on the fly. With Nginx:

```nginx
# Files precompressed at deployment (.gz, .br), served without recomputing
gzip_static on;          # gzip_static module, not in the default build but included in common packages
brotli_static on;        # ngx_brotli module

# Pages and API responses generated at each request
gzip on;
gzip_comp_level 5;       # 1 by default
brotli on;               # ngx_brotli module
brotli_comp_level 5;     # 6 by default

# text/html is always compressed; the other types must be listed
gzip_types   text/css application/javascript text/javascript application/json image/svg+xml text/xml text/plain application/wasm;
brotli_types text/css application/javascript text/javascript application/json image/svg+xml text/xml text/plain application/wasm;
gzip_min_length 256;     # 20 bytes by default
brotli_min_length 256;
gzip_vary on;            # adds Vary: Accept-Encoding
gzip_proxied any;        # also compresses responses to requests that went through a proxy or CDN
```

Without `gzip_types`, only HTML is compressed ([Nginx documentation](https://nginx.org/en/docs/http/ngx_http_gzip_module.html)). With Apache, the modules are `mod_deflate` and `mod_brotli`; with Caddy, `encode` and the `precompressed` option of `file_server`. The `Vary: Accept-Encoding` header tells caches that the response depends on what the client accepts (see [criterion 6.2](../6-2_cache-navigateur/)).

**5. Check end to end**, from the outside, because a CDN or proxy can change the result. In the **Network** tab, add the `Content-Encoding` column and compare, for each type of file, the size transferred with the size of the resource. On the command line:

```sh
for f in / /build/app.css /build/app.js /images/logo.svg; do
  for ae in br gzip; do
    printf '%-20s %-5s ' "$f" "$ae"
    curl -s -o /dev/null -D - -H "Accept-Encoding: $ae" "https://example.com$f" | grep -i '^content-encoding' || echo 'not compressed'
  done
done
```

Lighthouse is no longer enough: since version 13, it only checks the compression of the main HTML document.

**6. Keep an eye on security.** Over HTTPS, a compressed response that contains both a secret (a CSRF token) and text entered by the user may be exposed to the BREACH attack. Common frameworks protect against it, such as [Django](https://docs.djangoproject.com/en/stable/ref/csrf/): this is not a reason to disable compression of static files.

**7. Document** in the ecodesign declaration. For example: “Static files minified and precompressed at deployment with Brotli 11 and gzip 9. HTML pages and API responses compressed on the fly (Brotli 5, gzip 5), from 256 bytes. Check by type of file at each release.”

{{% /tab %}}

{{% tab tabName="Gzip, Brotli, Zstandard" %}}

Occupation(s) concerned: Developer, Systems administrator

The RGESN warns about the computing power needed to “decompress”. To assess this, the minified style sheet and JavaScript of the [French State design system](https://www.systeme-de-design.gouv.fr/) (DSFR 1.15.4) were compressed with each algorithm:

| Algorithm and level | CSS (728 KB) | JavaScript (115 KB) | CSS compression | CSS decompression |
|---|---:|---:|---:|---:|
| gzip 1 (Nginx default) | 125.3 KB | 36.4 KB | 3 ms | 1.2 ms |
| gzip 6 | 94.1 KB | 30.0 KB | 10 ms | 1.0 ms |
| gzip 9 | 93.6 KB | 29.9 KB | 21 ms | 1.0 ms |
| Brotli 5 | 79.2 KB | 28.5 KB | 6 ms | 0.6 ms |
| Brotli 11 | 62.2 KB | 25.9 KB | 774 ms | 0.6 ms |
| Zstandard 3 | 98.9 KB | 32.0 KB | 1 ms | 0.4 ms |

**Decompression costs next to nothing**: 1.2 ms at most. The transfer, on the other hand, takes seconds: at 512 kbit/s (the speed in [criterion 2.3](../../specifications/2-3_connexion-bas-debit/)), this style sheet takes 11.4 s without compression, 1.5 s with gzip 6 and 1 s with Brotli 11.

**Compression is costly for the server at high levels**: 774 ms with Brotli 11. Hence two settings:
- for a **static file**, compress once at the maximum level (Brotli 11, gzip 9) and serve the precompressed file;
- for a **response generated at each request**, an intermediate level: Brotli 5 is faster and more efficient than gzip 6. Gzip 1, the Nginx default, leaves a file a third heavier.

**Zstandard compresses quickly**: several times faster than gzip 6, for a file 5 to 7% heavier. It is only understood by 84% of users, compared with 97% for Brotli ([Can I Use](https://caniuse.com/zstd), accessed on 13 December 2026): gzip is still needed as a fallback.

**Small files.** The RGESN's warning proves true below a few hundred bytes:

| File | Size | gzip 9 | Brotli 11 |
|---|---:|---:|---:|
| JSON response for one municipality ([Administrative Division API](https://geo.api.gouv.fr/decoupage-administratif)) | 51 B | 68 B | 50 B |
| DSFR SVG icon (`arrow-right-line`) | 89 B | 97 B | 76 B |
| DSFR SVG icon (`account-pin-circle-line`) | 575 B | 340 B | 320 B |
| List of municipalities in Loire-Atlantique (JSON) | 8,039 B | 2,095 B | 1,734 B |

Below about a hundred bytes, gzip makes the file **heavier** and Brotli gains almost nothing. Servers therefore set a threshold: 20 bytes by default for Nginx, 512 for [Caddy](https://caddyserver.com/docs/caddyfile/directives/encode), 256 on GitHub Pages.

{{% /tab %}}

{{% tab tabName="Minifying and compressing" id="Minifier et compresser" %}}

Occupation(s) concerned: Developer

The RGESN asks for compression **and** minification. Measurements of 21 October 2026, on the versions published by the projects themselves:

| File | Raw size | gzip 6 | Brotli 11 |
|---|---:|---:|---:|
| jQuery 3.7.1, source | 285.3 KB | 84.1 KB | 69.5 KB |
| jQuery 3.7.1, minified | 87.5 KB | 30.4 KB | 27.4 KB |
| DSFR 1.15.4, source CSS | 868.6 KB | 102.8 KB | 68.4 KB |
| DSFR 1.15.4, minified CSS | 728.0 KB | 94.1 KB | 62.2 KB |

**Compression does most of the work**: it divides each file by 3 to 13. Once the files are compressed with gzip, minification brings a further 64% on jQuery, but less than 10% on the DSFR style sheet. It removes what compression cannot: comments and, for JavaScript, long variable names.

**In practice**, minifying JavaScript is essential; minifying CSS and HTML is an inexpensive addition. A compressed style sheet is still heavy if the page only uses part of it: this is the subject of [criterion 6.5](../6-5_chargement-ressources/).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Systems administrator

[Recommendation 7 of the Frontend family](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=7) of the [GR491](https://gr491.isit-europe.org/en/) (INR) asks, with **High** priority: [“Are the exchanged files compressed?”](https://gr491.isit-europe.org/en/crit.php?id=7-frontend-the-volume-of-data-transferred-increases-the-daf76e) Its test goes further than the RGESN: “Is the compression effective?” A service can compress its pages and forget its SVGs (see the case studies). It also advises that data should be “available in compressed form”: compress static files **once**, at deployment, rather than at each request.

[Recommendation 6](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=6) repeats the RGESN's warning: its criterion on [exchange volumes](https://gr491.isit-europe.org/en/crit.php?id=6-frontend-the-essential-exchanges-must-make-it-possible-f67021) warns that compression and decompression “can cancel out the benefit of compressing the exchanges”. The measurements in the [“Gzip, Brotli, Zstandard”](#complement-gzip-brotli-zstandard) tab put this risk into perspective: it applies to compression at high levels, not to decompression.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, Software architect

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link two factsheets to criterion 6.3, with the same strict validation rule: **no** unprocessed file.
- [**RWEB 0076 — “Compressing text files: CSS, JS, HTML and SVG”**](https://rweb.greenit.fr/en/fiches/RWEB_0076-compressing-text-files-css-js-html-and-svg) adds **SVG** to the RGESN's examples: it is a text file, which can be compressed like a style sheet. Its Nginx example calls for two clarifications. The Brotli modules are not part of Nginx: they come from the [ngx_brotli](https://github.com/google/ngx_brotli) project, packaged in Debian. And `brotli on` alone only compresses HTML, because the default value of `brotli_types` is `text/html`;
- [**RWEB 0077 — “Minifying text files: CSS, JS, HTML and SVG”**](https://rweb.greenit.fr/en/fiches/RWEB_0077-minifying-text-files-css-js-html-and-svg): among the tools mentioned, Babel-minify, which never left beta, has had no new version since 2022. [HTMLMinifier](https://github.com/j9t/html-minifier), abandoned in 2019, has been maintained again since version 5 (November 2026). [Terser](https://terser.org/), [cssnano](https://cssnano.github.io/cssnano/), [htmlnano](https://github.com/maltsev/htmlnano) and [SVGO](https://svgo.dev/) still are.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Developer, Systems administrator

The guideline [**“Reduce data transfer with compression”**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) of the W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) asks to compress server responses “while balancing processing costs”. Its Apache example is worth reading closely:
- it lists the types to be compressed, including `image/svg+xml` and `application/json`, and leaves out formats that are already compressed (JPEG, PNG, WOFF2);
- it restores the `Accept-Encoding` header that some proxies or antivirus programs alter: a practical case of the RGESN's “end-to-end” compression;
- it only enables gzip. Brotli requires the [`mod_brotli`](https://httpd.apache.org/docs/2.4/mod/mod_brotli.html) module.

The guideline [**“Minify and remove unused code”**](https://www.w3.org/TR/web-sustainability-guidelines/#minify-and-remove-unused-code) adds a condition to minification: “Ensure that minification does not introduce any errors”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

Four home pages were recorded on 21 October 2026 in Chromium 155. Each text file hosted by the site was then requested again with curl, accepting only gzip, only Brotli or only Zstandard, then compressed with Brotli to estimate the possible gain.

| Site | Compression offered | Text files: raw → transferred | Uncompressed files | Estimate, everything in Brotli |
|---|---|---:|---|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) | gzip | 2,638 KB → 553 KB | 11 SVG icons (3.4 KB) | 435 KB (−21%) |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/) | Brotli and gzip | 1,581 KB → 309 KB | 9 SVGs (8.1 KB) | 278 KB (−10%) |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | gzip | 2,253 KB → 416 KB | 24 SVGs (61 KB) | 287 KB (−31%) |
| [RGESN site](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (GitHub Pages) | gzip | 1,648 KB → 247 KB | 8 SVG icons of less than 256 bytes (1.7 KB) | 180 KB (−27%) |

**They all validate the criterion as it is worded**: their pages, style sheets and scripts arrive compressed. None offers Zstandard. The GR491's test, “Is the compression effective?”, reveals three areas for improvement:
- **forgotten SVGs**: DiaLog and SPOTE do not compress any. At SPOTE, these are pictograms of 3 to 15 KB that gzip would halve. This is what happens when `image/svg+xml` is missing from the list of compressed types;
- **Brotli, little used**: only Musée d'arts de Nantes uses it, but not for its HTML page. And its main style sheet is only offered in Brotli: a client that only accepts gzip receives it uncompressed (492 KB). Elsewhere, Brotli would reduce the text files by a further 21 to 31%;
- **GitHub Pages cannot be configured**: the RGESN site only has gzip, and files of less than 256 bytes are not compressed there, a reasonable threshold.

**What the declarations say.** [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks the criterion “Validated”. The improvement planned in its declaration, “compress the organisation logos further”, in fact comes under [criterion 5.2](../../contenus/5-2_compression-images/). [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marks the criterion “Validation in progress”: “Some files (JS in particular) are not compressed.” Yet all its scripts arrive compressed. What is missing is the **minification** of its consent manager: `tarteaucitron.services.js` (220 KB) and `tarteaucitron.js` (112 KB) are served in their source version. SPOTE, for its part, merely “compacts” its main JavaScript (540 KB) with SPIP, which keeps the variable names.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Developer, Software architect

- [criterion 6.1](../6-1_poids-requetes-ecran/) (maximum weight and request limit per screen): compression is the least expensive lever of this budget; it divides the weight of text files by five to seven on the sites measured, without touching the code;
- [criterion 5.2](../../contenus/5-2_compression-images/) (image compression), not to be confused with this one: a JPEG or WebP image gains nothing from being compressed with gzip;
- [criterion 6.2](../6-2_cache-navigateur/) (cache): a precompressed and versioned file is cached for a year;
- [criterion 4.8](../../ux-ui/4-8_polices-caracteres/) (fonts): the WOFF2 format already includes Brotli compression;
- [criterion 3.3](../../architecture/3-3_evolution-protocoles/) (evolution of protocols): compared with compressed JSON, schemaless binary formats only gain about 8%;
- [criterion 6.5](../6-5_chargement-ressources/) (loading only useful resources): it takes over, by not sending the useless code at all.

{{% /tab %}}
{{< /tabs >}}
