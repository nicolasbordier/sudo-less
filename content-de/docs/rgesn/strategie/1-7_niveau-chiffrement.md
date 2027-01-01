---
weight: 700
title: "1.7 - Verschlüsselungsniveau"
description: "Kriterium 1.7 des RGESN: wie sich Verschlüsselungsniveau und -mechanismen nach dem tatsächlichen Sicherheitsbedarf wählen lassen, ohne ihre Umweltkosten unnötig zu erhöhen."
icon: "encrypted"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Setzt der digitale Dienst ein Verschlüsselungsniveau ein, das seinem Bedarf entspricht?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Strategie |
| **Kriterium** | 1.7 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst keinen Verschlüsselungsmechanismus einsetzt |
| **Betroffene Rollen** | IT-Sicherheit, Leitung Datenschutz |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.7/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

In den meisten Situationen ist der Einsatz **kryptografischer Mechanismen** absolut unverzichtbar, um IT-Systeme und die erhobenen oder verarbeiteten – insbesondere personenbezogenen – Daten zu schützen. Diese Mechanismen haben einen **ökologischen Fußabdruck, der zu berücksichtigen ist**. So erhöht Verschlüsselung automatisch den Energieverbrauch: zunächst durch die Berechnung, die für sie und für die Entschlüsselung nötig ist, aber auch durch Speicherung und Last für die Kommunikationsnetze. Dennoch können sie in bestimmten Fällen **IT-Systeme entlasten** (durch Komprimierung der Archive zusammen mit der Verschlüsselung oder indem bestimmte Dateien nicht aufbewahrt oder übertragen werden müssen).

Diese Praxis soll daher die **Minimierung der Umweltkosten der Verschlüsselung** fördern, unter Berücksichtigung der einzuhaltenden Sicherheitsanforderungen. Verschlüsselung trägt außerdem zum Schutz und zur Sicherheit der Daten bei und verringert das Risiko von Sicherheitslücken und Datenlecks, deren spätere Behandlung einen energetischen Fußabdruck hat.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Für ein **gegebenes Sicherheitsniveau** die ressourcenschonendsten Optionen suchen:

- durch **Vergleichsmessungen** verschiedener Verschlüsselungsalgorithmen, um denjenigen auszuwählen, der bei gleicher Leistung die wenigsten Prozessorressourcen beansprucht;
- durch Bewertung der **Zweckmäßigkeit der Verschlüsselung** im Hinblick auf die Art der Daten und die damit verbundenen Risiken;
- wird Verschlüsselung in Betracht gezogen, möglichst **einen Algorithmus und eine Implementierung einsetzen, die den ökologischen Fußabdruck des Dienstes minimieren** (unbeschadet des erforderlichen Sicherheitsniveaus).

Kryptografische Mechanismen einsetzen, mit denen sich **Nachweise erzeugen lassen, ohne die nachzuweisende Datei aufbewahren oder offenlegen zu müssen** (zum Beispiel: Nachweis über die Vorlage eines Ausweisdokuments usw.).

**Verschlüsselte und komprimierte Archive** aufbewahren (kostenlose Werkzeuge wie 7zip oder Zed! arbeiten nach diesem Prinzip).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Beruht der Dienst auf **Verschlüsselungsmechanismen**, in der **Ökodesign-Erklärung** des Dienstes dokumentieren, dass die **Umsetzung** der kryptografischen Mechanismen im Hinblick auf die **IT-Sicherheitsrisiken** des Dienstes und die **Minimierung des damit verbundenen ökologischen Fußabdrucks** sachgerecht gewählt ist.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: IT-Sicherheit

**1. Die Mechanismen über HTTPS hinaus auflisten**: verschlüsselte Dateien oder Datenbankspalten, verschlüsselte Backups, Signaturen, Archive. Gibt es keine, ist das Kriterium nicht anwendbar (siehe die [„Praxisbeispiele“](#plus-loin-retours-dexperience)). Die TLS-Konfiguration gehört zu [Kriterium 3.3](../../architecture/3-3_evolution-protocoles/).

**2. Vor der Wahl messen**, wie es die [„Umsetzung“](#rgesn-mise-en-oeuvre) des Kriteriums verlangt. OpenSSL vergleicht die Algorithmen auf der Maschine, die sie ausführen wird:

```sh
openssl speed -seconds 2 -bytes 16384 -evp aes-128-gcm
openssl speed -seconds 2 -bytes 16384 -evp aes-256-gcm
openssl speed -seconds 2 -bytes 16384 -evp chacha20-poly1305
```

| Durchsatz auf einem Kern | Mit AES-NI | Ohne AES-NI |
|---|---:|---:|
| AES-128-GCM | 5,9 GB/s | 0,42 GB/s |
| AES-256-GCM | 5,4 GB/s | 0,36 GB/s |
| ChaCha20-Poly1305 | 3,2 GB/s | 1,8 GB/s |

Gemessen am 30. Oktober 2026 mit OpenSSL 3.5.7 auf einem Prozessor AMD Ryzen 7 7735HS, in Blöcken von 16 KB. Die Spalte „Ohne AES-NI“ schaltet die Beschleunigung mit der Variable `OPENSSL_ia32cap="~0x200000200000000"` ab. Mit der Beschleunigung verliert AES-256 gegenüber AES-128 nur 9 % Durchsatz. Ohne sie ist ChaCha20-Poly1305 vier- bis fünfmal schneller als AES. Die richtige Wahl hängt also von der Hardware ab, die verschlüsselt, Server oder altes Endgerät: Die Messung ist auf dieser Hardware zu wiederholen.

**3. Den Mehraufwand der Post-Quanten-Kryptografie messen.** Nach der Regel der ANSSI (Tab [„Vergleichstabelle“](#complement-tableau-comparatif)) ist der hybride Schlüsselaustausch für Daten gerechtfertigt, die über 2030 hinaus zu schützen sind. Seine Netzkosten lassen sich mit OpenSSL 3.5 oder neuer messen:

```sh
openssl s_client -connect exemple.fr:443 -tls1_3 -groups X25519 </dev/null 2>&1 | grep 'handshake has read'
openssl s_client -connect exemple.fr:443 -tls1_3 -groups X25519MLKEM768 </dev/null 2>&1 | grep 'handshake has read'
```

Gemessen am 30. Oktober 2026: Die Website des RGESN und DiaLog akzeptieren bereits den hybriden Austausch `X25519MLKEM768`. Er fügt jedem Handshake rund 1,2 KB gesendete und 1,1 KB empfangene Daten hinzu, also die Größe des öffentlichen Schlüssels von ML-KEM-768 (1184 Byte) und seines Chiffrats (1088 Byte). Dieser Mehraufwand fällt bei jeder Verbindung an, nicht bei jeder Anfrage: ein weiterer Grund, Verbindungen wiederzuverwenden (siehe [Kriterium 6.7](../../frontend/6-7_domaine-unique/)).

**4. Erst komprimieren, dann verschlüsseln**, wie es das RGESN-Merkblatt empfiehlt: Verschlüsselte Daten lassen sich nicht mehr komprimieren. [7-Zip](https://www.7-zip.org/) (freie Software) erledigt beides mit einem Befehl, und `-mhe=on` verschlüsselt auch die Dateinamen:

```sh
7z a -t7z -mhe=on -p archive.7z dossiers/
```

Getestet am 30. Oktober 2026 mit 7-Zip 26.04: Das Archiv ist mit LZMA2 komprimiert und mit AES-256 verschlüsselt. Ohne das beim Start abgefragte Passwort wird die Dateiliste nicht angezeigt.

[Zed!](https://www.primx.eu/en/encryption-software/zed-en/) vom französischen Unternehmen Prim'X folgt demselben Prinzip; die kostenlose Einstiegsversion verschlüsselt Dateien bis 200 MB. Die CNIL nennt beide Werkzeuge, dazu [PeaZip](https://peazip.github.io/) und [VeraCrypt](https://veracrypt.io/) für die Verschlüsselung von Verzeichnissen, in ihrem Merkblatt [„Dokumente und Verzeichnisse verschlüsseln“](https://www.cnil.fr/fr/comment-chiffrer-ses-documents-et-ses-repertoires) (auf Französisch).

**5. Nachweisen, ohne aufzubewahren.** Bei einem einmal geprüften Beleg das Prüfergebnis und einen Hashwert behalten statt der Datei:

```sh
sha256sum justificatif.pdf
```

Mit dem 64 Zeichen langen Hashwert lässt sich später prüfen, ob ein erneut vorgelegtes Dokument wirklich das geprüfte ist, ohne das Dokument zu speichern oder zu verschlüsseln.

**6. Dokumentieren**, und zwar in der Ökodesign-Erklärung für jeden Mechanismus: die geschützten Daten und ihre Schutzdauer, den nach dem Leitfaden der ANSSI gewählten Algorithmus samt Schlüssellänge und die Messung, die diese Wahl begründet.

{{% /tab %}}

{{% tab tabName="Vergleichstabelle" id="Tableau comparatif" %}}

Betroffene Rollen: IT-Sicherheit

In einem digitalen Dienst wirken drei Algorithmenfamilien zusammen, jede mit einem anderen Kompromiss zwischen Sicherheit, Leistung und Datenmenge. Die folgende Tabelle fasst die Schlüssellängen gemäß dem Referenzrahmen ANSSI-PG-083 und ihren typischen Einsatz zusammen:

| Familie | Algorithmus | Empfohlene Größe | Typischer Einsatz | Leistung / Fußabdruck | Post-Quanten-Sicherheit |
|---|---|---|---|---|---|
| **Symmetrisch** | AES-128-GCM | 128 Bit | Verschlüsselung von Daten bei der Übertragung oder im Ruhezustand, allgemeiner Fall | Schnell, mit der Hardwarebeschleunigung AES-NI fast kostenlos (neuere Server und Mobilgeräte) | Gilt als ausreichend gegen den Grover-Algorithmus; die ANSSI empfiehlt 192 Bit oder mehr, wenn Post-Quanten-Sicherheit angestrebt wird |
| **Symmetrisch** | AES-256-GCM | 256 Bit | Sensible Daten oder langer Vertraulichkeitshorizont (>2030) | 14 Verschlüsselungsrunden statt 10 bei AES-128, also etwas mehr Rechenaufwand | Ja *(über den von der ANSSI für Post-Quanten-Sicherheit empfohlenen 192 Bit)* |
| **Symmetrisch** | ChaCha20-Poly1305 | 256 Bit | Endgeräte ohne Hardwarebeschleunigung (Mobilgeräte der unteren und mittleren Klasse, IoT) | Als reine Softwareimplementierung sparsamer als AES | Ja *(256-Bit-Schlüssel, über den von der ANSSI für Post-Quanten-Sicherheit empfohlenen 192 Bit)* |
| **Klassisch asymmetrisch** | RSA-OAEP / RSA-PSS | ≥ 3072 Bit *(2048 Bit bis Ende 2030 toleriert)* | Herkömmliche Verschlüsselung/Signatur, breiteste Kompatibilität | Bei gleicher Sicherheit aufwendiger als ECC in Berechnung und Schlüssellänge | Nein – anfällig für den Shor-Algorithmus |
| **Klassisch asymmetrisch** | ECDH / ECDSA (P-256, P-384, X25519) | 256-384 Bit | TLS-Schlüsselaustausch, Signatur, leichte Alternative zu RSA (Mobil, IoT) | Bei gleicher Sicherheit deutlich leichter als RSA | Nein – anfällig für den Shor-Algorithmus |
| **Post-Quanten** | ML-KEM *(Kyber, FIPS 203)* | ML-KEM-768 empfohlen | Schlüsselkapselung bzw. -austausch, der einem Quantencomputer standhält | Schlüssel und Chiffrate größer als bei klassischem ECC (Mehraufwand im Netz) | Ja, aber die ANSSI lässt es nur hybrid mit einem klassischen Mechanismus zu |
| **Post-Quanten** | ML-DSA *(Dilithium, FIPS 204)* | Kein Parametersatz vorgeschrieben | Quantenresistente digitale Signatur | Größere Signaturen als RSA/ECDSA | Ja, aber die ANSSI lässt es nur hybrid mit einer klassischen Signatur zu |
| **Post-Quanten** | SLH-DSA *(SPHINCS+, FIPS 205)* | Kein Parametersatz vorgeschrieben | Signatur, die allein, ohne Hybridisierung, eingesetzt werden kann, auch nach 2030 | Deutlich größere Signaturen als ML-DSA | Ja: Ihre Sicherheit beruht auf der ihrer Hashfunktion |

**So lässt sich abwägen:** Die ANSSI gibt eine einfache Entscheidungsregel vor (`RecoSécuLongTerme`) statt einer Entweder-oder-Wahl zwischen „klassisch“ und „Post-Quanten“ – Post-Quanten-Sicherheit anstreben, **wenn die Nutzung über den 1. Januar 2030 hinaus vorgesehen ist oder das Risiko eines rückwirkenden Angriffs besteht** (*„{{< lang en >}}store now, decrypt later{{< /lang >}}“*: Angreifende zeichnen heute einen klassisch verschlüsselten Schlüsselaustausch auf, um ihn später zu entschlüsseln, sobald ein Quantencomputer verfügbar ist). Bei kurzfristigem Sicherheitsbedarf ohne dauerhaft zu schützende Daten bleibt ein richtig dimensionierter klassischer Algorithmus (AES-128, ECDH) **ausreichend und deutlich sparsamer** als ein Post-Quanten-Algorithmus mit größeren Schlüsseln und Signaturen. Für ML-KEM und ML-DSA schreibt der Referenzrahmen die **Hybridisierung** vor (Kombination eines klassischen mit einem Post-Quanten-Mechanismus). Beim Schlüsselaustausch ist das hybride X25519MLKEM768 in TLS 1.3 bei den wichtigsten Browsern und CDNs bereits standardmäßig aktiv (siehe Schritt 3 der [„Umsetzung“](#complement-mise-en-oeuvre)).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="ANSSI" %}}

Betroffene Rollen: IT-Sicherheit

Um eine Verschlüsselung „nach Bedarf“ statt pauschal maximal auszulegen, ist in Frankreich der Leitfaden [„Regeln und Empfehlungen zur Wahl und Dimensionierung kryptografischer Mechanismen“ (ANSSI-PG-083)](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf) (auf Französisch) maßgeblich, herausgegeben von der **ANSSI** (der nationalen Behörde für IT-Sicherheit). Die geltende Fassung (3.00, 2026) berücksichtigt nun die Bedrohung durch Quantencomputer.

Der Leitfaden legt für jede Art von Mechanismus (symmetrische und asymmetrische Verschlüsselung, Hashfunktionen …) die **empfohlene Mindestschlüssellänge nach der gewünschten Schutzdauer der Daten** fest – das lässt sich direkt auf die Logik des Kriteriums 1.7 übertragen: Eine Verschlüsselung, die im Verhältnis zur tatsächlichen Lebensdauer der Daten überdimensioniert ist, verbraucht Ressourcen ohne entsprechenden Sicherheitsgewinn. Er ist unter der französischen Licence Ouverte veröffentlicht und frei weiterverwendbar.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, Fortschrittsgrad insgesamt 48 %, auf Französisch) zeigt den in der Praxis häufigsten Fall: Das Kriterium ist als **„Nicht anwendbar“** gekennzeichnet, mit folgender Begründung in der Erklärung – „Außer dem HTTPS-Zugriff wurde kein Verschlüsselungsmechanismus festgestellt.“ Für einen Dienst, der nicht über die übliche Transportverschlüsselung hinausgeht, verlangt dieses Kriterium also weder übertriebene Technik noch eine komplizierte Begründung: Es genügt, die Nichtanwendbarkeit in der Ökodesign-Erklärung ehrlich zu dokumentieren.

Seinen vollen Sinn erhält das Kriterium, sobald ein Dienst weiter geht (Verschlüsselung ruhender Daten, elektronische Signatur, Dokumentennachweis, verschlüsselte Partitionen …) – siehe auch den Tab [„CNIL“](../1-6_collecte-donnees/#sources-cnil) des Kriteriums 1.6, der die Spannung zwischen Verschlüsselungspflichten und digitaler Suffizienz beschreibt.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: IT-Sicherheit, Leitung Datenschutz

- [Kriterium 1.6](../1-6_collecte-donnees/) (Datenerhebung): Was nicht erhoben wird, muss auch nicht verschlüsselt werden;
- [Kriterium 3.3](../../architecture/3-3_evolution-protocoles/) (Weiterentwicklung der Protokolle): die zu unterstützenden TLS-Versionen und verschlüsselten Protokolle;
- [Kriterium 3.5](../../architecture/3-5_dissociation-mises-a-jour/) (Trennung der Updates): Sicherheitspatches müssen sich einzeln installieren lassen.

{{% /tab %}}
{{< /tabs >}}
