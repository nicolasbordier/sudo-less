---
weight: 200
title: "Case studies"
description: "All the real case studies mentioned in the RGESN factsheets on this site, from public declarations to hosting, grouped by theme."
icon: "reviews"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

Each RGESN factsheet on this site mentions at least one real case study rather than a theoretical example. This page brings them all together in one place, grouped by theme rather than by criterion.

The last column links to the factsheets that mention each case. “2.1 to 2.10” means that the case is mentioned in all the factsheets from 2.1 to 2.10.

{{< tabs tabTotal="8">}}

{{% tab tabName="Public RGESN declarations" id="Déclarations RGESN publiques" %}}

| Organisation | What it illustrates | RGESN factsheets |
|---|---|---|
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries) | The declaration cited most often on this site: validated **and** unvalidated criteria documented honestly, with precise figures (page weight, browser versions, test on a 10-year-old laptop) and a named hosting provider and supplier. It also has its contradictions, such as a PUE of 1.46 in 8.3 and “less than or equal to 1.2” in 8.7 | [1.6](../rgesn/strategie/1-6_collecte-donnees/) à [1.9](../rgesn/strategie/1-9_technologies-standard/), [2.1](../rgesn/specifications/2-1_profils-materiels/) à [2.10](../rgesn/specifications/2-10_services-tiers/), [3.1](../rgesn/architecture/3-1_architecture-composants/) à [3.7](../rgesn/architecture/3-7_environnements-developpement-test/), [4.1](../rgesn/ux-ui/4-1_lecture-automatique/) à [4.15](../rgesn/ux-ui/4-15_controle-usages/), [5.1](../rgesn/contenus/5-1_format-images/) à [5.3](../rgesn/contenus/5-3_definition-videos/), [6.6](../rgesn/frontend/6-6_capteurs-terminaux/), [6.7](../rgesn/frontend/6-7_domaine-unique/), [7.1](../rgesn/backend/7-1_cache-serveur/) à [7.4](../rgesn/backend/7-4_mecanisme-consensus/), [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.10](../rgesn/hebergement/8-10_decalage-asynchrone/), [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/) à [9.7](../rgesn/algorithmie/9-7_strategie-inference/) |
| [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr) | Explicit distinction between primary users and end beneficiaries, budget per screen and quantified progress path (71% → 80% compliance targeted), open source code by default. Its declaration is also compared with measurements and with its source code: budget exceeded by the map, map library loaded on the home page, expired tokens purged but not yet drafts | [1.1](../rgesn/strategie/1-1_evaluation-utilite/), [1.2](../rgesn/strategie/1-2_cibles-utilisatrices/), [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [1.6](../rgesn/strategie/1-6_collecte-donnees/), [1.8](../rgesn/strategie/1-8_efforts-open-source/), [4.9](../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) à [4.15](../rgesn/ux-ui/4-15_controle-usages/), [5.1](../rgesn/contenus/5-1_format-images/) à [5.8](../rgesn/contenus/5-8_archivage-suppression/), [6.1](../rgesn/frontend/6-1_poids-requetes-ecran/) à [6.7](../rgesn/frontend/6-7_domaine-unique/), [7.1](../rgesn/backend/7-1_cache-serveur/) à [7.4](../rgesn/backend/7-4_mecanisme-consensus/), [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.10](../rgesn/hebergement/8-10_decalage-asynchrone/), [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/) à [9.7](../rgesn/algorithmie/9-7_strategie-inference/) |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) | Precise technical budget (3 s, 750 KB, 30 requests), which its home page exceeds when measured. Many criteria are “Validation in progress”, with rare self-criticism (the YouTube integration to be called into question), and discrepancies in both directions: an active server cache that is not declared, a site still served over HTTP/1.1 | [1.1](../rgesn/strategie/1-1_evaluation-utilite/), [1.3](../rgesn/strategie/1-3_referent-ecoconception/), [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [1.6](../rgesn/strategie/1-6_collecte-donnees/), [2.4](../rgesn/specifications/2-4_anciennes-versions-os/), [2.6](../rgesn/specifications/2-6_revue-conception-code/), [2.8](../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/), [6.1](../rgesn/frontend/6-1_poids-requetes-ecran/) à [6.7](../rgesn/frontend/6-7_domaine-unique/), [7.1](../rgesn/backend/7-1_cache-serveur/) à [7.4](../rgesn/backend/7-4_mecanisme-consensus/), [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.10](../rgesn/hebergement/8-10_decalage-asynchrone/), [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/) à [9.7](../rgesn/algorithmie/9-7_strategie-inference/) |
| [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (ecology ministries) | Target users narrowed down from the design stage, quantified technical budget (2 MB/page, 120 requests), precise hardware profiles (OS version **and** year of the device). When measured, the budget is met but generous, and the SVG pictograms arrive uncompressed | [1.1](../rgesn/strategie/1-1_evaluation-utilite/), [1.2](../rgesn/strategie/1-2_cibles-utilisatrices/), [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [2.1](../rgesn/specifications/2-1_profils-materiels/), [6.1](../rgesn/frontend/6-1_poids-requetes-ecran/) à [6.3](../rgesn/frontend/6-3_compression-ressources/), [6.5](../rgesn/frontend/6-5_chargement-ressources/), [6.7](../rgesn/frontend/6-7_domaine-unique/), [7.1](../rgesn/backend/7-1_cache-serveur/), [8.6](../rgesn/hebergement/8-6_localisation/) |
| [Alt Impact](https://altimpact.fr/ecoconception-du-site/) (ADEME) | The most detailed test matrix (BrowserStack back to Windows XP, Raspberry Pi 3), measurement tools assessed at each sprint, and a poorly integrated third-party widget, the impactco2.fr calculator (66 requests, 2 MB), which makes two criteria fail at once | [1.1](../rgesn/strategie/1-1_evaluation-utilite/), [1.3](../rgesn/strategie/1-3_referent-ecoconception/), [1.5](../rgesn/strategie/1-5_objectifs-environnementaux/), [2.2](../rgesn/specifications/2-2_anciens-terminaux/), [2.4](../rgesn/specifications/2-4_anciennes-versions-os/), [2.9](../rgesn/specifications/2-9_composants-interface/), [2.10](../rgesn/specifications/2-10_services-tiers/), [3.2](../rgesn/architecture/3-2_architecture-elastique/), [3.3](../rgesn/architecture/3-3_evolution-protocoles/) |
| [Les e-novateurs](https://les-enovateurs.com/eco-conception) (non-profit media outlet) | Tests filmed on old devices and on the train, including in tunnels, EcoIndex score above 50 required for each release, move to open source held up by the clean-up of API keys and Git history | [1.3](../rgesn/strategie/1-3_referent-ecoconception/), [1.4](../rgesn/strategie/1-4_revue-ecoconception/), [1.6](../rgesn/strategie/1-6_collecte-donnees/), [1.8](../rgesn/strategie/1-8_efforts-open-source/), [2.2](../rgesn/specifications/2-2_anciens-terminaux/), [2.3](../rgesn/specifications/2-3_connexion-bas-debit/), [2.5](../rgesn/specifications/2-5_terminaux-affichage/), [2.6](../rgesn/specifications/2-6_revue-conception-code/), [2.7](../rgesn/specifications/2-7_maintenance-decommissionnement/), [2.10](../rgesn/specifications/2-10_services-tiers/), [3.2](../rgesn/architecture/3-2_architecture-elastique/) |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) (French Ministry of Culture) | AI service that does not train any model: cache of identical responses, quotas, token cap, estimated energy displayed for each response. Its votes are published as reusable datasets | [9.1](../rgesn/algorithmie/9-1_necessite-entrainement/), [9.3](../rgesn/algorithmie/9-3_quantite-entrainement/) à [9.7](../rgesn/algorithmie/9-7_strategie-inference/) |
| [Les entreprises s'engagent](https://lesentreprises-sengagent.gouv.fr/eco-conception) | Declaration based on version 1 of the RGESN: “no unnecessary tracking”, 5-year backward compatibility for browsers and devices | [1.6](../rgesn/strategie/1-6_collecte-donnees/), [2.2](../rgesn/specifications/2-2_anciens-terminaux/), [2.4](../rgesn/specifications/2-4_anciennes-versions-os/) |
| [Territoires en Transitions](https://beta.gouv.fr/startups/territoires-en-transitions.html) (beta.gouv.fr / ADEME) | Ecodesign review integrated at the end of each sprint (every 2 weeks) rather than an isolated one-off audit; 51% less uploaded volume over 4 years by compressing PDFs | [1.4](../rgesn/strategie/1-4_revue-ecoconception/), [4.11](../rgesn/ux-ui/4-11_poids-formats-fichiers/) |
| [SNE](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/) (French national registration system for social housing applications) | Decommissioning of a module that had been diverted from its intended use, as part of an RGESN trial supported by the INR | [1.1](../rgesn/strategie/1-1_evaluation-utilite/), [2.7](../rgesn/specifications/2-7_maintenance-decommissionnement/) |
| [Digital4Better](https://digital4better.com/actualites/retour-d-experience-l-ecoconception-d-un-site-web-appliquee...a-nous-saison-1-episode-1/) | Reduction of the functional scope, with a direct measured impact on the carbon footprint, workload and schedule | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) |
| [Extia / Vamos](https://www.extia-group.com/fr-fr/blog/audit-d-ecoconception-d-un-service-numerique-existant-l-exemple-de-vamos-1) | One-off ecodesign audit of an **existing** service, rather than a case study on a new project — useful as a starting point, not enough on its own over time | [1.4](../rgesn/strategie/1-4_revue-ecoconception/) |
| [Orange](https://www.sofrecom.com/en/news-insights/driving-an-eco-design-approach-feedback-and-key-success-factors.html) (Sofrecom) | Structuring of an ecodesign approach across a large group: 8 months of work, 60 to 80 participants | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) |
| [Network of ministerial supervisors](https://acteurspublics.fr/articles/numerique-ecoresponsable-la-voie-reste-a-baliser-dans-les-ministeres/) (MiNumEco) | Uneven implementation of the supervisor role from one ministry to another; measured effect at the Ministry of Culture (projects reduced from 40 to 15 per year) | [1.3](../rgesn/strategie/1-3_referent-ecoconception/) |

{{% /tab %}}

{{% tab tabName="Obsolescence and closed hardware" id="Obsolescence et matériel fermé" %}}

| Case | What it illustrates | RGESN factsheets |
|---|---|---|
| Revolv (bought by Google/Nest) | Home automation hub sold with a promise of “lifetime” use, made inert overnight by the shutdown of the servers (2016) | [1.10](../rgesn/strategie/1-10_api-materiel/) |
| Insteon | Cloud servers shut down without notice, despite hardware investments of several hundred to several thousand dollars per household | [1.10](../rgesn/strategie/1-10_api-materiel/) |
| Wink | Switch to a paid monthly subscription to keep access to features (including the API) that were previously free | [1.10](../rgesn/strategie/1-10_api-materiel/) |
| HP Reverb G2 (VR headset) | Windows Mixed Reality portal removed by Microsoft (Windows 11 24H2), making the headset unusable except with an unofficial driver (Oasis, Nvidia GPUs only) | [1.10](../rgesn/strategie/1-10_api-materiel/) |
| Sonos “Recycle Mode” | Attempt (withdrawn after a public outcry and an apology from the CEO) to make working speakers unusable to encourage people to buy new ones | [1.10](../rgesn/strategie/1-10_api-materiel/) |

{{% /tab %}}

{{% tab tabName="Lifespan and open source" id="Durée de vie et open source" %}}

| Case | What it illustrates | RGESN factsheets |
|---|---|---|
| Fairphone 2 and [Murena](https://murena.com/) / **/e/OS** | Fairphone itself ported its Fairphone 2 (2015) to Android 9, without help from the chip manufacturer, thanks to Android's open code; free systems such as /e/OS, sold with support by Murena, likewise extend the life of smartphones | [1.8](../rgesn/strategie/1-8_efforts-open-source/) |
| [Fairphone](https://www.fairphone.com/software-longevity), Google and Samsung | Fairphone exceeds its own update commitments (7 years for the Fairphone 3, 8 to 10 years targeted for the Fairphone 5); Google and Samsung moved to 7 years in 2023-2024, with no established cause-and-effect link | [3.4](../rgesn/architecture/3-4_mises-a-jour-correctives/) |
| ATF (social and solidarity economy) | Testimonial: “on an old Core 2 Duo, Windows no longer runs, and it works very well under Linux” | [1.8](../rgesn/strategie/1-8_efforts-open-source/) |
| Fréco / Electrocycle | 100% of the popular computers from 2004 to 2015 remain usable and up to date with a free OS, compared with 0% with Windows 10 | [1.8](../rgesn/strategie/1-8_efforts-open-source/) |
| Ordi3.0 (reuse network) | 300,000 computers refurbished per year; one machine maintained for up to 18 years thanks to a free system | [1.8](../rgesn/strategie/1-8_efforts-open-source/) |
| [Emmabuntüs](https://emmabuntus.org/) | GNU/Linux distribution designed to make it easier for non-profits to refurbish used computers | [1.8](../rgesn/strategie/1-8_efforts-open-source/) |
| Tasmota / Home Assistant | Free firmware and hub that survive the shutdown of proprietary cloud services (Tuya, SmartLife) | [1.10](../rgesn/strategie/1-10_api-materiel/) |

{{% /tab %}}

{{% tab tabName="Rebound effects and utility" id="Effets rebond et utilité" %}}

| Case | What it illustrates | RGESN factsheets |
|---|---|---|
| Airbnb | Rebound effect: user-friendly interface and competitive offers, but contributes to the housing crisis in major cities | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) |
| Thomas 2019 / Cast Software / Standish Group | 50 to 80% of software features are never or rarely used, despite the environmental impact of producing them | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) |
| Google vs Yahoo! (home pages) | An uncluttered home page (Google) versus an overloaded one (the historical Yahoo!): interface sufficiency stems from a clear understanding of the real need | [1.2](../rgesn/strategie/1-2_cibles-utilisatrices/) |
| [RWEB 0111](https://rweb.greenit.fr/fr/fiches/RWEB_0111-limiter-les-outils-d-analytics-et-les-donnees-collectees) (anti-pattern) | Several competing analytics tools coexisting on the same service, added by different teams without consultation or clean-up | [1.6](../rgesn/strategie/1-6_collecte-donnees/) |
| Short food supply chains, Chalkboard Education, M-Pedigree, eCall | Four historical examples of digital services with high social utility, beyond the environmental issue alone | [1.1](../rgesn/strategie/1-1_evaluation-utilite/) |

{{% /tab %}}

{{% tab tabName="Architecture and backend" id="Architecture et backend" %}}

| Case | What it illustrates | RGESN factsheets |
|---|---|---|
| [Instant Coding, episode 12](https://www.youtube.com/watch?v=uEp7hPIRBC0) (public website for professionals) | A 3 MB interactive map loaded only on demand, production switched off from 10 pm to 7 am on Scalingo, and 8 months without a preproduction environment thanks to error tracking and temporary environments | [2.9](../rgesn/specifications/2-9_composants-interface/), [3.2](../rgesn/architecture/3-2_architecture-elastique/), [3.7](../rgesn/architecture/3-7_environnements-developpement-test/) |
| [Davidson](https://www.davidson.fr/blog/on-a-reussi-a-mesurer-une-pratique-deco-conception) | The same application as a PHP monolith then as Rust microservices: less energy with Rust, more network traffic with microservices, and the question of the carbon return on investment of a rewrite | [3.1](../rgesn/architecture/3-1_architecture-composants/) |
| [OCTO Technology / C'Bilan](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique) | LCA of three cumulative scenarios: −20% impacts by making containers lighter, −35% without preproduction, −80% by sharing the database with 4 other services | [3.2](../rgesn/architecture/3-2_architecture-elastique/) |
| Ethereum | Switch to proof of stake (2022 Merge) after almost two years of running in parallel: a change of consensus mechanism is possible, but costly | [7.4](../rgesn/backend/7-4_mecanisme-consensus/) |

{{% /tab %}}

{{% tab tabName="Interfaces, media and documents" id="Interfaces, médias et documents" %}}

| Case | What it illustrates | RGESN factsheets |
|---|---|---|
| [DSFR](https://www.systeme-de-design.gouv.fr/) (French State design system) | The design system plans to apply the RGESN component by component, with one variable font instead of 3 or 4 files. When poorly integrated, it is heavy: two versions of its JavaScript at SPOTE, an icon stylesheet of which 0.2% is used on the RGESN site | [2.9](../rgesn/specifications/2-9_composants-interface/), [6.5](../rgesn/frontend/6-5_chargement-ressources/) |
| [Designers Éthiques](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-7-forms) (contact form) | WordPress form replaced with a simple email address: no more failed submissions, and spam down from around ten a day to a few a week | [4.10](../rgesn/ux-ui/4-10_format-saisie/) |
| [European Commission](https://ec.europa.eu/commission/presscorner/detail/en/ip_23_418) | Check of 399 online shops in 2023: 148 with at least one manipulative interface, including 42 with fake countdown timers | [4.14](../rgesn/ux-ui/4-14_dark-patterns/) |
| [Netflix](https://help.netflix.com/en/node/87) | From 0.3 to 7 GB per hour depending on quality, with an “Auto” default setting; the AV1 codec for around 30% of viewing, with a third less bandwidth and an H.264 fallback | [5.3](../rgesn/contenus/5-3_definition-videos/), [5.4](../rgesn/contenus/5-4_compression-videos/) |
| [PeerTube](https://joinpeertube.org/) (Framatube, peertube.fr) | “Audio-only” mode disabled by default and unevenly offered across instances, sound re-encoded in stereo at the original bitrate, retention periods adjustable by type of data | [5.5](../rgesn/contenus/5-5_ecoute-seule/), [5.6](../rgesn/contenus/5-6_compression-audio/), [5.8](../rgesn/contenus/5-8_archivage-suppression/) |
| Radio France (France Inter podcast) | A spoken column encoded in stereo AAC at 192 kbit/s, i.e. 1.46 MB per minute: four times more than in mono at 48 kbit/s | [5.6](../rgesn/contenus/5-6_compression-audio/) |
| The RGESN PDF | The framework itself: 11 full-page images account for more than half of its 4.18 MB, and the triangle on the chapter pages would fit into 420 bytes as an SVG | [5.7](../rgesn/contenus/5-7_format-documents/) |

{{% /tab %}}

{{% tab tabName="Websites observed" id="Sites web observés" %}}

| Case | What it illustrates | RGESN factsheets |
|---|---|---|
| [Niji](https://www.niji.fr/en/) | An “éco+ mode” that can be enabled in one click, which replaces photos with SVG illustrations; photos in AVIF, WebP and JPEG, each in two widths | [4.15](../rgesn/ux-ui/4-15_controle-usages/), [5.1](../rgesn/contenus/5-1_format-images/), [5.2](../rgesn/contenus/5-2_compression-images/) |
| [Low-tech Lab](https://lowtechlab.org/en/news-blog) | Images hidden by default on the news page and downloaded only on demand; WebP with a PNG fallback | [4.15](../rgesn/ux-ui/4-15_controle-usages/), [5.1](../rgesn/contenus/5-1_format-images/) |
| [Low-tech Magazine](https://solar.lowtechmagazine.com/2018/09/how-to-build-a-low-tech-website/) | Static site with no JavaScript framework, logo, video or cookies, hosted on a solar-powered server whose availability follows the sunshine | [1.9](../rgesn/strategie/1-9_technologies-standard/) |
| [RGESN site](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) | The framework's official site, measured: files kept in cache for only 10 minutes, images larger than their display size, DSFR icon stylesheet of which 0.2% is used | [6.2](../rgesn/frontend/6-2_cache-navigateur/) à [6.5](../rgesn/frontend/6-5_chargement-ressources/), [6.7](../rgesn/frontend/6-7_domaine-unique/), [7.1](../rgesn/backend/7-1_cache-serveur/), [8.6](../rgesn/hebergement/8-6_localisation/) |
| [Prix des carburants](https://www.prix-carburants.gouv.fr/) (French fuel price site) | Geolocation offered as an option, never triggered on opening, and other sensors disabled by the `Permissions-Policy` header | [6.6](../rgesn/frontend/6-6_capteurs-terminaux/) |
| [cartes.gouv.fr](https://cartes.gouv.fr/explorer-les-cartes/) and [France services](https://www.france-services.gouv.fr/) | Geolocation offered without being triggered on opening, but without a `Permissions-Policy` header | [6.6](../rgesn/frontend/6-6_capteurs-terminaux/) |

{{% /tab %}}

{{% tab tabName="Hosting" id="Hébergement" %}}

| Case | What it illustrates | RGESN factsheets |
|---|---|---|
| [Scalingo](https://doc.scalingo.com/compliance/rgesn), on Outscale (DiaLog's hosting) | An RGESN page by the hosting provider dated May 2023: average PUE of 1.64 in 2021, WUE not monitored, “green energy” contract not detailed. An up-to-date page would save each customer from having to investigate | [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.7](../rgesn/hebergement/8-7_chaleur-fatale/) |
| Ecritel (hosting for the Musée d'arts de Nantes) | A hosting provider without its own data centre: PUE and WUE to be requested from its suppliers, “100% renewable” electricity without proof, cold aisles cited for waste heat although they relate to PUE | [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.7](../rgesn/hebergement/8-7_chaleur-fatale/) |
| The ministry's ECO hosting (FACE) | A shared internal offering: virtual machines without elasticity, participation in the European Code of Conduct in progress, electricity that is 93% low-carbon but 28% renewable, identical redundancy for all services | [3.2](../rgesn/architecture/3-2_architecture-elastique/), [8.1](../rgesn/hebergement/8-1_demarche-hebergeur/) à [8.7](../rgesn/hebergement/8-7_chaleur-fatale/), [8.9](../rgesn/hebergement/8-9_duplication-donnees/) |
| GitHub Pages (RGESN site) | A platform that cannot be configured: 10 minutes of cache for all files and gzip only, but a CDN that serves the pages from Paris | [6.2](../rgesn/frontend/6-2_cache-navigateur/), [6.3](../rgesn/frontend/6-3_compression-ressources/), [7.1](../rgesn/backend/7-1_cache-serveur/), [8.6](../rgesn/hebergement/8-6_localisation/) |
| GitHub Actions (DiaLog's scheduled tasks) | The import of traffic orders, each working day, runs on a server whose location is neither chosen nor declared, at 5:15 pm in winter, one of the most carbon-intensive hours | [8.6](../rgesn/hebergement/8-6_localisation/), [8.10](../rgesn/hebergement/8-10_decalage-asynchrone/) |

{{% /tab %}}

{{< /tabs >}}
