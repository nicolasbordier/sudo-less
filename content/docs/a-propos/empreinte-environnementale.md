---
weight: 320
title: "Empreinte environnementale du site"
description: "Empreinte environnementale de sudo-less.dev : méthode, résultats par lecture et par an, hypothèses, limites, objectifs de réduction et budget par page."
icon: "footprint"
date: "2026-11-01T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
draft: false
toc: true
---

Cette page détaille l'empreinte environnementale de **sudo-less.dev**, ses objectifs et son budget par page. Elle complète la [déclaration d'écoconception](../declaration-ecoconception/), pour les critères 1.5, 4.15 et 6.1.

## Méthode

Évaluée le 1er novembre 2026 et mise à jour le 29 décembre 2026, pour le critère 1.5. C'est une évaluation simplifiée, pas une analyse de cycle de vie complète : elle repose sur des données génériques, y compris pour l'hébergement. Elle suit le [RCP d'un service numérique](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) de l'ADEME (version 2, juin 2026), relu le 12 décembre 2026 sans changer les calculs. La part d'un terminal est attribuée au temps d'utilisation, celle du réseau au volume de données transférées : ce sont des règles de second rang du RCP, justifiées dans les [limites](#limites). Les impacts de fabrication des terminaux viennent de la Base IMPACTS de l'ADEME, via l'[API de Boavizta](https://api.boavizta.org/) 3.0.0, et non des déclarations des fabricants, dont les périmètres diffèrent. Les durées de vie, les consommations et le réseau viennent de l'[étude ADEME-Arcep](https://www.arcep.fr/uploads/tx_gspublication/etude-numerique-environnement-ademe-arcep-volet02-synthese_janv2022.pdf) de 2022. Le script [`scripts/estimate-footprint.py`](https://github.com/nicolasbordier/sudo-less/blob/main/scripts/estimate-footprint.py) refait tout le calcul.

**Unité fonctionnelle : lire une fiche RGESN en entier**, en France, sur un ordinateur portable relié à une box ou sur un smartphone en 4G. Une fiche se lit en 7,6 minutes en moyenne (78 fiches en français, temps de lecture affiché sous leur titre). Le calcul compte 100 Ko transférés : le [budget par page](#budget-par-page).

## Par lecture d'une fiche

| Par lecture d'une fiche | Ordinateur portable | Smartphone |
|---|---:|---:|
| Émissions de gaz à effet de serre | 1,8 g CO2e | 1,6 g CO2e |
| Énergie primaire | 39 kJ | 24 kJ |
| Ressources abiotiques (minéraux et métaux) | 83 µg Sb éq. | 39 µg Sb éq. |
| Eau bleue, pour l'électricité seulement | 1,3 mL | 0,19 mL |

La fabrication du terminal fait 96 % des émissions d'une lecture sur ordinateur portable, et 99 % sur smartphone. Le reste vient presque entièrement de l'électricité du terminal : le réseau compte pour moins de 0,1 %, l'hébergement pour moins de 0,01 %. L'empreinte d'une lecture dépend donc de sa durée, pas du poids de la page. Une fiche de 10 minutes, la plus longue autorisée, émet 2,4 g CO2e sur ordinateur portable. Chaque fiche affiche l'empreinte de sa lecture sous son titre, à côté de son temps de lecture : 0,23 g CO2e par minute, la moyenne de l'ordinateur portable et du smartphone (critère 4.15).

## Projection annuelle

Les visites ne sont suivies que depuis le 1er janvier 2027 ([statistiques de visite](../declaration-ecoconception/#statistiques-de-visite)) : la projection prend pour hypothèse 10 000 lectures de fiche par an, à remplacer par une valeur observée à la revue d'octobre 2027.

| Par an | Gaz à effet de serre | Énergie primaire | Ressources abiotiques | Eau, électricité seule |
|---|---:|---:|---:|---:|
| 10 000 lectures, toutes sur ordinateur portable | 18 kg CO2e | 390 MJ | 827 mg Sb éq. | 13 L |
| 10 000 lectures, toutes sur smartphone | 16 kg CO2e | 237 MJ | 394 mg Sb éq. | 1,9 L |
| Construction et publication du site : 153 publications en 12 mois, depuis le 1er juillet 2026 | 0,027 kg CO2e | 0,7 MJ | 0,12 mg Sb éq. | Non évaluée |

Selon la part des smartphones, le site émettrait donc de 16 à 18 kg CO2e par an, environ 4 % de l'empreinte numérique annuelle d'un habitant en France (434 kg CO2e en 2022, selon la [mise à jour de l'étude ADEME-Arcep](https://ecoresponsable.numerique.gouv.fr/docs/2024/etude-ademe-impacts-environnementaux-numerique.pdf) publiée en janvier 2025). Les publications en représentent moins de 0,2 %. Une publication sur GitHub Actions dure 193 secondes et émet 0,29 g CO2e, 8,0 kJ et 1,3 µg Sb éq. La vérification du budget par page en occupe 143 secondes. Ces valeurs, relevées le 29 décembre 2026, avant le changement d'hébergeur, sont la moyenne des quatre publications du site dans ses quatre langues : elles ont duré de 182 à 207 secondes (voir les [objectifs](#objectifs)).

## Hypothèses

| Élément | Hypothèse | Source |
|---|---|---|
| Ordinateur portable | 181 kg CO2e à la fabrication, 5 ans de vie, 29,1 kWh par an | Base IMPACTS de l'ADEME via l'API Boavizta, ADEME-Arcep |
| Smartphone | 84 kg CO2e à la fabrication, 2,5 ans de vie, 3,9 kWh par an | Base IMPACTS de l'ADEME via l'API Boavizta, ADEME-Arcep |
| Utilisation d'un terminal | 7,2 heures par jour. Une lecture reçoit une part de la fabrication et de la consommation au prorata de sa durée. | Boavizta (valeur par défaut), RCP de l'ADEME (critère de temps) |
| Électricité en France | Par kWh : 46 g CO2e, pour le mix moyen consommé en 2025, que le RCP impose, amont des combustibles et construction des centrales compris ; 11,3 MJ d'énergie primaire ; 0,9 L d'eau, soit l'eau du refroidissement des centrales (12 % des 4,1 milliards de m³ d'eau douce consommés chaque année en France) rapportée aux 542 TWh produits par an de 2010 à 2018 | Base Empreinte de l'ADEME, [reprise par Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone) (GES) ; Boavizta (énergie primaire) ; [SDES](https://www.statistiques.developpement-durable.gouv.fr/leau-en-france-ressource-et-utilisation-synthese-des-connaissances-en-2021) et RTE (eau) |
| Réseau | 0,034 kWh par Go sur le réseau fixe, hors box ; 0,24 kWh par Go sur le réseau mobile | ADEME-Arcep |
| Hébergement | Borne haute : un serveur entier, occupé à envoyer la page à 1 Gbit/s | Boavizta (serveur par défaut) |
| Construction | Machine GitHub Actions de 4 processeurs et 16 Go de mémoire, chargée à moitié, aux États-Unis | Boavizta (instance Azure d4ads_v5) |
| Audience | 10 000 lectures de fiche par an | Hypothèse, jusqu'à la revue d'octobre 2027 |

## Limites

- **Énergie primaire** : l'API ne la calcule pas pour la fabrication des terminaux. L'indicateur « ressources fossiles » (`adpf`), qui inclut l'uranium, la remplace. Dans l'étude ADEME-Arcep, les deux indicateurs diffèrent de 3 % sur l'ensemble du numérique français.
- **Eau** : seule l'eau consommée pour produire l'électricité en France est comptée. Aucune source ouverte ne donne l'eau consommée par la fabrication des terminaux : la valeur de la Base IMPACTS, fournie par Boavizta, est négative, et l'étude ADEME-Arcep ne mesure pas l'eau. La valeur publiée est donc un minimum, sans doute très inférieur à la réalité. Le RCP range cette consommation d'eau parmi les indicateurs de flux facultatifs ; son indicateur d'impact sur l'eau, l'épuisement de la ressource, n'est pas calculé ici. L'eau de la construction, aux États-Unis, n'est pas évaluée.
- **Temps d'utilisation** : le RCP fait passer avant lui un critère physique, le stockage et la puissance de calcul qu'une lecture mobilise sur le terminal, que le site ne mesure pas. Avec 3,6 heures par jour au lieu de 7,2, la part de fabrication attribuée à une lecture double.
- **Réseau** : la part fixe de la box, allumée en permanence, n'est pas comptée : le RCP permet de la négliger quand la connexion sert à de nombreux services. La fabrication du réseau n'est pas comptée non plus. Même multipliée par dix, la part du réseau resterait sous 1 %.
- **Taux de charge** : le RCP demande d'en tenir compte. La borne haute de l'hébergement suppose un serveur occupé à plein pendant l'envoi ; avec un serveur chargé à 10 %, la part de l'hébergement serait dix fois plus élevée et resterait sous 0,1 %.

## Objectifs

| Objectif | Indicateurs | Départ (novembre 2026) | Cible | Moyens |
|---|---|---|---|---|
| Ne pas alourdir la lecture d'une fiche | Les quatre | Ordinateur portable : 1,6 g CO2e, 34 kJ, 73 µg Sb éq., 1,1 mL. Smartphone : 1,4 g CO2e, 21 kJ, 35 µg Sb éq., 0,17 mL | Jusqu'en 2030, à hypothèses constantes, pas plus que les valeurs de décembre 2026 : 1,8 g CO2e sur ordinateur portable et 1,6 g sur smartphone | Temps de lecture moyen des fiches de 7,6 minutes au plus, 10 minutes au plus pour chacune (page [Contribuer](../contribuer/)) ; budget par page vérifié à chaque publication |
| Réduire l'empreinte d'une publication | Gaz à effet de serre, énergie primaire, ressources abiotiques | 0,37 g CO2e, 10 kJ, 1,6 µg Sb éq. | −50 % d'ici octobre 2027 | Accélérer la vérification du budget par page |

**L'objectif de lecture a été relevé le 26 décembre 2026.** Fixé en novembre, le premier plafond était de 6,7 minutes en moyenne. Il n'a pas été tenu : les contenus ajoutés en décembre, dont un onglet « Mise en œuvre » dans 66 fiches, ont porté la moyenne à 7,6 minutes, et l'empreinte d'une lecture a augmenté d'autant, de 13 %. Ces contenus aident à appliquer les critères : ils sont gardés, et le plafond passe à 7,6 minutes. La limite de 10 minutes par fiche ne change pas, et toutes les fiches la respectent.

**L'empreinte d'une publication n'a presque pas baissé.** Avec l'hypothèse d'une machine chargée à moitié, elle est de 0,29 g CO2e, contre 0,37 g au départ. Mais les processeurs sont maintenant pleinement occupés pendant la vérification du budget : si l'on en tient compte, elle est de 0,35 g, soit 6 % de moins qu'au départ. Depuis le 26 décembre 2026, plusieurs Chrome se partagent les pages pendant cette vérification, et chaque page n'est plus mesurée qu'à une taille d'écran. Les traductions ont absorbé l'essentiel du gain : le site compte environ quatre fois plus de pages qu'en novembre, et chacune est vérifiée. Avant les pages en allemand, une publication durait 161 secondes et émettait 0,28 g avec le même calcul. En local, sur 4 processeurs comme chez GitHub, les 552 pages des quatre langues prennent 141 secondes, contre environ 13 minutes l'une après l'autre aux deux tailles.

Pour la lecture, l'objectif est une limitation, pas une réduction. Une baisse de 6 % par an, alignée sur l'ITU-T L.1470, obligerait à raccourcir les fiches chaque année : la fabrication du terminal fait plus de 90 % de l'empreinte et ne dépend pas du site. Le site agit pourtant sur elle en restant utilisable sur des appareils anciens (critères 2.2 et 2.4), ce qui allonge leur durée de vie ; ce calcul ne mesure pas cet effet.

L'évaluation est refaite chaque année en octobre, avec la déclaration d'écoconception : le script donne les nouvelles valeurs, le temps de lecture moyen, la durée moyenne des dernières publications et l'empreinte par minute affichée sous le titre des fiches.

## Budget par page

Chaque page du site doit respecter ce budget au premier chargement : cache désactivé, page entièrement défilée, sans interaction.

| | Budget | Maximum mesuré | Page la plus lourde |
|---|---:|---:|---|
| Poids transféré | 100 Ko | 78 Ko | [Déclaration d'écoconception](../declaration-ecoconception/), version allemande |
| Requêtes | 10 | 7 | Toutes les pages, sauf les pages d'accueil et d'erreur |
| Éléments du DOM | 1 500 | 1 179 | [Fiche 6.5](../../rgesn/frontend/6-5_chargement-ressources/), version allemande |

Mesuré le 31 décembre 2026 dans Chromium 159 sur les 552 pages du site, en français, en anglais, en espagnol et en allemand, pages d'erreur comprises, à 1 366 × 768 et 390 × 844 pixels : toutes respectent le budget. Le DOM compte toutes les balises de la page, y compris celles des images SVG.

Le budget est vérifié à chaque publication, avant la mise en ligne : le site construit est servi en local, compressé en gzip, et chaque page est chargée dans Chrome à 1 366 × 768 pixels. Une page charge les mêmes fichiers à toutes les tailles d'écran : la mesure à 390 × 844 pixels, qui le vérifie, est refaite chaque année en octobre (option `--all-sizes` du script `check-budget.py`). Si une page dépasse le budget, la publication échoue. Chaque page affiche en pied de page son propre poids et son nombre de requêtes, issus de cette mesure et arrondis au Ko supérieur.

À 512 kbit/s, le débit testé pour le critère 2.3, 100 Ko se transfèrent en 1,6 seconde environ.

Le budget porte sur le chargement de la page. Il ne compte pas la recherche : à la première saisie, elle télécharge sa bibliothèque et son index, en 2 requêtes et 425 Ko (394 Ko en anglais, 420 Ko en espagnol, 434 Ko en allemand), un poids annoncé dès son ouverture (critère 4.12).

Avec le cache, passer d'une page à l'autre ne télécharge que le HTML : 1 requête et 24 Ko au plus. Une page revue dans l'heure ne demande aucun téléchargement ; au-delà, seul son HTML est téléchargé de nouveau (critère 6.2).
