---
weight: 800
title: "8.8 - Hot and cold data hosted separately"
description: "RGESN criterion 8.8: above 10 TB, separate the data in use from archives and backups, and place the latter on cold storage suited to how often they are accessed."
icon: "ac_unit"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service host “hot” and “cold” data differently?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.8 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | High |
| **Applicability** | N/A if the digital service hosts the equivalent of less than 10 TB of data |
| **Occupations concerned** | Web hosting manager, CSR/digital sustainability manager, Database architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.8/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Hot data are employed data, while cold data are archived data. Using different hosting providers for the two is a way to reduce the service’s environmental impact.

*Editor's note: the French original speaks of different hosting solutions (“hébergements”), not necessarily of different hosting providers.*

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Separate hot data from cold data by using technical solutions adapted to the context of use. It is worth thinking about how cold data is stored: there are several technologies on the market, not all of which necessarily have the same impact.

For example, archives and backups that need to be kept over time can be kept in "cold" storage.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verify the separation of hot and cold data in the digital service architecture, for instance by reviewing the systems’ configuration, ensuring that they are separate for the two types of data.

To validate this criterion, ensure that appropriate storage strategies are in place for cold data, taking their environmental footprint into account.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

[Criterion 7.2](../../backend/7-2_durees-conservation/) sets **when** data become cold, then when they are deleted. 8.8 is about **where** they are stored between the two.

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Database architect, Web hosting manager

**1. Measure the volume** to find out whether the criterion applies: databases, uploaded files, backups and archives. Below 10 TB, it is not applicable.

**2. Classify the data by access frequency**, from logs or last-read dates: active, accessed occasionally, archived.

**3. Place cold files in an archive class.** On S3-compatible object storage, a lifecycle rule moves files after a certain period, then deletes them. A complete example is given in step 3 of [criterion 7.2](../../backend/7-2_durees-conservation/).

**4. Also separate within the database.** With PostgreSQL, the old partitions of a timestamped table (see [criterion 5.8](../../contenus/5-8_archivage-suppression/)) can be moved to slower disks:

```sql
CREATE TABLESPACE cold LOCATION '/srv/slow-disks/postgresql';
ALTER TABLE access_log_2025_10 SET TABLESPACE cold;
```

The move locks the partition during the copy: plan it outside hours of use.

**5. Take backups out of production.** Backups more than a few weeks old go to the cold medium; the most recent ones remain accessible for a quick restore.

**6. Test a restore** from cold storage, to find out how long it really takes.

**7. Document** in the ecodesign declaration: the total volume, the storage classes used and the rule for moving from one to another.

{{% /tab %}}

{{% tab tabName="Which cold storage?" id="Quel stockage froid ?" %}}

Occupation(s) concerned: Web hosting manager, Database architect

The RGESN asks to think about the medium, because there are several technologies, “not all of which necessarily have the same impact”. The main ones, from hottest to coldest:

| Medium | Use | At rest | Access time |
|---|---|---|---|
| SSD | Active data, databases | Low consumption | Immediate |
| Hard disk | Warm data, recent backups | Consumes as long as it is spinning | Immediate |
| Archive class of object storage | Archives, old backups | Depends on the hosting provider's technology | From a few minutes to a few hours |
| Magnetic tape | Long-term archives | No consumption except when reading | Several minutes, often hours |

**Storage is chosen according to access frequency.** An archive read once a year does not need an immediate medium, and a restore taking a few hours suits it. Conversely, data read every day but placed in an archive cost repeated restores.

**Volume matters too.** Fewer copies and incremental backups reduce cold storage itself (see [criterion 8.9](../8-9_duplication-donnees/)).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Database architect, Web hosting manager

The [GR491](https://gr491.isit-europe.org/en/) (INR) raises the question in the Backend family, [“Are "live" and "dead" data handled differently?”](https://gr491.isit-europe.org/en/crit.php?id=1-backend-historical-data-must-be-retained-for-legal-3761e0), with the example of “slow storage for "dead" data”. In the Hosting family, [“Do storage solutions reduce the number of components?”](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-the-density-of-the-storage-space-determines-b39c01) (**Medium** priority) suggests an indicator: the “ratio between the space consumed and the volume of data”.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Database architect, Web hosting manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) ask, in the guideline [**“Store data according to the needs of users”**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users), to adapt storage to access frequency, by moving rarely accessed data “to energy-efficient storage”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reviewed on 13 December 2026.

| Site | Declaration | Justification |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not assessed | — |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validated | Site on LXC servers, backups on a backup server |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not applicable | “The digital service relies on hosting less than the equivalent of 10 TB of data.” |

**FACE** (Regional Planning, Ecology and Housing ministries) applies the applicability rule as intended: below 10 TB, the criterion does not apply.

**Musée d'arts de Nantes** (Nantes Métropole) validates the criterion by separating the site from its backups. The declaration does not give the volume hosted: below 10 TB, the criterion would be not applicable. If it does apply, a separate backup server does separate the data, but the testing method also asks for storage suited to their footprint: the type of medium remains to be specified.

**DiaLog** (beta.gouv.fr) does not assess the criterion in its declaration. It should at least state the volume, so as to declare the criterion not applicable if it is below 10 TB.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Database architect

- [criterion 7.2](../../backend/7-2_durees-conservation/) (retention periods): sets the date for moving to cold storage, then deletion;
- [criterion 5.8](../../contenus/5-8_archivage-suppression/) (archiving content): the same approach for published content;
- [criterion 8.9](../8-9_duplication-donnees/) (duplication): each additional copy adds to storage, hot or cold.

{{% /tab %}}
{{< /tabs >}}
