---
weight: 400
title: "7.4 - Resource-efficient consensus mechanism"
description: "RGESN criterion 7.4: first ask whether a blockchain is necessary, rule out proof of work, choose proof of stake or proof of authority, set the block frequency and measure the consumption of the nodes."
icon: "token"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service rely on a consensus mechanism that minimises its resource consumption?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Backend |
| **Criterion** | 7.4 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | High |
| **Applicability** | N/A if the service does not rely on a consensus mechanism |
| **Occupations concerned** | Developer, Systems administrator, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.4/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The energy footprint of digital services based on public blockchain technology will depend mainly on the chosen consensus mechanism. Unlike private and consortium blockchains, public blockchains are open to any participant and must therefore rely on a particularly secure consensus mechanism. Proof-of-work is the consensus mechanism that consumes the most energy, as it relies on data mining. The goal is therefore to reduce the blockchain’s environmental impact by avoiding any consensus algorithm based on data mining, and by choosing one that consumes less energy, and fewer resources in general.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Take the energy consumption criterion into account when choosing a blockchain.

Choose an alternative consensus mechanism to proof-of-work that does not rely on mining, and ensure that the consensus algorithm is low power consumption. For instance:

- Proof of Stake
- Delegated Proof of Stake
- Proof of Authority

If possible, define the blockchain’s parameters in such a way as to minimise its energy and hardware resource consumption (e.g., the frequency of validations or management of block sizes).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verify the energy and hardware resource consumption of the digital service’s consensus mechanism: the algorithm must be tested or recognised as low in energy and resource consumption. Depending on the service’s features, choose a blockchain consensus algorithm that will minimise the required energy consumption. Verify that the blockchain's parameters minimise its environmental impact.

If the service is based on a proof-of-work blockchain or a mining-based consensus algorithm that is generally associated with high energy and resource consumption, the criterion is not validated.

Document the choice of blockchain and the relevance of the chosen consensus algorithm with regard to environmental issues in the Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Software architect, Systems administrator, Developer

**1. Justify the use of a blockchain**, by comparing it with the alternatives in the [“Do you need a blockchain?”](#complement-faut-il-une-blockchain) tab. [Criterion 1.1](../../strategie/1-1_evaluation-utilite/) (utility of the service) also applies to this technical choice.

**2. On a public blockchain, rule out proof of work**, and write as little as possible to it. To prove that documents exist, group their hashes (`SHA-256`) in a Merkle tree and record only its root, once a day for example: one transaction instead of one per document. No personal data goes into the chain.

**3. On a private or consortium network, choose proof of authority.** Besu (formerly Hyperledger Besu), an Ethereum client also used for private networks, recommends QBFT, “the recommended enterprise-grade consensus protocol for private networks”. It no longer supports Ethash, its proof of work ([documentation](https://docs.besu-eth.org/private-networks/how-to/configure/consensus)).

**4. Set the block frequency**, as the RGESN asks. By default, QBFT produces a block every second, even an empty one, i.e. 86,400 blocks a day. In the `genesis.json` file:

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

At most one block every five seconds when there are transactions, and at most one empty block per minute when there are none, i.e. at most 1,440 empty blocks a day ([QBFT documentation](https://docs.besu-eth.org/private-networks/how-to/configure/consensus/qbft)). The number of validators can also be set: QBFT needs four of them to tolerate one failure, and each additional one adds a server.

**5. Measure the consumption of the nodes** operated by the service: hosting provider's reading or wattmeter, multiplied by the number of nodes, in kWh per year, the MiCA indicator.

**6. Document** in the ecodesign declaration, as the testing methods require. For example: “Besu consortium network, QBFT consensus, four validators. At most one empty block per minute. Estimated consumption: 1,200 kWh per year. Only the roots of Merkle trees are recorded, once a day.”

{{% /tab %}}

{{% tab tabName="Do you need a blockchain?" id="Faut-il une blockchain ?" %}}

Occupation(s) concerned: Software architect, Developer

The leanest mechanism is still not having one. The CNIL, the French data protection authority, in [“{{< lang fr >}}Blockchain et RGPD : quelles solutions pour un usage responsable en présence de données personnelles ?{{< /lang >}}”](https://www.cnil.fr/fr/technologies/blockchain-et-rgpd-quelles-solutions-pour-un-usage-responsable-en-presence-de-donnees-personnelles) (on blockchain and the GDPR, 20 September 2018), asks for the use of “blockchain technology rather than an alternative technology” to be justified from the design stage.

It also points out that data recorded in the chain “cannot be modified or deleted”, and recommends not storing personal data in clear text in it. This conflicts directly with the retention periods of [criterion 7.2](../7-2_durees-conservation/): what is written in a blockchain stays there.

For the most common needs, there are other solutions:

| Need | Alternative without consensus |
|---|---|
| Sharing data between a few organisations | A shared database, with rights for each organisation and a log of changes |
| Proving that a document existed on a given date | Timestamping by an authority ([RFC 3161](https://www.rfc-editor.org/rfc/rfc3161)) |
| Proving that a document has not been modified | An electronic signature |

{{% /tab %}}

{{% tab tabName="Consensus mechanisms" id="Les mécanismes de consensus" %}}

Occupation(s) concerned: Software architect

| Mechanism | Who validates the blocks | What consumes energy | Criterion 7.4 |
|---|---|---|---|
| Proof of work | The first miner to solve a computation | The computation itself, whose difficulty increases with the computing power of the network | **Not validated** |
| Proof of stake | A validator drawn at random from those who have locked up tokens | The network's nodes | Compatible |
| Delegated proof of stake | Delegates elected by token holders | The delegates' nodes | Compatible |
| Proof of authority | Identified and authorised validators | The validators' nodes | Compatible, for a private or consortium network |

**With proof of work, the expenditure is the security mechanism.** An attacker would have to spend more than all the other miners combined. Optimising the software makes no difference, as the difficulty adjusts to keep the same pace of blocks.

**Without mining, consumption depends on the number of nodes and their hardware.** This is what can be measured and adjusted, along with the block frequency.

{{% /tab %}}

{{% tab tabName="Orders of magnitude" id="Ordres de grandeur" %}}

Occupation(s) concerned: Software architect, Systems administrator

**Ethereum** switched from proof of work to proof of stake on 15 September 2022, during the “[Merge](https://ethereum.org/roadmap/merge/)”. According to the Crypto Carbon Ratings Institute (CCRI) study quoted by [ethereum.org](https://ethereum.org/energy-consumption/), this change reduced the network's annual electricity consumption by “more than 99.988%”.

The same page compares annual consumption figures, whose scopes differ:

| Network | Annual consumption |
|---|---:|
| Bitcoin (proof of work) | 149 TWh |
| Ethereum before the Merge (proof of work) | 21 TWh |
| Ethereum after the Merge (proof of stake) | 0.0026 TWh, i.e. 2,601 MWh |

The same network, with the same uses, consumes about 8,000 times less without mining. This gap shows how much the consensus mechanism weighs in the impact of a service.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

No RWEB factsheet and no recommendation in the GR491 or the W3C's Web Sustainability Guidelines deals with blockchain. The tabs in this factsheet therefore rely on the CNIL, European law and the projects themselves.

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="MiCA regulation" id="Réglementation MiCA" %}}

Occupation(s) concerned: Software architect

The European regulation on markets in crypto-assets (MiCA, Regulation (EU) 2023/1114) requires crypto-asset service providers to publish, on their website, the principal adverse impacts on the climate and the environment of the consensus mechanism of each crypto-asset offered (Article 66(5)). Issuers do so in their white paper.

Delegated Regulation (EU) 2025/422, published on 31 March 2025, sets out the content ([published text](https://eur-lex.europa.eu/eli/reg_del/2025/422/oj/eng)):
- one mandatory indicator, **annual energy consumption**, in kWh;
- above **500,000 kWh** per year, additional indicators on energy and greenhouse gas emissions.

MiCA only concerns crypto-assets. A public service that uses a blockchain can nevertheless use these indicators to document criterion 7.4 with a recognised method.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reread on 13 December 2026.

| Site | Declaration | Justification |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not applicable | — |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Not applicable | “No consensus mechanism.” |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not applicable | “The service does not rely on a consensus mechanism.” |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Not detailed | — |

**None of the services reviewed uses a blockchain.** For a service that does use one, the [“Orders of magnitude”](#complement-ordres-de-grandeur) tab shows the gap between two mechanisms.

**Ethereum** shows that changing mechanism is possible, but costly: its proof-of-stake chain, the Beacon Chain, ran in parallel from 1 December 2020 until the Merge of 15 September 2022 ([ethereum.org](https://ethereum.org/roadmap/merge/)). For a new service, the choice is made from the design stage.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect

- [criterion 1.1](../../strategie/1-1_evaluation-utilite/) (utility): a blockchain must meet a need that a database does not cover;
- [criterion 3.1](../../architecture/3-1_architecture-composants/) (ecodesigned components): its testing methods mention mining among the “particularly energy-intensive and resource-intensive technological building blocks”;
- [criterion 7.2](../7-2_durees-conservation/) (retention periods): data recorded in the chain cannot be deleted;
- [criterion 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (impacts of suppliers): a blockchain provided as a service also comes under the assessment of suppliers.

{{% /tab %}}
{{< /tabs >}}
