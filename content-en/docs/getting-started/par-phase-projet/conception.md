---
weight: 200
title: "Design: RGESN criteria"
linkTitle: "Design"
description: "The RGESN criteria to apply during the design phase of a digital project."
icon: "draw"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

The RGESN assigns 69 of its 78 criteria to the **design** phase: this is where the architecture, interface, content and hosting are decided. They are grouped below by family. Criteria 1.3, 1.4 and 1.8 apply to all phases. Many are then put into practice during [implementation](../implementation/) and checked during the [run](../run/) phase.

## 1. Strategy

| Criterion | Roles concerned | What to do |
|---|---|---|
| [1.3](../../../rgesn/strategie/1-3_referent-ecoconception/) — Ecodesign supervisor | Project leader, CSR/digital sustainability manager | Check that the ecodesign supervisor is involved in the technical decisions of this phase. |
| [1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) — Ecodesign review | CSR/digital sustainability manager, IT Manager, Developer | Include reducing environmental impact as a design review criterion. |
| [1.6](../../../rgesn/strategie/1-6_collecte-donnees/) — Data collection | Data Scientist, Chief legal officer | Only collect the data strictly necessary for the service to work. |
| [1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/) — Encryption level | IT security expert, Data protection manager | Size encryption to exactly the level of security required, neither under- nor oversized. |
| [1.8](../../../rgesn/strategie/1-8_efforts-open-source/) — Open source efforts | Project leader, Development manager, Chief legal officer | Choose a suitable open source licence before the code is already written. |
| [1.9](../../../rgesn/strategie/1-9_technologies-standard/) — Standard and interoperable technologies | IT Manager, Developer | Prefer standard and interoperable technologies to proprietary or closed solutions. |
| [1.10](../../../rgesn/strategie/1-10_api-materiel/) — Open APIs for hardware | IT Manager, Developer, Systems architect | Design documented and open APIs for any hardware controlled by the service. |

## 2. Specifications

| Criterion | Roles concerned | What to do |
|---|---|---|
| [2.2](../../../rgesn/specifications/2-2_anciens-terminaux/) — Older device models | IT Manager, CSR/digital sustainability manager, Developer | Test critical features on an old device: 7-year-old equipment for a native application, a device with a 10-year-old processor for a web service. |
| [2.3](../../../rgesn/specifications/2-3_connexion-bas-debit/) — Low-speed or offline connection | IT Manager, CSR/digital sustainability manager, Developer | Test the service on 3G and at 512 kbit/s, and provide an offline mode when possible. |
| [2.4](../../../rgesn/specifications/2-4_anciennes-versions-os/) — Older OS and browser versions | IT Manager, CSR/digital sustainability manager, Developer | Make critical journeys work on 2-year-old browsers and 5-year-old operating systems. |
| [2.5](../../../rgesn/specifications/2-5_terminaux-affichage/) — Display devices | Developer, IT Manager, Designer | Implement a mobile-first responsive design rather than duplicating the interface for each device. |
| [2.6](../../../rgesn/specifications/2-6_revue-conception-code/) — Design and code review | Software architect, Developer, CSR/digital sustainability manager | Include reducing the impacts of each feature among the objectives of design and code reviews. |
| [2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) — Suppliers and environmental impacts | Partnership manager, CSR/digital sustainability manager, Project leader | Require suppliers to have a documented approach to reducing their impacts, in purchasing and contracts. |
| [2.9](../../../rgesn/specifications/2-9_composants-interface/) — Off-the-shelf interface components | Designer, Developer, IT Manager | Assess the weight of interface component libraries, and only load the elements used. |
| [2.10](../../../rgesn/specifications/2-10_services-tiers/) — Third-party services | Partnership manager, Software architect, CSR/digital sustainability manager | Assess the impact of third-party services (video, map, audience measurement…) before integrating them, and check their approach (criteria 1.4 and 1.5). |

## 3. Architecture

| Criterion | Roles concerned | What to do |
|---|---|---|
| [3.1](../../../rgesn/architecture/3-1_architecture-composants/) — Ecodesigned architecture, resources and components | Systems architect, Developer, CSR/digital sustainability manager | Choose frameworks and components by comparing their footprint, and document this choice in the declaration. |
| [3.2](../../../rgesn/architecture/3-2_architecture-elastique/) — Elastic architecture and resource adaptation | Systems architect, Developer, CSR/digital sustainability manager | Automatically adapt resources to the actual load: scaling, shutdown when not in use. |
| [3.3](../../../rgesn/architecture/3-3_evolution-protocoles/) — Evolution of protocols | Systems architect, Developer, CSR/digital sustainability manager | Support recent protocols (HTTPS with TLS 1.3, HTTP/2 or HTTP/3, IPv6) and be able to change them without a redesign. |
| [3.4](../../../rgesn/architecture/3-4_mises-a-jour-correctives/) — Corrective updates for equipment | Project leader, Software architect, CSR/digital sustainability manager | Guarantee corrective updates throughout the planned lifespan of the equipment and software linked to the service. |
| [3.5](../../../rgesn/architecture/3-5_dissociation-mises-a-jour/) — Separating patch and feature updates | Software architect, Project leader, Quality control manager | Deliver patches separately from new features, so that users can secure their device without weighing it down. |
| [3.6](../../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) — Incremental updates | Software architect, Project leader, Quality control manager, CSR/digital sustainability manager | Distribute incremental updates rather than replacing all the code with each version. |
| [3.7](../../../rgesn/architecture/3-7_environnements-developpement-test/) — Optimising development, preproduction and test environments | Systems architect, Software architect, CSR/digital sustainability manager | Size development, preproduction and test environments according to need, and switch them off when they are not in use. |

## 4. UX/UI

| Criterion | Roles concerned | What to do |
|---|---|---|
| [4.1](../../../rgesn/ux-ui/4-1_lecture-automatique/) — Disabling autoplay | Developer, UX/UI designer, Quality control manager | Disable autoplay for videos, sounds and animations. |
| [4.2](../../../rgesn/ux-ui/4-2_defilement-infini/) — No infinite scroll | Developer, Designer, UX/UI designer | Replace infinite scroll with pagination or a “see more” button. |
| [4.3](../../../rgesn/ux-ui/4-3_parcours-navigation/) — Optimised clickstream | Developer, UX/UI designer, Quality control manager | Shorten the journey for each main feature, based on user tests and usage statistics. |
| [4.4](../../../rgesn/ux-ui/4-4_activation-service-tiers/) — User's choice to enable a third-party service | Developer, Quality control manager, Data protection manager | Only load a third-party service (video, map, social media…) after an action by the user. |
| [4.5](../../../rgesn/ux-ui/4-5_composants-natifs/) — Native functional components | Developer, Software architect | Prefer the native components of the browser, system or language to added libraries. |
| [4.6](../../../rgesn/ux-ui/4-6_contenu-porteur-information/) — Informative video, audio and animated content | Developer, Designer | Only keep videos, sounds and animations that convey information. |
| [4.7](../../../rgesn/ux-ui/4-7_choix-sobre-format/) — Choice of the leanest format | Developer, Designer, Quality control manager | Choose the leanest format that meets the need: text rather than an image, an image rather than a video. |
| [4.8](../../../rgesn/ux-ui/4-8_polices-caracteres/) — Limiting downloaded fonts | Developer, Software architect | Limit the number of fonts downloaded, or use system fonts. |
| [4.9](../../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) — Limiting server requests during user input | Developer, Software architect | Limit the requests sent during input (autocomplete, checks): delay, minimum number of characters. |
| [4.10](../../../rgesn/ux-ui/4-10_format-saisie/) — Information about the expected input format | UX/UI designer, Developer | State the expected input format, and check the form in the browser before sending it. |
| [4.11](../../../rgesn/ux-ui/4-11_poids-formats-fichiers/) — Information on expected file size and formats | UX/UI designer, Developer, Software architect | State the size and file formats accepted before the transfer, and check them in the browser. |
| [4.12](../../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) — Information on features with a high environmental impact | UX/UI designer, Developer, Software architect, CSR/digital sustainability manager | Tell users, before use, about features with a high environmental impact. |
| [4.13](../../../rgesn/ux-ui/4-13_notifications/) — Limiting notifications | UX/UI designer, Developer | Limit notifications to what is necessary, and let users disable them. |
| [4.14](../../../rgesn/ux-ui/4-14_dark-patterns/) — No manipulative techniques (dark patterns) | UX/UI designer, Developer, Marketing manager | Remove manipulative techniques that encourage people to consume more: chained playback, reminders, fake countdowns. |
| [4.15](../../../rgesn/ux-ui/4-15_controle-usages/) — Control of usage and lean mode | UX/UI designer, Developer, CSR/digital sustainability manager | Give users a way to monitor and reduce their usage, for example a lean mode. |

## 5. Content

| Criterion | Roles concerned | What to do |
|---|---|---|
| [5.1](../../../rgesn/contenus/5-1_format-images/) — File format suited to each image | Developer, Software architect | Choose the right format for each image: SVG for vector illustrations, AVIF or WebP for photos. |
| [5.2](../../../rgesn/contenus/5-2_compression-images/) — Compression level suited to each image | Developer, Software architect | Set the compression of each image according to its content and display context. |
| [5.3](../../../rgesn/contenus/5-3_definition-videos/) — Video definition suited to the content and the device | Developer, Software architect, Project leader | Adapt the definition of each video to its content and to the device that plays it. |
| [5.4](../../../rgesn/contenus/5-4_compression-videos/) — Efficient and suitable video compression | Developer, Software architect | Encode videos at a variable bitrate with an efficient codec (AV1, VP9 or HEVC), with H.264 as a fallback. |
| [5.5](../../../rgesn/contenus/5-5_ecoute-seule/) — “Audio-only” mode for videos | Developer, IT Manager | Offer an “audio-only” mode that only downloads the soundtrack. |
| [5.6](../../../rgesn/contenus/5-6_compression-audio/) — Suitable audio compression | Developer, IT Manager | Compress audio content according to its nature: speech or music. |
| [5.7](../../../rgesn/contenus/5-7_format-documents/) — File format suited to each document | Developer, IT Manager | Choose the format suited to the use of each document (HTML for reading online), and compress it without losing its accessibility. |
| [5.8](../../../rgesn/contenus/5-8_archivage-suppression/) — Archiving and deleting obsolete content | Software architect, Data Scientist, IT security manager, Chief legal officer | Define a strategy for archiving and deleting obsolete content, automatically or manually. |

## 6. Frontend

| Criterion | Roles concerned | What to do |
|---|---|---|
| [6.1](../../../rgesn/frontend/6-1_poids-requetes-ecran/) — Maximum weight and request limit per screen | Developer, UX/UI designer, Product manager | Set a weight and request budget per screen, and check it with each version. |
| [6.2](../../../rgesn/frontend/6-2_cache-navigateur/) — User-side caching | Systems administrator, Developer, Software architect | Cache in the browser all the content that the service controls. |
| [6.3](../../../rgesn/frontend/6-3_compression-ressources/) — Compression of transferred resources | Developer, Systems administrator, Software architect | Compress the text resources transferred (gzip, Brotli). |
| [6.4](../../../rgesn/frontend/6-4_dimensions-images/) — Image dimensions suited to the display | Developer, UX/UI designer | Serve images at their display dimensions, with several sizes depending on the screen. |
| [6.5](../../../rgesn/frontend/6-5_chargement-ressources/) — Loading only useful resources | Developer, UX/UI designer | Only load the resources needed by the feature displayed, and defer the others. |
| [6.6](../../../rgesn/frontend/6-6_capteurs-terminaux/) — Use of sensors limited to the needs of the service | Developer, UX/UI designer | Only use sensors (geolocation, camera, accelerometer…) when and as often as the service needs them. |
| [6.7](../../../rgesn/frontend/6-7_domaine-unique/) — Static resources on a single domain | Systems administrator, Developer, Software architect | Serve static resources from the service's domain rather than from several third-party domains. |

## 7. Backend

| Criterion | Roles concerned | What to do |
|---|---|---|
| [7.1](../../../rgesn/backend/7-1_cache-serveur/) — Server cache for the most popular data | Systems administrator, Developer, Software architect | Cache the most requested data on the server side. |
| [7.2](../../../rgesn/backend/7-2_durees-conservation/) — Data retention periods | Systems administrator, Developer, Product manager, Software architect | Set a retention period for each type of data, then delete or archive them. |
| [7.3](../../../rgesn/backend/7-3_traitement-arriere-plan/) — Information about processing in progress | Developer, Product manager | Inform users about a process running in the background, so that they do not start it again. |
| [7.4](../../../rgesn/backend/7-4_mecanisme-consensus/) — Resource-efficient consensus mechanism | Developer, Systems administrator, Software architect | For a blockchain, choose a resource-efficient consensus mechanism rather than proof of work. |

## 8. Hosting

| Criterion | Roles concerned | What to do |
|---|---|---|
| [8.1](../../../rgesn/hebergement/8-1_demarche-hebergeur/) — Hosting provider committed to reducing its footprint | Web hosting manager, CSR/digital sustainability manager, Purchasing manager, Systems administrator | Choose a hosting provider that publishes its environmental indicators and commits to reducing them. |
| [8.2](../../../rgesn/hebergement/8-2_gestion-equipements/) — Sustainable management of the hosting provider's equipment | Web hosting manager, CSR/digital sustainability manager, Purchasing manager | Check that the hosting provider has a sustainable management policy for its equipment: lifespan, reuse, end of life. |
| [8.3](../../../rgesn/hebergement/8-3_pue/) — Hosting PUE | Web hosting manager, CSR/digital sustainability manager, Purchasing manager | Choose a hosting solution whose real-world PUE is less than 1.5. |
| [8.4](../../../rgesn/hebergement/8-4_wue/) — Hosting WUE | Web hosting manager, CSR/digital sustainability manager, Purchasing manager | Choose a hosting solution that monitors and reduces its water consumption (WUE, target of 0.4 L/kWh). |
| [8.5](../../../rgesn/hebergement/8-5_electricite-renouvelable/) — Electricity from renewable sources | Web hosting manager, CSR/digital sustainability manager, Purchasing manager | Check that the hosting provider's electricity is documented and mostly renewable, with supporting documents. |
| [8.6](../../../rgesn/hebergement/8-6_localisation/) — Hosting location | Web hosting manager, CSR/digital sustainability manager, Logistics manager | Host the service in a country whose electricity emits less than 100 g CO2e/kWh, consistent with the location of its users. |
| [8.7](../../../rgesn/hebergement/8-7_chaleur-fatale/) — Management of the heat produced by servers | Web hosting manager, CSR/digital sustainability manager | Prefer a hosting provider that recovers the heat from its servers, or whose real-world PUE is less than 1.3. |
| [8.8](../../../rgesn/hebergement/8-8_donnees-chaudes-froides/) — Hot and cold data hosted separately | Web hosting manager, CSR/digital sustainability manager, Database architect | Above 10 TB, separate current data from archives and backups, on cold storage. |
| [8.9](../../../rgesn/hebergement/8-9_duplication-donnees/) — Data duplication according to need | Web hosting manager, Storage engineer, IT security manager, Systems architect/engineer | Only duplicate data according to a service level (SLA) suited to the need. |
| [8.10](../../../rgesn/hebergement/8-10_decalage-asynchrone/) — Asynchronous computing and transfers at the right time | Programming manager, Software architect, CSR/digital sustainability manager | Shift asynchronous computing and transfers to the hours when electricity is least carbon-intensive and networks are least busy. |

## 9. Algorithms

| Criterion | Roles concerned | What to do |
|---|---|---|
| [9.2](../../../rgesn/algorithmie/9-2_methode-apprentissage/) — The leanest learning method | Project leader, Data Scientist, Software architect, CSR/digital sustainability manager | Choose the least complex learning method that is sufficient for the actual use. |
| [9.3](../../../rgesn/algorithmie/9-3_quantite-entrainement/) — Limiting the amount of training | Project leader, Data Scientist, Software architect, CSR/digital sustainability manager | Limit the amount of training, starting if possible from a pre-trained model. |
| [9.4](../../../rgesn/algorithmie/9-4_donnees-apprentissage/) — Training data limited to what is necessary | Data Scientist, Software architect, CSR/digital sustainability manager, Data protection manager, Developer | Limit training data to what is strictly necessary. |
| [9.5](../../../rgesn/algorithmie/9-5_frequence-reentrainement/) — Model retraining frequency | Project leader, Data Scientist, Product marketing manager | Retrain models as often as the need justifies, not out of habit. |
| [9.6](../../../rgesn/algorithmie/9-6_compression-modeles/) — Model compression | Data Scientist, Software architect, CSR/digital sustainability manager | Compress models: quantisation, pruning, distillation. |
| [9.7](../../../rgesn/algorithmie/9-7_strategie-inference/) — Lean inference strategy | Project leader, Data Scientist, Developer | Optimise inference: the smallest model that is sufficient, response cache. |

---

See the page [Design: tools](../../../outils/par-phase-projet/conception/) for practical tools to use at this stage.
