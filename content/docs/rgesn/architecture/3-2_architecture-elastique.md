---
weight: 200
title: "3.2 - Architecture élastique et adaptation des ressources"
description: "Critère 3.2 du RGESN : pourquoi et comment adapter dynamiquement les ressources serveurs à la consommation réelle du service, plutôt que surdimensionner l'infrastructure."
icon: "auto_graph"
date: "2026-07-14T00:00:00+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique fonctionne-t-il sur une architecture pouvant adapter la quantité de ressources utilisées à la consommation du service ?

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
| **Critère**  | `3.2` |
| **Phase** | `Conception` |
| **Priorité** | `Recommandé` |
| **Difficulté** | `Fort` |
| **Applicabilité** | `N/A si le service ne repose pas sur des ressources serveurs` |
| **Métiers concernés** | `Architecte Système` `Développeur` `Responsable RSE/Numérique soutenable` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.2/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

L'objectif est d'éviter une architecture surdimensionnée et de privilégier une architecture capable d'ajuster dynamiquement la quantité de ressources utilisées en fonction de la demande du service, et passer à l'échelle. Cela contribue à optimiser l'efficacité énergétique et à éviter le gaspillage de ressources inutiles.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Dans un premier temps, évaluer finement le besoin, le nombre d'utilisateurs pour adapter les ressources informatiques nécessaires. Dans un second temps, s'assurer que l'architecture peut s'adapter de manière optimale afin que soient allouées les ressources informatiques strictement nécessaires pour répondre à la demande fluctuante du service.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le service numérique fonctionne sur une architecture qui peut adapter les ressources allouées à la demande. Afin de s'en assurer, plusieurs moyens de test peuvent être envisagés, par exemple :

- **Suivi de l'évolution du ratio entre ressources allouées et consommées** : construire un comparatif entre les ressources allouées et celles consommées sur une période de temps et corriger les défauts existants en termes d'adaptation. Des outils de surveillance des ressources peuvent aussi être mis en place pour collecter des données sur l'utilisation du processeur, de la mémoire, de la bande passante, etc.
- **Simulation de montées en charge** : vérifier si l'architecture est capable de détecter automatiquement l'augmentation de la demande et d'allouer dynamiquement les ressources nécessaires pour maintenir les performances. Des tests de montée en charge réelle en situation réelle sont également utiles.
- **Mécanismes d'auto-ajustement** : ces mécanismes se déclenchent automatiquement en fonction des conditions de charge (par exemple : utilisation de mécanismes d'auto-scaling pour créer dynamiquement des instances du service en fonction de la demande).

Démontrer dans la déclaration d'écoconception l'adaptation de la consommation en ressources de l'architecture en fonction des besoins du service.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation ?

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Développeur`

**1. Mesurer la courbe de charge réelle** avant de dimensionner, comme le demande la mise en œuvre. Le journal d'accès du serveur web suffit pour un premier relevé : avec le format par défaut de Nginx ou d'Apache, cette commande compte les requêtes par heure.

```sh
awk '{ print substr($4, 2, 14) }' access.log | sort | uniq -c
```

L'écart entre l'heure la plus chargée et la plus creuse donne ce que l'élasticité peut faire gagner. Un service consulté aux heures de bureau, presque vide la nuit et le week-end, est le cas le plus favorable.

**2. Calculer le ratio entre ressources allouées et consommées**, le premier moyen de test cité. Sous Kubernetes, avec Prometheus, cAdvisor et kube-state-metrics :

```promql
sum(rate(container_cpu_usage_seconds_total{namespace="production", container!=""}[5m]))
  / sum(kube_pod_container_resource_requests{namespace="production", resource="cpu"})
```

Un ratio qui reste durablement sous 50 % signale un surdimensionnement : c'est le seuil par défaut de VMware Aria Operations (onglet [« Outils »](#complement-outils)). Pour des machines virtuelles, les outils de recommandation des fournisseurs donnent la même information.

**3. Choisir le mécanisme d'ajustement** d'après cette courbe : mise à l'échelle horizontale pour une charge variable, mise à zéro pour un service souvent inactif, réduction planifiée pour une charge prévisible, redimensionnement périodique pour une machine de taille fixe. Par exemple, avec le Horizontal Pod Autoscaler de Kubernetes :

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: api
spec:
  scaleTargetRef: { apiVersion: apps/v1, kind: Deployment, name: api }
  minReplicas: 1
  maxReplicas: 6
  metrics:
    - type: Resource
      resource: { name: cpu, target: { type: Utilization, averageUtilization: 70 } }
```

Le pourcentage se calcule sur les ressources demandées par chaque conteneur (`resources.requests`) : sans elles, l'autoscaler ne peut pas fonctionner.

**4. Vérifier par une montée en charge**, le deuxième moyen de test : lancer le scénario k6 du [critère 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) et suivre le nombre de réplicas avec `kubectl get hpa api --watch`. Vérifier aussi la redescente après le test : par défaut, l'autoscaler attend cinq minutes de charge basse avant de retirer des réplicas.

**5. Démontrer l'adaptation dans la déclaration d'écoconception**, comme le demande le moyen de test : la courbe de charge, le ratio entre ressources allouées et consommées sur une période, le mécanisme d'ajustement et le résultat de la montée en charge.

{{% /tab %}}

{{% tab tabName="Outils" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Développeur`

**Ajuster les ressources en temps réel selon la charge :**

- Sur Kubernetes, le [Horizontal Pod Autoscaler](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) (natif) ajuste le nombre de pods selon le CPU ou la mémoire. [KEDA](https://keda.sh/) (CNCF, open source) permet en plus le **scale-to-zero** : un service sans trafic descend à zéro réplique, puis redémarre au premier événement. C'est l'équivalent automatisé de l'extinction nocturne citée par la fiche RWEB 0027.
- Hors Kubernetes, les groupes d'auto-scaling des fournisseurs cloud ([AWS Auto Scaling](https://aws.amazon.com/autoscaling/), équivalents chez GCP et Azure) suivent la même logique.
- Le **serverless** (AWS Lambda, Google Cloud Functions, Cloudflare Workers…) n'alloue aucune ressource entre deux invocations : c'est la forme la plus aboutie du « provisionning/déprovisionning dynamique » demandé par le [GR491](#sources-inr-gr491). Son bémol est le **cold start** : chaque nouvelle instance créée après une inactivité ajoute de la latence et une consommation qui peut compenser une partie du gain, en particulier pour des appels peu fréquents mais réguliers.
- Les **services managés** (bases de données managées, Kubernetes managé…) mutualisent les ressources entre de nombreux clients, comme la virtualisation de la fiche [RWEB 0092](#sources-rweb-greenit), mais opérée par le fournisseur.

**Redimensionner périodiquement une machine de taille fixe** au vu de son usage réel répond à la question du [GR491](#sources-inr-gr491) : « Le nombre de cœurs attribués est-il fonction de l'usage réel ? ». Les plateformes proposent un outil de recommandation :

| Outil | Règle documentée |
|---|---|
| VMware Aria Operations, déjà cité au [critère 3.7](../3-7_environnements-developpement-test/) : [détection des VM surdimensionnées](https://docs.vmware.com/en/vRealize-Operations/8.10/com.vmware.vcom.user.doc/GUID-62358711-BEA7-4C26-8BB2-8247DDEE03E2.html) | VM signalée quand sa consommation de CPU, de mémoire ou de disque reste sous 50 % de la capacité allouée sur la période analysée |
| [AWS Compute Optimizer](https://aws.amazon.com/compute-optimizer/) | 14 jours de métriques CloudWatch ; chaque instance EC2 classée sous-dimensionnée, surdimensionnée, optimale ou inactive |
| [Azure Advisor](https://learn.microsoft.com/en-us/azure/advisor/advisor-cost-recommendations) | VM sous-utilisée si CPU ≤ 5 % et trafic réseau ≤ 7 Mo pendant 4 jours ou plus |
| [GCP Recommender](https://docs.cloud.google.com/compute/docs/instances/apply-machine-type-recommendations-for-instances) | 8 jours de métriques Cloud Monitoring ; gains annoncés de 20 à 40 % sur le coût de calcul |

[**IBM Turbonomic**](https://www.ibm.com/products/turbonomic) (commercial) réunit les deux approches dans un moteur continu : redimensionnement des VM et des conteneurs, placement des charges et réplicas Kubernetes, sur VMware, AWS, Azure, GCP et OpenShift. Chaque action est simulée avant d'être exécutée. IBM annonce 33 % de gaspillage en moins chez ses clients, un chiffre commercial et non une mesure indépendante.

Pour vérifier dans la durée que ces mécanismes fonctionnent, voir les outils de suivi continu de la page [Outils > Run](../../../outils/par-phase-projet/run/) (Kepler, Scaphandre, tableaux de bord des fournisseurs cloud).

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Responsable IT`

Le critère 3.2 rejoint la [recommandation n°3 de la famille Hébergement](https://gr491.isit-europe.org/?famille=hebergement&num_reco=3) du [GR491](https://gr491.isit-europe.org/) (INR), « Adapter l'utilisation des équipements techniques aux besoins » — déjà citée aux pages [critère 2.7](../../specifications/2-7_maintenance-decommissionnement/) et [Outils > Run](../../../outils/par-phase-projet/run/). Ses critères sont directement transposables en tests pour ce critère : « Le provisionning/déprovisionning est-il dynamique en fonction de la charge ? », « Le nombre de cœurs attribués est-il fonction de l'usage réel ? », « Les cœurs inutilisés sont-ils désactivés ? », « La taille du parc physique est-elle en adéquation avec le volume de machines virtuelles à exécuter ? »

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Administrateur Systèmes`

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) a trois fiches qui couvrent chacune une facette différente du critère 3.2 :

- [**RWEB 0027 — « Mettre en place une architecture élastique »**](https://rweb.greenit.fr/fr/fiches/RWEB_0027-mettre-en-place-une-architecture-elastique) : correspond au critère quasiment à l'identique. La fiche prévient toutefois que l'élasticité a un coût de mise en œuvre (charge de travail, complexité accrue) et n'est pas indispensable pour une application à charge faible ou stable — exemple donné : redimensionner automatiquement selon une programmation horaire (extinction nocturne) ou selon le nombre de requêtes.
- [**RWEB 0091 — « Adapter la qualité de service et le niveau de disponibilité »**](https://rweb.greenit.fr/fr/fiches/RWEB_0091-adapter-la-qualite-de-service-et-le-niveau-de-disponibilite) : à efficience énergétique équivalente, un centre de données plus disponible a une empreinte environnementale plus élevée (redondance des chaînes d'alimentation et de froid). La fiche cite les géants du Web, qui n'utilisent pas de disponibilité Tier IV partout — un temps de bascule de quelques secondes en cas de panne serveur reste acceptable pour l'utilisateur final.
- [**RWEB 0092 — « Utiliser des serveurs virtualisés »**](https://rweb.greenit.fr/fr/fiches/RWEB_0092-utiliser-des-serveurs-virtualises) : la virtualisation ([VMware](https://www.vmware.com/), [Xen](https://xenproject.org/), [KVM](https://www.linux-kvm.org/)) et la conteneurisation ([Docker](https://www.docker.com/), [Kubernetes](https://kubernetes.io/)) permettent de mutualiser des ressources sous-utilisées — exemple donné : remplacer quatre serveurs dédiés chargés à 20 % chacun par un seul hyperviseur rendant le même service.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Développeur`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C ont une recommandation qui correspond littéralement au « Moyen de test » du critère, dans la fiche [**« Use automation wisely »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-automation-wisely) : « Use autoscaling to adjust server capacity based on demand. Implement buffering and throttling to manage load pressures. Scale resources up during high demand and scale down when demand drops to avoid overprovisioning. »

Une seconde recommandation, [**« Avoid maintaining unnecessary virtualized environments or containers »**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-maintaining-unnecessary-virtualized-environments-or-containers), recoupe la fiche [RWEB 0092](#sources-rweb-greenit) : désactiver ou retirer les environnements virtualisés (conteneurs, VM) redondants ou inutilisés, sans dégrader les garanties de sécurité, d'isolation ou de conformité requises.

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin :

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 17 janvier 2025) marque ce critère **« Non validé »**, avec une justification concise mais révélatrice : « L'hébergement est assuré par le Ministère via l'offre ECO en mode Legacy à base de machine virtuelle, sans élasticité. »

Ce cas illustre une situation fréquente dans les organisations publiques : l'hébergement dépend d'une offre interne mutualisée (ici « ECO » côté ministériel), sur laquelle l'équipe projet n'a pas nécessairement la main pour activer un mécanisme d'élasticité — la non-conformité relève alors autant d'une décision d'infrastructure organisationnelle que d'un choix technique de l'équipe produit.

À l'inverse, un [audit d'écoconception mené par OCTO Technology sur l'outil C'Bilan (ICDC Informatique)](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique), documenté via une analyse de cycle de vie (ACV) complète, chiffre précisément l'intérêt de la mutualisation. Trois scénarios cumulatifs ont été comparés : l'optimisation des conteneurs (suppression des réplicas superflus sur un service jugé non critique, vCPU 10,4 → 5,6, **-20 % d'impacts**), le passage en « Prod Only » (suppression des environnements de pré-production, vCPU 10,4 → 1,4, **-35 % d'impacts**), et enfin la **mutualisation de la base de données avec 4 autres services** (**-80 % d'impacts**) : le serveur de base de données dédié à C'Bilan restait allumé en permanence pour un usage ponctuel et peu de sollicitations. C'est ce dernier scénario — le plus proche de ce que demande le critère 3.2 — qui obtient de très loin le plus fort levier de réduction des trois.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (site porté par l'ADEME, audit Conserto) documente un cas intermédiaire, entre l'absence totale d'élasticité de FACE et l'auto-scaling complet : « l'architecture du service numérique n'est pas en capacité de faire correspondre la quantité de ressources utilisée et la consommation effective de ces ressources de façon automatique, mais l'hébergeur [Datacampus] est en capacité de le faire de façon manuelle après validation », grâce à un monitoring de fréquentation qui permet de faire évoluer au jour le jour la configuration serveur. Ce n'est pas une élasticité automatique au sens strict du critère, mais un mécanisme d'ajustement manuel piloté par la donnée réelle plutôt qu'un dimensionnement figé à la conception.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) marquent ce critère **« Non applicable »**, avec une justification assumée plutôt que subie : « nous n'utilisons pas de solution Docker ou Kubernetes, notre configuration serveur est suffisante pour gérer un flux moyen d'utilisateur [...] nous adaptons le service au fur et à mesure des années en fonction de la demande. » Pour un média associatif à trafic stable et croissance progressive, une architecture élastique serait une complexité disproportionnée par rapport au besoin réel — un rappel utile que ce critère n'impose pas l'élasticité en toute circonstance, seulement lorsque la variation de charge la justifie.

L'épisode 12 du talk-show [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0), partage un retour d'expérience sur un site public à destination de professionnels (consultation de données, sans transaction), hébergé sur [Scalingo](https://scalingo.com/) : le conteneur de **production** lui-même est **scalé à zéro entre 22h et 7h** via l'API de la plateforme, l'usage du service étant limité aux horaires de bureau de ses utilisateurs professionnels. Point notable : le client a accepté l'extinction nocturne (7 h sur 24, soit environ 30 % du temps) mais a refusé l'extinction complète du week-end par précaution, certains utilisateurs pouvant s'y connecter en dehors des horaires normaux — un compromis pragmatique plutôt qu'une élasticité totale. L'argument de réduction de coûts (facturation à la minute chez Scalingo) a d'ailleurs pesé autant que l'argument environnemental pour emporter l'adhésion du client. Le même retour d'expérience illustre aussi le rightsizing du côté conception : le conteneur a été dimensionné sur le plus petit gabarit disponible (taille « S » chez Scalingo) et validé par un test de charge artisanal (1000 requêtes envoyées d'affilée), sans qu'un gabarit supérieur ait jamais été nécessaire pour environ 80 utilisateurs.

L'[analyse de cycle de vie de la messagerie Treebal](https://gauthierroussilhe.com/book/treebal/SENSIBILITES.html) (Eric Fourboul et Gauthier Roussilhe pour Treebal, 2021-2022) chiffre le coût d'une infrastructure sous-utilisée. À la date de l'étude, ses 6 nœuds Kubernetes traitaient 13 000 messages par jour et peuvent en absorber 429 000, soit 33 fois plus. Plus la charge augmente, plus l'empreinte carbone du centre de données par message baisse, jusqu'à un plancher inférieur de 97,5 % à celle mesurée à la charge actuelle. Au-delà de 429 000 messages, l'architecture ajoute un nœud par tranche de 71 500 messages quotidiens, pour garder l'impact par message au plus bas. Ce chiffre ne concerne que le calcul et le stockage : l'empreinte totale d'un message reste dominée par les smartphones (voir le [critère 2.2](../../specifications/2-2_anciens-terminaux/)).

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Architecte Système`, `Développeur`

- le [critère 3.7](../3-7_environnements-developpement-test/) (environnements de développement et de test) : la même adaptation, pour les environnements hors production ;
- le [critère 7.1](../../backend/7-1_cache-serveur/) (cache serveur) : un cache absorbe les pics sans ajouter de serveur ;
- le [critère 8.9](../../hebergement/8-9_duplication-donnees/) (duplication des données) : le niveau de disponibilité visé fixe la capacité de secours ;
- le [critère 8.10](../../hebergement/8-10_decalage-asynchrone/) (traitements décalés) : décaler les calculs lisse la charge.

{{% /tab %}}
{{< /tabs >}}
