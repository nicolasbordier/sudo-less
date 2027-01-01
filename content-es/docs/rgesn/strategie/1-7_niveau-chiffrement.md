---
weight: 700
title: "1.7 - Nivel de cifrado"
description: "Criterio 1.7 del RGESN: cómo elegir un nivel y unos mecanismos de cifrado adaptados a las necesidades reales de seguridad, sin sobredimensionar su coste ambiental."
icon: "encrypted"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## ¿Recurre el servicio digital a un nivel de cifrado adaptado a sus necesidades?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Estrategia |
| **Criterio** | 1.7 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no recurre a un mecanismo de cifrado |
| **Perfiles implicados** | Experto en seguridad informática, Responsable de protección de datos |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.7/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

En la mayoría de las situaciones, recurrir a **mecanismos criptográficos** es absolutamente esencial para proteger los sistemas informáticos, así como los datos –en particular los personales– recopilados o tratados. Estos mecanismos tienen una **huella ambiental que hay que tener en cuenta**. Por ejemplo, el cifrado aumenta automáticamente el consumo energético, en primer lugar por el cálculo necesario para esta operación y para el descifrado, pero también por el almacenamiento y la carga para las redes de comunicación. No obstante, en algunos casos pueden permitir **aligerar los sistemas informáticos** (comprimiendo los archivos comprimidos en paralelo al cifrado, o evitando conservar o hacer circular ciertos archivos).

Por tanto, esta práctica busca promover la **minimización del coste ambiental del cifrado**, teniendo en cuenta las exigencias de seguridad que deben respetarse. El cifrado contribuye además a la protección y la seguridad de los datos, y reduce el riesgo de brecha y de fuga de datos, cuyos tratamientos posteriores tienen una huella energética.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Buscar, para un **nivel de seguridad dado**, las opciones óptimas para preservar los recursos:

- Realizando **mediciones comparativas** de distintos algoritmos de cifrado, para seleccionar el que consuma la menor cantidad de recursos de procesador con el mismo rendimiento;
- Evaluando la **pertinencia del cifrado** en función de la naturaleza de los datos y de los riesgos asociados;
- En caso de que se contemple el cifrado, aplicar, cuando sea posible, **un algoritmo y una implementación que minimicen la huella ambiental del servicio** (sin perjuicio del nivel de seguridad exigido).

Recurrir a mecanismos criptográficos que permitan **generar pruebas sin necesidad de conservar o divulgar el archivo que se debe probar** (por ejemplo: prueba de presentación de un documento de identidad, etc.).

Conservar **archivos cifrados y comprimidos** (herramientas gratuitas como 7zip o Zed! funcionan según este principio).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Si el servicio se basa en **mecanismos de cifrado**, documentar en la **declaración de ecodiseño** del servicio la **pertinencia de la opción de implementación** de los mecanismos criptográficos en función de los **riesgos de seguridad informática** del servicio y de la **minimización de la huella ambiental** asociada.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Experto en seguridad informática

**1. Enumerar los mecanismos más allá del HTTPS**: archivos o columnas cifrados en la base de datos, copias de seguridad cifradas, firmas, archivos históricos. Si no hay ninguno, el criterio no es aplicable (véanse los [«Casos prácticos»](#plus-loin-retours-dexperience)). La configuración de TLS corresponde al [criterio 3.3](../../architecture/3-3_evolution-protocoles/).

**2. Medir antes de elegir**, como pide la [«Puesta en práctica»](#rgesn-mise-en-oeuvre) del criterio. OpenSSL compara los algoritmos en la máquina que los ejecutará:

```sh
openssl speed -seconds 2 -bytes 16384 -evp aes-128-gcm
openssl speed -seconds 2 -bytes 16384 -evp aes-256-gcm
openssl speed -seconds 2 -bytes 16384 -evp chacha20-poly1305
```

| Rendimiento en un núcleo | Con AES-NI | Sin AES-NI |
|---|---:|---:|
| AES-128-GCM | 5,9 GB/s | 0,42 GB/s |
| AES-256-GCM | 5,4 GB/s | 0,36 GB/s |
| ChaCha20-Poly1305 | 3,2 GB/s | 1,8 GB/s |

Medido el 30 de octubre de 2026 con OpenSSL 3.5.7 en un procesador AMD Ryzen 7 7735HS, por bloques de 16 KB. La columna «Sin AES-NI» desactiva la aceleración con la variable `OPENSSL_ia32cap="~0x200000200000000"`. Con la aceleración, AES-256 solo pierde un 9 % de rendimiento frente a AES-128. Sin ella, ChaCha20-Poly1305 va de cuatro a cinco veces más rápido que AES. La buena elección depende, por tanto, del hardware que cifra, servidor o dispositivo antiguo: la medición se repite en ese hardware.

**3. Medir el sobrecoste del cifrado poscuántico.** Según la regla de la ANSSI (pestaña [«Tabla comparativa»](#complement-tableau-comparatif)), el intercambio de claves híbrido se justifica para datos que deban protegerse más allá de 2030. Su coste de red se mide con OpenSSL 3.5 o más reciente:

```sh
openssl s_client -connect exemple.fr:443 -tls1_3 -groups X25519 </dev/null 2>&1 | grep 'handshake has read'
openssl s_client -connect exemple.fr:443 -tls1_3 -groups X25519MLKEM768 </dev/null 2>&1 | grep 'handshake has read'
```

Medido el 30 de octubre de 2026: el sitio del RGESN y DiaLog ya aceptan el intercambio híbrido `X25519MLKEM768`. Añade alrededor de 1,2 KB enviados y 1,1 KB recibidos en cada establecimiento de conexión, es decir, el tamaño de la clave pública ML-KEM-768 (1184 bytes) y de su texto cifrado (1088 bytes). Este sobrecoste se paga en cada conexión, no en cada petición: una razón más para reutilizar las conexiones (véase el [criterio 6.7](../../frontend/6-7_domaine-unique/)).

**4. Comprimir y después cifrar**, como recomienda la ficha RGESN: un dato cifrado ya no se comprime. [7-Zip](https://www.7-zip.org/) (software libre) hace ambas cosas con un solo comando, y `-mhe=on` cifra también los nombres de los archivos:

```sh
7z a -t7z -mhe=on -p archive.7z dossiers/
```

Probado el 30 de octubre de 2026 con 7-Zip 26.04: el archivo se comprime en LZMA2 y se cifra en AES-256. Sin la contraseña, que se solicita al iniciar, no se muestra la lista de archivos.

[Zed!](https://www.primx.eu/en/encryption-software/zed-en/), de la empresa francesa Prim'X, sigue el mismo principio; su versión de prueba gratuita cifra archivos de hasta 200 MB. La CNIL cita estas dos herramientas, junto con [PeaZip](https://peazip.github.io/) y [VeraCrypt](https://veracrypt.io/) para cifrar directorios, en su ficha [sobre cómo cifrar documentos y directorios](https://www.cnil.fr/fr/comment-chiffrer-ses-documents-et-ses-repertoires) (en francés).

**5. Probar sin conservar.** Para un justificante que se comprueba una sola vez, guardar el resultado del control y un resumen criptográfico (hash) en lugar del archivo:

```sh
sha256sum justificatif.pdf
```

El resumen de 64 caracteres permite comprobar más tarde que un documento presentado de nuevo es el mismo que se controló, sin almacenar ni cifrar el documento.

**6. Documentar** en la declaración de ecodiseño, para cada mecanismo: el dato protegido y su periodo de protección, el algoritmo y el tamaño de clave elegidos según la guía de la ANSSI, y la medición que justifica esta elección.

{{% /tab %}}

{{% tab tabName="Tabla comparativa" id="Tableau comparatif" %}}

Perfiles implicados: Experto en seguridad informática

En un servicio digital se combinan tres familias de algoritmos, cada una con un compromiso distinto entre seguridad, rendimiento y peso. La tabla siguiente resume los tamaños de clave conformes con el documento ANSSI-PG-083 y sus casos de uso típicos:

| Familia | Algoritmo | Tamaño recomendado | Caso de uso típico | Rendimiento / huella | Resistencia poscuántica |
|---|---|---|---|---|---|
| **Simétrica** | AES-128-GCM | 128 bits | Cifrado de datos en tránsito o en reposo, caso general | Rápido, casi gratuito con aceleración por hardware AES-NI (servidores y móviles recientes) | Se supone suficiente frente al algoritmo de Grover; la ANSSI recomienda 192 bits o más si se busca una seguridad poscuántica |
| **Simétrica** | AES-256-GCM | 256 bits | Datos sensibles, u horizonte de confidencialidad largo (>2030) | 14 rondas de cifrado en lugar de 10 para AES-128, es decir, algo más de cálculo | Sí *(por encima de los 192 bits recomendados por la ANSSI en poscuántico)* |
| **Simétrica** | ChaCha20-Poly1305 | 256 bits | Dispositivos sin aceleración por hardware (móviles de gama baja/media, IoT) | Más económico que AES en implementación puramente por software | Sí *(clave de 256 bits, por encima de los 192 bits recomendados por la ANSSI en poscuántico)* |
| **Asimétrica clásica** | RSA-OAEP / RSA-PSS | ≥ 3072 bits *(2048 bits tolerado hasta finales de 2030)* | Cifrado/firma histórico, la compatibilidad más amplia | Más costoso que la ECC en cálculo y en tamaño de clave, con seguridad equivalente | No: vulnerable al algoritmo de Shor |
| **Asimétrica clásica** | ECDH / ECDSA (P-256, P-384, X25519) | 256-384 bits | Intercambio de claves TLS, firma, alternativa ligera a RSA (móvil, IoT) | Mucho más ligero que RSA con seguridad equivalente | No: vulnerable al algoritmo de Shor |
| **Poscuántica** | ML-KEM *(Kyber, FIPS 203)* | ML-KEM-768 recomendado | Encapsulación / intercambio de claves resistente a un ordenador cuántico | Claves y textos cifrados más voluminosos que la ECC clásica (sobrecoste de red) | Sí, pero la ANSSI solo lo admite en hibridación con un mecanismo clásico |
| **Poscuántica** | ML-DSA *(Dilithium, FIPS 204)* | Ningún conjunto de parámetros impuesto | Firma digital resistente a la computación cuántica | Firmas más voluminosas que RSA/ECDSA | Sí, pero la ANSSI solo lo admite en hibridación con una firma clásica |
| **Poscuántica** | SLH-DSA *(SPHINCS+, FIPS 205)* | Ningún conjunto de parámetros impuesto | Firma utilizable por sí sola, sin hibridación, incluso después de 2030 | Firmas mucho más voluminosas que ML-DSA | Sí: su seguridad se basa en la de su función hash |

**Cómo decidir:** la ANSSI fija una regla de decisión sencilla (`RecoSécuLongTerme`) en lugar de una elección binaria «clásico o poscuántico»: buscar una seguridad poscuántica **si el uso está previsto más allá del 1 de enero de 2030, o si existe un riesgo de ataque retroactivo** (llamado *«{{< lang en >}}store now, decrypt later{{< /lang >}}»*: un adversario registra hoy un intercambio de claves cifrado de forma clásica, para descifrarlo más tarde, cuando disponga de un ordenador cuántico). Para una necesidad de seguridad a corto plazo sin datos que proteger de forma duradera, un algoritmo clásico bien dimensionado (AES-128, ECDH) sigue siendo **suficiente y claramente más sobrio** que un algoritmo poscuántico con claves y firmas más voluminosas. Para ML-KEM y ML-DSA, el documento exige la **hibridación** (combinar un mecanismo clásico y uno poscuántico). Para el intercambio de claves, el híbrido X25519MLKEM768 ya está desplegado por defecto en TLS 1.3 en los principales navegadores y CDN (véase la etapa 3 de la [«Puesta en práctica»](#complement-mise-en-oeuvre)).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="ANSSI" %}}

Perfiles implicados: Experto en seguridad informática

Para dimensionar un cifrado «adaptado a las necesidades» en lugar de sistemáticamente máximo, la referencia francesa es la guía [«{{< lang fr >}}Règles et recommandations concernant le choix et le dimensionnement des mécanismes cryptographiques{{< /lang >}}» (ANSSI-PG-083)](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf), en francés, publicada por la **ANSSI** (la agencia nacional francesa de seguridad de los sistemas de información). Su versión vigente (3.00, 2026) ya integra la amenaza poscuántica.

Esta guía fija, para cada familia de mecanismos (cifrado simétrico, asimétrico, funciones hash…), el **tamaño de clave mínimo recomendado según el periodo durante el que se quieren proteger los datos**, lo que se puede trasladar directamente a la lógica del criterio 1.7: un cifrado sobredimensionado respecto a la vida real del dato consume recursos sin un beneficio de seguridad proporcionado. Publicada con la Licence Ouverte (licencia abierta del Estado francés), se puede reutilizar libremente.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025, puntuación global del 48 %) ilustra el caso más frecuente en la práctica: el criterio está marcado como **«No aplicable»**, con la siguiente justificación en la declaración: «No se ha identificado ningún mecanismo de cifrado, aparte del acceso HTTPS.» Para un servicio que no va más allá del cifrado de transporte estándar, este criterio no exige, pues, ni un exceso de ingeniería ni una justificación compleja: basta con documentar con honestidad en la declaración de ecodiseño que no es aplicable.

Este criterio cobra todo su sentido en cuanto un servicio va más lejos (cifrado de datos en reposo, firma electrónica, prueba documental, particiones cifradas…): véase también la pestaña [«CNIL»](../1-6_collecte-donnees/#sources-cnil) del criterio 1.6, que detalla la tensión entre las obligaciones de cifrado y la sobriedad digital.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Experto en seguridad informática, Responsable de protección de datos

- el [criterio 1.6](../1-6_collecte-donnees/) (recogida de datos): no recopilar un dato evita tener que cifrarlo;
- el [criterio 3.3](../../architecture/3-3_evolution-protocoles/) (evolución de los protocolos): las versiones de TLS y los protocolos cifrados que hay que admitir;
- el [criterio 3.5](../../architecture/3-5_dissociation-mises-a-jour/) (disociación de las actualizaciones): los parches de seguridad deben poder instalarse por separado.

{{% /tab %}}
{{< /tabs >}}
