---
weight: 300
title: "3.3 - Évolution technique des protocoles"
description: "Critère 3.3 du RGESN : pourquoi et comment garantir la pérennité du service face à l'évolution des protocoles réseau (IPv6, HTTPS/TLS, protocoles d'échange de données)."
icon: "network_check"
date: "2026-07-14T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique est-il en mesure de supporter l'évolution technique des protocoles ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Architecture |
| **Critère** | 3.3 |
| **Phase** | Conception |
| **Priorité** | Modéré |
| **Difficulté** | Moyen |
| **Applicabilité** | N/A si le service numérique n'utilise pas de connexion réseau internet |
| **Métiers concernés** | Architecte Système, Développeur, Responsable RSE/Numérique soutenable |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.3/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Le choix des protocoles sous-jacents aux échanges réseaux associés au service numérique développé a un impact sur la sollicitation des infrastructures, mais aussi sur la durée de vie du service numérique. En effet, les évolutions techniques des protocoles non supportées par le service numérique peuvent conduire à des dysfonctionnements de certains modules ou fonctionnalités de celui-ci. Prendre en compte ces risques d'obsolescence pour faire les meilleurs choix en matière de protocole permettra de limiter les mises à jour/modernisations nécessaires, et rendra ainsi le service numérique plus durable et pérenne. L'objectif est donc de limiter l'obsolescence du service induite par l'obsolescence des protocoles utilisés, en tenant compte particulièrement des éléments suivants :

- **Protocole d'adressage** : face à la pénurie d'IPv4 et la généralisation d'IPv6 (à moyen terme, certains accès à internet ne proposeront plus de connectivité IPv4), un service disponible en IPv6 en assure sa pérennité. Ce choix permet aussi de limiter le nombre de plateformes nécessaires et la consommation d'énergie associée chez les opérateurs ayant recours à du partage d'IPv4 entre clients. L'IPv6 n'a pas besoin de passer par la plateforme CG-Nat qui est coûteuse en matériel et en énergie ([voir la présentation vidéo « Adressage et transition IPv6 » de décembre 2023](https://www.dailymotion.com/video/x8qpqtz)).
- **Protocole de chiffrement/d'authentification** : les navigateurs tendent vers le blocage du protocole HTTP et l'obligation d'utiliser HTTPS, qui devient donc le choix le plus pérenne. En outre, la couche de chiffrement TLS doit être adaptée à l'évolution de ce protocole puisque les anciennes versions de TLS (TLS v1.0 et TLS v1.1) ne sont plus prises en charge par les navigateurs web.
- **Protocole d'échanges de données** : s'assurer de l'adéquation entre le choix du protocole et le type des contenus échangés.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Vérifier que le choix des protocoles sous-jacents au service — protocole d'adressage, d'authentification et chiffrement et d'échanges de données — favorise la pérennité du service. Considérer en particulier les actions suivantes selon les fonctionnalités du service :

- Vérifier que le service est accessible en IPv6 et définir une stratégie de test IPv6 incluant des tests depuis un équipement où la connectivité IPv4 est désactivée. Objectif : déceler du code ou des fonctions qui ne fonctionnent qu'en IPv4-only, qui seront inutilisables à moyen terme, avec le retrait d'IPv4.
- Utiliser le protocole d'authentification et de chiffrement HTTPS. Dans un contexte où l'utilisateur accède au service numérique par son navigateur, il est le plus souvent obligatoire d'utiliser HTTPS au lieu de HTTP (l'utilisation d'un moyen sécurisé pour le transfert de données personnelles est une obligation de l'article 32 du RGPD).
- Pour le protocole de sécurité, la version de TLS utilisée doit prendre en charge la version la plus récente (au moment de la rédaction de ce référentiel : TLS v1.3). Par exemple, avec Apache la ligne de configuration recommandée est « `SSLProtocol al -SSLv3 -TLSv1 -TLSv1.1` », ce qui permet d'activer les nouvelles versions de TLS quand elles sont disponibles et de désactiver les versions de TLS problématiques d'un point de vue sécurité.
- Pour les protocoles d'échanges de données, il est recommandé de comparer les protocoles disponibles en fonction des types de contenu et des fonctionnalités recherchées. Cette évaluation devrait prendre en considération des critères tels que l'efficacité de transfert des données, la latence, la compatibilité avec les technologies utilisées, ainsi que l'impact environnemental de chaque protocole. Par exemple :
  - Pour la vidéo : Multicast, HTTP Live Streaming (HLS), Real-Time Messaging Protocol (RTMP), Web Real-Time Communications (WebRTC)…
  - Pour les API : REST, SOAP, GraphQL, Protocol Buffers…

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Vérifier la mise en œuvre en s'assurant :

- Que les différents composants du service numérique fonctionnent bien :
  - En IPv6 et ne font appel à aucun service tiers IPv4-only.
  - En HTTPS et non en HTTP.
- Que la dernière version de TLS (au moment de la rédaction de ce référentiel : TLS v1.3) est bien supportée.
- De l'adéquation du protocole utilisé par rapport au contenu transféré en tenant compte de son empreinte environnementale, ce qui peut être réalisé en :
  - Analysant les caractéristiques techniques du protocole dans le contexte des besoins du service, voire en réalisant des scénarios-tests ou des comparaisons de performances ;
  - Prenant en compte l'impact environnemental du protocole utilisé, notamment la consommation d'énergie et les ressources informatiques sous-jacentes à son usage.

Le critère est validé si le choix des protocoles nécessaires au fonctionnement du service en assure sa pérennité, en respectant, selon ses fonctionnalités, les conditions susmentionnées. Documenter les protocoles utilisés dans la déclaration d'écoconception.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

**1. Vérifier l'adressage IPv6 de chaque domaine**, y compris ceux des API et services tiers appelés, puisque le moyen de test exclut tout service tiers IPv4-only :

```sh
dig +short AAAA exemple.fr
```

Une réponse vide signale un domaine joignable seulement en IPv4. Le cas est courant : le 12 décembre 2026, ni ecoresponsable.numerique.gouv.fr, qui publie le RGESN, ni github.com, ni api.github.com ne déclaraient d'adresse IPv6. Pour le premier, la correction est dans la zone DNS : GitHub Pages, qui l'héberge, fournit des adresses IPv6 (`2606:50c0:8000::153` à `2606:50c0:8003::153`) à déclarer en enregistrements AAAA.

**2. Tester depuis un poste sans IPv4**, comme le demande la mise en œuvre. `curl -6 -sI https://exemple.fr/` vérifie un domaine. Pour un parcours complet, avec ses services tiers, désactiver IPv4 sur un poste Linux, parcourir le service et chercher les requêtes en échec dans l'onglet **Réseau** des outils de développement :

```sh
nmcli connection modify "<connexion>" ipv4.method disabled
nmcli connection up "<connexion>"
```

Remettre `ipv4.method auto` après le test. Le faire sur un accès fixe : sur un réseau mobile, la traduction NAT64 de l'opérateur peut masquer un service IPv4-only.

**3. Vérifier HTTPS** : `curl -sI http://exemple.fr/` doit renvoyer une redirection permanente (301 ou 308) vers `https://`, et la réponse HTTPS l'en-tête `Strict-Transport-Security`, qui fait passer le navigateur directement en HTTPS aux visites suivantes.

**4. Vérifier les versions de TLS acceptées** :

```sh
for v in tls1_3 tls1_2 tls1_1 tls1; do
  printf '%s : ' $v
  openssl s_client -connect exemple.fr:443 -servername exemple.fr -$v -cipher DEFAULT@SECLEVEL=0 </dev/null 2>/dev/null \
    | grep -q 'Cipher is (NONE)' && echo refusé || echo accepté
done
```

Le résultat attendu : TLS 1.3 et 1.2 acceptés, 1.1 et 1.0 refusés. L'option `-cipher DEFAULT@SECLEVEL=0` est nécessaire avec OpenSSL 3 : sans elle, c'est le client qui refuse TLS 1.1 et 1.0, et le test affiche « refusé » même si le serveur les accepte. La ligne Apache de la mise en œuvre comporte une coquille : il faut lire `SSLProtocol all -SSLv3 -TLSv1 -TLSv1.1`. Avec Nginx : `ssl_protocols TLSv1.2 TLSv1.3;`. Pour un audit plus complet, voir les [« Outils de test »](#complement-outils-de-test).

**5. Justifier le protocole d'échange de données** de chaque flux, à l'aide des onglets [« Protocoles d'échange de données »](#complement-protocoles-dechange-de-donnees) et [« Activer HTTP/2 et HTTP/3 »](#complement-activer-http2-et-http3). La colonne **Protocole** de l'onglet Réseau, à afficher par un clic droit sur les en-têtes de colonnes, indique `h2` ou `h3` pour chaque ressource, y compris celles des services tiers.

**6. Documenter** dans la déclaration d'écoconception, pour chaque domaine : IPv6, redirection HTTPS et HSTS, versions de TLS acceptées, version de HTTP, et le format d'échange retenu avec sa justification.

{{% /tab %}}

{{% tab tabName="Protocoles d'échange de données" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

Le critère cite REST, SOAP, GraphQL et Protocol Buffers sans trancher : le choix dépend du contexte.

- [**REST**](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) : le plus simple à mettre en œuvre et à déboguer, et le seul des trois à profiter pleinement du cache HTTP (navigateur, CDN) grâce à des adresses stables ;
- [**GraphQL**](https://graphql.org/) : le client ne demande que les champs dont il a besoin, au prix d'un traitement supplémentaire côté serveur à chaque requête ;
- [**gRPC**](https://grpc.io/) et [**Protocol Buffers**](https://protobuf.dev/) : un encodage binaire sur HTTP/2, adapté aux échanges internes à fort volume, de service à service.

**Le format d'encodage pèse moins qu'on ne le dit.** Les gains de 20 à 50 % souvent annoncés pour les formats binaires sont mesurés face à du JSON non compressé. L'étude [« {{< lang en >}}A Benchmark of JSON-compatible Binary Serialization Specifications{{< /lang >}} »](https://arxiv.org/abs/2201.03051) (Viotti et Kinderkhedia, université d'Oxford, 2022) les compare au JSON **compressé** (meilleur résultat entre GZIP, LZ4 et LZMA), sur 27 documents représentatifs tirés des 480 de la suite de tests SchemaStore :

| Format (compressé) | Schéma | Gain médian face au JSON compressé | Usage typique |
|---|---|---:|---|
| [Apache Avro](https://avro.apache.org/) | Oui | 52,2 % | Flux d'événements (Kafka), pipelines de données |
| [Protocol Buffers](https://protobuf.dev/) | Oui | 46,4 % | gRPC, échanges entre services, API mobiles |
| [CBOR](https://cbor.io/) ([RFC 8949](https://www.rfc-editor.org/rfc/rfc8949)) | Non | 8,8 % | Objets connectés (CoAP), WebAuthn |
| [MessagePack](https://msgpack.org/) | Non | 7,5 % | Temps réel sur WebSocket |

Une fois la compression HTTP en place ([critère 6.3](../../frontend/6-3_compression-ressources/)), un format binaire **sans schéma** n'apporte presque rien. Le gain vient des formats **avec schéma**, qui n'envoient pas le nom des champs à chaque message.

Un format compact réduit la taille de la réponse, mais une réponse servie depuis un cache évite la requête elle-même, ce qui est souvent le gain le plus important.

{{% /tab %}}

{{% tab tabName="Activer HTTP/2 et HTTP/3" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

**Nginx** :

- HTTP/2 : depuis Nginx 1.25.1, la directive dédiée `http2 on;` remplace l'ancien paramètre `listen ... http2` :
  ```nginx
  server {
      listen 443 ssl;
      http2 on;
      ssl_certificate     server.crt;
      ssl_certificate_key server.key;
  }
  ```
- HTTP/3 : nécessite le module `--with-http_v3_module`, absent de certains paquets, et repose sur QUIC (UDP) :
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
  L'en-tête `Alt-Svc` annonce aux navigateurs que HTTP/3 est disponible sur le même port, en UDP.

**Apache httpd** :

- HTTP/2 : activer `mod_http2`, puis déclarer les protocoles supportés via la directive `Protocols` :
  ```apache
  LoadModule http2_module modules/mod_http2.so
  Protocols h2 http/1.1
  ```
  Le premier protocole de la liste est le préféré.
- HTTP/3 : **Apache httpd ne le prend pas en charge**, faute de module QUIC. Placer devant lui un proxy inverse ou un CDN qui le gère (Nginx, Caddy…).

{{% /tab %}}

{{% tab tabName="Outils de test" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

- Le test de site d'[internet.nl](https://internet.nl/) vérifie, pour un domaine public, l'adressage IPv6, la redirection vers HTTPS, les versions de TLS acceptées et l'en-tête HSTS. Il ne teste que le domaine saisi : les services tiers appelés se vérifient avec l'étape 1 de la [« Mise en œuvre »](#complement-mise-en-oeuvre).
- [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) audite la configuration TLS d'un serveur public (versions supportées, suites de chiffrement, note de A à F) ; [testssl.sh](https://testssl.sh/) fait de même en ligne de commande, utile pour l'intégrer en CI/CD ou tester un serveur non accessible publiquement.
- Le [Mozilla SSL Configuration Generator](https://ssl-config.mozilla.org/) produit, pour chaque serveur (Apache, Nginx…), une configuration TLS sans les versions obsolètes, comme la ligne Apache de la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du critère.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) recoupent directement ce critère dans la fiche [**« {{< lang en >}}Assess the impact and requirements of data processing{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing) : « {{< lang en >}}Choose communication protocols that balance user needs, security, and sustainability... Prioritize secure options like HTTPS and SFTP/SSH, avoid insecure legacy protocols such as HTTP and FTP, and adopt modern standards like HTTP/2 or HTTP/3 for better performance and lower network overhead.{{< /lang >}} »

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non validé »** : « Le service numérique repose sur le protocole HTTPS. La version de TLS utilisée prend en charge la version la plus récente (...) : TLS v1.3. Cependant, à ce jour, le service numérique n'est pas accessible en IPv6. »

Le chiffrement (HTTPS, TLS 1.3) est conforme ; l'adressage ne l'est pas, faute d'IPv6. Le troisième volet, le protocole d'échange de données, n'est pas documenté : la déclaration dit seulement que les protocoles sont « pérennes et adaptés à ses fonctionnalités ».

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) est dans la même situation, HTTPS avec TLS 1.3 mais pas d'IPv6, et en conclut l'inverse : « Validé », avec cette « Limitation : IPv6 non encore supporté par l'hébergeur Scalingo ». Le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) exige IPv6 : c'est la conclusion de FACE qui est conforme. Le 13 décembre 2026, dialog.beta.gouv.fr ne déclarait toujours pas d'adresse IPv6.

Le [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) valide le critère : « Le site prend bien en compte le protocole HTTPS (avec une version de TLS récente) et est accessible en IPV6. » Le 13 décembre 2026, son domaine n'avait aucun enregistrement AAAA, ce que l'étape 1 de la [« Mise en œuvre »](#complement-mise-en-oeuvre) suffit à voir.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) valident le critère sans parler des protocoles, en invoquant les mises à jour de la Debian de leur serveur. Grâce à Cloudflare placé devant le site, le test confirme IPv6 et TLS 1.3. Le 13 décembre 2026, le site acceptait pourtant encore TLS 1.0 et 1.1, que la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du critère demande de désactiver ; Cloudflare permet de fixer une version minimale.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (site porté par l'ADEME, audit Conserto) valide le critère en une phrase : « l'hébergeur Datacampus est accessible en IPv6 / HTTPS / TLS 1.3. » L'échange de données n'est pas traité, et l'hébergeur ne répond pas pour les services tiers, que le moyen de test inclut : le même audit en cite au moins deux, Google Tag Manager et le calculateur d'impactco2.fr (voir le [critère 2.10](../../specifications/2-10_services-tiers/#plus-loin-retours-dexperience)).

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

- le [critère 6.7](../../frontend/6-7_domaine-unique/) (domaine unique) : HTTP/2 et HTTP/3 sur tous les domaines du service ;
- le [critère 6.3](../../frontend/6-3_compression-ressources/) (compression des ressources) : HTTP/2 compresse les en-têtes, le 6.3 le contenu ;
- le [critère 1.7](../../strategie/1-7_niveau-chiffrement/) (niveau de chiffrement) : les versions de TLS à prendre en charge.

{{% /tab %}}
{{< /tabs >}}
