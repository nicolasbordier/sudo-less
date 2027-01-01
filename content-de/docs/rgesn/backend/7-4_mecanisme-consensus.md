---
weight: 400
title: "7.4 - Sparsamer Konsensmechanismus"
description: "Kriterium 7.4 des RGESN: sich zuerst fragen, ob eine Blockchain nötig ist, Proof of Work ausschließen, Proof of Stake oder Proof of Authority wählen, die Häufigkeit der Blöcke einstellen und den Verbrauch der Knoten messen."
icon: "token"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Stützt sich der digitale Dienst auf einen Konsensmechanismus, der seinen Ressourcenverbrauch minimiert?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Backend |
| **Kriterium** | 7.4 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst nicht auf einem Konsensmechanismus beruht |
| **Betroffene Rollen** | Entwicklung, Systemadministration, Softwarearchitektur |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Der Energiefußabdruck digitaler Dienste, die auf einer öffentlichen Blockchain-Technologie beruhen, hängt im Wesentlichen vom gewählten Konsensmechanismus ab. Anders als private Blockchains und Konsortium-Blockchains stehen öffentliche Blockchains allen Teilnehmenden offen und müssen sich daher auf einen besonders sicheren Konsensmechanismus stützen. Proof of Work ist der verwendete Konsensmechanismus, der am meisten Energie verbraucht, da er auf Mining beruht. Ziel ist es also, die Umweltauswirkungen der Blockchain zu verringern, indem jeder auf Mining beruhende Konsensalgorithmus vermieden und ein weniger energieintensiver und allgemein weniger ressourcenintensiver Konsensmechanismus gewählt wird.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Bei der Wahl der Blockchain die Kriterien der Umweltleistung berücksichtigen.

Insbesondere einen Konsensmechanismus wählen, der eine Alternative zu Proof of Work ist und nicht auf Mining beruht, und sicherstellen, dass der Konsensalgorithmus einen geringen Energieverbrauch hat. Zum Beispiel:

- Proof of Stake;
- Delegated Proof of Stake;
- Proof of Authority.

Wenn möglich, die Parameter der Blockchain so festlegen, dass ihr Verbrauch an Energie und Hardwareressourcen minimiert wird (zum Beispiel: die Häufigkeit der Validierungen oder die Größe der Blöcke).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Den Verbrauch an Energie und Hardwareressourcen des vom digitalen Dienst verwendeten Konsensmechanismus prüfen: Der Algorithmus muss getestet oder als arm an Energie- und Ressourcenverbrauch anerkannt sein. Je nach den Funktionen des Dienstes den Konsensalgorithmus der Blockchain wählen, mit dem sich der nötige Energieverbrauch minimieren lässt. Es ist sicherzustellen, dass die Parameter der Blockchain ihre Umweltauswirkungen minimieren.

Beruht der Dienst auf einer Blockchain, die Proof of Work oder einen auf Mining beruhenden Konsensalgorithmus verwendet und allgemein mit einem hohen Energie- und Ressourcenverbrauch verbunden ist, ist das Kriterium nicht erfüllt.

Die Wahl der Blockchain und die Eignung des gewählten Konsensalgorithmus im Hinblick auf die Umwelt sind in der Ökodesign-Erklärung zu dokumentieren.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Softwarearchitektur, Systemadministration, Entwicklung

**1. Den Einsatz einer Blockchain begründen** und dabei mit den Alternativen aus dem Tab [„Braucht es eine Blockchain?“](#complement-faut-il-une-blockchain) vergleichen. [Kriterium 1.1](../../strategie/1-1_evaluation-utilite/) (Nutzen des Dienstes) gilt auch für diese technische Entscheidung.

**2. Bei einer öffentlichen Blockchain Proof of Work ausschließen** und so wenig wie möglich hineinschreiben. Um die Existenz von Dokumenten nachzuweisen, ihre Hashwerte (`SHA-256`) in einem Merkle-Baum zusammenfassen und nur dessen Wurzel eintragen, zum Beispiel einmal pro Tag: eine Transaktion statt einer pro Dokument. In die Kette kommen keine personenbezogenen Daten.

**3. In einem privaten oder Konsortiumsnetz Proof of Authority wählen.** Besu (früher Hyperledger Besu), ein Ethereum-Client, der auch für private Netze dient, empfiehlt QBFT, „{{< lang en >}}the recommended enterprise-grade consensus protocol for private networks{{< /lang >}}“. Ethash, sein Proof of Work, unterstützt er nicht mehr ([Dokumentation](https://docs.besu-eth.org/private-networks/how-to/configure/consensus)).

**4. Die Häufigkeit der Blöcke einstellen**, wie es das RGESN verlangt. Standardmäßig erzeugt QBFT jede Sekunde einen Block, selbst einen leeren, also 86 400 Blöcke pro Tag. In der Datei `genesis.json`:

```json
{
  "config": {
    "qbft": {
      "blockperiodseconds": 5,
      "emptyblockperiodseconds": 60,
      "requesttimeoutseconds": 10
    }
  }
}
```

Höchstens ein Block alle fünf Sekunden, wenn es Transaktionen gibt, und höchstens ein leerer Block pro Minute, wenn es keine gibt, also höchstens 1440 leere Blöcke pro Tag ([QBFT-Dokumentation](https://docs.besu-eth.org/private-networks/how-to/configure/consensus/qbft)). Auch die Zahl der Validatoren lässt sich einstellen: QBFT verlangt vier, um einen Ausfall zu tolerieren, und jeder weitere fügt einen Server hinzu.

**5. Den Verbrauch der Knoten messen**, die der Dienst betreibt: Angabe des Hosting-Anbieters oder Strommessgerät, multipliziert mit der Zahl der Knoten, in kWh pro Jahr, dem Indikator von MiCA.

**6. In der Ökodesign-Erklärung dokumentieren**, wie es die Prüfmethode verlangt. Zum Beispiel: „Konsortiumsnetz mit Besu, Konsens QBFT, vier Validatoren. Höchstens ein leerer Block pro Minute. Geschätzter Verbrauch: 1200 kWh pro Jahr. Nur die Wurzeln von Merkle-Bäumen werden eingetragen, einmal pro Tag.“

{{% /tab %}}

{{% tab tabName="Braucht es eine Blockchain?" id="Faut-il une blockchain ?" %}}

Betroffene Rollen: Softwarearchitektur, Entwicklung

Der sparsamste Mechanismus ist weiterhin, keinen zu haben. Die CNIL verlangt in [„Blockchain und DSGVO: Welche Lösungen für eine verantwortungsvolle Nutzung bei personenbezogenen Daten?“](https://www.cnil.fr/fr/technologies/blockchain-et-rgpd-quelles-solutions-pour-un-usage-responsable-en-presence-de-donnees-personnelles) (20. September 2018, auf Französisch), schon bei der Konzeption zu begründen, warum „die Blockchain-Technologie statt einer alternativen Technologie“ eingesetzt wird.

Sie erinnert auch daran, dass in die Kette geschriebene Daten „nicht geändert oder gelöscht werden können“, und empfiehlt, dort keine personenbezogenen Daten im Klartext zu speichern. Das steht in direktem Widerspruch zu den Aufbewahrungsfristen aus [Kriterium 7.2](../7-2_durees-conservation/): Was in eine Blockchain geschrieben ist, bleibt dort.

Für die häufigsten Bedürfnisse gibt es andere Lösungen:

| Bedarf | Alternative ohne Konsens |
|---|---|
| Daten zwischen einigen Organisationen teilen | Eine gemeinsame Datenbank mit Rechten pro Organisation und einem Änderungsprotokoll |
| Nachweisen, dass ein Dokument zu einem bestimmten Datum existierte | Ein Zeitstempel einer Zeitstempelstelle ([RFC 3161](https://www.rfc-editor.org/rfc/rfc3161)) |
| Nachweisen, dass ein Dokument nicht geändert wurde | Eine elektronische Signatur |

{{% /tab %}}

{{% tab tabName="Die Konsensmechanismen" id="Les mécanismes de consensus" %}}

Betroffene Rollen: Softwarearchitektur

| Mechanismus | Wer die Blöcke validiert | Was verbraucht | Kriterium 7.4 |
|---|---|---|---|
| Proof of Work | Der erste Miner, der eine Berechnung löst | Die Berechnung selbst, deren Schwierigkeit mit der Rechenleistung des Netzes steigt | **Nicht erfüllt** |
| Proof of Stake | Ein ausgeloster Validator unter denen, die Token hinterlegt haben | Die Knoten des Netzes | Vereinbar |
| Delegated Proof of Stake | Von den Token-Inhabern gewählte Delegierte | Die Knoten der Delegierten | Vereinbar |
| Proof of Authority | Identifizierte und zugelassene Validatoren | Die Knoten der Validatoren | Vereinbar, für ein privates oder Konsortiumsnetz |

**Bei Proof of Work ist der Aufwand der Sicherheitsmechanismus.** Ein Angreifer müsste mehr ausgeben als alle anderen Miner zusammen. Die Software zu optimieren, ändert daran nichts, denn die Schwierigkeit passt sich an, um denselben Blockrhythmus beizubehalten.

**Ohne Mining hängt der Verbrauch von der Zahl der Knoten und ihrer Hardware ab.** Das lässt sich messen und einstellen, ebenso wie die Häufigkeit der Blöcke.

{{% /tab %}}

{{% tab tabName="Größenordnungen" id="Ordres de grandeur" %}}

Betroffene Rollen: Softwarearchitektur, Systemadministration

**Ethereum** hat am 15. September 2022 mit dem „[Merge](https://ethereum.org/roadmap/merge/)“ von Proof of Work auf Proof of Stake umgestellt. Laut der von [ethereum.org](https://ethereum.org/energy-consumption/) zitierten Studie des Crypto Carbon Ratings Institute (CCRI) hat diese Änderung den jährlichen Stromverbrauch des Netzes um „{{< lang en >}}more than 99.988%{{< /lang >}}“ gesenkt.

Dieselbe Seite vergleicht jährliche Verbräuche, deren Abgrenzungen sich unterscheiden:

| Netz | Jährlicher Verbrauch |
|---|---:|
| Bitcoin (Proof of Work) | 149 TWh |
| Ethereum vor dem Merge (Proof of Work) | 21 TWh |
| Ethereum nach dem Merge (Proof of Stake) | 0,0026 TWh, also 2601 MWh |

Dasselbe Netz verbraucht bei gleicher Nutzung ohne Mining nur etwa ein Achttausendstel (1/8000). Dieser Unterschied zeigt, welches Gewicht der Konsensmechanismus für die Auswirkungen eines Dienstes hat.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

Kein Blatt von RWEB, keine Empfehlung des GR491 oder der Web Sustainability Guidelines des W3C behandelt Blockchains. Die Tabs dieses Merkblatts stützen sich daher auf die CNIL (französische Datenschutzbehörde), das europäische Recht und die Projekte selbst.

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="MiCA-Verordnung" id="Réglementation MiCA" %}}

Betroffene Rollen: Softwarearchitektur

Die europäische Verordnung über Märkte für Kryptowerte (MiCA, Verordnung (EU) 2023/1114) verpflichtet Anbieter von Kryptowerte-Dienstleistungen, auf ihrer Website die wichtigsten nachteiligen Auswirkungen des Konsensmechanismus jedes angebotenen Kryptowerts auf Klima und Umwelt zu veröffentlichen (Artikel 66 Absatz 5). Die Emittenten tun dies in ihrem Whitepaper.

Die am 31. März 2025 veröffentlichte Delegierte Verordnung (EU) 2025/422 legt den Inhalt fest ([veröffentlichter Text](https://eur-lex.europa.eu/eli/reg_del/2025/422/oj/deu)):

- ein verpflichtender Indikator, der **jährliche Energieverbrauch** in kWh;
- ab **500 000 kWh** pro Jahr zusätzliche Indikatoren zu Energie und Treibhausgasemissionen.

MiCA betrifft nur Kryptowerte. Ein öffentlicher Dienst, der eine Blockchain verwendet, kann diese Indikatoren jedoch übernehmen, um Kriterium 7.4 mit einer anerkannten Methode zu dokumentieren.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 13. Dezember 2026 erneut gelesen.

| Website | Erklärung | Begründung |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht anwendbar | — |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | Nicht anwendbar | „Kein Konsensmechanismus.“ |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht anwendbar | „Der Dienst beruht nicht auf einem Konsensmechanismus.“ |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | Nicht im Einzelnen angegeben | — |

**Keiner der erfassten Dienste verwendet eine Blockchain.** Für einen Dienst, der eine verwendet, zeigt der Tab [„Größenordnungen“](#complement-ordres-de-grandeur) den Abstand zwischen zwei Mechanismen.

**Ethereum** zeigt, dass ein Wechsel des Mechanismus möglich, aber aufwendig ist: Seine Proof-of-Stake-Kette, die Beacon Chain, lief vom 1. Dezember 2020 bis zum Merge am 15. September 2022 parallel ([ethereum.org](https://ethereum.org/roadmap/merge/)). Bei einem neuen Dienst fällt die Entscheidung schon bei der Konzeption.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur

- [Kriterium 1.1](../../strategie/1-1_evaluation-utilite/) (Nutzen): Eine Blockchain muss einem Bedarf entsprechen, den eine Datenbank nicht abdeckt;
- [Kriterium 3.1](../../architecture/3-1_architecture-composants/) (Komponenten mit Ökodesign): Seine Prüfmethode nennt Mining unter den „besonders energieintensiven technischen Bausteinen“;
- [Kriterium 7.2](../7-2_durees-conservation/) (Aufbewahrungsfristen): In die Kette geschriebene Daten können nicht gelöscht werden;
- [Kriterium 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (Auswirkungen der Anbieter): Eine als Dienst bereitgestellte Blockchain fällt auch unter die Bewertung der Anbieter.

{{% /tab %}}
{{< /tabs >}}
