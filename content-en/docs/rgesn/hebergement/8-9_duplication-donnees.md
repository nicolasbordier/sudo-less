---
weight: 900
title: "8.9 - Data duplication according to need"
description: "RGESN criterion 8.9: set a service level (SLA, RPO, RTO) per feature, choose the lightest recovery strategy that meets it, only duplicate critical data and make incremental backups."
icon: "content_copy"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service duplicate data only when necessary?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Hosting |
| **Criterion** | 8.9 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | Medium |
| **Applicability** | N/A if the service does not use a hosting service |
| **Occupations concerned** | Web hosting manager, Storage engineer, IT security manager, Systems architect/engineer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.9/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Reduce the IT and storage resources used.

This means tailoring the service level to actual need. The higher the required availability rate, the more financially and environmentally costly the required infrastructure will be.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Do not systematically duplicate all data. Identify the data that need to be duplicated (e.g., critical or high-demand data). A balance must be found between security (to avoid data loss) and dissemination (having too much of it everywhere).

Consider the relevance of the service’s redundancy, to achieve the right balance. Is it critical if one of the service’s features is not available for a brief period?

- Backup & Restore is the cheapest solution, perfectly suited to applications that have an RTO (Recovery Time Objective) or RPO (Recovery Point Objective) of a few hours;
- Pilot Light, a "mirrored"/duplicated database but with VMs turned off, for instance. A slightly more expensive process than Backup & Restore, it works for most applications that do not have extreme SLA (Service Level Agreement) requirements (less than one hour);
- Warm Standby, when VMs are already running but with limited scalability, almost in real time but potentially in slightly degraded quality if there is an incident;
- Multi-site hot standby: total resiliency for real-time SLAs. No loss of service is tolerated, but it necessarily comes at a cost.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate this criterion, check the presence of an SLA (Service Level Agreement) that is tailored to need.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Systems architect/engineer, Storage engineer

**1. Set the service level per feature**, with the business teams, as the GR491 asks. For example, to be adapted:

| Feature | Availability | RPO | RTO | Strategy |
|---|---|---|---|---|
| Public consultation | 99.5% | 24 h | 4 h | Backup and restore |
| Entry of applications | 99.9% | 1 h | 1 h | Pilot Light |
| Payment, emergency | 99.99% | No loss | A few minutes | Warm or Hot Standby |

**2. Only duplicate what justifies it.** Caches, thumbnails and exports can be recomputed: they need neither replication nor backup.

**3. Make incremental backups**, with deduplication and a retention period. With restic, for example:

```sh
restic backup /srv/data
restic forget --keep-daily 7 --keep-weekly 4 --keep-monthly 12 --prune
```

Only modified blocks are sent at each backup. The second command keeps 7 daily, 4 weekly and 12 monthly backups, and frees up the rest.

**4. Test the restore** at least once a year, and measure the actual RTO. A target that has never been tested is not a service level.

**5. Document the SLA** in the ecodesign declaration, as the testing method requires: the table from step 1, the strategy chosen and the date of the last restore test.

{{% /tab %}}

{{% tab tabName="Choosing the service level" id="Choisir le niveau de service" %}}

Occupation(s) concerned: Web hosting manager, Systems architect/engineer

Three quantities define the service level:
- **availability** (SLA): the share of time during which the service works;
- the **RPO** (*Recovery Point Objective*): the amount of data you accept to lose, expressed in time;
- the **RTO** (*Recovery Time Objective*): the acceptable duration of an interruption.

Each “9” of availability divides the interruption allowed by ten:

| Availability | Interruption allowed per year |
|---|---:|
| 99% | 3.65 days |
| 99.9% | 8.8 hours |
| 99.99% | 53 minutes |

The RGESN's four strategies are ranked according to these objectives, and according to what they keep running permanently:

| Strategy | Typical RTO | What runs permanently |
|---|---|---|
| Backup and restore | A few hours | Production only, plus backup storage |
| Pilot Light | Around one hour | A copy of the database, without application servers |
| Warm Standby | A few minutes | A second, smaller production environment |
| Multi-site hot standby | No interruption | Two complete production environments |

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Storage engineer, IT security manager

[Recommendation 3 of the Hosting family](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) of the [GR491](https://gr491.isit-europe.org/en/) (INR) contains two criteria with **High** priority:
- [“Is high availability designed in a modular fashion?”](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-the-security-needs-are-different-depending-on-242cad), with the test: “Is the need for security defined for each function?” The same “generic rule of excellence” is not always necessary;
- [“Is the backup system incremental (disk optimization)?”](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-security-is-one-of-the-key-points-115877), with the test: “What is the volume of daily backups?” Unmodified data “have no reason to clutter up backup space unnecessarily”.

One piece of advice in recommendation 6 pulls in the opposite direction: having [several data centres more than 100 km apart](https://gr491.isit-europe.org/en/crit.php?id=6-hosting-the-impacts-of-natural-or-industrial-disasters-aadb3e). 8.9 asks to reserve this level for the functions that require it.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Web hosting manager, Systems architect/engineer

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link the factsheet [**RWEB 0091 — “Adapt quality of service and availability level”**](https://rweb.greenit.fr/en/fiches/RWEB_0091-adapt-quality-of-service-and-availability-level) to 8.9, also linked to criteria [3.1](../../architecture/3-1_architecture-composants/) and [3.2](../../architecture/3-2_architecture-elastique/). It considers it unnecessary to replicate the database continuously over several data centres, especially if users accept an availability of 99% or less for a non-critical service.

It explains why: the more available a data centre is, the higher its footprint, because everything is redundant and active, power supply and cooling alike. Its validation rule: **no** increase in the availability level when the current level is sufficient.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Storage engineer, IT security manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) cover backups in the guideline [**“Back up critical data at routine intervals”**](https://www.w3.org/TR/web-sustainability-guidelines/#back-up-critical-data-at-routine-intervals). Its “Data backups” criterion asks for “secure and incremental” backups, with limited access, and mechanisms that avoid keeping information that can identify users for a long time.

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
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validation in progress | Data duplicated in real time on two physical servers, failover in 5 minutes |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Not validated | “The data are redundant according to the hosting provider's criteria, but no adjustment has been identified for this digital product.” |

**FACE** (Regional Planning, Ecology and Housing ministries) identifies what is missing: the redundancy is the one the hosting provider applies to everyone, not a level chosen for the service. The criterion is therefore not validated.

**Musée d'arts de Nantes** (Nantes Métropole) describes a high level: duplication “in real time on 2 physical servers”, with automatic failover in 5 minutes at most: this is close to a Warm Standby. The declaration does not say whether an interruption of a few hours would be acceptable; if so, a backup with a restore would be enough. The testing method asks for an SLA “tailored to need”: the analysis that justifies this level is missing.

**DiaLog** (beta.gouv.fr) does not assess the criterion. Its declaration states neither its target availability nor its backup strategy.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Systems architect/engineer

- [criterion 3.2](../../architecture/3-2_architecture-elastique/) (elastic architecture): a second, smaller production environment can grow when needed;
- [criterion 8.8](../8-8_donnees-chaudes-froides/) (hot and cold data): old backups go to cold storage;
- [criterion 7.2](../../backend/7-2_durees-conservation/) (retention periods): deleted data remain in backups until these expire;
- [criterion 7.1](../../backend/7-1_cache-serveur/) (server cache): a cache is rebuilt, not backed up.

{{% /tab %}}
{{< /tabs >}}
