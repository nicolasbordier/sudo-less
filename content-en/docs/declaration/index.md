---
weight: 250
title: "Writing my declaration"
description: "How to write an RGESN ecodesign declaration and calculate its progress score: mandatory content, official templates, calculation formula and real examples."
icon: "edit_document"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Publishing an **ecodesign declaration** is a prerequisite for claiming to apply the [RGESN](../rgesn/): it documents the efforts made, criterion by criterion, and makes it possible to calculate a **progress score**. This page explains how to write one and calculate the other.

{{< tabs tabTotal="3">}}

{{% tab tabName="Writing your declaration" id="Rédiger sa déclaration" %}}

The framework recommends providing, on the first page of the declaration:

- The **name of the service assessed**, the date the declaration was written and the date of the last update.
- The **list of validated and unvalidated criteria** (the number of the factsheet is enough to identify them).
- The service's **progress score** — see the “Calculating the progress score” tab — and, if possible, the previously calculated score as well as the target score (for example in 2 years' time).
- The **action plan**: the commitments made and the actions taken to reduce the service's environmental impacts, in particular reducing its contribution to device obsolescence.
- The **critical paths and functional units assessed** — the main features of the service must be part of the sample tested.
- The **detailed documentation** of how each applicable criterion is implemented, consistent with the framework's factsheets.

The declaration should be **dated and regularly updated**, ideally with each significant change to the service. It can be published on the website of the service itself or of the organisation responsible — for example in the legal notice, alongside an accessibility statement, or on a dedicated page.

**Official templates** (RGESN, DINUM/Arcep), in English:

- Sample declaration in text form: [.docx](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.docx), [.odt](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.odt), [.html](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.html)
- Self-assessment spreadsheet, which makes it possible both to write the declaration and to calculate the score automatically: [.xlsx](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.xlsx), [.ods](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.ods)

{{% /tab %}}

{{% tab tabName="Calculating the progress score" id="Calculer le score d'avancement" %}}

The progress score **is not an indicator of environmental impact**: it is an indicator for monitoring the implementation of the framework, which allows a service designer to measure their progress dynamically.

Each validated criterion counts according to the **weighting of its priority level**:

| Priority level | Weighting |
|---|---|
| Top priority | × 1.5 |
| Recommended | × 1.25 |
| Moderate | × 1.0 |

**Official formula:**

```
Score = [Σ(validated criteria × weighting) / Σ(applicable criteria × weighting)] × 100
```

In other words, detailing each level:

```
[(no. of validated Top priority criteria × 1.5) + (no. of validated Recommended criteria × 1.25) + (no. of validated Moderate criteria × 1.0)]
──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── × 100
[(no. of applicable Top priority criteria × 1.5) + (no. of applicable Recommended criteria × 1.25) + (no. of applicable Moderate criteria × 1.0)]
```

Points to watch for a reliable calculation:

- A criterion marked **“Applicable to all services”** in its factsheet must **never** be counted as “N/A”, even if it seems difficult to apply in the context of the service assessed.
- If the testing methods of a criterion are only **partially validated**, the criterion must **not** be considered validated.
- The precise conditions for validating each criterion, or for considering it not applicable, are detailed in the “Implementation” and “Testing and monitoring methods” tabs of its RGESN factsheet — see this site's [Strategy](../rgesn/strategie/) and [Specifications](../rgesn/specifications/) factsheets.

In practice, the [official spreadsheet](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.xlsx) applies this formula automatically based on the answers entered criterion by criterion — so there is no need to calculate this score manually.

{{% /tab %}}

{{% tab tabName="Real examples" id="Exemples réels" %}}

These public declarations, all in French, show what a published progress score and criterion-by-criterion documentation really look like:

- [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries): a complete criterion-by-criterion declaration, including unvalidated criteria acknowledged as such — cited several times in this site's factsheets (for example criteria [2.2](../rgesn/specifications/2-2_anciens-terminaux/), [2.3](../rgesn/specifications/2-3_connexion-bas-debit/) and [2.5](../rgesn/specifications/2-5_terminaux-affichage/)).
- [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (ecology ministries): a declaration with a detailed mapping to the SDGs and examples of little-used features being decommissioned.
- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr): a public declaration that justifies the business need and explicitly takes into account accessibility constraints and poor connectivity.
- [Territoires en Transitions](https://beta.gouv.fr/startups/territoires-en-transitions.html) (beta.gouv.fr, led by ADEME): an ecodesign review built into the rhythm of sprints rather than an isolated one-off audit.

To position a service before even writing a full declaration, [NumEcoDiag](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/numecodiag/) (MiNumEco/DINUM, free browser extension, in French) offers a quick self-assessment on the 79 criteria (2022 version) and generates an HTML badge and a CSV export that can be reused as a starting point.

{{% /tab %}}

{{< /tabs >}}
