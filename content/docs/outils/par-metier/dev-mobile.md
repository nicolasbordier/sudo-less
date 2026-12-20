---
weight: 300
title: "Dev Mobile : outils"
linkTitle: "Dev Mobile"
description: "Tableau récapitulatif des outils gratuits et payants pour mesurer et piloter l'écoconception d'une application mobile, Android et iOS."
icon: "smartphone"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

Cette page récapitule les outils déjà présentés dans les fiches RGESN, spécifiques au développement mobile : mesure d'énergie sur terminal réel, automatisation de parcours, suivi natif en production, et mécanismes natifs qui réduisent les données échangées (voir notamment le [critère 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Les critères RGESN qui concernent ce métier, avec ce qu'il y a à faire pour chacun, sont sur la page [Dev Mobile : critères RGESN](../../../getting-started/par-metier/dev-mobile/).

Les **outils prioritaires** sont à mettre en place en premier : gratuits, utiles à la plupart des projets et liés à un critère « Prioritaire » du RGESN ou à plusieurs critères à la fois. Les **outils complémentaires** répondent à un besoin plus ciblé (un type de contenu, un écosystème ou un fournisseur particulier), sont payants, ou offrent une alternative à un outil prioritaire.

## Outils prioritaires

{{< outils prioritaires >}}

## Outils complémentaires

{{< outils complementaires >}}

---

Ces outils se combinent plutôt qu'ils ne se remplacent : **Maestro** automatise le parcours, **Flashlight** ou **Proxyman** mesurent ce qui se passe pendant ce parcours (CPU/RAM/FPS ou réseau), tandis qu'**Android Vitals** et **MetricKit** prennent le relais une fois l'application publiée, en continu et sans instrumentation. **GreenSpector** reste la seule option qui mesure une consommation énergétique réelle sur banc de terminaux physiques — les autres outils gratuits en restent des proxys (réseau, CPU, wake locks). Les bibliothèques hors ligne et les mécanismes de mise à jour incrémentielle ne mesurent rien : ils réduisent directement les données échangées. Voir le détail complet de cette logique au [critère 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/) et le choix des technologies standard au [critère 1.9](../../../rgesn/strategie/1-9_technologies-standard/).
