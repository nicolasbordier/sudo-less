---
weight: 300
title: "Other frameworks"
description: "Overview of the frameworks, standards, guides and regulations mentioned on this site in addition to the RGESN: GR491, RWEB, W3C, Designers Éthiques, ISO, RGAA, CNIL, DSA..."
icon: "library_books"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

The [RGESN](../rgesn/) is the guiding thread of this site, but each factsheet also draws on other frameworks — technical, legal or methodological — to clarify, illustrate or complete a recommendation. They are classified below by field.

The last column links to the factsheets that draw on each framework. “2.1 to 2.10” means all the factsheets from 2.1 to 2.10.

{{< tabs tabTotal="12">}}

{{% tab tabName="Web" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [GR491](https://gr491.isit-europe.org/en/) (Institut du Numérique Responsable) | Responsible design framework | 8 families of recommendations (Strategy, Specifications, Architecture, Frontend, Backend, UX-UI, Hosting, Content); serves as an additional question grid for almost all the RGESN criteria | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) à [1.3](../rgesn/strategie/1-3_referent-ecoconception/), [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [1.6](../rgesn/strategie/1-6_collecte-donnees/), [1.9](../rgesn/strategie/1-9_technologies-standard/), [2.1](../rgesn/specifications/2-1_profils-materiels/) à [2.10](../rgesn/specifications/2-10_services-tiers/), [3.1](../rgesn/architecture/3-1_architecture-composants/), [3.2](../rgesn/architecture/3-2_architecture-elastique/), [3.7](../rgesn/architecture/3-7_environnements-developpement-test/), [4.1](../rgesn/ux-ui/4-1_lecture-automatique/), [4.3](../rgesn/ux-ui/4-3_parcours-navigation/), [4.5](../rgesn/ux-ui/4-5_composants-natifs/) à [4.15](../rgesn/ux-ui/4-15_controle-usages/), [5.1](../rgesn/contenus/5-1_format-images/) à [5.8](../rgesn/contenus/5-8_archivage-suppression/), [6.1](../rgesn/frontend/6-1_poids-requetes-ecran/) à [6.7](../rgesn/frontend/6-7_domaine-unique/), [7.1](../rgesn/backend/7-1_cache-serveur/) à [7.4](../rgesn/backend/7-4_mecanisme-consensus/), [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.9](../rgesn/hebergement/8-9_duplication-donnees/), [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/) |
| [Ecodesign guide](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services) (Designers Éthiques) | Methodological guide | 8 design/UX-oriented chapters (defining the need, assessing and measuring, testing...), complementing a more technical approach | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) à [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [2.2](../rgesn/specifications/2-2_anciens-terminaux/) à [2.5](../rgesn/specifications/2-5_terminaux-affichage/), [2.10](../rgesn/specifications/2-10_services-tiers/), [4.1](../rgesn/ux-ui/4-1_lecture-automatique/) à [4.4](../rgesn/ux-ui/4-4_activation-service-tiers/), [4.6](../rgesn/ux-ui/4-6_contenu-porteur-information/) à [4.15](../rgesn/ux-ui/4-15_controle-usages/), [5.1](../rgesn/contenus/5-1_format-images/) à [5.8](../rgesn/contenus/5-8_archivage-suppression/), [6.1](../rgesn/frontend/6-1_poids-requetes-ecran/), [6.4](../rgesn/frontend/6-4_dimensions-images/) à [6.6](../rgesn/frontend/6-6_capteurs-terminaux/), [7.2](../rgesn/backend/7-2_durees-conservation/), [7.3](../rgesn/backend/7-3_traitement-arriere-plan/) |
| [RWEB](https://rweb.greenit.fr/en) (Collectif GreenIT) | Web ecodesign good practice guidelines | More than 115 factsheets organised by life cycle phase, each rated on its environmental impact (1 to 5) and accompanied by a quantified validation rule | [1.2](../rgesn/strategie/1-2_cibles-utilisatrices/), [1.3](../rgesn/strategie/1-3_referent-ecoconception/), [1.6](../rgesn/strategie/1-6_collecte-donnees/), [2.2](../rgesn/specifications/2-2_anciens-terminaux/), [2.7](../rgesn/specifications/2-7_maintenance-decommissionnement/), [2.10](../rgesn/specifications/2-10_services-tiers/), [3.1](../rgesn/architecture/3-1_architecture-composants/), [3.2](../rgesn/architecture/3-2_architecture-elastique/), [4.1](../rgesn/ux-ui/4-1_lecture-automatique/) à [4.3](../rgesn/ux-ui/4-3_parcours-navigation/), [4.7](../rgesn/ux-ui/4-7_choix-sobre-format/) à [4.11](../rgesn/ux-ui/4-11_poids-formats-fichiers/), [4.13](../rgesn/ux-ui/4-13_notifications/), [5.1](../rgesn/contenus/5-1_format-images/) à [5.8](../rgesn/contenus/5-8_archivage-suppression/), [6.1](../rgesn/frontend/6-1_poids-requetes-ecran/) à [6.5](../rgesn/frontend/6-5_chargement-ressources/), [6.7](../rgesn/frontend/6-7_domaine-unique/), [7.1](../rgesn/backend/7-1_cache-serveur/) à [7.4](../rgesn/backend/7-4_mecanisme-consensus/), [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.5](../rgesn/hebergement/8-5_electricite-renouvelable/), [8.7](../rgesn/hebergement/8-7_chaleur-fatale/), [8.9](../rgesn/hebergement/8-9_duplication-donnees/), [8.10](../rgesn/hebergement/8-10_decalage-asynchrone/), [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/) |
| [RWP — WordPress ecodesign good practices](https://rwp.greenit.fr/) (CNUMR, version 1, October 2022, in French) | Good practice guidelines (CMS) | A version of RWEB specific to WordPress (43% of the web in 2022), with solutions for several levels of technical skill — for non-developers as well as for designers/developers. Most of its factsheets have not changed since 2022: the factsheets on this site correct those they draw on | [2.9](../rgesn/specifications/2-9_composants-interface/), [4.8](../rgesn/ux-ui/4-8_polices-caracteres/), [5.8](../rgesn/contenus/5-8_archivage-suppression/), [6.5](../rgesn/frontend/6-5_chargement-ressources/), [7.1](../rgesn/backend/7-1_cache-serveur/) |
| [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (W3C, Sustainable Web Interest Group) | International guidelines | Around 70 guidelines divided into 4 sections (UX Design, Web Development, Hosting/Infrastructure, Business/Product); the factsheets link to the guideline that corresponds to each criterion | [2.8](../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) à [2.10](../rgesn/specifications/2-10_services-tiers/), [3.1](../rgesn/architecture/3-1_architecture-composants/) à [3.3](../rgesn/architecture/3-3_evolution-protocoles/), [3.6](../rgesn/architecture/3-6_mises-a-jour-incrementielles/), [3.7](../rgesn/architecture/3-7_environnements-developpement-test/), [4.1](../rgesn/ux-ui/4-1_lecture-automatique/) à [4.9](../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/), [4.11](../rgesn/ux-ui/4-11_poids-formats-fichiers/) à [4.15](../rgesn/ux-ui/4-15_controle-usages/), [5.2](../rgesn/contenus/5-2_compression-images/) à [5.5](../rgesn/contenus/5-5_ecoute-seule/), [5.7](../rgesn/contenus/5-7_format-documents/), [5.8](../rgesn/contenus/5-8_archivage-suppression/), [6.1](../rgesn/frontend/6-1_poids-requetes-ecran/) à [6.7](../rgesn/frontend/6-7_domaine-unique/), [7.1](../rgesn/backend/7-1_cache-serveur/), [7.2](../rgesn/backend/7-2_durees-conservation/), [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.6](../rgesn/hebergement/8-6_localisation/), [8.8](../rgesn/hebergement/8-8_donnees-chaudes-froides/) à [8.10](../rgesn/hebergement/8-10_decalage-asynchrone/), [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/) à [9.5](../rgesn/algorithmie/9-5_frequence-reentrainement/), [9.7](../rgesn/algorithmie/9-7_strategie-inference/) |
| [Ecodesign documentation](https://gauthierroussilhe.com/book/ademe/) (Gauthier Roussilhe et al., ADEME assignment, in French) | Methodological guide | Practical sheets (technical choices, asset management, infrastructure, audience data) resulting from a real assignment supporting the ecodesign of the State start-up [Territoires en Transitions](https://beta.gouv.fr/startups/territoires-en-transitions.html) (2020-2022) | [4.5](../rgesn/ux-ui/4-5_composants-natifs/), [4.6](../rgesn/ux-ui/4-6_contenu-porteur-information/), [4.8](../rgesn/ux-ui/4-8_polices-caracteres/), [4.11](../rgesn/ux-ui/4-11_poids-formats-fichiers/) |
| [“{{< lang fr >}}Je code : les bonnes pratiques en écoconception de service numérique à destination des développeurs de logiciels{{< /lang >}}”](https://hal.science/hal-03009741) (EcoInfo and the DevLOG network, version 6, February 2026, in French) | Practical guide | A 19-page booklet for developers, organised by project stage (before, during and after development), with sheets on scientific computing, the web and generative AI. Under a CC BY-SA 4.0 licence, like this site, and regularly updated since 2020 | [2.7](../rgesn/specifications/2-7_maintenance-decommissionnement/) |
| [“{{< lang fr >}}Comment réduire en 5 minutes le poids d'une vidéo{{< /lang >}}”](https://theshiftproject.org/app/uploads/2025/05/Guide-Reduire-le-poids-de-vos-videos-en-5-minutes_V6.pdf) (The Shift Project and Gauthier Roussilhe, 2019, in French) | Practical guide | Settings of the free HandBrake software to make a video lighter with no visible loss, with a benchmark for the bitrate of the soundtrack | [5.4](../rgesn/contenus/5-4_compression-videos/), [5.6](../rgesn/contenus/5-6_compression-audio/) |
| [AFNOR SPEC 2201 “Ecoresponsible digital services”](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2201/ecoresponsible-digital-services/fa203506/323315) (AFNOR, April 2022, free download) | AFNOR specification | A simple question grid to share within the project team, the “3U rule” (Useful, Usable, Used), to identify superfluous features before developing them | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) |
| [ISO/IEC TS 20125-1](https://www.iso.org/standard/86105.html) on the ecodesign of digital services, part 1 (February 2026) | International technical specification | The first international standard dedicated to the ecodesign of digital services, building on AFNOR SPEC 2201: ecopractices for each stage of the life cycle, starting with gathering and prioritising needs | [1.1](../rgesn/strategie/1-1_evaluation-utilite/), [1.2](../rgesn/strategie/1-2_cibles-utilisatrices/) |
| [French State design system](https://www.systeme-de-design.gouv.fr/) (DSFR, in French) | Design system | Mandatory for the websites of the French administration: its components serve as a common base, and its “download link” variant requires the format and weight of the file to be displayed. Its weight also serves as an example for compression and loading by component | [2.9](../rgesn/specifications/2-9_composants-interface/), [4.11](../rgesn/ux-ui/4-11_poids-formats-fichiers/), [6.3](../rgesn/frontend/6-3_compression-ressources/), [6.5](../rgesn/frontend/6-5_chargement-ressources/) |
| [French Digital Barometer](https://www.arcep.fr/cartes-et-donnees/nos-publications-chiffrees/barometre-du-numerique/le-barometre-du-numerique-edition-2026.html) (Arcep/CRÉDOC/ANCT/Arcom, in French) | Annual quantified survey | A snapshot of the equipment and actual uses in France, to base a hardware profile on facts rather than arbitrarily on the latest models available | [2.1](../rgesn/specifications/2-1_profils-materiels/) |

{{% /tab %}}

{{% tab tabName="Accessibility" id="Accessibilité" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [RGAA](https://accessibilite.numerique.gouv.fr/) (French general accessibility improvement framework, in French) | Official framework | Mandatory for French public services. Several of its criteria overlap with ecodesign: input checks (11.10), status messages (7.5), tagged documents, not to be lost when compressing a PDF | [4.1](../rgesn/ux-ui/4-1_lecture-automatique/), [4.10](../rgesn/ux-ui/4-10_format-saisie/), [5.7](../rgesn/contenus/5-7_format-documents/), [7.3](../rgesn/backend/7-3_traitement-arriere-plan/) |
| [WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/) (W3C) | International recommendation | The basis of the RGAA: its criteria provide established thresholds, such as pausing moving content (2.2.2) or keyboard access, which infinite scroll can block | [4.1](../rgesn/ux-ui/4-1_lecture-automatique/), [4.2](../rgesn/ux-ui/4-2_defilement-infini/), [4.10](../rgesn/ux-ui/4-10_format-saisie/), [7.3](../rgesn/backend/7-3_traitement-arriere-plan/) |

{{% /tab %}}

{{% tab tabName="Mobile" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [Best Practices Mobile](https://github.com/cnumr/best-practices-mobile) (CNUMR) | Code smell guidelines | A catalogue of 60+ environmental and social code smells specific to native Android/iOS development (sensor leaks, wake locks, untimely notifications...), detectable by static analysis (SonarQube [creedengo](https://github.com/green-code-initiative/creedengo-android-java) plugins, CodeQL) — published by the same collective as [GreenIT-Analysis](https://github.com/cnumr/GreenIT-Analysis), already mentioned on the [Mobile developer](../outils/par-metier/dev-mobile/) page | [1.4](../rgesn/strategie/1-4_revue-ecoconception/), [6.6](../rgesn/frontend/6-6_capteurs-terminaux/) |

{{% /tab %}}

{{% tab tabName="Backend / API" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [Sustainable API Green Score](https://github.com/API-Green-Score/APIGreenScore) (Collectif API Thinking) | API assessment grid | 7 areas dedicated to APIs (life cycle, data exchange, data, architecture, tools, infrastructure, communication) — a backend/architect angle that no other framework in this list covers in detail. The project describes itself as being at a very early stage: its 24 rules remain brief, and their priority, difficulty and impact have not yet been filled in | No factsheet yet |
| [Semantic Versioning](https://semver.org/) (SemVer) | Versioning convention | `MAJOR.MINOR.PATCH` numbering, the de facto open source standard, which separates patches from new features: the basis of a policy of separate updates | [3.5](../rgesn/architecture/3-5_dissociation-mises-a-jour/) |

{{% /tab %}}

{{% tab tabName="AI" id="IA" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [General framework for frugal AI](https://www.boutique.afnor.org/en-gb/standard/afnor-spec-2314//fa208976/421140) (AFNOR SPEC 2314, June 2024) | AFNOR specification | Measurement methodology and good practices to reduce the environmental impact of an AI system, with case studies (including an AI image generation service) | [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/) à [9.3](../rgesn/algorithmie/9-3_quantite-entrainement/) |
| [RIA — good practice guidelines for the use of generative AI](https://ria.greenit.fr/) (Collectif GreenIT + DECENZ consortium, in French) | Good practice guidelines | Good practices organised across the 7 phases of the life cycle (specifications to end of life), specifically for generative AI, with indicators of environmental impact, ease of implementation and priority for each factsheet, and its correspondence with the RGESN | [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/) à [9.7](../rgesn/algorithmie/9-7_strategie-inference/) |
| [Environmental assessment of projects involving AI methods](https://hal.science/hal-03853135) (EcoInfo, scoping document, version of 15 March 2022, in French) | Assessment questionnaire | Questions written at the request of the French Ministry for the Ecological Transition for its calls for projects: hardware inventory, estimate of computations and data, justification for using AI, indirect effects and countermeasures | [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/), [9.3](../rgesn/algorithmie/9-3_quantite-entrainement/) |

{{% /tab %}}

{{% tab tabName="Packaged software" id="Progiciel" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [REIPRO — good practices for integrating packaged software](https://github.com/cnumr/best-practices-packaged-software) (CNUMR, with Cosmo Consult and Zenika) | Good practice guidelines | 15 practices focused on integrating packaged software/ERPs rather than custom development: quantifying the need, minimising specific developments, managing the containers and builds of an integration project sparingly — an “integrator” profile missing from the other frameworks in this list. Each practice shows its correspondence with the RGESN (criteria 1.1, 2.7, 3.2, 4.8, 5.1 and 5.7) | [3.7](../rgesn/architecture/3-7_environnements-developpement-test/) |

{{% /tab %}}

{{% tab tabName="Hosting" id="Hébergement" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [European Code of Conduct for data centres](https://e3p.jrc.ec.europa.eu/communities/data-centres-code-conduct) (European Commission, JRC) | Voluntary European framework | Mentioned by the RGESN to check a hosting provider's approach. Participation is checked site by site in the list of participants: that of a parent company does not cover all its data centres | [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) |
| ISO/IEC 30134 | International standards | Define the data centre indicators: PUE (part 2), share of renewable energy REF (part 3), energy reuse ERF (part 6) and WUE (part 9) | [8.3](../rgesn/hebergement/8-3_pue/) à [8.5](../rgesn/hebergement/8-5_electricite-renouvelable/), [8.7](../rgesn/hebergement/8-7_chaleur-fatale/) |
| [Climate Neutral Data Centre Pact](https://www.climateneutraldatacentre.net/) | Voluntary industry commitment | A commitment by European operators to climate neutrality, which the RGESN does not mention: not to be confused with the Code of Conduct | [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) |

{{% /tab %}}

{{% tab tabName="Security" id="Sécurité" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [ANSSI-PG-083](https://messervices.cyber.gouv.fr/documents-guides/anssi-guide-mecanismes-crypto-3.00.pdf) (guide to cryptographic mechanisms, in French) | Official technical framework | Cryptographic sizing: recommended key sizes and algorithms to choose a level of encryption proportionate to the need | [1.7](../rgesn/strategie/1-7_niveau-chiffrement/) |

{{% /tab %}}

{{% tab tabName="Communication / Awareness" id="Communication / Sensibilisation" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [Alt Impact](https://altimpact.fr/) (ADEME, with Inria and CNRS, in French) | Awareness-raising platform | Practical guides by audience (individuals, employees, organisations), including a guide on extending the lifespan of smartphones. The factsheets mainly mention its ecodesign declaration, presented in [Case studies](../retours-experience/) | [1.1](../rgesn/strategie/1-1_evaluation-utilite/), [1.3](../rgesn/strategie/1-3_referent-ecoconception/), [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [2.2](../rgesn/specifications/2-2_anciens-terminaux/), [2.4](../rgesn/specifications/2-4_anciennes-versions-os/), [2.9](../rgesn/specifications/2-9_composants-interface/), [2.10](../rgesn/specifications/2-10_services-tiers/), [3.2](../rgesn/architecture/3-2_architecture-elastique/), [3.3](../rgesn/architecture/3-3_evolution-protocoles/) |
| [Skills framework for eco-responsible digital technology](https://ecoresponsable.numerique.gouv.fr/actualites/referentiel-competences-beta/) (DINUM, beta, in French) | Skills framework | A skills grid to support an ecodesign supervisor taking up their role or to assess objectively the skills already present in a team | [1.3](../rgesn/strategie/1-3_referent-ecoconception/) |

{{% /tab %}}

{{% tab tabName="Legal / Regulatory" id="Juridique / Réglementaire" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [Cahier IP no. 9, “{{< lang fr >}}Données, empreinte et libertés{{< /lang >}}”](https://www.cnil.fr/sites/cnil/files/2023-07/cnil_cahier_ip9_0.pdf) (CNIL, in French) | Think piece | Sets digital sufficiency against personal data protection, to decide on well-considered data collection | [1.6](../rgesn/strategie/1-6_collecte-donnees/), [9.4](../rgesn/algorithmie/9-4_donnees-apprentissage/) |
| [GDPR](https://www.cnil.fr/fr/reglement-europeen-protection-donnees) and [guide to retention periods](https://www.cnil.fr/fr/passer-laction/les-durees-de-conservation-des-donnees) (CNIL, in French) | Legal framework | Minimisation, consent and a set retention period for each item of personal data: obligations that overlap with data collection, archiving and deletion | [1.6](../rgesn/strategie/1-6_collecte-donnees/), [3.3](../rgesn/architecture/3-3_evolution-protocoles/), [4.4](../rgesn/ux-ui/4-4_activation-service-tiers/), [5.8](../rgesn/contenus/5-8_archivage-suppression/), [6.6](../rgesn/frontend/6-6_capteurs-terminaux/), [7.2](../rgesn/backend/7-2_durees-conservation/), [7.4](../rgesn/backend/7-4_mecanisme-consensus/), [9.4](../rgesn/algorithmie/9-4_donnees-apprentissage/) |
| [European data regulation](https://digital-strategy.ec.europa.eu/en/policies/data-act) (Data Act) | Legal framework | Has required, since 2025, open and documented APIs for the data generated by a connected device, a legal condition for avoiding a forced end of life | [1.10](../rgesn/strategie/1-10_api-materiel/), [3.4](../rgesn/architecture/3-4_mises-a-jour-correctives/) |
| [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) and [Sale of Goods Directive](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L0771) (EU) | Legal framework | Free security updates for at least 5 years for digital products, and updates to maintain conformity for the period expected by the consumer: part of criterion 3.4 is becoming an obligation | [3.4](../rgesn/architecture/3-4_mises-a-jour-correctives/) |
| [Digital Services Act](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022R2065) (DSA), article 25 | Legal framework | Bans online platforms from using deceptive or manipulative interfaces: the legal basis for the criterion on dark patterns | [4.14](../rgesn/ux-ui/4-14_dark-patterns/) |
| French REEN Act and [Arcom recommendation](https://www.arcom.fr/nos-ressources/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (July 2023, in French) | Legal framework | The Act of 15 November 2021 is the basis for the RGESN (article 25). The recommendation by Arcom, the French audiovisual regulator (article 26), asks video services for a lean mode accessible in one or two clicks and a lean image quality by default | [4.13](../rgesn/ux-ui/4-13_notifications/), [4.15](../rgesn/ux-ui/4-15_controle-usages/), [5.3](../rgesn/contenus/5-3_definition-videos/) |
| [MiCA Regulation](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023R1114) (markets in crypto-assets) | Legal framework | Requires crypto-asset service providers to publish the climate and environmental impacts of the consensus mechanism of each crypto-asset offered | [7.4](../rgesn/backend/7-4_mecanisme-consensus/) |
| [Directive 2023/1791](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023L1791) on energy efficiency, French Act of 30 April 2025 and decree of 29 December 2025 | Legal framework | Data centres with 500 kW or more of IT power submit and publish their energy and sustainability indicators each year, and those of 1 MW or more must recover their waste heat | [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/), [8.3](../rgesn/hebergement/8-3_pue/), [8.4](../rgesn/hebergement/8-4_wue/), [8.7](../rgesn/hebergement/8-7_chaleur-fatale/) |
| [Guide to open source licences](https://code.gouv.fr/fr/doc/licences-libres-dinum/) (DINUM, in French) | Legal reference | Helps to choose an open source licence suited to a public service or private context | [1.8](../rgesn/strategie/1-8_efforts-open-source/), [2.7](../rgesn/specifications/2-7_maintenance-decommissionnement/) |

{{% /tab %}}

{{% tab tabName="Organisation and purchasing" id="Organisation et achats" %}}

| Framework | Type | Audience | What it provides | RGESN factsheets |
|---|---|---|---|---|
| [Green IT maturity framework](https://club.greenit.fr/doc/2022-06-GREENIT-Referentiel_maturite-v3.pdf) (v3, June 2022 — latest edition to date, in French) | Organisational maturity framework | IT departments | 74 good practices and a method of scoring out of 100, to assess the Green IT maturity of an **entire IT department** rather than a single digital service — rolled out since 2014 in most large French public and private organisations | No factsheet yet |
| [EROOM](https://boavizta.org/en/eroom) (Boavizta, CC BY-SA 4.0 licence, spreadsheet in version 1.1) | Optimisation diagnosis by service | IT departments, product teams | Self-assessment scored from 1 to 5, converted into a percentage of optimisation potential. The [quick diagnosis](https://boavizta.org/en/eroom/quick-diagnosis) (16 questions, 10 to 15 minutes per service) ranks the services of an information system. Five detailed sections (product, architecture, infrastructure, storage and data, algorithms and code) and an “ease of change” section then show where to act and at what cost. The score measures maturity, not environmental impact, and the spreadsheet is still a work in progress (untranslated passages, numbering to be corrected) | [1.4](../rgesn/strategie/1-4_revue-ecoconception/) |
| [Practical guide to sustainable digital procurement](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/) (French State Procurement Department, INR, Ministry for the Ecological Transition, DINUM, in French) and [ISO 20400](https://www.iso.org/standard/63026.html) | Practical guide and international standard | Buyers | Practical factsheets to include the environment in digital purchasing, to which criterion 2.8 refers; the ISO 20400 standard provides the general framework for sustainable procurement | [2.8](../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) |

{{% /tab %}}

{{% tab tabName="Environment" id="Environnement" %}}

| Framework | Type | What it provides | RGESN factsheets |
|---|---|---|---|
| [Science Based Targets initiative](https://sciencebasedtargets.org/) + [ITU-T L.1470](https://www.itu.int/rec/T-REC-L.1470) | Climate trajectory frameworks | Align a service's emissions reduction goals with a recognised scientific trajectory (Paris Agreement, ICT sector); the threshold of 100 gCO2eq/kWh in criterion 8.6 comes from an SBTi trajectory | [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/), [8.6](../rgesn/hebergement/8-6_localisation/) |
| [Product Category Rules (PCR) for digital services](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) (ADEME, in French) | Life cycle assessment method | An LCA method specific to digital services, to be used to quantify a footprint or display environmental information | [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [4.15](../rgesn/ux-ui/4-15_controle-usages/) |
| [Empreinte Projet](https://base-empreinte.ademe.fr/empreinte-projet) (ADEME, in French) | Assessment method and tool | Compares a scenario with the project to a reference scenario without the project, to build the consequence tree requested in criterion 1.1 and inform the design review | [1.1](../rgesn/strategie/1-1_evaluation-utilite/), [2.6](../rgesn/specifications/2-6_revue-conception-code/) |
| [Questioning guide for the development of digital services](https://librairie.ademe.fr/industrie-et-production-durable/4739-guide-de-questionnement-pour-le-developpement-de-services-numeriques-9791029717932.html) (ADEME, 2021, in French) | Methodological guide | Questions to ask at each stage about the utility of using digital technology and its social and environmental effects, designed with Ouishare | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) |
| [5Rs](https://en.wiki.isit-europe.org/nr/5R) (INR) | Decision hierarchy | Refuse, Reduce, Repair, Reuse, Recycle: five steps to go through in order before any investment in software or hardware | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) |

{{% /tab %}}

{{< /tabs >}}

---

These frameworks do not replace the RGESN: they clarify how to apply it (GR491, RWEB, W3C, Designers Éthiques guide), or cover an angle that the RGESN does not itself detail — cryptographic sizing (ANSSI), privacy decisions (CNIL, GDPR), accessibility (RGAA), data centre indicators (ISO/IEC 30134), climate trajectory (SBTi/ITU-T), or legal obligations (Data Act, DSA, MiCA, French 2025 Act on data centres). See the [Tools](../outils/) section for the software and services that put them into practice.
