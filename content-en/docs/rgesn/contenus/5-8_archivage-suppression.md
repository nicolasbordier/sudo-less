---
weight: 800
title: "5.8 - Archiving and deleting obsolete content"
description: "RGESN criterion 5.8: set a lifespan for each type of content, automatically purge what expires, plan a manual review, comply with the GDPR and public archives law, and monitor storage occupancy."
icon: "auto_delete"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service have an automatic or manual archiving and deletion strategy for obsolete or outdated content?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Content |
| **Criterion** | 5.8 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not manage content |
| **Occupations concerned** | Software architect, Data Scientist, IT security manager, Chief legal officer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.8/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Relieving databases and physical servers of useless data.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Define a strategy for archiving and deleting content that is obsolete, expired, outdated, or does not need to be kept by the digital service. This policy can be automated by setting an expiration date and an automatic archiving and/or purge process.

In addition to automatic archiving mechanisms, there should also be manual deletion mechanisms for specific content that needs to be assessed by a human.

This strategy is mandatory for the subset of personal data collected by the services, which requires the definition and communication of a retention period for personal data (GDPR Art.13-2).

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate this criterion, verify the existence of a clearly defined archiving and deletion policy, the existence of automatic mechanisms and manual processes for content that requires human intervention to process. This strategy can be monitored by regularly assessing the occupancy rate of databases and physical servers.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Software architect, Data Scientist

**1. Draw up an inventory of content and its lifespan.** This is the “clearly defined” policy in the testing methods. For example, to be adapted:

| Type of content | Time in the active database | On expiry | Mechanism |
|---|---|---|---|
| Abandoned drafts | 6 months without modification | Deletion | Automatic |
| Tokens and login links | Their expiration date | Deletion | Automatic |
| Inactive accounts | 2 years without logging in | Reminder, then deletion | Automatic |
| Technical logs | 12 months | Deletion | Automatic (rotation) |
| News, events | Annual review | Lighter archive or deletion | Manual |
| Uploaded files | Lifetime of the case to which they are linked | Deletion with the case | Automatic |

These periods are examples, to be set according to the purpose and, for a public service, with the archives department.

**2. Set the expiration date at creation, and purge every night.** PostgreSQL and MySQL have no native time to live: the purge is a scheduled task.

```sql
ALTER TABLE draft ADD COLUMN expires_at timestamptz;
-- Each time a draft is modified: expires_at = now() + interval '6 months'

-- Daily purge
DELETE FROM draft WHERE expires_at < now();
```

The purge is run by a scheduled task (`cron`, systemd timer, hosting provider's tasks), as at DiaLog for its tokens.

**3. For large volumes of timestamped data**, such as access logs or measurements, partition the table by month and drop whole partitions:

```sql
CREATE TABLE access_log (
  created_at timestamptz NOT NULL,
  path       text
) PARTITION BY RANGE (created_at);

CREATE TABLE access_log_2026_10 PARTITION OF access_log
  FOR VALUES FROM ('2026-10-01') TO ('2026-11-01');

-- One year later
DROP TABLE access_log_2025_10;
```

Dropping a partition “is far faster than a bulk operation” ([PostgreSQL](https://www.postgresql.org/docs/current/ddl-partitioning.html)) and avoids the `VACUUM` of a massive `DELETE`. For logs in files, `logrotate` does the same job:

```text
/var/log/my-service/*.log {
    weekly
    rotate 52
    compress
    missingok
    notifempty
}
```

52 weekly files are kept, i.e. one year.

**4. Configure CMSs.** By default, WordPress keeps all revisions of posts ([documentation](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/)). One line in `wp-config.php` limits them:

```php
define( 'WP_POST_REVISIONS', 5 );
```

This is factsheet [RWP 4.03](https://rwp.greenit.fr/fr/fiches/RWP_4.03-limiter-le-nombre-de-revisions) of the [RWP](https://rwp.greenit.fr/) (in French), the WordPress version of RWEB. Its factsheet [RWP 8.01](https://rwp.greenit.fr/fr/fiches/RWP_8.01-entretenir-son-site-regulierement), the WordPress version of [RWEB 0116](#sources-rweb-greenit), adds three clean-ups: unused media in the library, leftovers in the database (spam comments, drafts, data from deleted extensions) and old backups.

**5. Plan the manual review** of content whose obsolescence calls for judgement: a last review date on each piece of content and, every year, the list of content that has not been reviewed for more than a year. Old content that is still useful can be made lighter and presented as an archive.

**6. Monitor the occupancy rate**, as the testing methods suggest:

```sql
SELECT pg_size_pretty(pg_database_size(current_database()));

SELECT relname, pg_size_pretty(pg_total_relation_size(relid)) AS size
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC
LIMIT 10;
```

After a `DELETE`, PostgreSQL does not return the space to the system: the standard `VACUUM` “will not return the space to the operating system” ([documentation](https://www.postgresql.org/docs/current/routine-vacuuming.html)). A successful purge therefore first shows as a size that **stops growing**. For uploaded files, `du -sh` recorded every month plays the same role.

**7. Do not forget backups.** Deleted data remains in backups until they expire: their retention period sets how long it really takes to disappear.

**8. Document in the declaration** the strategy, as the testing methods require: the table from step 1, the automatic mechanisms (task, frequency), the manual process (who, when) and the retention period of backups.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Software architect

The [GR491](https://gr491.isit-europe.org/en/) (INR) approaches the subject from three angles.

**Content.** [“Are an archiving schedule and a lighter version of the old searchable content implemented?”](https://gr491.isit-europe.org/en/crit.php?id=5-uxui-often-a-significant-amount-of-files-often-2ba955) suggests an indicator, “Volume deleted / Volume of inactive content”, and a middle way between keeping and deleting: a **lighter version** of old content. The advice [“Does every video content have an associated lifespan?”](https://gr491.isit-europe.org/en/crit.php?id=4-contents-videos-can-be-news-stories-that-are-35b86f) points out that the end date is often known “at creation”.

**Data.** In the [Backend family](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1), two criteria with **High** priority ask whether [the data has an expiration date](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-specifications-reveal-data-collections-of-asynchronous-44a117) and whether [the removal of obsolete data is managed](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-regulations-require-control-of-the-data-0b5888). Before deletion, the GR491 also suggests reducing the precision of old data.

**Storage.** [“Are "live" and "dead" data handled differently (eg: Slow storage for "dead" data)?”](https://gr491.isit-europe.org/en/crit.php?id=1-backend-historical-data-must-be-retained-for-legal-3761e0): inactive data does not justify high-performance storage.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Software architect

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) have three factsheets labelled “RGESN 5.8”. The most direct is [**RWEB 0114 — “Set up a content end-of-life plan”**](https://rweb.greenit.fr/en/fiches/RWEB_0114-set-up-a-content-end-of-life-plan). It is about **unpublished** content, to be deleted from active media, or kept if necessary on cold storage. Its validation rule: **no** content stored that is not accessible on the web pages.

The other two widen the scope:
- [**RWEB 0023 — on reducing the volume of stored data to what is strictly necessary**](https://rweb.greenit.fr/en/fiches/RWEB_0023-reduce-stored-data-volume-to-the-bare-minimum), also labelled 7.2, gives a complete cycle: an annual report on SSD when released, archived one month later, deleted after ten years. Its “18-month” period for GDPR compliance has no general validity: each period is deduced from the purpose of the processing;
- [**RWEB 0115 — “Have an end of life strategy for the website”**](https://rweb.greenit.fr/en/fiches/RWEB_0115-have-an-end-of-life-strategy-for-the-website), also labelled 2.7, deals with the end of life of the whole site: the list of all the resources to be decommissioned, deleted or backed up, with an owner and a date for each one.

Two factsheets not linked to 5.8 complete the picture:
- [**RWEB 0116 — “Maintain your site regularly”**](https://rweb.greenit.fr/en/fiches/RWEB_0116-maintain-your-site-regularly) provides the **manual** side: no content that has not been reviewed for more than **one year**;
- [**RWEB 0079 — “Define a data expiration and deletion policy”**](https://rweb.greenit.fr/en/fiches/RWEB_0079-define-a-data-expiration-and-deletion-policy) states that many relational database systems natively manage a time to live. This is not the case for PostgreSQL or MySQL, which need a scheduled task.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Occupation(s) concerned: Software architect, Chief legal officer

The resource [**“The RGESN and what designers should try to do”**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) (in French) by Designers Éthiques asks to “identify how long content needs to be kept for users: drafts, posts, history...” from the research phase, because “it is better to set the management rules before the data is collected”. Three questions to settle:
- “how long do we keep this data?”
- “what process should be put in place to remember to delete it on expiry (if manual)?”
- “do we archive it or do we eventually delete it?”

The decision is made when designing the user journeys; the purge is scheduled afterwards.

{{% /tab %}}

{{% tab tabName="GDPR and public archives" id="RGPD et archives publiques" %}}

Occupation(s) concerned: Chief legal officer, Software architect

The **chief legal officer** is concerned by two sets of rules, which the CNIL, the French data protection authority, combines in its [practical guide on retention periods](https://www.cnil.fr/sites/cnil/files/atoms/files/guide_durees_de_conservation.pdf) (in French), written with the French national archives service (Service interministériel des archives de France).

**The GDPR** does not set a period: according to the [CNIL page on the subject](https://www.cnil.fr/fr/passer-laction/les-durees-de-conservation-des-donnees) (in French), the data controller must determine it “according to the purpose of the processing”. The guide distinguishes three phases:

| Phase | What it covers |
|---|---|
| Active database | “The data is accessible, in the immediate working environment” |
| Intermediate archiving | Data that is no longer needed for the purpose set, but is still useful (litigation) or required by law, consulted “occasionally and with a stated reason by specifically authorised people” |
| Permanent archiving | Kept with no time limit, only for archives in the public interest |

This is the pattern in criterion 5.8. Anonymisation can replace erasure.

**Public archives.** In France, the data produced by a public service are public archives (Heritage Code, article L. 211-1), whose destruction is subject to “the authorisation for destruction of the person in charge of scientific and technical control”. A public service therefore sets its retention periods with its archives department; the automatic purge then applies authorised rules. Without this authorisation, it is an unauthorised destruction.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Software architect, IT security manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) have a success criterion that matches 5.8 almost word for word, “Outdated content”, in the guideline [**“Promote responsible data practices”**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices):

> “Archive and delete outdated or otherwise expired product content and data via automated expiration dates and scheduled product audits.”

The guideline [**“Store data according to the needs of users”**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users) adds the deletion of unused data (“dark data”), lifecycle rules for each type of data, and the rotation of **logs**, a category that is often forgotten and grows endlessly if nobody sets its retention period.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) marks the criterion **“Not validated”**: “A rule for automatically archiving drafts after 6 months is planned and will be put in place soon.” Its [source code](https://github.com/MTES-MCT/dialog), consulted on 20 October 2026, does not contain it yet. The mechanism does exist for another type of data: every night, `cron.json` runs `app:user_tokens:purge`, which deletes expired tokens. The rule for drafts fits the same pattern.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) also marks it **“Not validated”**: “No strategy identified to date.” The inventory in step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab is the starting point.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark it **“Validated”** (assessment of 28 May 2024): “We manually delete content that is not useful, based on the number of page views or on whether it is no longer maintained.” They keep their articles, because “it is essential for a media outlet to preserve its historical memory”. Yet the testing methods require automatic mechanisms **and** manual processes: without an automatic purge, manual review alone is not enough.

[PeerTube](https://joinpeertube.org/) shows a strategy that can be set for each type of data, according to its default [configuration file](https://github.com/Chocobozzz/PeerTube/blob/develop/config/production.yaml.example):

| Data | Default period |
|---|---|
| View statistics for videos from other instances | 30 days (`views.videos.remote.max_age`) |
| Account export archives | 2 days (`export_expiration`) |
| View statistics for local videos | No limit (`views.videos.local.max_age: -1`) |
| Users' viewing history | No limit (`history.videos.max_age: -1`) |

Viewing history is personal data, for which the GDPR requires a retention period to be set: one line of configuration (for example `'6 months'`) is enough to purge it.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect, Chief legal officer

- [criterion 1.6](../../strategie/1-6_collecte-donnees/) (data collection): the easiest data to delete is the data that was never collected;
- [criterion 2.7](../../specifications/2-7_maintenance-decommissionnement/) (maintenance and decommissioning): the end of life of the whole **service**, which the factsheet [RWEB 0115](#sources-rweb-greenit) also links to 5.8;
- [criterion 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (file weight and formats): the weight limit slows the growth of storage, the lifespan stops it;
- [criterion 5.7](../5-7_format-documents/) (document format): a compressed document remains stored until it is deleted;
- [criterion 7.2](../../backend/7-2_durees-conservation/) (data retention periods): the counterpart of 5.8 for data, in the Backend family.

{{% /tab %}}
{{< /tabs >}}
