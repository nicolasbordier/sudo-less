---
weight: 400
title: "Run : outils"
linkTitle: "Run"
description: "Tableau récapitulatif des outils spécifiques à la phase de run : surveiller en continu la consommation d'un service déjà en production et ajuster son dimensionnement."
icon: "play_circle"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

Une fois le service déployé, la phase de **run** consiste à le surveiller en continu plutôt qu'à le mesurer ponctuellement — la logique de revue régulière du [critère 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/), qui demande aussi de tenir à jour la déclaration d'écoconception. Voir les pages [Ops](../../par-metier/ops/) et [Responsable RSE](../../par-metier/responsable-rse/) pour le détail complet.

Les critères RGESN à appliquer à cette phase, avec ce qu'il y a à faire pour chacun, sont sur la page [Run : critères RGESN](../../../getting-started/par-phase-projet/run/).

Les **outils prioritaires** sont à mettre en place en premier : gratuits, utiles à la plupart des projets et liés à un critère « Prioritaire » du RGESN ou à plusieurs critères à la fois. Les **outils complémentaires** répondent à un besoin plus ciblé (un type de contenu, un écosystème ou un fournisseur particulier), sont payants, ou offrent une alternative à un outil prioritaire.

## Outils prioritaires

{{< outils prioritaires >}}

## Outils complémentaires

{{< outils complementaires >}}

---

Ces mesures n'ont d'intérêt que si elles déclenchent une action de dimensionnement (autoscaling, arrêt de ressources inutilisées) plutôt que de rester un tableau de bord ignoré — voir le détail de cette logique sur la page [Ops](../../par-metier/ops/). C'est aussi durant cette phase que se détecte un signal d'alerte propre à la phase suivante : un service qui ne justifie plus son maintien en l'état amorce sa [fin de vie](../fin-de-vie/).
