---
weight: 500
title: "3.5 - Separating patch and feature updates"
description: "RGESN criterion 3.5: why and how to separate patch updates from feature updates, with a changelog and a long-term support policy."
icon: "manage_history"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service provide the ability to install patch updates independently of features updates, in a transparent fashion?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Architecture |
| **Criterion** | 3.5 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not provide (non- essential) features updates |
| **Occupations concerned** | Software architect, Project leader, Quality control manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.5/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Since Ordinance No. 2021-1247 of 29 September 2021 on the legal guarantee of conformity for goods, digital content and digital services, the Consumer Code sets forth several obligations relating to software updates to guarantee the receipt of the updates necessary for the conformity of the goods throughout the duration of the legal guarantee of conformity (two years or more), or the entire duration of the contract if the supply of the goods is guaranteed for more than two years. In addition, several obligations are defined for vendors concerning updates that are not necessary for the conformity of the goods in terms of informing consumers, the right to refuse and to disable and installation of the update by said vendor.

In line with these provisions, the goal of the practice is thus to curtail any contribution to the user equipment’s obsolescence by allowing the user to opt for only the updates necessary to the service’s or device’s proper functioning, security and compliance. This “segregation” can also prevent the addition of “convenience” features that may be unusable on one's device or require additional hardware or computing resources that can lead to rapid device obsolescence.

This criterion also aims to promote long-term support policies and enable the digital service to run on older generation operating systems. It will also increase the transparency of information on the type of updates installed and prevent the risk of **bloatware**.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

This criterion is particularly relevant for a digital service such as an API/ components /library /framework / open source tools and, far more rarely, a product intended for end users.

The ability to install patch updates in a segregated manner, as well as any other updates essential to the digital service or user device’s compliance and security, features updates that are not necessary for the good’s/product’s/compliance.

In addition, the frequency of unnecessary features updates must be monitored. If the nature of the service permits, the possibility of installing patches should be allowed independently of features updates, at the user's request.

In general, features updates should not prevent the digital service from operating during the entire maintenance period for the supported operating systems (provided there are no technical or security constraints). There must be guaranteed transparency on the changes made, by keeping a changelog. In addition, an optimal version control strategy should be encouraged, e.g. with the proposal of "Long term support" releases.

*Editor's note: the second paragraph is incomplete in the official translation. The French text says that patch updates, and any other update essential to compliance and security, can be installed separately from feature updates that are not necessary for compliance.*

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

To validate this criterion:

- Indicate in an application's update description (changelog) when it is a security or maintenance update ("hotfixes") or if it is a rolling update that adds functionality.
- Ensure that features updates that are not critical to service compliance do not prevent the service from operating for any maintenance period for supported operating systems.
- Whenever possible, ensure that updates that are essential to the digital service or user device’s compliance and security can be installed separately from features updates that are not necessary for the product’s compliance.
- If possible, check for the presence of a release management strategy with “Long term support” releases.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Software architect, Quality control manager

**1. Classify each change at commit time.** The [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) convention adds a prefix to each message: `fix:` for a correction, `feat:` for a feature, `BREAKING CHANGE` for a break in compatibility. These prefixes match the levels of [“Semantic Versioning”](#complement-semantic-versioning): `fix` gives a PATCH version, `feat` a MINOR version. Tools such as [release-please](https://github.com/googleapis/release-please) or [semantic-release](https://github.com/semantic-release/semantic-release) use them to work out the version number and generate the [“Changelog”](#complement-changelog), with fixes and new features separated: the first point of the testing methods is met without any manual input.

**2. Publish fixes without feature updates.** Keep a maintenance branch for the latest minor version and carry each fix over to it:

```sh
git switch maintenance/2.4
git cherry-pick 3f2c1ab
git tag v2.4.8
```

Users who stay on 2.4 receive the fix without the features of 2.5. For dependencies, a constraint such as `~2.4.0` (npm) only accepts patch versions of 2.4: this is the separate installation the criterion asks for.

**3. Announce the removal of an API feature in advance**, so that clients are not forced to follow every change. The `Deprecation` ([RFC 9745](https://www.rfc-editor.org/rfc/rfc9745)) and `Sunset` ([RFC 8594](https://www.rfc-editor.org/rfc/rfc8594)) headers state, in each response, from when an endpoint is deprecated and on what date it will disappear:

```http
Deprecation: @1798761600
Sunset: Fri, 31 Dec 2027 23:59:59 GMT
Link: <https://example.com/docs/migration-v3>; rel="deprecation"
```

**4. Track the frequency of feature updates**, as the implementation section asks. With the convention from step 1, one command is enough:

```sh
git log --since=2026-01-01 --format=%s | grep -oE '^(feat|fix)' | sort | uniq -c
```

A sharp rise in `feat` from one year to the next is a sign of bloatware, to be examined during the ecodesign review ([criterion 1.4](../../strategie/1-4_revue-ecoconception/)).

**5. Test each version on the oldest supported platform**, since feature updates must not prevent the service from working throughout the maintenance period of the supported systems: add this version to the continuous integration matrix ([criterion 2.4](../../specifications/2-4_anciennes-versions-os/#complement-mise-en-oeuvre)).

**6. Document the version policy** in the ecodesign declaration and the project documentation: which versions still receive fixes, until when (see [“Long-term support (LTS)”](#complement-support-a-long-terme-lts)) and how to receive fixes only. For example, for a fictional service:

| Version | Status | Fixes until |
|---|---|---|
| 3.x | current | release of 4.0 |
| 2.4 | maintenance | 31/12/2027 |
| 2.3 and earlier | end of life | — |

{{% /tab %}}

{{% tab tabName="Semantic Versioning" %}}

Occupation(s) concerned: Software architect, Quality control manager

For the APIs, libraries and frameworks that the criterion targets first, the reference numbering convention is [Semantic Versioning](https://semver.org/) (SemVer), `MAJOR.MINOR.PATCH`, followed by npm and most package managers:
- **PATCH** (e.g. 2.1.3 → 2.1.4): a backward-compatible bug fix, without any new feature — this is the criterion's “patch update”.
- **MINOR** (e.g. 2.1.4 → 2.2.0): a backward-compatible new feature — a “feature update” that breaks nothing existing.
- **MAJOR** (e.g. 2.2.0 → 3.0.0): a change that is not backward compatible.

Users, or their dependency manager, can thus tell a patch update from a feature update **by the version number alone**: this is what makes separate installation possible.

{{% /tab %}}

{{% tab tabName="Changelog" %}}

Occupation(s) concerned: Software architect, Project leader

The criterion explicitly asks for a changelog. [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) is the most widely adopted convention for structuring this document: each version lists its changes under fixed categories — `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security` — the `Fixed`/`Security` categories corresponding directly to the criterion's patch updates, and the others to feature updates.

For each version, users can thus see whether it only contains fixes and can be installed without any change in behaviour.

{{% /tab %}}

{{% tab tabName="Long-term support (LTS)" id="Support à long terme (LTS)" %}}

Occupation(s) concerned: Software architect, Quality control manager

The criterion encourages “long-term support” releases, a policy that varies greatly from one language to another:

| Language / Runtime | Support policy | Details |
|---|---|---|
| [Node.js](https://nodejs.org/en/about/previous-releases) | Explicit LTS | Up to Node.js 26, a major version every 6 months, every other one becoming **LTS**: it no longer receives features, only security and bug fixes, for **30 months**. From Node.js 27 (April 2027), the project [only publishes one major version per year](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule), which becomes LTS in October: Node.js 27 will receive fixes until April 2030. In both cases, a stable target that only receives patch updates. |
| [Java](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) | Explicit LTS | An LTS version every 2 years (8, 11, 17, 21, 25…) with tiered support: 5 years of fixes (Premier Support), +3 additional years (Extended Support), then unlimited support but without fixes (Sustaining Support). |
| [Python](https://devguide.python.org/versions/) | Equivalent support, without the “LTS” name | Each version has a 5-year cycle standardised by [PEP 602](https://peps.python.org/pep-0602/): 2 years of bug fixes, then 3 additional years of security fixes only. |
| [Rust](https://github.com/rust-lang/rfcs/pull/2483) | No LTS | A stable version every 6 weeks, and only the latest is supported. An RFC proposing an LTS channel was discussed but never adopted. The *editions* (2015, 2018, 2021, 2024) are not a form of long-term support: they avoid breaking compatibility, without receiving fixes of their own. |
| [Go](https://go.dev/doc/devel/release) | No LTS | **The last two major versions** are supported (one every 6 months, i.e. about 1 year of support per version), with minor fixes (1.26.1, 1.26.2…). The Go team encourages continuous updating rather than a frozen version. |

The same goes for operating systems:

| Operating system | Support policy | Details |
|---|---|---|
| [Ubuntu](https://ubuntu.com/about/release-cycle) | Explicit LTS | An LTS version every two years, with **5 years of security updates** (extendable to 10 years with Ubuntu Pro), compared with only 9 months for a standard version. |
| [Debian](https://www.debian.org/releases/) | Explicit, tiered LTS | A stable version every ~2 years: **3 years** of support by the security team, then **2 years** of LTS by a separate team, and a commercial **Extended LTS** ([Freexian](https://www.freexian.com/lts/extended/)) for up to 10 years in total. |
| [RHEL](https://access.redhat.com/support/policy/updates/errata) | Longest LTS on the market | **10 years** of fixes (Full Support then Maintenance Support). Since RHEL 9, the paid Extended Life Cycle Premium and Long-Life extensions have extended them to up to **14 years** on certain minor versions. |
| [Windows](https://learn.microsoft.com/en-us/windows/whats-new/ltsc/overview) | Two separate channels | The consumer channel receives one feature update per year, supported for 2 to 3 years. The **LTSC** channel, reserved for specialised systems (medical equipment, cash registers), receives none and guarantees **5 years** of fixes (10 years for the IoT version). |
| macOS | No published LTS policy | **No commitment on duration**: one major version per year, and in practice security fixes for the previous two, i.e. about 3 years (tracked on [endoflife.date](https://endoflife.date/macos)). |

There is nothing universal about an “LTS” policy: check it for the language, framework and system actually used, rather than assuming it by analogy with Node.js or Ubuntu.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Software architect, Quality control manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) overlap with this criterion in the guideline [**“Provide cross-platform compatibility support”**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), success criterion “Maintaining compatibility”:
- “Clearly explain whether updates are major changes that may affect performance or smaller updates that fix issues or improve security”: this is the first point of the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle), the changelog that separates fixes from feature updates;
- “Maintain compatibility for as long as reasonably possible”: this is the second point, feature updates that do not prevent the service from working throughout the maintenance period of the supported systems.

The WSG ask neither for the separate installation of patches nor for long-term support versions.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not applicable”**, without further justification. Yet the “Applicability” line only provides for this exclusion for a service that does not offer feature updates, and the declaration does not say that FACE no longer receives any. The [“Implementation”](#rgesn-mise-en-oeuvre) section only states that the criterion concerns products intended for end users “far more rarely”. For a web service, separate installation makes little sense, since the browser always loads the latest version. The first point of the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) nevertheless remains applicable: a changelog that states, for each version, whether it is a fix or a feature update.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Software architect, Quality control manager

- [criterion 3.4](../3-4_mises-a-jour-correctives/) (corrective updates for equipment): how long fixes are provided;
- [criterion 3.6](../3-6_mises-a-jour-incrementielles/) (incremental updates): updates that only transfer what changes;
- [criterion 2.4](../../specifications/2-4_anciennes-versions-os/) (older OS and browser versions): a separate fix can still be installed on an older version.

{{% /tab %}}
{{< /tabs >}}
