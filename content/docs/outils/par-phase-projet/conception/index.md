---
weight: 200
title: "Conception : outils"
linkTitle: "Conception"
description: "Tableau récapitulatif des outils spécifiques à la phase de conception : minimisation des données, dimensionnement du chiffrement, choix de technologies standard et ouverture des API matérielles."
icon: "draw"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

La phase de **conception** est celle où se prennent les choix techniques structurants qui ne relèvent plus d'une décision « poursuivre ou arrêter » ([phase d'exploration](../exploration/)), mais qui restent réversibles avant l'écriture du code : quelles données collecter ([critère 1.6](../../../rgesn/strategie/1-6_collecte-donnees/)), quel niveau de chiffrement ([critère 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/)), quelles technologies standard ([critère 1.9](../../../rgesn/strategie/1-9_technologies-standard/)) et quelles API matérielles ouvrir ([critère 1.10](../../../rgesn/strategie/1-10_api-materiel/)), mais aussi quels fournisseurs, composants et services tiers retenir ([critères 2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) à [2.10](../../../rgesn/specifications/2-10_services-tiers/)), quelle architecture (famille [Architecture](../../../rgesn/architecture/)), quels motifs d'interface (famille [UX/UI](../../../rgesn/ux-ui/)), quel hébergement (famille [Hébergement](../../../rgesn/hebergement/)) et, pour un service qui recourt à l'IA, s'il faut entraîner un modèle (famille [Algorithmie](../../../rgesn/algorithmie/)). Voir aussi les pages [Architecte](../../par-metier/architecte/), [Dev Back](../../par-metier/dev-back/) et [Data Scientist](../../par-metier/data-scientist/) pour une vue par métier.

Les critères RGESN à appliquer à cette phase, avec ce qu'il y a à faire pour chacun, sont sur la page [Conception : critères RGESN](../../../getting-started/par-phase-projet/conception/).

Les **outils prioritaires** sont à mettre en place en premier : gratuits, utiles à la plupart des projets et liés à un critère « Prioritaire » du RGESN ou à plusieurs critères à la fois. Les **outils complémentaires** répondent à un besoin plus ciblé (un type de contenu, un écosystème ou un fournisseur particulier), sont payants, ou offrent une alternative à un outil prioritaire.

## Outils prioritaires

{{< outils prioritaires >}}

## Outils complémentaires

{{< outils complementaires >}}

---

Contrairement à la phase d'exploration où les outils sont surtout des grilles de questionnement, cette phase mobilise des **référentiels techniques précis** (ANSSI, GR491, Data Act) qui engagent des choix coûteux à revenir en arrière une fois le développement lancé — dimensionnement cryptographique, schéma de données, choix web vs natif. C'est pourquoi le critère 1.9 recommande d'évaluer ces choix « bien en amont du développement », et non au moment de le livrer. Il en va de même pour les services tiers, les dépendances et les fournisseurs : un composant intégré ou un contrat signé se remplace bien plus difficilement qu'il ne se choisit.
