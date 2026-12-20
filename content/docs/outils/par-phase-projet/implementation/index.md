---
weight: 300
title: "Implémentation : outils"
linkTitle: "Implémentation"
description: "Tableau récapitulatif des outils spécifiques à la phase d'implémentation : mesurer l'impact du code au fur et à mesure de son écriture, avant la mise en production."
icon: "code_blocks"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

Une fois les choix de [conception](../conception/) arrêtés, la phase d'**implémentation** consiste à écrire le code et à produire les contenus en vérifiant, au fil de l'eau, qu'ils respectent les budgets et standards définis en amont — voir les pages [Dev Front](../../par-metier/dev-front/), [Dev Back](../../par-metier/dev-back/), [Dev Mobile](../../par-metier/dev-mobile/) et [Data Scientist](../../par-metier/data-scientist/) pour le détail complet par métier.

Les critères RGESN à appliquer à cette phase, avec ce qu'il y a à faire pour chacun, sont sur la page [Implémentation : critères RGESN](../../../getting-started/par-phase-projet/implementation/).

Les **outils prioritaires** sont à mettre en place en premier : gratuits, utiles à la plupart des projets et liés à un critère « Prioritaire » du RGESN ou à plusieurs critères à la fois. Les **outils complémentaires** répondent à un besoin plus ciblé (un type de contenu, un écosystème ou un fournisseur particulier), sont payants, ou offrent une alternative à un outil prioritaire.

## Outils prioritaires

{{< outils prioritaires >}}

## Outils complémentaires

{{< outils complementaires >}}

---

Le point commun de ces outils : ils s'utilisent **pendant que le code est encore modifiable à faible coût**, contrairement aux outils de la phase [Run](../run/) qui n'observent qu'un système déjà déployé. Intégrer ces vérifications en CI (Lighthouse CI, EcoSonar) plutôt qu'en revue manuelle ponctuelle permet de détecter une régression au moment précis où elle est introduite. Les outils de traitement des médias suivent la même logique : une image ou une vidéo s'encode une fois, avant sa mise en ligne, plutôt qu'à chaque affichage. De même, un modèle d'IA se mesure (CodeCarbon, EcoLogits) et s'allège (LoRA, quantification) avant d'être déployé.
