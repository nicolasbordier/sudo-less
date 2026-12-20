---
weight: 600
title: "Ops : outils"
linkTitle: "Ops"
description: "Tableau récapitulatif des outils pour surveiller en continu la consommation d'une infrastructure et ajuster son dimensionnement au besoin réel."
icon: "monitoring"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

Contrairement aux outils de choix d'infrastructure de la page [Architecte](../architecte/), les ressources ci-dessous s'utilisent surtout une fois le service en production : **surveillance continue** de la consommation, ajustement du dimensionnement et configuration des serveurs — la même logique de revue régulière que le [critère 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/).

Les critères RGESN qui concernent ce métier, avec ce qu'il y a à faire pour chacun, sont sur la page [Ops : critères RGESN](../../../getting-started/par-metier/ops/).

Les **outils prioritaires** sont à mettre en place en premier : gratuits, utiles à la plupart des projets et liés à un critère « Prioritaire » du RGESN ou à plusieurs critères à la fois. Les **outils complémentaires** répondent à un besoin plus ciblé (un type de contenu, un écosystème ou un fournisseur particulier), sont payants, ou offrent une alternative à un outil prioritaire.

## Outils prioritaires

{{< outils prioritaires >}}

## Outils complémentaires

{{< outils complementaires >}}

---

Ces mesures n'ont d'intérêt que si elles débouchent sur une action : la [recommandation n°3 de la famille Hébergement](https://gr491.isit-europe.org/?famille=hebergement&num_reco=3) du [GR491](https://gr491.isit-europe.org/) (INR), « Adapter l'utilisation des équipements techniques aux besoins », donne la checklist correspondante — mémoire et cœurs CPU alloués selon l'usage réel, cœurs inutilisés désactivés, provisionnement/déprovisionnement dynamique selon la charge. Les mécanismes d'autoscaling (HPA/VPA Kubernetes, autoscaling groups cloud) sont l'implémentation technique la plus courante de cette recommandation, à condition de dimensionner leurs seuils sur la base des métriques remontées par Kepler ou Scaphandre plutôt que sur des marges de sécurité arbitraires. Les recommandations de redimensionnement et l'extinction planifiée des environnements hors production sont les deux actions les plus rapides à mettre en place.
