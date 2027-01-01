---
weight: 300
title: "3.3 - Evolución técnica de los protocolos"
description: "Criterio 3.3 del RGESN: por qué y cómo garantizar la perennidad del servicio ante la evolución de los protocolos de red (IPv6, HTTPS/TLS, protocolos de intercambio de datos)."
icon: "network_check"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Es capaz el servicio digital de admitir la evolución técnica de los protocolos?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Arquitectura |
| **Criterio** | 3.3 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no utiliza una conexión a internet |
| **Perfiles implicados** | Arquitecto de sistemas, Desarrollador, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.3/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

La elección de los protocolos en los que se basan los intercambios de red asociados al servicio digital desarrollado influye en el uso de las infraestructuras, pero también en la vida útil del servicio digital. En efecto, las evoluciones técnicas de los protocolos que no admita el servicio digital pueden provocar fallos en algunos de sus módulos o funcionalidades. Tener en cuenta estos riesgos de obsolescencia para tomar las mejores decisiones en materia de protocolo permitirá limitar las actualizaciones/modernizaciones necesarias, y hará así que el servicio digital sea más duradero y perenne. El objetivo es, por tanto, limitar la obsolescencia del servicio inducida por la obsolescencia de los protocolos utilizados, teniendo en cuenta en especial los siguientes elementos:

- **Protocolo de direccionamiento**: ante la escasez de IPv4 y la generalización de IPv6 (a medio plazo, algunos accesos a internet ya no ofrecerán conectividad IPv4), un servicio disponible en IPv6 garantiza su perennidad. Esta elección permite además limitar el número de plataformas necesarias y el consumo de energía asociado en los operadores que recurren a compartir direcciones IPv4 entre clientes. IPv6 no necesita pasar por la plataforma CG-NAT, que es costosa en hardware y en energía ([véase la presentación en vídeo «{{< lang fr >}}Adressage et transition IPv6{{< /lang >}}» de diciembre de 2023](https://www.dailymotion.com/video/x8qpqtz), en francés).
- **Protocolo de cifrado/autenticación**: los navegadores tienden a bloquear el protocolo HTTP y a obligar a utilizar HTTPS, que se convierte así en la opción más perenne. Además, la capa de cifrado TLS debe adaptarse a la evolución de este protocolo, ya que los navegadores web ya no admiten las versiones antiguas de TLS (TLS v1.0 y TLS v1.1).
- **Protocolo de intercambio de datos**: asegurarse de que el protocolo elegido es adecuado al tipo de contenidos intercambiados.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Comprobar que la elección de los protocolos en los que se basa el servicio (protocolo de direccionamiento, de autenticación y cifrado, y de intercambio de datos) favorece la perennidad del servicio. Considerar en particular las siguientes acciones según las funcionalidades del servicio:

- Comprobar que el servicio es accesible en IPv6 y definir una estrategia de pruebas IPv6 que incluya pruebas desde un equipo con la conectividad IPv4 desactivada. Objetivo: detectar código o funciones que solo funcionen en IPv4-only, que serán inutilizables a medio plazo con la retirada de IPv4.
- Utilizar el protocolo de autenticación y cifrado HTTPS. En un contexto en el que el usuario accede al servicio digital desde su navegador, casi siempre es obligatorio utilizar HTTPS en lugar de HTTP (el uso de un medio seguro para la transferencia de datos personales es una obligación del artículo 32 del RGPD).
- En cuanto al protocolo de seguridad, la versión de TLS utilizada debe admitir la versión más reciente (en el momento de redactar este marco: TLS v1.3). Por ejemplo, con Apache la línea de configuración recomendada es «`SSLProtocol al -SSLv3 -TLSv1 -TLSv1.1`», lo que permite activar las nuevas versiones de TLS cuando estén disponibles y desactivar las versiones de TLS problemáticas desde el punto de vista de la seguridad.
- Para los protocolos de intercambio de datos, se recomienda comparar los protocolos disponibles en función de los tipos de contenido y de las funcionalidades buscadas. Esta evaluación debería tener en cuenta criterios como la eficacia de la transferencia de los datos, la latencia, la compatibilidad con las tecnologías utilizadas y el impacto ambiental de cada protocolo. Por ejemplo:
  - Para el vídeo: Multicast, HTTP Live Streaming (HLS), Real-Time Messaging Protocol (RTMP), Web Real-Time Communications (WebRTC)…
  - Para las API: REST, SOAP, GraphQL, Protocol Buffers…

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Controlar la aplicación asegurándose de:

- Que los distintos componentes del servicio digital funcionan correctamente:
  - En IPv6 y no recurren a ningún servicio de terceros IPv4-only.
  - En HTTPS y no en HTTP.
- Que se admite correctamente la última versión de TLS (en el momento de redactar este marco: TLS v1.3).
- De la adecuación del protocolo utilizado al contenido transferido, teniendo en cuenta su huella ambiental, lo que puede hacerse:
  - Analizando las características técnicas del protocolo en el contexto de las necesidades del servicio, o incluso realizando escenarios de prueba o comparaciones de rendimiento;
  - Teniendo en cuenta el impacto ambiental del protocolo utilizado, en particular el consumo de energía y los recursos informáticos que implica su uso.

El criterio se valida si la elección de los protocolos necesarios para el funcionamiento del servicio garantiza su perennidad, respetando, según sus funcionalidades, las condiciones mencionadas. Documentar los protocolos utilizados en la declaración de ecodiseño.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

**1. Comprobar el direccionamiento IPv6 de cada dominio**, incluidos los de las API y los servicios de terceros a los que se llama, ya que el medio de prueba excluye cualquier servicio de terceros IPv4-only:

```sh
dig +short AAAA exemple.fr
```

Una respuesta vacía indica un dominio al que solo se puede llegar en IPv4. El caso es frecuente: el 12 de diciembre de 2026, ni ecoresponsable.numerique.gouv.fr, que publica el RGESN, ni github.com, ni api.github.com declaraban una dirección IPv6. Para el primero, la corrección está en la zona DNS: GitHub Pages, que lo aloja, proporciona direcciones IPv6 (`2606:50c0:8000::153` a `2606:50c0:8003::153`) que hay que declarar en registros AAAA.

**2. Probar desde un equipo sin IPv4**, como pide la puesta en práctica. `curl -6 -sI https://example.com/` comprueba un dominio. Para un recorrido completo, con sus servicios de terceros, desactivar IPv4 en un equipo Linux, recorrer el servicio y buscar las peticiones fallidas en la pestaña **Red** de las herramientas de desarrollo:

```sh
nmcli connection modify "<conexion>" ipv4.method disabled
nmcli connection up "<conexion>"
```

Restablecer `ipv4.method auto` tras la prueba. Hacerlo con un acceso fijo: en una red móvil, la traducción NAT64 del operador puede ocultar un servicio IPv4-only.

**3. Comprobar HTTPS**: `curl -sI http://example.com/` debe devolver una redirección permanente (301 o 308) hacia `https://`, y la respuesta HTTPS, la cabecera `Strict-Transport-Security`, que hace que el navegador pase directamente a HTTPS en las visitas siguientes.

**4. Comprobar las versiones de TLS aceptadas**:

```sh
for v in tls1_3 tls1_2 tls1_1 tls1; do
  printf '%s : ' $v
  openssl s_client -connect example.com:443 -servername example.com -$v -cipher DEFAULT@SECLEVEL=0 </dev/null 2>/dev/null \
    | grep -q 'Cipher is (NONE)' && echo rechazado || echo aceptado
done
```

El resultado esperado: TLS 1.3 y 1.2 aceptados, 1.1 y 1.0 rechazados. La opción `-cipher DEFAULT@SECLEVEL=0` es necesaria con OpenSSL 3: sin ella, es el cliente el que rechaza TLS 1.1 y 1.0, y la prueba muestra «rechazado» aunque el servidor los acepte. La línea de Apache de la puesta en práctica contiene una errata: hay que leer `SSLProtocol all -SSLv3 -TLSv1 -TLSv1.1`. Con Nginx: `ssl_protocols TLSv1.2 TLSv1.3;`. Para una auditoría más completa, véanse las [«Herramientas de prueba»](#complement-outils-de-test).

**5. Justificar el protocolo de intercambio de datos** de cada flujo, con la ayuda de las pestañas [«Protocolos de intercambio de datos»](#complement-protocoles-dechange-de-donnees) y [«Activar HTTP/2 y HTTP/3»](#complement-activer-http2-et-http3). La columna **Protocolo** de la pestaña Red, que se muestra con un clic derecho en las cabeceras de las columnas, indica `h2` o `h3` para cada recurso, incluidos los de los servicios de terceros.

**6. Documentar** en la declaración de ecodiseño, para cada dominio: IPv6, redirección HTTPS y HSTS, versiones de TLS aceptadas, versión de HTTP, y el formato de intercambio elegido con su justificación.

{{% /tab %}}

{{% tab tabName="Protocolos de intercambio de datos" id="Protocoles d'échange de données" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

El criterio cita REST, SOAP, GraphQL y Protocol Buffers sin decantarse: la elección depende del contexto.

- [**REST**](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm): el más sencillo de implementar y de depurar, y el único de los tres que aprovecha plenamente la caché HTTP (navegador, CDN) gracias a direcciones estables;
- [**GraphQL**](https://graphql.org/): el cliente solo pide los campos que necesita, a cambio de un procesamiento adicional en el servidor en cada petición;
- [**gRPC**](https://grpc.io/) y [**Protocol Buffers**](https://protobuf.dev/): una codificación binaria sobre HTTP/2, adaptada a los intercambios internos de gran volumen, de servicio a servicio.

**El formato de codificación influye menos de lo que se dice.** Las ganancias del 20 al 50 % que suelen anunciarse para los formatos binarios se miden frente a JSON sin comprimir. El estudio [«{{< lang en >}}A Benchmark of JSON-compatible Binary Serialization Specifications{{< /lang >}}»](https://arxiv.org/abs/2201.03051) (Viotti y Kinderkhedia, Universidad de Oxford, 2022) los compara con JSON **comprimido** (mejor resultado entre GZIP, LZ4 y LZMA), en 27 documentos representativos extraídos de los 480 de la batería de pruebas SchemaStore:

| Formato (comprimido) | Esquema | Ganancia mediana frente a JSON comprimido | Uso típico |
|---|---|---:|---|
| [Apache Avro](https://avro.apache.org/) | Sí | 52,2 % | Flujos de eventos (Kafka), pipelines de datos |
| [Protocol Buffers](https://protobuf.dev/) | Sí | 46,4 % | gRPC, intercambios entre servicios, API móviles |
| [CBOR](https://cbor.io/) ([RFC 8949](https://www.rfc-editor.org/rfc/rfc8949)) | No | 8,8 % | Objetos conectados (CoAP), WebAuthn |
| [MessagePack](https://msgpack.org/) | No | 7,5 % | Tiempo real con WebSocket |

Una vez implantada la compresión HTTP ([criterio 6.3](../../frontend/6-3_compression-ressources/)), un formato binario **sin esquema** no aporta casi nada. La ganancia viene de los formatos **con esquema**, que no envían el nombre de los campos en cada mensaje.

Un formato compacto reduce el tamaño de la respuesta, pero una respuesta servida desde una caché evita la propia petición, que suele ser la ganancia más importante.

{{% /tab %}}

{{% tab tabName="Activar HTTP/2 y HTTP/3" id="Activer HTTP/2 et HTTP/3" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

**Nginx**:

- HTTP/2: desde Nginx 1.25.1, la directiva específica `http2 on;` sustituye al antiguo parámetro `listen ... http2`:
  ```nginx
  server {
      listen 443 ssl;
      http2 on;
      ssl_certificate     server.crt;
      ssl_certificate_key server.key;
  }
  ```
- HTTP/3: necesita el módulo `--with-http_v3_module`, ausente en algunos paquetes, y se basa en QUIC (UDP):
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
  La cabecera `Alt-Svc` anuncia a los navegadores que HTTP/3 está disponible en el mismo puerto, en UDP.

**Apache httpd**:

- HTTP/2: activar `mod_http2` y declarar después los protocolos admitidos con la directiva `Protocols`:
  ```apache
  LoadModule http2_module modules/mod_http2.so
  Protocols h2 http/1.1
  ```
  El primer protocolo de la lista es el preferido.
- HTTP/3: **Apache httpd no lo admite**, por falta de un módulo QUIC. Colocar delante de él un proxy inverso o un CDN que lo gestione (Nginx, Caddy…).

{{% /tab %}}

{{% tab tabName="Herramientas de prueba" id="Outils de test" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

- La prueba de sitio de [internet.nl](https://internet.nl/) comprueba, para un dominio público, el direccionamiento IPv6, la redirección a HTTPS, las versiones de TLS aceptadas y la cabecera HSTS. Solo prueba el dominio introducido: los servicios de terceros a los que se llama se comprueban con la etapa 1 de la [«Puesta en práctica»](#complement-mise-en-oeuvre).
- [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) audita la configuración TLS de un servidor público (versiones admitidas, suites de cifrado, nota de la A a la F); [testssl.sh](https://testssl.sh/) hace lo mismo en línea de comandos, útil para integrarlo en CI/CD o probar un servidor no accesible públicamente.
- El [Mozilla SSL Configuration Generator](https://ssl-config.mozilla.org/) produce, para cada servidor (Apache, Nginx…), una configuración TLS sin las versiones obsoletas, como la línea de Apache de la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) coinciden directamente con este criterio en la ficha [**«{{< lang en >}}Assess the impact and requirements of data processing{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#assess-the-impact-and-requirements-of-data-processing): «{{< lang en >}}Choose communication protocols that balance user needs, security, and sustainability... Prioritize secure options like HTTPS and SFTP/SSH, avoid insecure legacy protocols such as HTTP and FTP, and adopt modern standards like HTTP/2 or HTTP/3 for better performance and lower network overhead.{{< /lang >}}»

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**: «El servicio digital se basa en el protocolo HTTPS. La versión de TLS utilizada admite la versión más reciente (...): TLS v1.3. No obstante, a día de hoy, el servicio digital no es accesible en IPv6.»

El cifrado (HTTPS, TLS 1.3) es conforme; el direccionamiento no lo es, por falta de IPv6. El tercer aspecto, el protocolo de intercambio de datos, no está documentado: la declaración solo dice que los protocolos son «perennes y adecuados a sus funcionalidades».

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) está en la misma situación, HTTPS con TLS 1.3 pero sin IPv6, y concluye lo contrario: «Validado», con esta «Limitación: IPv6 todavía no admitido por el proveedor de alojamiento Scalingo». Los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) exigen IPv6: la conclusión conforme es la de FACE. El 13 de diciembre de 2026, dialog.beta.gouv.fr seguía sin declarar una dirección IPv6.

El [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) valida el criterio: «El sitio tiene en cuenta correctamente el protocolo HTTPS (con una versión de TLS reciente) y es accesible en IPV6.» El 13 de diciembre de 2026, su dominio no tenía ningún registro AAAA, lo que basta para verlo con la etapa 1 de la [«Puesta en práctica»](#complement-mise-en-oeuvre).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) validan el criterio sin hablar de los protocolos, invocando las actualizaciones de la Debian de su servidor. Gracias a Cloudflare, situado delante del sitio, la prueba confirma IPv6 y TLS 1.3. Sin embargo, el 13 de diciembre de 2026 el sitio todavía aceptaba TLS 1.0 y 1.1, que la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio pide desactivar; Cloudflare permite fijar una versión mínima.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (sitio de la ADEME, auditoría de Conserto) valida el criterio en una frase: «el proveedor de alojamiento Datacampus es accesible en IPv6 / HTTPS / TLS 1.3.» No se trata el intercambio de datos, y el proveedor de alojamiento no responde por los servicios de terceros, que el medio de prueba incluye: la misma auditoría cita al menos dos, Google Tag Manager y la calculadora de impactco2.fr (véase el [criterio 2.10](../../specifications/2-10_services-tiers/#plus-loin-retours-dexperience)).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

- el [criterio 6.7](../../frontend/6-7_domaine-unique/) (dominio único): HTTP/2 y HTTP/3 en todos los dominios del servicio;
- el [criterio 6.3](../../frontend/6-3_compression-ressources/) (compresión de los recursos): HTTP/2 comprime las cabeceras; el 6.3, el contenido;
- el [criterio 1.7](../../strategie/1-7_niveau-chiffrement/) (nivel de cifrado): las versiones de TLS que hay que admitir.

{{% /tab %}}
{{< /tabs >}}
