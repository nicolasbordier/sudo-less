---
weight: 800
title: "1.8 - Open source efforts"
description: "RGESN criterion 1.8: why and how to publish a digital service's source code under a free licence, to extend its lifespan and that of the associated hardware."
icon: "share"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Has the digital service taken steps to embrace open source?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Strategy |
| **Criterion** | 1.8 |
| **Phase** | All phases |
| **Priority** | Recommended |
| **Difficulty** | High |
| **Applicability** | Applicable to all services |
| **Occupations concerned** | Project leader, Development manager, Chief legal officer |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.8/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

**Open source** means that the code can be used for other projects, thereby avoiding a **waste of dedicated resources**. The publication of a digital service’s source code in open source also helps **extend the service’s lifespan** by relying on collaboration with the community of developers and researchers to fix any bugs and add new features. It also makes it easier to **audit** and be more **transparent**, including from an environmental standpoint.

Open source is also a way to **extend the life of the hardware** associated with using a digital service. For instance, open source applications or pilot projects associated with a connected object (smart speaker, smart watch, etc.) or a peripheral (printer, etc.) make it possible to supplement the life of the “proprietary” programs required to run them.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

**Publishing a digital service’s source code** as open source (licence-free) for those elements that are **not covered by confidentiality obligations**, and in accordance with any applicable **intellectual property rights**.

Whenever possible, **use open source code** for the service’s design and development.

*Editor's note: “licence-free” is a mistranslation. The French text asks for the code to be published under a free (libre) licence: without a licence, nobody has the right to reuse it.*

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The digital service’s **source code** is published as open source when it is not subject to confidentiality restrictions or intellectual property rights.

If some parts of the digital service’s code are **not published as open source**, the reasons for that choice need to be **substantiated in the digital service’s Ecodesign declaration of conformity**, so that it can be audited by a third party. If applicable, the provider must show that it has **made an effort to open all or part** of its source code. Whenever possible, the digital service should **use open source code** for its own operation.

The criterion is **validated** if the service’s code is published with a royalty-free licence, **and** if the choices and efforts made in this area are substantiated in the digital service’s Ecodesign declaration of conformity.

*Editor's note: the French text says “{{< lang fr >}}ou{{< /lang >}}” (or), not “and”: either condition is enough to validate the criterion.*

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Development manager, Chief legal officer

**1. Reuse before developing**, as the criterion also requires: look for an existing open source building block in the [SILL](https://code.gouv.fr/sill/) or on [code.gouv.fr](https://code.gouv.fr/fr/) ([“code.gouv.fr / DINUM”](#sources-codegouvfr-dinum) tab), then in the usual package registries, checking its licence and its maintenance (date of the last commit, number of maintainers). The choice of components also comes under [criterion 3.1](../../architecture/3-1_architecture-composants/).

To then publish the code, the three obstacles mentioned by Les e-novateurs (see the [“Case studies”](#plus-loin-retours-dexperience)), API keys, the Git history and the README, are dealt with in that order.

**2. Look for secrets** in the files and in the whole history, with [Gitleaks](https://github.com/gitleaks/gitleaks) (open source):

```sh
gitleaks dir -v .                       # current files
gitleaks git -v --log-opts="--all" .    # history of all branches
```

The `--redact` option hides the secrets in the report, which is useful in continuous integration.

**3. Revoke every secret found**, before any rewriting. The git-filter-repo documentation points this out: a revoked key no longer gives access to anything, and that may be enough without touching the history.

**4. Publish in a new repository** rather than making the private repository public. Forges keep references that cannot be rewritten (`refs/pull/*`, `refs/merge-requests/*`), which retain the old commits ([git-filter-repo](https://github.com/newren/git-filter-repo/blob/main/Documentation/git-filter-repo.txt)). There are two options.

**Without the history**, when it is not worth cleaning up:

```sh
git checkout --orphan publication
git commit -m "Initial release"
git push https://forge.example.com/public-service.git publication:main
```

Tested on 30 October 2026 with Git 2.54 on a dummy repository: the published repository contains only one commit, without the `.env` file removed beforehand. The current files must have passed `gitleaks dir`.

**With the history**, by removing sensitive files and strings in a fresh clone, with [git-filter-repo](https://github.com/newren/git-filter-repo) 2.47 or later:

```sh
git filter-repo --sensitive-data-removal --invert-paths --path .env
git filter-repo --sensitive-data-removal --replace-text secrets.txt
```

The `secrets.txt` file contains one string per line, replaced by `***REMOVED***`.

**5. State the licence in each file.** Once the licence has been chosen ([“code.gouv.fr / DINUM”](#sources-codegouvfr-dinum) tab), the FSFE's [REUSE](https://reuse.software/) tool adds an SPDX header to each file, downloads the text of the licence and checks that nothing is missing:

```sh
reuse annotate --copyright "Example Ministry" --license EUPL-1.2 --recursive src/
reuse download --all
reuse lint
```

**6. Write the README**: what the service does, how to install it and run it locally, how to contribute, who to contact.

**7. Get the repository listed.** For a French administration, declare its organisation account on code.gouv.fr: write to floss@numerique.gouv.fr or propose an addition to the [`comptes-organismes-publics.yml`](https://github.com/codegouvfr/codegouvfr-data/blob/main/comptes-organismes-publics.yml) file. Personal accounts are not listed.

**8. Document** in the ecodesign declaration: the address of the repository, the licence, and the parts that are not published with the reason (confidentiality, third-party intellectual property), as the testing methods require.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="code.gouv.fr / DINUM" %}}

Occupation(s) concerned: Project leader, Chief legal officer

For a French public body, opening up source code is not just good ecodesign practice: it is a **legal obligation**. Since the French law for a Digital Republic, source code produced by an administration has been an **administrative document that must be disclosed**, subject to the same openness obligations as public databases. According to the [code.gouv.fr documentation](https://code.gouv.fr/documentation/), this obligation applies to local authorities with more than 3,500 inhabitants and public bodies with more than 50 staff, for “completed” code whose intellectual property is held by the body.

DINUM's [Free Software unit](https://code.gouv.fr/fr/), which has been steering this policy since the Prime Minister's circular of 27 April 2021, offers several directly actionable resources:

- [code.gouv.fr](https://code.gouv.fr/fr/) lists the source code and libraries published by administrations, to encourage their **reuse** rather than redevelopment (see the [“Implementation”](#rgesn-mise-en-oeuvre) section of the criterion);
- its [guide to free licences](https://code.gouv.fr/fr/doc/licences-libres-dinum/) (in French) lists, for public source code, the licences recognised by both the FSF and the OSI: permissive (**MIT**, **Apache 2.0**, **BSD**) or copyleft (**GPL v3**, **AGPL v3**, **LGPL v3**, **MPL 2.0**, **EPL 2.0**, **EUPL 1.2**). It adds the French **CeCILL** family (CEA, CNRS, Inria), recognised by only one of the two: CeCILL 2.1 by the OSI, CeCILL-B and CeCILL-C by the FSF;
- the [interministerial catalogue of free software (SILL)](https://code.gouv.fr/sill/) lists the free software recommended for the administration, to be preferred when choosing third-party components.

{{% /tab %}}

{{% tab tabName="beta.gouv.fr" %}}

Occupation(s) concerned: Project leader

The [beta.gouv.fr manifesto](https://beta.gouv.fr/manifeste) (in French) makes open source a founding principle rather than an option: “In return for this autonomy, the team ensures the greatest possible transparency about its work (**open source code**, public impact measurement, open budget, frequent demonstrations, easily accessible documentation).” State startups therefore publish their code by default, under the [github.com/betagouv](https://github.com/betagouv) organisation (724 public repositories on 12 December 2026) or that of their administration, like DiaLog on [github.com/MTES-MCT/dialog](https://github.com/MTES-MCT/dialog).

This “open source by default” policy is a concrete illustration of the spirit of criterion 1.8: opening up the code is not treated as a one-off effort to be justified afterwards, but as a design constraint from the very start of the project.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Project leader, Development manager

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) go further than using free software in [**“Use and contribute to open source”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-and-contribute-to-open-source): define an open source policy (choice, validation and publication of components) that encourages reuse and avoids duplication, and contribute regularly to community projects “through code, time, or financial support”.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

Three public ecodesign declarations illustrate the possible outcomes for this criterion:

- [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**, with the following justification: “The digital service does not publish its source code under an open-source licence at this time.” This is an honestly documented non-compliance.
- [Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) also mark this criterion **“Not validated”**, but with a justification that shows work under way rather than a lack of commitment: “the source code is available on GitHub, but privately. The API keys and the Git history need to be cleaned up and the README needs work before it can be made public.” — the three concrete obstacles (secrets committed by accident, history to be cleaned up, documentation to be written) that most often prevent an existing repository from going open source.
- By contrast, [DiaLog](https://dialog.beta.gouv.fr/ecoconception), which applies [beta.gouv.fr](#sources-betagouvfr)'s open source by default, validates the criterion: “The digital service publishes all of its code as open source, under the GPL v3 licence”, with no compliance work needed afterwards.

This contrast is a reminder that this criterion, rated “High” in difficulty, is much easier to deal with **upstream** (choosing a licence and a public repository when the project is initialised) than **afterwards**, on code already written without this constraint — which then leaves questions of intellectual property, business secrets mixed in with the code, or proprietary dependencies to isolate before publication.

The report on [the contribution of free software to the durability of equipment](https://code.gouv.fr/docs/2023_01_RapportIndiceDurabilite.pdf) (Pierre-Yves Gibello/OW2 for DINUM, in French, January 2023) documents, with accounts from companies and non-profits, the direct link between this criterion and the **longer hardware lifespan** mentioned in the goal of the RGESN factsheet:

- **Fairphone** updated its Fairphone 2, released in 2015, to Android 9 by compiling the system itself “without any support from chip-maker Qualcomm”, which Android's open code makes possible. Free systems such as /e/OS, sold with support by [Murena](https://murena.com/), likewise extend the life of smartphones.
- **ATF** (a social and solidarity economy company, 350,000 computers refurbished per year): its former development director reports — “on an old Core 2 Duo, Windows no longer runs, and it works very well under Linux” — attributing the problem to a joint strategy of planned obsolescence between manufacturers and proprietary OS publishers.
- **Fréco / Electrocycle** estimates that 100% of the popular computers from 2004 to 2015 can still be used and kept up to date with a free system, compared with 0% with Windows.
- The **Ordi3.0** network (302 certified organisations in 2025, 300,000 computers refurbished/year) quotes one of its members keeping workstations going for up to **18 years** thanks to an open source operating system and software suite.

Outside this report, ADEME mentions [Emmabuntüs](https://emmabuntus.org/), a GNU/Linux distribution designed to make it easier for non-profits to refurbish used computers ([ADEME, review of low-tech approaches — Digital factsheet](https://librairie.ademe.fr/economie-circulaire-et-dechets/5421-demarches-low-tech.html), in French, 2021).

These examples illustrate, by contrast, why this criterion goes beyond code transparency alone: open source is a **concrete lever for hardware sufficiency**, avoiding the replacement of equipment that still works but no longer has software support.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Project leader, Development manager

- [criterion 1.9](../1-9_technologies-standard/) (standard technologies): open code and standard formats reinforce each other;
- [criterion 1.10](../1-10_api-materiel/) (open APIs for hardware): the same openness, applied to hardware;
- [criterion 3.1](../../architecture/3-1_architecture-composants/) (ecodesigned components): reusing an open source building block rather than developing it;
- [criterion 2.7](../../specifications/2-7_maintenance-decommissionnement/) (maintenance and decommissioning): published code can be taken over after the service ends.

{{% /tab %}}
{{< /tabs >}}
