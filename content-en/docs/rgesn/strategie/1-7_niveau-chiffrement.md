---
weight: 700
title: "1.7 - Encryption level"
description: "RGESN criterion 1.7: how to choose an encryption level and mechanisms suited to actual security needs, without oversizing their environmental cost."
icon: "encrypted"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Does the digital service use an encryption level tailored to its needs?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.7 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not use an encryption mechanism |
| **Occupations concerned** | IT security expert, Data protection officer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.7/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

In most situations, the use of **cryptographic mechanisms** is absolutely essential for protecting IT systems, as well as the – notably personal – data that are collected and processed. These mechanisms have an **environmental footprint to consider**. For instance, encryption automatically increases power consumption, first by the computing needed to execute both the encryption and subsequent decryption, but also by the storage and load on the communication networks. In some cases, they can nevertheless help **lighten the load on IT systems** (by compressing archives parallel to encryption, or by avoiding having to keep or circulate certain files).

This practice therefore aims to promote the **minimisation of encryption’s environmental cost**, while factoring in the required security constraints. Encryption also increases data protection and security, and reduces the risk of security breaches and data leaks, whose subsequent handling have an energy footprint.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

For a **given security level**, find the optimum choices for preserving resources:

- by performing **comparative measures** of the different encryption algorithms, to select the one that introduces the smallest amount of processor resources for an equivalent performance;
- by assessing the **need for encryption** considering the nature of the data and associated risks;
- should encryption be planned, implement, whenever possible, **an algorithm and an implementation process that minimise the service’s environmental footprint** (without compromising the required level of security)

Use encryption mechanisms that provide the ability to **generate proof without having to keep or divulge the file to be proven** (e.g. proof of the supply of an ID card, etc.).

Keep the **encrypted and compressed archives** (free tools such as 7zip and Zed! operate on this principle).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

If the service relies on **encryption mechanisms**, document the **reasons for choosing to implement them** in terms of the service’s **IT security risks** and the **minimisation of the associated environmental footprint**, in the service’s **Ecodesign declaration of conformity**.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: IT security expert

**1. List the mechanisms beyond HTTPS**: encrypted files or database columns, encrypted backups, signatures, archives. If there are none, the criterion is not applicable (see the [“Case studies”](#plus-loin-retours-dexperience)). TLS configuration comes under [criterion 3.3](../../architecture/3-3_evolution-protocoles/).

**2. Measure before choosing**, as the [“Implementation”](#rgesn-mise-en-oeuvre) section of the criterion requires. OpenSSL compares the algorithms on the machine that will run them:

```sh
openssl speed -seconds 2 -bytes 16384 -evp aes-128-gcm
openssl speed -seconds 2 -bytes 16384 -evp aes-256-gcm
openssl speed -seconds 2 -bytes 16384 -evp chacha20-poly1305
```

| Throughput on one core | With AES-NI | Without AES-NI |
|---|---:|---:|
| AES-128-GCM | 5.9 GB/s | 0.42 GB/s |
| AES-256-GCM | 5.4 GB/s | 0.36 GB/s |
| ChaCha20-Poly1305 | 3.2 GB/s | 1.8 GB/s |

Measured on 30 October 2026 with OpenSSL 3.5.7 on an AMD Ryzen 7 7735HS processor, in 16 KB blocks. The “Without AES-NI” column disables acceleration with the variable `OPENSSL_ia32cap="~0x200000200000000"`. With acceleration, AES-256 loses only 9% of throughput compared with AES-128. Without it, ChaCha20-Poly1305 is four to five times faster than AES. The right choice therefore depends on the hardware that does the encryption, whether a server or an old device: repeat the measurement on that hardware.

**3. Measure the overhead of post-quantum cryptography.** According to ANSSI's rule ([“Comparison table”](#complement-tableau-comparatif) tab), hybrid key exchange is justified for data that must be protected beyond 2030. Its network cost can be measured with OpenSSL 3.5 or later:

```sh
openssl s_client -connect example.com:443 -tls1_3 -groups X25519 </dev/null 2>&1 | grep 'handshake has read'
openssl s_client -connect example.com:443 -tls1_3 -groups X25519MLKEM768 </dev/null 2>&1 | grep 'handshake has read'
```

Measured on 30 October 2026: the RGESN site and DiaLog already accept the `X25519MLKEM768` hybrid exchange. It adds about 1.2 KB sent and 1.1 KB received to each handshake, which is the size of the ML-KEM-768 public key (1,184 bytes) and its ciphertext (1,088 bytes). This overhead is paid at each connection, not at each request: one more reason to reuse connections (see [criterion 6.7](../../frontend/6-7_domaine-unique/)).

**4. Compress, then encrypt**, as the RGESN factsheet recommends: encrypted data can no longer be compressed. [7-Zip](https://www.7-zip.org/) (free software) does both in a single command, and `-mhe=on` also encrypts the file names:

```sh
7z a -t7z -mhe=on -p archive.7z folders/
```

Tested on 30 October 2026 with 7-Zip 26.04: the archive is compressed with LZMA2 and encrypted with AES-256. Without the password, requested when the command starts, the list of files is not displayed.

[Zed!](https://www.primx.eu/en/encryption-software/zed-en/), from the French company Prim'X, follows the same principle; its free discovery version encrypts files up to 200 MB. The CNIL mentions both tools, along with [PeaZip](https://peazip.github.io/) and [VeraCrypt](https://veracrypt.io/) for encrypting folders, in its guide on [how to encrypt documents and folders](https://www.cnil.fr/fr/comment-chiffrer-ses-documents-et-ses-repertoires) (in French).

**5. Prove without keeping.** For a supporting document that is checked once, keep the result of the check and a hash rather than the file:

```sh
sha256sum document.pdf
```

The 64-character hash makes it possible to check later that a document presented again is indeed the one that was checked, without storing or encrypting the document.

**6. Document** in the ecodesign declaration, for each mechanism: the data protected and how long it must be protected, the algorithm and key size chosen in light of ANSSI's guide, and the measurement that justifies this choice.

{{% /tab %}}

{{% tab tabName="Comparison table" id="Tableau comparatif" %}}

Occupation(s) concerned: IT security expert

Three families of algorithms are combined in a digital service, each with a different compromise between security, performance and weight. The table below summarises the key sizes compliant with the ANSSI-PG-083 guide and their typical use cases:

| Family | Algorithm | Recommended size | Typical use case | Performance / footprint | Post-quantum resistance |
|---|---|---|---|---|---|
| **Symmetric** | AES-128-GCM | 128 bits | Encryption of data in transit or at rest, general case | Fast, almost free with AES-NI hardware acceleration (servers and recent mobiles) | Presumed sufficient against Grover's algorithm; ANSSI recommends 192 bits or more if post-quantum security is required |
| **Symmetric** | AES-256-GCM | 256 bits | Sensitive data, or a long confidentiality horizon (>2030) | 14 encryption rounds instead of 10 for AES-128, so slightly more computing | Yes *(above the 192 bits recommended by ANSSI for post-quantum security)* |
| **Symmetric** | ChaCha20-Poly1305 | 256 bits | Devices without hardware acceleration (low-end and mid-range mobiles, IoT) | More economical than AES in a purely software implementation | Yes *(256-bit key, above the 192 bits recommended by ANSSI for post-quantum security)* |
| **Classical asymmetric** | RSA-OAEP / RSA-PSS | ≥ 3072 bits *(2048 bits tolerated until the end of 2030)* | Long-established encryption/signature, broadest compatibility | More expensive than ECC in computing and key size, for equivalent security | No — vulnerable to Shor's algorithm |
| **Classical asymmetric** | ECDH / ECDSA (P-256, P-384, X25519) | 256-384 bits | TLS key exchange, signature, lightweight alternative to RSA (mobile, IoT) | Much lighter than RSA for equivalent security | No — vulnerable to Shor's algorithm |
| **Post-quantum** | ML-KEM *(Kyber, FIPS 203)* | ML-KEM-768 recommended | Key encapsulation / exchange resistant to a quantum computer | Larger keys and ciphertexts than classical ECC (network overhead) | Yes, but ANSSI only accepts it hybridised with a classical mechanism |
| **Post-quantum** | ML-DSA *(Dilithium, FIPS 204)* | No parameter set imposed | Quantum-resistant digital signature | Larger signatures than RSA/ECDSA | Yes, but ANSSI only accepts it hybridised with a classical signature |
| **Post-quantum** | SLH-DSA *(SPHINCS+, FIPS 205)* | No parameter set imposed | Signature that can be used alone, without hybridisation, including after 2030 | Much larger signatures than ML-DSA | Yes: its security relies on that of its hash function |

**How to decide:** ANSSI sets a simple decision rule (`RecoSécuLongTerme`) rather than a binary “classical or post-quantum” choice — aim for post-quantum security **if use is planned beyond 1 January 2030, or if there is a risk of a retroactive attack** (known as *“store now, decrypt later”*: an adversary records a classically encrypted key exchange today, in order to decrypt it later once a quantum computer is available). For a short-term security need with no data to protect over time, a properly sized classical algorithm (AES-128, ECDH) remains **sufficient and much leaner** than a post-quantum algorithm with larger keys and signatures. For ML-KEM and ML-DSA, **hybridisation** (combining a classical and a post-quantum mechanism) is required by the guide. For key exchange, the X25519MLKEM768 hybrid is already deployed by default in TLS 1.3 by the main browsers and CDNs (see step 3 of the [“Implementation”](#complement-mise-en-oeuvre) tab).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="ANSSI" %}}

Occupation(s) concerned: IT security expert

To size encryption that is “tailored to needs” rather than systematically maximal, the French reference is the guide on [rules and recommendations for the choice and sizing of cryptographic mechanisms (ANSSI-PG-083)](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf) (in French), published by **ANSSI** (the French national cybersecurity agency). Its current version (3.00, 2026) now takes the post-quantum threat into account.

For each family of mechanism (symmetric encryption, asymmetric encryption, hash functions…), this guide sets the **minimum recommended key size according to how long the data needs to be protected** — which can be directly transposed to the logic of criterion 1.7: encryption that is oversized in relation to the actual lifetime of the data consumes resources with no proportionate security benefit. Published under the French government's Open Licence, it can be freely reused.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025, overall score 48%) illustrates the most common case in practice: the criterion is marked **“Not applicable”**, with the following justification recorded in the declaration — “No encryption mechanism, other than HTTPS access, was identified.” For a service that does not go beyond standard transport encryption, this criterion therefore calls for neither over-engineering nor complex justification: it is enough to document this finding of non-applicability honestly in the ecodesign declaration.

This criterion becomes fully meaningful as soon as a service goes further (encryption of data at rest, electronic signature, documentary evidence, encrypted partitions…) — see also the [“CNIL”](../1-6_collecte-donnees/#sources-cnil) tab of criterion 1.6, which details the tension between encryption obligations and digital sufficiency.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: IT security expert, Data protection officer

- [criterion 1.6](../1-6_collecte-donnees/) (data collection): data that is not collected does not have to be encrypted;
- [criterion 3.3](../../architecture/3-3_evolution-protocoles/) (evolution of protocols): the TLS versions and encrypted protocols to support;
- [criterion 3.5](../../architecture/3-5_dissociation-mises-a-jour/) (separating updates): it must be possible to install security patches on their own.

{{% /tab %}}
{{< /tabs >}}
