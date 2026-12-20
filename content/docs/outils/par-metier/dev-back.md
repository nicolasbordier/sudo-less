---
weight: 200
title: "Dev Back : outils"
linkTitle: "Dev Back"
description: "Tableau récapitulatif des outils gratuits et payants pour mesurer et piloter l'écoconception d'une application côté backend, API et infrastructure."
icon: "dns"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

Cette page récapitule les outils déjà présentés dans les fiches RGESN, spécifiques au développement backend, aux API et aux traitements batch : mesure de consommation par processus, mesure en CI/CD, estimation de l'empreinte matérielle, poids des dépendances et allègement de ce que le serveur envoie (voir notamment le [critère 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Les critères RGESN qui concernent ce métier, avec ce qu'il y a à faire pour chacun, sont sur la page [Dev Back : critères RGESN](../../../getting-started/par-metier/dev-back/).

Les **outils prioritaires** sont à mettre en place en premier : gratuits, utiles à la plupart des projets et liés à un critère « Prioritaire » du RGESN ou à plusieurs critères à la fois. Les **outils complémentaires** répondent à un besoin plus ciblé (un type de contenu, un écosystème ou un fournisseur particulier), sont payants, ou offrent une alternative à un outil prioritaire.

## Outils prioritaires

{{< outils prioritaires >}}

## Outils complémentaires

{{< outils complementaires >}}

---

**Scaphandre** et **PowerAPI** répondent au même besoin (mesure de la consommation par processus) avec des approches différentes : Scaphandre s'appuie sur les compteurs RAPL du processeur, quand PowerAPI privilégie une approche par modèle, plus portable mais moins directement liée au matériel réel. **GreenFrame** se distingue en mesurant un scénario applicatif complet (API + dépendances) plutôt qu'un processus isolé — pertinent en CI, avant mise en production. **Boaviztapi** et **Cloud Carbon Footprint** interviennent à un niveau différent : le choix et le dimensionnement de l'infrastructure plutôt que le code applicatif lui-même — voir aussi le détail de ces outils au [critère 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/). Les outils de compression, d'images et de documents ne mesurent rien : ils réduisent directement le volume de ce que le serveur envoie.
