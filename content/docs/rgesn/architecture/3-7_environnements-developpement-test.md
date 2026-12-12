---
weight: 700
title: "3.7 - Optimisation des environnements de développement, préproduction et test"
description: "Critère 3.7 du RGESN : pourquoi et comment optimiser la sollicitation des environnements de développement, de préproduction ou de test en fonction des besoins réels (mutualisation, extinction automatique)."
icon: "bedtime"
date: "2026-07-15T00:00:00+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique optimise-t-il la sollicitation des environnements de développement, de préproduction ou de test en fonction de ses besoins ?

{{< table "table-borderless" >}}
|  |
| ---: |
| Version 2. Dernière mise à jour le 24 septembre 2024 |
{{< /table >}}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type**  | `Architecture` |
| **Critère**  | `3.7` |
| **Phase** | `Conception` |
| **Priorité** | `Modéré` |
| **Difficulté** | `Moyen` |
| **Applicabilité** | `N/A si le service numérique ne repose pas sur l'utilisation de serveur` |
| **Métiers concernés** | `Architecte Système` `Architecte Logiciel` `Responsable RSE/Numérique soutenable` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.7/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Faire fonctionner des serveurs ou machines virtuelles inutilisés consomme des ressources. Ce critère vise à limiter cette perte en optimisant l'utilisation des environnements de développement, de préproduction ou de test grâce à la mutualisation ou l'extinction de leur fonctionnement sur les plages horaires où ils sont inutilisés.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

S'appuyer sur des environnements de développement, de préproduction ou de test mutualisés (par exemple : une machine virtuelle).
Si cela n'est pas possible, désactivez-ces environnements sur les plages horaires où ils sont inutilisés (par exemple la nuit). La remise en service de ces environnements peut se faire automatiquement à une heure donnée, via un signal permettant de savoir qu'ils pourraient être prochainement utilisés, ou manuellement.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le critère est validé si le service s'appuie sur des environnements de développement / préproduction / tests mutualisés, ou bien si ces environnements sont désactivés sur les plages horaires où ils sont inutilisés. Indiquer dans la déclaration d'écoconception du service numérique les choix réalisés pour limiter les ressources utilisées par les environnements de développement, de préproduction ou de test.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation ?

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Développeur`

**1. Relever les heures d'utilisation réelles** de chaque environnement hors production. Le journal d'accès suffit, au format par défaut de Nginx ou d'Apache :

```sh
awk '{ print substr($4, 14, 2) " h" }' access.log | sort | uniq -c
```

Les heures sans requête, une fois retirées celles des sondes de supervision, sont des heures d'extinction possibles.

**2. Choisir, pour chaque environnement, entre mutualiser, éteindre et détruire** :

| Usage constaté | Choix | Outillage |
|---|---|---|
| Plusieurs équipes ou branches, en continu | mutualiser, ou un environnement par merge request | [« Mutualisation »](#complement-mutualisation-environnements-a-la-demande) |
| Aux heures de bureau | éteindre en dehors | [« Extinction planifiée »](#complement-extinction-planifiee-outillage-cloud-et-virtualisation) |
| Ponctuel : test d'endurance, correctif urgent | créer puis détruire | [« Infrastructure as Code »](#complement-infrastructure-as-code-environnements-sur-mesure) |

**3. Prévoir la remise en service**, que le RGESN veut possible « automatiquement à une heure donnée, via un signal […] ou manuellement ». Pour le réveil manuel, documenter une commande, par exemple sous Kubernetes `kubectl scale deployment --all --replicas=1 -n recette`, et communiquer les horaires à l'équipe.

**4. Vérifier la première nuit** : après l'heure d'arrêt, `kubectl get pods -n recette` ne doit plus rien lister. Une machine virtuelle arrêtée garde son disque et son adresse IP, souvent facturés : un environnement inutilisé depuis des semaines se détruit plutôt qu'il ne s'éteint.

**5. Documenter** dans la déclaration d'écoconception la liste des environnements, le choix fait pour chacun, la plage d'extinction et le mode de remise en service.

{{% /tab %}}

{{% tab tabName="Extinction planifiée : outillage cloud et virtualisation" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Architecte Logiciel`

Pour la partie « désactivez ces environnements sur les plages horaires où ils sont inutilisés » et sa remise en service automatique, chaque plateforme propose un outillage prêt à l'emploi plutôt que de scripter un mécanisme sur mesure :

- **AWS** — [Instance Scheduler on AWS](https://docs.aws.amazon.com/solutions/latest/instance-scheduler-on-aws/solution-overview.html) est une solution officielle (basée sur EventBridge, Lambda et des tags de ressources) qui arrête et redémarre automatiquement des instances EC2 et RDS selon un planning défini par équipe ou par environnement. Limiter des environnements non-production à des horaires de bureau (passer de 168 h à environ 50 h par semaine) permet, selon la documentation, jusqu'à **70 % d'économie** sur ces instances.
- **Azure** — [DevTest Labs](https://learn.microsoft.com/en-us/azure/devtest-labs/devtest-lab-auto-shutdown) intègre nativement des politiques d'[**auto-shutdown**](https://learn.microsoft.com/en-us/azure/devtest-labs/devtest-lab-auto-shutdown) et d'[**auto-start**](https://learn.microsoft.com/en-us/azure/devtest-labs/devtest-lab-auto-startup-vm) appliquées à l'ensemble des VM d'un labo, avec la possibilité de personnaliser l'horaire par machine.
- **Kubernetes** — [KEDA](https://keda.sh/) ramène un déploiement à zéro réplique hors des horaires ouvrés avec un `ScaledObject` à déclencheur `cron` et `minReplicaCount: 0`, puis le remonte à l'heure prévue. [**DailyClean**](https://github.com/AxaFrance/dailyclean) (AXA France, licence MIT), conçu pour cet usage (« Save the planet by auto turn off your pods on kubernetes »), éteint et rallume pods, Deployments ou StatefulSets par CronJob, et permet un réveil manuel depuis son interface. L'opérateur [**kube-green**](https://kube-green.dev/) (licence MIT) agit sur un espace de noms : une ressource `SleepInfo` y fixe les jours, l'heure de mise en veille (`sleepAt`) et celle du réveil (`wakeUpAt`), et peut exclure un déploiement. Dans l'[exemple d'OCTO](https://blog.octo.com/arreter-ses-environnements-avec-kubernetes), un arrêt de 19 h 30 à 8 h et tout le week-end coupe l'environnement 110 h 30 sur les 168 h d'une semaine, soit environ deux tiers du temps.
- **Virtualisation VMware sur site** — [**VMware Aria Operations**](https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-operations.html) (anciennement vRealize Operations, vROPS) propose le tableau de bord [**« Environmental Impact of Idle VMs »**](https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-operations/8-16/vmware-aria-operations-configuration-guide-8-16/predefined-dashboards-in-vrealize-operations-manager/sustainability-dashboards/environmental-impact-of-idle-vms-dashboard.html) : il chiffre l'énergie (Wh) et les émissions (kg CO2) des VM inactives, et recommande de les éteindre ou de les supprimer. Ce n'est pas un ordonnanceur mais un outil de détection : l'équipe éteint ensuite les environnements repérés, à la main ou par un script vSphere.

**Un arrêt suivi d'un redémarrage coûte-t-il plus qu'il ne rapporte ?** Non, dès que l'arrêt dure quelques minutes. Le groupe [EcoInfo](https://www.eco-info.org/spip_article132.html) a mesuré en 2009 l'énergie d'un cycle d'arrêt et de redémarrage sur deux serveurs physiques : éteindre devient rentable au-delà d'environ 6 minutes d'inactivité (5 min 53 s pour l'un, 5 min 58 s pour l'autre). Une extinction de nuit ou de week-end en est très loin.

{{% /tab %}}

{{% tab tabName="Mutualisation : environnements à la demande" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable RSE/Numérique soutenable`

Le critère cite aussi la mutualisation comme alternative à l'extinction programmée. Une déclinaison moderne de cette mutualisation consiste à ne plus maintenir des environnements de préproduction permanents du tout, mais à en générer un **à la demande**, pour la durée exacte du besoin : les [Review Apps de GitLab](https://docs.gitlab.com/ci/review_apps/) déploient automatiquement un environnement éphémère pour chaque merge request, puis l'arrêtent dès que la branche est fusionnée ou supprimée — ou après un délai défini via `auto_stop_in` (par exemple une semaine), afin d'éviter l'accumulation d'environnements de revue oubliés. Le même principe existe chez la plupart des plateformes de déploiement continu (Vercel, Netlify, Heroku Review Apps…) sous le nom d'« environnements de prévisualisation » ou « preview deployments ».

Cette approche répond aux deux volets du critère à la fois : elle mutualise l'infrastructure sous-jacente (un seul mécanisme de déploiement pour tous les environnements de revue) tout en garantissant qu'aucun environnement ne reste actif au-delà de son besoin réel, sans nécessiter de planning d'extinction manuel.

**Les builds d'intégration continue** sollicitent eux aussi des environnements de test. Le référentiel [REIPRO](https://github.com/cnumr/best-practices-packaged-software) du CNUMR, écrit pour l'intégration de progiciels, propose d'en [limiter la fréquence](https://github.com/cnumr/best-practices-packaged-software/blob/main/practices/10_limiter-la-frequence-de-lancement-des-builds.md) : réserver à chaque pull request les pipelines qui la concernent, et lancer les autres, comme celui de la prochaine version majeure, une fois par mois. Il conseille aussi de [les répartir dans le temps](https://github.com/cnumr/best-practices-packaged-software/blob/main/practices/11_repartir-les-builds-dans-le-temps.md) entre projets : si 50 projets lancent le même build en même temps, les serveurs de build doivent être dimensionnés pour ce pic.

{{% /tab %}}

{{% tab tabName="Infrastructure as Code : environnements sur mesure" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Architecte Logiciel`

Les [Review Apps](#complement-mutualisation-environnements-a-la-demande) couvrent l'environnement de prévisualisation lié à une merge request, mais pas un environnement de forme libre (nombre de machines, topologie réseau) nécessaire ponctuellement : valider un correctif urgent en conditions proches de la production, ou mener un test d'endurance. Décrire l'infrastructure en code avec [**Terraform**](https://www.hashicorp.com/en/products/terraform) ou [**Ansible**](https://docs.ansible.com/) la rend reproductible et jetable : `terraform apply` crée l'environnement requis, `terraform destroy` le supprime entièrement, sans laisser de machines éteintes mais toujours allouées (stockage, IP…), contrairement à une extinction planifiée.

- **Terraform** — HashiCorp a industrialisé ce principe sous forme de fonctionnalité managée avec les [**Ephemeral Workspaces**](https://www.infoq.com/news/2023/09/terraform-ephemeral-workspaces/) de Terraform Cloud (bêta publique depuis septembre 2023) : une date de désapprovisionnement est définie à la création du workspace, et Terraform exécute automatiquement un plan de destruction une fois cette date atteinte — sans intervention manuelle de nettoyage.
- **Ansible** — sans agent, il convient à l'orchestration ponctuelle de bancs de test complets : [TestRail décrit](https://www.testrail.com/blog/ansible-ephemeral-testing/) le provisionnement de « centaines de VM ou conteneurs représentant des milliers de microservices interdépendants » pour une campagne de test de performance, détruits ensuite. Pour rejouer un test, on reprovisionne l'environnement à l'identique au lieu de restaurer bases de données et systèmes de fichiers.

Ces besoins ponctuels, sans horaire fixe, se prêtent mal à [l'extinction planifiée](#complement-extinction-planifiee-outillage-cloud-et-virtualisation) : la création et la destruction à la demande leur conviennent mieux.

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Architecte Logiciel`, `Responsable RSE/Numérique soutenable`

Contrairement aux critères précédents de cette même fiche, celui-ci trouve une correspondance directe et explicite dans le [GR491](https://gr491.isit-europe.org/) de l'Institut du Numérique Responsable : la [recommandation n°2](https://gr491.isit-europe.org/crit.php?id=2-architecture-en-dehors-de-la-production-qui-peut-51d36e) (famille Architecture), classée **« recommandation incontournable »**, pose exactement la même question : « Est-ce que les environnements autres que production (DEV, QA, ...) sont éteints ou décommissionnés en dehors des plages d'usage ? ». Sa justification rejoint mot pour mot celle du RGESN : « Lorsque les environnements ne sont pas utilisés, ils ne doivent pas être actifs afin de réduire les consommations énergétiques. »

Le GR491 appuie cette recommandation sur un chiffre concret : une étude de 2015 menée par [Anthesis Group et le chercheur Jonathan Koomey (Stanford)](https://www.anthesisgroup.com/report-zombie-and-comatose-servers-redux-jon-taylor-and-jonathan-koomey/) a établi qu'environ **30 % des serveurs physiques dans le monde étaient « comateux »** — c'est-à-dire qu'ils n'avaient fourni aucun service informatique depuis six mois ou plus — soit environ 10 millions de serveurs, représentant plus de 30 milliards de dollars de capital immobilisé pour rien. Si l'étude porte sur des serveurs de production oubliés plutôt que sur des environnements de test au sens strict, l'ordre de grandeur illustre bien l'ampleur du gaspillage que ce critère cherche à éviter.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Architecte Logiciel`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) recoupent elles aussi directement ce critère, à travers deux fiches distinctes :

- [**« Avoid maintaining unnecessary virtualized environments or containers »**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-maintaining-unnecessary-virtualized-environments-or-containers) : « Reduce the number of active environments by deactivating, offlining, or removing unused or redundant virtual and physical environments (e.g., containers and virtual machines) wherever this can be done without reducing required security, isolation, or compliance guarantees. […] Similarly, codebases and setups for unused branches, environments, and services, and remove what is no longer needed. »
- [**« Use automation wisely »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-automation-wisely), qui recommande notamment : « Use autoscaling to adjust server capacity based on demand. […] Scale resources up during high demand and scale down when demand drops to avoid overprovisioning. »

La première fiche correspond au volet « extinction » du critère RGESN (y compris son extension naturelle aux branches et environnements applicatifs abandonnés, pas seulement aux machines), la seconde à l'automatisation de la remise en service évoquée dans la [« Mise en œuvre »](#rgesn-mise-en-oeuvre).

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin :

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 17 janvier 2025) marque ce critère **« Non validé »**, avec une justification franche et sans ambiguïté : « Le service numérique utilise des environnements de développement, préproduction, et/ou tests, qui fonctionnent actuellement de manière continue. » Contrairement aux critères voisins 3.4, 3.5 et 3.6 de cette même déclaration — marqués « Non applicable » faute de mécanisme concerné — celui-ci s'applique pleinement à FACE et documente un axe d'amélioration identifié mais non encore traité : les environnements non-production tournent en continu, sans extinction ni mutualisation.

À l'opposé de ce constat, l'épisode 12 du talk-show [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0), partage le retour d'expérience d'un site public (consultation de données pour des professionnels, sans transaction ni authentification) resté **8 mois sans aucun environnement de préproduction** entre les postes de développement et la production. L'argumentation détaillée mérite d'être citée : la détection d'erreur en quelques minutes (via un outil de suivi d'erreurs type Sentry) combinée à une correction systématique en moins d'une heure a été présentée au client comme garde-fou de substitution à un environnement de recette classique — un point du critère explicitement couvert par le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle), qui admet l'absence de mutualisation ou d'extinction dès lors que le besoin réel est démontré. Le consultant souligne aussi un effet secondaire recherché : sans environnement tampon, la responsabilité de la qualité (tests, relecture de code) retombe directement sur le développeur, chaque mise en production étant immédiatement visible plutôt que filtrée par une étape de recette. Ce choix n'excluait toutefois pas ponctuellement un environnement temporaire : les [Review Apps de Scalingo](https://doc.scalingo.com/platform/app/review-apps) étaient mobilisées quelques minutes ou heures pour sécuriser une opération jugée risquée (migration de base de données), avant d'être détruites — une illustration concrète de la mutualisation « à la demande » déjà décrite plus haut, plutôt qu'un environnement de test permanent.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Responsable RSE/Numérique soutenable`

Ce critère est le pendant, côté environnements non-production, du [critère 3.2](../3-2_architecture-elastique/) (architecture élastique et adaptation des ressources) : le 3.2 porte sur l'adaptation dynamique des ressources de **production** à la charge réelle du service, tandis que le 3.7 porte sur les environnements de **développement, préproduction et test**, dont l'usage est généralement discontinu (horaires de bureau, périodes de campagne de tests) et non corrélé à une charge utilisateur. Les deux critères partagent le même principe de fond — ne pas maintenir des ressources actives au-delà du besoin réel — mais s'appliquent à des couches différentes de l'infrastructure et avec des mécanismes techniques distincts (autoscaling piloté par la charge pour le 3.2, planification horaire ou événementielle pour le 3.7).

{{% /tab %}}
{{< /tabs >}}
