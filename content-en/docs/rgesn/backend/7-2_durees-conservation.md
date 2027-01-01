---
weight: 200
title: "7.2 - Data retention periods"
description: "RGESN criterion 7.2: give each piece of data an expiration date, archive rarely accessed data on cold storage, help users identify their obsolete data, purge automatically and track changes in storage."
icon: "inventory_2"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Has the digital service implemented retention periods for data and documents, with a view to deleting or archiving them once they expire?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Backend |
| **Criterion** | 7.2 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not use a server |
| **Occupations concerned** | Systems administrator, Developer, Product manager, Software architect |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Data storage is neither unlimited nor free, it has an environmental impact and must be optimised. Some services process large amounts of data that are never accessed because the user has stopped using the product (but has not deleted their account, for instance) or because the data has been out of date for some time. Setting retention periods for personal data is also one of the GDPR obligations.

The goal is to relieve databases and physical servers of the burden of useless data.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Set expiration dates on data (files, database entries, etc.) to archive and/or delete them. Implement features that help users identify outdated data through flags and/or location suggestions where data can be deleted. Set up a process (preferably automatic) for archiving or deleting data (files, database entries, etc.) whose retention period has expired.

Whenever possible, archive infrequently accessed information and incorporate a "retrieval from archive" interface into user interactions. Delete unused archives after a period of time communicated to the user. If necessary, move the archives (cold data) to a location other than the one used for active data (hot data), see criterion 8.8.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate this criterion, set expiration dates for obsolete information and set up a mechanism for archiving or deleting data whose set retention period has expired, and track changes in the size of stored files and databases.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

[Criterion 5.8](../../contenus/5-8_archivage-suppression/) deals with published **content**: it details the inventory of retention periods, the framework set by the GDPR and French public archives law, purging in SQL, partitions, log rotation and measuring the size of databases. 7.2 extends the approach to **all the data** on the server, and adds three requirements: archiving on cold storage, a retrieval interface and indicators for users.

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Systems administrator, Developer

**1. Complete the inventory of retention periods** from [criterion 5.8](../../contenus/5-8_archivage-suppression/) with the data that the service produces without publishing it: accounts, uploaded files, task queues, temporary files, caches, generated exports, logs and backups. Each is given a retention period and an action when it expires: archive or delete.

**2. Store the expiration date with the data**, as soon as the date is known, at creation or closure, rather than recalculating it during the purge:

```sql
ALTER TABLE case_file ADD COLUMN archived_at timestamptz,
                      ADD COLUMN delete_at timestamptz;

-- When a case is closed: archived, then deleted one year later
UPDATE case_file SET archived_at = now(), delete_at = now() + interval '1 year' WHERE id = $1;

-- Daily purge
DELETE FROM case_file WHERE delete_at < now();
```

The `delete_at` date is the one displayed by the interface in the [“User side”](#complement-cote-utilisateur) tab. The purge is run by a scheduled task, as in 5.8.

**3. Move cold files to another medium.** On S3-compatible object storage, a lifecycle rule does the job without any code. For example, at Scaleway, which offers a `GLACIER` archive class:

```json
{
  "Rules": [{
    "ID": "attachments",
    "Filter": { "Prefix": "attachments/" },
    "Status": "Enabled",
    "Transitions": [{ "Days": 90, "StorageClass": "GLACIER" }],
    "Expiration": { "Days": 1095 }
  }]
}
```

```sh
aws s3api put-bucket-lifecycle-configuration --bucket my-service \
  --lifecycle-configuration file://lifecycle.json --endpoint-url https://s3.fr-par.scw.cloud
```

Attachments are archived after 90 days and deleted after three years. At Scaleway, a rule created since April 2026 must leave a file at least 90 days in the standard class before it moves to `GLACIER`. The command also replaces the bucket's entire lifecycle configuration: it must include the existing rules ([documentation](https://www.scaleway.com/en/docs/object-storage/storage-classes/lifecycle-rules/)). Classes and time limits vary from one hosting provider to another. Restoring an archived file takes time, which is suitable for rarely accessed data.

**4. Calculate the indicator shown to the user**:

```sql
SELECT count(*), pg_size_pretty(sum(size)) FROM file
WHERE owner = $1 AND opened_at < now() - interval '2 years';
```

**5. Track changes in size**, as the testing methods require. One row per month is enough:

```sql
CREATE TABLE storage_tracking (recorded_on date PRIMARY KEY, database bigint, files bigint);

-- Every month, with the size of the files recorded by du -sb or by the object storage:
INSERT INTO storage_tracking VALUES (current_date, pg_database_size(current_database()), $1);
```

A curve that stops rising shows that the purge is working. PostgreSQL does not immediately return the freed space to the disk (see 5.8).

**6. Document** in the ecodesign declaration: the table of retention periods, the purge and archiving tasks with their frequency, the medium used for archives and the tracking curve.

{{% /tab %}}

{{% tab tabName="User side" id="Côté utilisateur" %}}

Occupation(s) concerned: Product manager, Developer

7.2 also asks for features: users know better than the server what they no longer need. Designers Éthiques, in [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French), link these choices to criteria [5.8](../../contenus/5-8_archivage-suppression/) and 7.2 and ask for them to be made from the design stage: “how long do we keep this data?”

Three interface elements meet the criterion:
- **an indicator**, in the user's area. For example: “312 files (1.2 GB) have not been opened for two years”, with a link to the list sorted by size;
- **a retrievable archive**: a closed case is moved to the archive, out of the current view, with a “Restore” button. The time left before deletion is displayed on the page, for example “Archive deleted on 30 October 2027”;
- **a recycle bin with a stated retention period**, for example “Items deleted more than 30 days ago are permanently erased”.

The period announced must be the one that really applies. By default, Nextcloud keeps the files in the recycle bin “for at least 30 days”, then only erases them “if space is needed” ([documentation](https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/config_sample_php_parameters.html)). Without a quota, the limit is the free space on the disk: the recycle bin can grow for years. The setting `'trashbin_retention_obligation' => '30, 30'` erases files after 30 days.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Software architect, Systems administrator

The [GR491](https://gr491.isit-europe.org/en/) (INR) is a reminder of the data that nobody sees. The criterion [“Does the data have an expiration date when it is deleted?”](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-specifications-reveal-data-collections-of-asynchronous-44a117), with **High** priority, targets data from “asynchronous procedures or periodic tasks”. It is “most often invisible”, therefore: “Each of these elements must carry its own end-of-life information.”

Two criteria in [recommendation 2 of the Backend family](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) give examples:
- [“Are temporary files included in the "logrotate"?”](https://gr491.isit-europe.org/en/crit.php?id=2-backend-during-the-runtime-temporary-files-are-produced.-0d119d), with the indicator “Monitored temporary files / temporary files”;
- [“Is the level of logs adapted to the environment?”](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-deployment-of-services-is-linked-to-fbe34a): debugging traces “collected to be ignored” are a waste in production.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Systems administrator, Software architect

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link two factsheets to criterion 7.2.

[**RWEB 0079 — “Define a data expiration and deletion policy”**](https://rweb.greenit.fr/en/fiches/RWEB_0079-define-a-data-expiration-and-deletion-policy) asks for a retention period for each piece of data stored. Its validation rule: **no** unused data stored.

Its example, presented as an Oracle database in Java, actually uses Berkeley DB Java Edition, an Oracle key-value database. The factsheet also states that many relational database systems natively manage a time to live, which is the case neither for PostgreSQL nor for MySQL (see 5.8).

[**RWEB 0023 — on reducing the volume of stored data to what is strictly necessary**](https://rweb.greenit.fr/en/fiches/RWEB_0023-reduce-stored-data-volume-to-the-bare-minimum), also mentioned under criterion [5.8](../../contenus/5-8_archivage-suppression/), describes the cycle of an annual report: stored on SSD when released, archived on conventional storage one month later, deleted after ten years. Its “18-month” period for GDPR compliance has no general validity: each period is deduced from the purpose of the processing.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Software architect, Systems administrator

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover 7.2 in two guidelines:
- in [**“Store data according to the needs of users”**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users), also mentioned under criterion [5.8](../../contenus/5-8_archivage-suppression/), the “Lifecycle management” success criterion asks for data to be classified in order to set its “retention, expiration, and archiving” rules, and for the least accessed data to be moved “to energy-efficient storage”. This is the cold storage of 7.2;
- in [**“Reduce the number and complexity of database queries”**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-number-and-complexity-of-database-queries), the “Data lifecycle controls” criterion mentions time to live (“Time-to-Live (TTL)”), anonymisation and minimisation of stored data.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

The declarations were reread and DiaLog's source code consulted on 30 October 2026.

| Site | Declaration | Justification |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Not validated | “To do: Define a data deletion policy” |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not validated | “Data is timestamped but no deletion or archiving strategy has been identified.” |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validation in progress | “To be discussed with the client.” |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Not detailed | — |

**None of the services validates the criterion.** 7.2 requires a decision on how long each piece of data is kept, which the technical team cannot make alone. The Musée refers the question back to the client, as with [5.8](../../contenus/5-8_archivage-suppression/).

**DiaLog** already has the mechanism: every night, its `cron.json` file runs `app:user_tokens:purge`, which deletes expired tokens. The three other scheduled tasks update a ranking, send reminders or regenerate an export: none of them deletes data. The rule for archiving drafts after six months, announced for 5.8, is not yet in the code. The retention period of other data, such as inactive accounts, also remains to be set.

**FACE** has completed the first step: its data is timestamped. A creation date is not enough by itself. For each type of data, a retention period is still needed, along with a task that compares this date with the period.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect, Product manager

- [criterion 5.8](../../contenus/5-8_archivage-suppression/) (archiving and deleting content): the same work for published content;
- [criterion 1.6](../../strategie/1-6_collecte-donnees/) (data collection): the easiest data to delete is the data that was never collected;
- [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (file weight): the weight limit slows growth, the retention period stops it;
- [criterion 7.4](../7-4_mecanisme-consensus/) (consensus): data recorded in a blockchain can no longer be deleted;
- [criterion 8.8](../../hebergement/8-8_donnees-chaudes-froides/) (hot and cold data): 7.2 refers to it for the storage of archives;
- [criterion 8.9](../../hebergement/8-9_duplication-donnees/) (data duplication): deleted data remains in backups until they expire themselves.

{{% /tab %}}
{{< /tabs >}}
