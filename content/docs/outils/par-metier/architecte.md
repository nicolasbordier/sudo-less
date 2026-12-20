---
weight: 500
title: "Architecte : outils"
linkTitle: "Architecte"
description: "Tableau récapitulatif des outils pour dimensionner une infrastructure, choisir un hébergeur et sécuriser un service en tenant compte de l'empreinte environnementale."
icon: "account_tree"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

Contrairement aux outils de mesure applicative des pages [Dev Back](../dev-back/) et [Dev Mobile](../dev-mobile/), les ressources ci-dessous interviennent au niveau des **choix d'infrastructure, de composants et de dimensionnement** : type d'instance, hébergeur, services tiers, frameworks, protocoles, algorithme de chiffrement (voir le [critère 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/), la famille [Architecture](../../../rgesn/architecture/) et le détail infra du [critère 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Les critères RGESN qui concernent ce métier, avec ce qu'il y a à faire pour chacun, sont sur la page [Architecte : critères RGESN](../../../getting-started/par-metier/architecte/).

Les **outils prioritaires** sont à mettre en place en premier : gratuits, utiles à la plupart des projets et liés à un critère « Prioritaire » du RGESN ou à plusieurs critères à la fois. Les **outils complémentaires** répondent à un besoin plus ciblé (un type de contenu, un écosystème ou un fournisseur particulier), sont payants, ou offrent une alternative à un outil prioritaire.

## Outils prioritaires

{{< outils prioritaires >}}

## Outils complémentaires

{{< outils complementaires >}}

---

Deux logiques distinctes coexistent pour l'infrastructure : les outils **Boavizta** (Boaviztapi, Datavizta, Cloud Scanner) et **Cloud Carbon Footprint** permettent d'objectiver un choix *avant* ou *après* déploiement, indépendamment du fournisseur — utile pour comparer plusieurs options. Les **tableaux de bord natifs** sont plus rapides à consulter mais enferment dans l'écosystème d'un seul fournisseur. Le **guide ANSSI**, enfin, ne mesure rien : il évite de surdimensionner un mécanisme de sécurité au détriment de la sobriété — voir le tableau comparatif complet des algorithmes au [critère 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/). Les autres outils complémentaires couvrent des choix plus ponctuels : centre de données (DCFootprint, DCWatch), frameworks (TechEmpower), protocoles (outils TLS et IPv6), versions et mises à jour (endoflife.date, SemVer, bsdiff), environnements hors production (Review Apps, Terraform).
