---
weight: 100
title: "3.1 - Ecodesigned architecture, resources and components"
description: "RGESN criterion 3.1: why and how to check that the architecture, frameworks and components used are themselves designed to reduce their environmental impacts."
icon: "extension"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Is the digital service based on an architecture, resources and components designed to reduce their own environmental impacts?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Architecture |
| **Criterion** | 3.1 |
| **Phase** | Design |
| **Priority** | Top priority |
| **Difficulty** | High |
| **Applicability** | N/A if the service does not rely on components |
| **Occupations concerned** | Systems architect, Developer, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.1/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The digital service can depend on an architecture and components that are not developed by the same team or that are provided by production frameworks. The aim is to ensure that these dependencies are also designed in such a way as to reduce their own environmental impacts. Some components are particularly heavy consumers of energy and resources and should be avoided (e.g. mining, virtual/augmented reality requiring the acquisition of dedicated devices, certain learning algorithms, etc.).

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Ensure that the architecture, resources and components used by the digital service, including for the frontend and backend, are deliberately designed to minimise their environmental impacts. Do they meet the policy framework’s criteria? More specifically:

- **Framework assessment**: Examine the frameworks used for frontend and backend development in terms of ecodesign. The analysis may take into account: the efficient use of hardware and energy resources, the use of efficient compression techniques, the optimisation of client-server requests.
- **Component assessment**: Verify that components, whether internal or external, adhere to ecodesign principles. The analysis may take into account: the efficient use of hardware and energy resources, the use of efficient compression techniques, the optimisation of client-server requests.

See also criteria 2.9 and 2.10 for consideration of interface components’ and third-party services’ impacts.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

Verification of implementation: by analysing and optimising the environmental footprint to assess the components’ and frameworks’ energy performance. In particular, check that the service does not rely on particularly energy-intensive and resource-intensive technological building blocks (machine learning, mining, metaverse in particular). When using this type of technology, the most resource-efficient solution should be used by default and the choice should be documented in the digital service’s Ecodesign declaration of conformity.

Documentation of the choice of architecture and components in the Ecodesign declaration of conformity, with regard to their environmental impact (in particular by verifying these elements’ validation of this policy framework’s criteria 2.9 of 2.10), including a comparison with the other possible options.

The criterion is validated if the choice of the architecture’s framework and components has been made taking into account their environmental footprint and ecodesign, and that it is documented in the service’s Ecodesign declaration of conformity.

*Editor's note: “criteria 2.9 of 2.10” should read “2.9 and 2.10”.*

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Systems architect, Developer

**1. Take stock of the building blocks of the architecture**, with their version: frontend and backend frameworks, runtime environment, database, middleware, interface components ([criterion 2.9](../../specifications/2-9_composants-interface/#complement-mise-en-oeuvre)) and third-party services ([criterion 2.10](../../specifications/2-10_services-tiers/#complement-mise-en-oeuvre)). Point out from the start those targeted by the testing methods: machine learning ([Algorithms family](../../algorithmie/)), mining and consensus mechanisms ([criterion 7.4](../../backend/7-4_mecanisme-consensus/)), virtual or augmented reality. If they are present, the leanest solution must be used by default and the choice justified in writing.

**2. Compare at least two options for each structural choice**, since the testing methods require “a comparison with the other possible options”. Generic rankings ([“Energy study by language”](#sources-etude-energie-par-langage) and [“API framework benchmarks”](#complement-benchmarks-frameworks-api) tabs) point the way; a measurement on a prototype of the most frequent feature settles the matter:

| Measurement | Frontend | Backend |
|---|---|---|
| Resources | weight transferred and requests for the first screen ([criterion 6.1](../../frontend/6-1_poids-requetes-ecran/)) | processor and memory under a fixed load, with the k6 scenario from [criterion 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) and `docker stats` |
| Computing | JavaScript execution time (**Performance** tab of the developer tools) | energy estimated by CodeCarbon for a Python process ([“Measurement tools”](#complement-outils-de-mesure) tab) |
| Exchanges | compression of resources ([criterion 6.3](../../frontend/6-3_compression-ressources/)) | format and number of calls ([criterion 3.3](../3-3_evolution-protocoles/#complement-protocoles-dechange-de-donnees)) |

Add to the comparison how long each option will be maintained: a version without long-term support means migrating more often ([criterion 3.5](../3-5_dissociation-mises-a-jour/#complement-support-a-long-terme-lts)).

**3. Tune the chosen option before switching to another**: production build, latest stable version of the language and framework (RWEB factsheet 0029, [“RWEB (GreenIT)”](#sources-rweb-greenit) tab), server cache ([criterion 7.1](../../backend/7-1_cache-serveur/)), pages that are static or rendered on the server when interactivity does not justify a single-page application.

**4. Document** in the ecodesign declaration: the building blocks chosen, the comparison with the options rejected and their measurements, the status of criteria 2.9 and 2.10, and the justification for any energy-intensive building block, as the testing methods require.

{{% /tab %}}

{{% tab tabName="Measurement tools" id="Outils de mesure" %}}

Occupation(s) concerned: Developer, Systems architect

To measure the consumption of a component or an algorithm rather than relying on a generic ranking:
- [CodeCarbon](https://github.com/mlco2/codecarbon), originally developed by volunteers from the Mila institute and Data For Good, is a Python package installed with `pip install codecarbon` and used with the `@track_emissions` decorator on the function to be measured. On Linux, it reads the processor's energy counters (RAPL) when they are accessible, and otherwise estimates the energy from the load. It converts the result into CO2 equivalent according to the carbon intensity of the local electricity. It is suitable for the “learning algorithms” mentioned in the goal of the criterion.
- [Scaphandre](https://github.com/hubblo-org/scaphandre) measures the consumption of each process, whatever its language: it can be used to compare two backend frameworks under the same load (see the [Tools > Backend developer](../../../outils/par-metier/dev-back/) and [Tools > Run](../../../outils/par-phase-projet/run/) pages).

{{% /tab %}}

{{% tab tabName="API framework benchmarks" id="Benchmarks frameworks API" %}}

Occupation(s) concerned: Developer, Systems architect

Once the language has been chosen, the gap between two frameworks in the **same** ecosystem can also be significant. [TechEmpower Framework Benchmarks](https://github.com/TechEmpower/FrameworkBenchmarks) remains the broadest reference for comparing API frameworks with one another (plaintext, JSON serialisation, database queries): it covers [Actix](https://actix.rs/), [Axum](https://github.com/tokio-rs/axum) and [Rocket](https://rocket.rs/) for Rust, Quarkus for Java, [FastAPI](https://fastapi.tiangolo.com/) for Python, and several Go frameworks, among others. Note that the project was **archived in March 2026** — the last published results can still be used to compare orders of magnitude between frameworks in the same ecosystem, but are no longer updated.

For Java specifically, [Quarkus](https://quarkus.io/) compiled to native code with [GraalVM](https://www.graalvm.org/) is a game changer compared with a traditional JVM deployment: the official Quarkus documentation gives the example of a `getting-started` application starting in **0.012 s** in native mode (compared with several seconds on a traditional JVM), as the embedded JVM is reduced and class metadata is resolved at compile time rather than at run time. Native Quarkus therefore behaves more like a compiled binary, close to Go or Rust in terms of start-up and memory footprint, than like a traditional JVM.

A higher request throughput is not strictly equivalent to lower energy consumption (this also depends on the load profile and the hardware), but handling more requests with the same CPU points in the same direction as the [Pereira et al. study](#sources-etude-energie-par-langage): less CPU time per request means less energy consumed for the same service.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Developer, Systems architect

Criterion 3.1 echoes [recommendation 2 of the Backend family](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Use the technical components that improve the sustainable IT aspects, security and performance”, which breaks the framework assessment down into directly actionable criteria: is there a lighter framework or library that meets the functional need? Is an open source solution available for the functional need? Can dependencies be reduced with an alternative component? Has the dependency tree of the integrated components been assessed?

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Developer, Systems architect

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) are the richest source of matches for this criterion (13 factsheets in total). Here are three that are particularly representative of criterion 3.1:
- [**RWEB 0029 — on using the latest version of the language and the platform**](https://rweb.greenit.fr/en/fiches/RWEB_0029-use-the-latest-language-version-of-the-langage-and-the-platform): each new version of a server language brings gains in performance and memory management — the example given is PHP 8.0 and its JIT (Just in Time) compiler, which compiles and caches certain parts of the code, improving both performance and memory management.
- [**RWEB 0068 — on using performance-oriented application forks**](https://rweb.greenit.fr/fr/fiches/RWEB_0068-utiliser-certains-forks-applicatifs-orientes-performance) (in French): an optimised fork of open source software generally offers the same functional scope while consuming fewer resources — the example given is preferring [KeyDB](https://docs.keydb.dev/) (a multi-threaded fork of Redis) to Redis itself. However, KeyDB has not published any version since October 2023; the actively maintained fork of Redis is now [Valkey](https://valkey.io/), under the aegis of the Linux Foundation.
- [**RWEB 0086 — “Using an asynchronous server”**](https://rweb.greenit.fr/en/fiches/RWEB_0086-using-an-asynchronous-server): asynchronous servers ([Nginx](https://nginx.org/), Node.js…) avoid creating a process or thread per request. Figure given: Nginx serves 2 times more requests per second than [Apache](https://httpd.apache.org/).

{{% /tab %}}

{{% tab tabName="Energy study by language" id="Étude énergie par langage" %}}

Occupation(s) concerned: Developer, Systems architect

To base the choice of a language or a backend framework on facts, the reference study [“Ranking Programming Languages by Energy Efficiency”](https://haslab.github.io/SAFER/scp21.pdf) (Pereira et al., Science of Computer Programming, Elsevier, 2021) measures the energy consumption of 27 languages on identical benchmarks. Results normalised to the most efficient language (C = 1.00): Rust 1.03, Java 1.98, JavaScript 4.45, Python 75.88, and Perl 79.58, in last place.

This ranking is disputed. The study [“It's Not Easy Being Green: On the Energy Efficiency of Programming Languages”](https://arxiv.org/abs/2410.05460) (van Kempen, Kwon, Nguyen and Berger, University of Massachusetts, presented at the ASE 2025 conference) shows that at equal processor utilisation, the energy consumed is proportional to execution time, whatever the language. What matters is therefore the computing time and the number of cores used by the real program, more than the name of the language: this is what the prototype comparison in step 2 of the [“Implementation”](#complement-mise-en-oeuvre) tab measures.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Systems architect, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) contain three guidelines that directly overlap with criterion 3.1:
- [**“Use the latest stable language version”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-latest-stable-language-version): use the latest stable version of the chosen language and framework, like [RWEB factsheet 0029](#sources-rweb-greenit).
- [**“Use dependencies sparingly and maintain them”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-dependencies-sparingly-and-maintain-them): review dependencies regularly to remove unused libraries, limit external dependencies to what is strictly necessary, and do not replace proven security libraries with home-made implementations in the name of sufficiency.
- [**“Use the most efficient solution for your service”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-most-efficient-solution-for-your-service): prefer the most efficient approach for the actual need, weighing development effort against performance and environmental impact — well-controlled custom code is not always the leanest choice compared with an existing solution that is already optimised.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**, naming its technical stack precisely: “The backend and frontend are developed with Spring Boot (Java 8) and Angular 17. No study is available showing that these frameworks are committed to an ecodesign approach.”

The criterion does not judge the language, but asks for a choice that has been compared and documented: this is what FACE lacks, as with criteria [2.6](../../specifications/2-6_revue-conception-code/) and [2.7](../../specifications/2-7_maintenance-decommissionnement/) in the same declaration. The versions mentioned raise another problem. Angular 17 has not been maintained since May 2025, and Spring Boot only works with Java 8 in its 2.x branch, whose open source maintenance ended in 2023. This is what [RWEB factsheet 0029](#sources-rweb-greenit) and the W3C guideline on the latest stable version are about, and support duration is part of the comparison in step 2 of the [“Implementation”](#complement-mise-en-oeuvre) tab.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) validates this criterion by justifying its choice: Symfony and the Twig template engine produce the pages on the server side, and the Hotwire libraries (Turbo, Stimulus) only add interactivity where it is useful, “considerably reducing the amount of JavaScript sent, compiled and executed on devices”. This is the opposite option to FACE's Angular single-page application. However, it lacks what the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) require: a measured comparison with the options rejected.

The consultancy [Davidson](https://www.davidson.fr/blog/on-a-reussi-a-mesurer-une-pratique-deco-conception) (in French) carried out this type of comparison: the same application, as a PHP/MySQL monolith and then as Rust microservices, measured over 20 runs (energy, network transfer, storage). Rust consumes much less energy than PHP, but microservices increase network traffic, as exchanges internal to the monolith become calls between services. Davidson also raises the question of the **carbon return on investment**: a rewrite that keeps a team busy for a year to save a few watts has to run for a long time before it pays back its own cost.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Systems architect, CSR/digital sustainability manager

- [criterion 2.9](../../specifications/2-9_composants-interface/) (interface components): off-the-shelf interface components, whose status is required by the testing methods;
- [criterion 2.10](../../specifications/2-10_services-tiers/) (third-party services): the external services integrated, also mentioned in the testing methods;
- [criterion 3.5](../3-5_dissociation-mises-a-jour/) (separating updates): how long the chosen versions are supported;
- [criterion 7.4](../../backend/7-4_mecanisme-consensus/) (consensus mechanism): one of the energy-intensive building blocks targeted by the testing methods.

{{% /tab %}}
{{< /tabs >}}
