---
weight: 300
title: "3.3 - Evolution of protocols"
description: "RGESN criterion 3.3: why and how to make sure the service lasts as network protocols evolve (IPv6, HTTPS/TLS, data exchange protocols)."
icon: "network_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Can the digital service support protocols’ ongoing technical development?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Architecture |
| **Criterion** | 3.3 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not use an internet connection |
| **Occupations concerned** | Systems architect, Developer, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.3/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The choice of protocols underlying the network exchanges associated with the developed digital service affects the demand on infrastructures, as well as the digital service’s lifespan. Technical developments in protocols that are not supported by the digital service can lead to malfunctions in certain modules or their features. Taking these obsolescence risks into account to make the best choices in terms of protocol will limit the updates/upgrades required, and thus make the digital service more robust and sustainable. The goal is therefore to prevent the service’s obsolescence induced by the obsolescence of the protocol used, for instance:

- given the shortage of IPv4 addresses and the ubiquity of IPv6 (in the medium term, some internet access lines will no longer offer IPv4 connectivity) by guaranteeing its interoperability and sustainability;
- a service available in IPv6 makes it possible to limit the number of platforms needed and the associated energy consumption for operators using IPv4-sharing between customers. IPv6 does not need to go through the CG-Nat platform which is expensive in terms of both hardware and power (See the video presentation "IPv6 Addressing and Transition" from December 2023);
- browsers are tending to block HTTP and forcing the mandatory use of HTTPS;
- because older versions of TLS (TLS v1.0 and TLS v1.1) are no longer supported by web browsers;
- ensure that the choice of protocol aligns with the type of content exchanged.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

For instance:

- Define an IPv6 testing strategy that includes testing on a device where IPv4 connectivity is disabled. Goal: to detect code or functions that run solely in IPv4-only, which will be unusable in the medium term, with the phasing out of IPv4.
- In a context where users access the digital service through their browser, HTTPS must be employed instead of HTTP (Article 32 of the GDPR requires an appropriate level of security to be implemented for personal data transfers).
- The TLS version used must support the most recent version (at the time of this writing: TLS v1.3). For instance, with Apache, the recommended line configuration is "SSL Protocol all -SSLv3 -TLSv1 - TLSv1.1", which provides the ability to enable new versions of TLS when they are available and to disable TLS versions that are problematic from a security viewpoint.
- Multiple protocols exist, each with its own set of advantages and disadvantages. It is recommended that a comparison be made between the available protocols according to the types of target content and features. This assessment should take into account criteria such as data transfer efficiency, latency, compatibility with the technologies used, as well as the environmental impact of each protocol. E.g.:
- for video: Multicast, HTTP Live Streaming (HLS), Real-Time Messaging Protocol (RTMP), Web Real-Time Communications (WebRTC)...
- for APIs: REST, SOAP, GraphQL, Protocol Buffers...

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Check that the digital service’s various components are working properly:

- in IPv6 and do not use any IPv4-only service, and that the service uses DNS names and not hard coded IP addresses;
- in HTTPS and not HTTP;
- verify that the latest version of TLS (at the time of writing this policy framework: TLS v1.3) is properly supported.
- Assess the adequacy of the protocol used in relation to the content being transferred, taking into account its environmental footprint. This can be achieved by performing the following actions:
- Analyse the protocol’s technical characteristics with respect to the service’s needs, or even conduct test scenarios or performance comparisons.
- Consider the environmental impact of the protocol used, including the power consumption and underlying computing resource use.

The criterion is validated if the choice of protocol used by the service aligns with the type of content and features targeted, while minimising its environmental cost, and is documented, if possible, in the Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Systems architect, Developer

**1. Check the IPv6 addressing of each domain**, including those of the APIs and third-party services called, since the testing methods exclude any IPv4-only third-party service:

```sh
dig +short AAAA example.com
```

An empty response indicates a domain that can only be reached over IPv4. This is common: on 12 December 2026, neither ecoresponsable.numerique.gouv.fr, which publishes the RGESN, nor github.com, nor api.github.com declared an IPv6 address. For the first, the fix lies in the DNS zone: GitHub Pages, which hosts it, provides IPv6 addresses (`2606:50c0:8000::153` to `2606:50c0:8003::153`) to be declared as AAAA records.

**2. Test from a machine without IPv4**, as the implementation section asks. `curl -6 -sI https://example.com/` checks a domain. For a complete path, with its third-party services, disable IPv4 on a Linux machine, browse the service and look for failed requests in the **Network** tab of the developer tools:

```sh
nmcli connection modify "<connection>" ipv4.method disabled
nmcli connection up "<connection>"
```

Set `ipv4.method auto` again after the test. Do this on a fixed line: on a mobile network, the operator's NAT64 translation can hide an IPv4-only service.

**3. Check HTTPS**: `curl -sI http://example.com/` must return a permanent redirect (301 or 308) to `https://`, and the HTTPS response must return the `Strict-Transport-Security` header, which makes the browser go straight to HTTPS on later visits.

**4. Check which TLS versions are accepted**:

```sh
for v in tls1_3 tls1_2 tls1_1 tls1; do
  printf '%s: ' $v
  openssl s_client -connect example.com:443 -servername example.com -$v -cipher DEFAULT@SECLEVEL=0 </dev/null 2>/dev/null \
    | grep -q 'Cipher is (NONE)' && echo refused || echo accepted
done
```

Expected result: TLS 1.3 and 1.2 accepted, 1.1 and 1.0 refused. The `-cipher DEFAULT@SECLEVEL=0` option is necessary with OpenSSL 3: without it, it is the client that refuses TLS 1.1 and 1.0, and the test displays “refused” even if the server accepts them. The Apache line in the official text contains typographical errors: it should read `SSLProtocol all -SSLv3 -TLSv1 -TLSv1.1`. With Nginx: `ssl_protocols TLSv1.2 TLSv1.3;`. For a more complete audit, see the [“Testing tools”](#complement-outils-de-test).

**5. Justify the data exchange protocol** of each flow, with the help of the [“Data exchange protocols”](#complement-protocoles-dechange-de-donnees) and [“Enabling HTTP/2 and HTTP/3”](#complement-activer-http2-et-http3) tabs. The **Protocol** column of the Network tab, displayed by right-clicking on the column headers, shows `h2` or `h3` for each resource, including those of third-party services.

**6. Document** in the ecodesign declaration, for each domain: IPv6, HTTPS redirection and HSTS, TLS versions accepted, HTTP version, and the exchange format chosen with its justification.

{{% /tab %}}

{{% tab tabName="Data exchange protocols" id="Protocoles d'échange de données" %}}

Occupation(s) concerned: Systems architect, Developer

The criterion mentions REST, SOAP, GraphQL and Protocol Buffers without deciding between them: the choice depends on the context.
- [**REST**](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm): the simplest to implement and debug, and the only one of the three to take full advantage of the HTTP cache (browser, CDN) thanks to stable addresses;
- [**GraphQL**](https://graphql.org/): the client only asks for the fields it needs, at the cost of extra server-side processing for each request;
- [**gRPC**](https://grpc.io/) and [**Protocol Buffers**](https://protobuf.dev/): binary encoding over HTTP/2, suited to high-volume internal exchanges, from service to service.

**The encoding format matters less than is often claimed.** The gains of 20 to 50% often quoted for binary formats are measured against uncompressed JSON. The study [“A Benchmark of JSON-compatible Binary Serialization Specifications”](https://arxiv.org/abs/2201.03051) (Viotti and Kinderkhedia, University of Oxford, 2022) compares them with **compressed** JSON (best result among GZIP, LZ4 and LZMA), on 27 representative documents taken from the 480 in the SchemaStore test suite:

| Format (compressed) | Schema | Median gain over compressed JSON | Typical use |
|---|---|---:|---|
| [Apache Avro](https://avro.apache.org/) | Yes | 52.2% | Event streams (Kafka), data pipelines |
| [Protocol Buffers](https://protobuf.dev/) | Yes | 46.4% | gRPC, exchanges between services, mobile APIs |
| [CBOR](https://cbor.io/) ([RFC 8949](https://www.rfc-editor.org/rfc/rfc8949)) | No | 8.8% | Connected objects (CoAP), WebAuthn |
| [MessagePack](https://msgpack.org/) | No | 7.5% | Real time over WebSocket |

Once HTTP compression is in place ([criterion 6.3](../../frontend/6-3_compression-ressources/)), a binary format **without a schema** brings almost nothing. The gain comes from formats **with a schema**, which do not send the field names with every message.

A compact format reduces the size of the response, but a response served from a cache avoids the request itself, which is often the greatest gain.

{{% /tab %}}

{{% tab tabName="Enabling HTTP/2 and HTTP/3" id="Activer HTTP/2 et HTTP/3" %}}

Occupation(s) concerned: Systems architect, Developer

**Nginx**:
- HTTP/2: since Nginx 1.25.1, the dedicated `http2 on;` directive replaces the old `listen ... http2` parameter:
  ```nginx
  server {
      listen 443 ssl;
      http2 on;

      ssl_certificate     server.crt;
      ssl_certificate_key server.key;
  }
  ```
- HTTP/3: requires the `--with-http_v3_module` module, missing from some packages, and relies on QUIC (UDP):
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
  The `Alt-Svc` header tells browsers that HTTP/3 is available on the same port, over UDP.

**Apache httpd**:
- HTTP/2: enable `mod_http2`, then declare the supported protocols with the `Protocols` directive:
  ```apache
  LoadModule http2_module modules/mod_http2.so
  Protocols h2 http/1.1
  ```
  The first protocol in the list is the preferred one.
- HTTP/3: **Apache httpd does not support it**, as it has no QUIC module. Place a reverse proxy or a CDN that supports it (Nginx, Caddy…) in front of it.

{{% /tab %}}

{{% tab tabName="Testing tools" id="Outils de test" %}}

Occupation(s) concerned: Systems architect, Developer

- The [internet.nl](https://internet.nl/) website test checks, for a public domain, the IPv6 addressing, the redirection to HTTPS, the TLS versions accepted and the HSTS header. It only tests the domain entered: the third-party services called are checked with step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab.
- [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) audits the TLS configuration of a public server (supported versions, cipher suites, grade from A to F); [testssl.sh](https://testssl.sh/) does the same on the command line, which is useful for including it in CI/CD or testing a server that is not publicly accessible.
- The [Mozilla SSL Configuration Generator](https://ssl-config.mozilla.org/) produces, for each server (Apache, Nginx…), a TLS configuration without the obsolete versions, like the Apache line in the criterion's [“Implementation”](#rgesn-mise-en-oeuvre) section.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Systems architect, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) directly overlap with this criterion in the guideline [**“Assess the impact and requirements of data processing”**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing): “Choose communication protocols that balance user needs, security, and sustainability... Prioritize secure options like HTTPS and SFTP/SSH, avoid insecure legacy protocols such as HTTP and FTP, and adopt modern standards like HTTP/2 or HTTP/3 for better performance and lower network overhead.”

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**: “The digital service relies on the HTTPS protocol. The TLS version used supports the most recent version (...): TLS v1.3. However, to date, the digital service is not accessible over IPv6.”

Encryption (HTTPS, TLS 1.3) is compliant; addressing is not, as there is no IPv6. The third aspect, the data exchange protocol, is not documented: the declaration only says that the protocols are “long-lasting and suited to its features”.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) is in the same situation, HTTPS with TLS 1.3 but no IPv6, and draws the opposite conclusion: “Validated”, with this “Limitation: IPv6 not yet supported by the hosting provider Scalingo”. The [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require IPv6: it is FACE's conclusion that is compliant. On 13 December 2026, dialog.beta.gouv.fr still did not declare an IPv6 address.

The [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) validates the criterion: “The site does support the HTTPS protocol (with a recent version of TLS) and is accessible over IPV6.” On 13 December 2026, its domain had no AAAA record, which step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab is enough to reveal.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) validate the criterion without mentioning protocols, referring instead to the updates of the Debian system on their server. Thanks to Cloudflare in front of the site, the test confirms IPv6 and TLS 1.3. Yet on 13 December 2026, the site still accepted TLS 1.0 and 1.1, which the criterion's [“Implementation”](#rgesn-mise-en-oeuvre) section asks to be disabled; Cloudflare makes it possible to set a minimum version.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (a site run by ADEME, audited by Conserto) validates the criterion in one sentence: “the hosting provider Datacampus is accessible over IPv6 / HTTPS / TLS 1.3.” Data exchange is not covered, and the hosting provider cannot answer for the third-party services, which the testing methods include: the same audit mentions at least two of them, Google Tag Manager and the impactco2.fr calculator (see [criterion 2.10](../../specifications/2-10_services-tiers/#plus-loin-retours-dexperience)).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Systems architect, Developer

- [criterion 6.7](../../frontend/6-7_domaine-unique/) (single domain): HTTP/2 and HTTP/3 on all of the service's domains;
- [criterion 6.3](../../frontend/6-3_compression-ressources/) (compression of resources): HTTP/2 compresses the headers, 6.3 the content;
- [criterion 1.7](../../strategie/1-7_niveau-chiffrement/) (encryption level): the TLS versions to support.

{{% /tab %}}
{{< /tabs >}}
