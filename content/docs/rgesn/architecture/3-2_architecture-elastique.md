---
weight: 200
title: "3.2 - Architecture élastique et adaptation des ressources"
description: "Critère 3.2 du RGESN : pourquoi et comment adapter dynamiquement les ressources serveurs à la consommation réelle du service, plutôt que surdimensionner l'infrastructure."
icon: "auto_graph"
date: "2026-07-14T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique fonctionne-t-il sur une architecture pouvant adapter la quantité de ressources utilisées à la consommation du service ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Architecture |
| **Critère** | 3.2 |
| **Phase** | Conception |
| **Priorité** | Recommandé |
| **Difficulté** | Fort |
| **Applicabilité** | N/A si le service ne repose pas sur des ressources serveurs |
| **Métiers concernés** | Architecte Système, Développeur, Responsable RSE/Numérique soutenable |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.2/ |
{{< /table >}}

---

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

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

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

Un ratio qui reste durablement bas, par exemple sous 50 %, signale un surdimensionnement. Pour des machines virtuelles, les outils de recommandation des fournisseurs (onglet [« Outils »](#complement-outils)) donnent la même information, machine par machine.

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

Profil(s) métier concerné(s) : Architecte Système, Développeur

**Ajuster les ressources en temps réel selon la charge :**

- Sur Kubernetes, le [Horizontal Pod Autoscaler](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) (natif) ajuste le nombre de pods selon le CPU ou la mémoire. [KEDA](https://keda.sh/) (CNCF, open source) permet en plus le **scale-to-zero** : un service sans trafic descend à zéro réplique, puis redémarre au premier événement. C'est l'équivalent automatisé de l'extinction nocturne citée par la fiche [RWEB 0027](#sources-rweb-greenit).
- Hors Kubernetes, les groupes d'auto-scaling des fournisseurs cloud ([AWS Auto Scaling](https://aws.amazon.com/autoscaling/), équivalents chez GCP et Azure) suivent la même logique.
- Le **serverless** (AWS Lambda, Google Cloud Functions, Cloudflare Workers…) n'alloue aucune ressource entre deux invocations : c'est la forme la plus aboutie du provisionnement dynamique en fonction de la charge que demande le [GR491](#sources-inr-gr491). Son bémol est le **cold start** : chaque nouvelle instance créée après une inactivité ajoute de la latence et une consommation qui peut compenser une partie du gain, en particulier pour des appels peu fréquents mais réguliers.
- Les **services managés** (bases de données managées, Kubernetes managé…) mutualisent les ressources entre de nombreux clients, comme la virtualisation de la fiche [RWEB 0092](#sources-rweb-greenit), mais opérée par le fournisseur.

**Redimensionner périodiquement une machine de taille fixe** au vu de son usage réel répond à la question du [GR491](#sources-inr-gr491) : « Le nombre de cœurs attribués est-il fonction de l'usage réel ? ». Les plateformes proposent un outil de recommandation :

| Outil | Règle documentée |
|---|---|
| [VCF Operations](https://blogs.vmware.com/cloud-foundation/2025/08/12/vmware-cloud-foundation-helps-you-optimally-size-vms-and-keep-your-infrastructure-and-workloads-running-smoothly/) (anciennement VMware Aria Operations) : page « Rightsizing » | VM surdimensionnées et sous-dimensionnées listées avec leur taille recommandée ; une réduction proposée ne dépasse pas 50 % de la taille actuelle |
| [AWS Compute Optimizer](https://aws.amazon.com/compute-optimizer/) | 14 jours de métriques CloudWatch ; chaque instance EC2 classée sous-dimensionnée, surdimensionnée, optimale ou inactive |
| [Azure Advisor](https://learn.microsoft.com/en-us/azure/advisor/advisor-cost-recommendations) | 7 jours de métriques ; arrêt recommandé si le CPU reste sous 3 % (95e centile), sous 2 % en moyenne sur les 3 derniers jours, et le trafic sortant sous 2 % |
| [GCP Recommender](https://docs.cloud.google.com/compute/docs/instances/apply-machine-type-recommendations-for-instances) | 8 jours de métriques Cloud Monitoring ; type de machine recommandé d'après l'usage du CPU et de la mémoire |

[**IBM Turbonomic**](https://www.ibm.com/products/turbonomic) (commercial) réunit les deux approches dans un moteur continu : redimensionnement des VM et des conteneurs, placement des charges et réplicas Kubernetes, sur VMware, AWS, Azure, GCP et OpenShift. Chaque action est simulée avant d'être exécutée.

Pour vérifier dans la durée que ces mécanismes fonctionnent, voir les outils de suivi continu de la page [Outils > Run](../../../outils/par-phase-projet/run/) (Kepler, Scaphandre, tableaux de bord des fournisseurs cloud).

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Architecte Système

Le critère 3.2 rejoint la [recommandation n°3 de la famille Hébergement](https://gr491.isit-europe.org/?famille=hebergement&num_reco=3) du [GR491](https://gr491.isit-europe.org/) (INR), « Adapter l'utilisation des équipements techniques aux besoins », que citent aussi le [critère 2.7](../../specifications/2-7_maintenance-decommissionnement/) et la page [Outils > Run](../../../outils/par-phase-projet/run/). Ses critères sont directement transposables en tests pour ce critère : « Le provisionning/déprovisionning est-il dynamique en fonction de la charge ? », « Le nombre de cœurs attribués est-il fonction de l'usage réel ? », « Les cœurs inutilisés sont-ils désactivés ? », « La taille du parc physique est-elle en adéquation avec le volume de machines virtuelles à exécuter ? »

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Architecte Système

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) rattache huit fiches au critère 3.2 ; trois en couvrent chacune une facette :

- [**RWEB 0027 — « Mettre en place une architecture élastique »**](https://rweb.greenit.fr/fr/fiches/RWEB_0027-mettre-en-place-une-architecture-elastique) : correspond au critère quasiment à l'identique. La fiche prévient toutefois que l'élasticité a un coût de mise en œuvre (charge de travail, complexité accrue) et n'est pas indispensable pour une application à charge faible ou stable — exemple donné : redimensionner automatiquement selon une programmation horaire (extinction nocturne) ou selon le nombre de requêtes.
- [**RWEB 0091 — « Adapter la qualité de service et le niveau de disponibilité »**](https://rweb.greenit.fr/fr/fiches/RWEB_0091-adapter-la-qualite-de-service-et-le-niveau-de-disponibilite) : à efficience énergétique équivalente, un centre de données plus disponible a une empreinte environnementale plus élevée (redondance des chaînes d'alimentation et de froid). La fiche cite les géants du Web, qui n'utilisent pas de disponibilité Tier IV partout — un temps de bascule de quelques secondes en cas de panne serveur reste acceptable pour l'utilisateur final.
- [**RWEB 0092 — « Utiliser des serveurs virtualisés »**](https://rweb.greenit.fr/fr/fiches/RWEB_0092-utiliser-des-serveurs-virtualises) : la virtualisation ([VMware](https://www.vmware.com/), [Xen](https://xenproject.org/), [KVM](https://www.linux-kvm.org/)) et la conteneurisation ([Docker](https://www.docker.com/), [Kubernetes](https://kubernetes.io/)) permettent de mutualiser des ressources sous-utilisées — exemple donné : remplacer quatre serveurs dédiés chargés à 20 % chacun par un seul hyperviseur rendant le même service.

Les cinq autres portent sur les connexions aux bases de données ([RWEB 0024](https://rweb.greenit.fr/fr/fiches/RWEB_0024-ne-se-connecter-a-une-base-de-donnees-que-si-necessaire), que cite aussi le [critère 7.1](../../backend/7-1_cache-serveur/)), le découpage en modules ([RWEB 0028](https://rweb.greenit.fr/fr/fiches/RWEB_0028-creer-une-architecture-applicative-modulaire)), les traitements JavaScript trop longs ([RWEB 0053](https://rweb.greenit.fr/fr/fiches/RWEB_0053-eviter-les-temps-de-blocages-par-des-traitements-javascript-trop-longs), que cite aussi le [critère 6.1](../../frontend/6-1_poids-requetes-ecran/)), l'assemblage des pages par un Service Worker ([RWEB 0060](https://rweb.greenit.fr/fr/fiches/RWEB_0060-economiser-de-la-bande-passante-grace-a-un-serviceworker)) et le stockage des fichiers dans le cloud ([RWEB 0080](https://rweb.greenit.fr/fr/fiches/RWEB_0080-stocker-les-donnees-dans-le-cloud)).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) ont une recommandation qui correspond au [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) du critère, dans le critère de succès « {{< lang en >}}Automated scaling{{< /lang >}} » de la fiche [**« {{< lang en >}}Use automation wisely{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-automation-wisely) : « {{< lang en >}}Regularly review infrastructure utilization and reduce allocated capacity when resources are consistently underused. […] Use autoscaling, buffering, throttling and other techniques to scale resource utilization to avoid overprovisioning.{{< /lang >}} »

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non validé »** : « L'hébergement est assuré par le Ministère via l'offre ECO en mode Legacy à base de machine virtuelle, sans élasticité. » L'hébergement dépend ici d'une offre interne mutualisée, sur laquelle l'équipe projet n'a pas la main pour activer un mécanisme d'élasticité : la non-conformité relève autant de l'offre d'hébergement que de l'équipe produit.

À l'inverse, un [audit d'écoconception mené par OCTO Technology sur l'outil C'Bilan (ICDC Informatique)](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique), documenté via une analyse de cycle de vie (ACV) complète, chiffre précisément l'intérêt de la mutualisation. Trois scénarios cumulatifs ont été comparés : l'optimisation des conteneurs (suppression des réplicas superflus sur un service jugé non critique, vCPU 10,4 → 5,6, **-20 % d'impacts**), le passage en « {{< lang en >}}Prod Only{{< /lang >}} » (suppression des environnements de pré-production, vCPU 10,4 → 1,4, **-35 % d'impacts**), et enfin la **mutualisation de la base de données avec 4 autres services** (**-80 % d'impacts**) : le serveur de base de données dédié à C'Bilan restait allumé en permanence pour un usage ponctuel et peu de sollicitations. Aucun des trois n'est de l'élasticité au sens strict : le premier retire de la capacité inutile, le deuxième relève du [critère 3.7](../3-7_environnements-developpement-test/) (environnements hors production), le troisième de la mutualisation de la fiche [RWEB 0092](#sources-rweb-greenit). Tous partent du constat que vise le premier moyen de test : des ressources allouées bien au-delà de celles consommées.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) marquent ce critère **« Non applicable »** : « nous n'utilisons pas de solution Docker ou Kubernetes, notre configuration serveur est suffisante pour gérer un flux moyen d'utilisateur [...] nous adaptons le service au fur et à mesure des années en fonction de la demande. » La case « Applicabilité » du critère n'exclut pourtant que les services qui ne reposent pas sur des ressources serveur, et ce média en a une. Que l'élasticité ne soit pas indispensable à une charge faible ou stable, c'est la fiche [RWEB 0027](#sources-rweb-greenit) qui le dit, pas le RGESN. L'ajustement fait d'année en année pourrait en revanche servir au premier moyen de test : le ratio entre ressources allouées et consommées, suivi dans le temps.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) valide ce critère parce que son hébergeur, Scalingo, « permet de moduler la quantité de ressources », avec des outils d'autoscaling « pas utilisés à ce jour ». Le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) demande pourtant de démontrer l'adaptation, pas la possibilité de l'activer. Le cas suivant, sur le même hébergeur, montre une adaptation effectivement en place.

L'épisode 12 du talk-show [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) partage un retour d'expérience sur un site public à destination de professionnels (consultation de données, sans transaction), hébergé sur [Scalingo](https://scalingo.com/) : le conteneur de **production** lui-même est **ramené à zéro entre 22 h et 7 h** via l'API de la plateforme, l'usage du service étant limité aux horaires de bureau de ses utilisateurs. Le client a accepté cette extinction nocturne (9 h sur 24, soit 37,5 % du temps), mais pas celle du week-end, certains utilisateurs pouvant se connecter en dehors des horaires habituels. La réduction des coûts, avec une facturation à la minute, a pesé autant que l'argument environnemental. Le conteneur a aussi été dimensionné sur le plus petit gabarit de la plateforme (taille « S ») et validé par un test de charge de 1 000 requêtes envoyées d'affilée, sans qu'un gabarit supérieur ait été nécessaire pour environ 80 utilisateurs.

L'[analyse de cycle de vie de la messagerie Treebal](https://gauthierroussilhe.com/book/treebal/SENSIBILITES.html) (Eric Fourboul et Gauthier Roussilhe pour Treebal, 2021-2022) chiffre le coût d'une infrastructure sous-utilisée. À la date de l'étude, ses 6 nœuds Kubernetes traitaient 13 000 messages par jour et peuvent en absorber 429 000, soit 33 fois plus. Plus la charge augmente, plus l'empreinte carbone du centre de données par message baisse, jusqu'à un plancher inférieur de 97,5 % à celle mesurée à la charge actuelle. Au-delà de 429 000 messages, l'architecture ajoute un nœud par tranche de 71 500 messages quotidiens, pour garder l'impact par message au plus bas. Ce chiffre ne concerne que le calcul et le stockage : l'empreinte totale d'un message reste dominée par les smartphones (voir le [critère 2.2](../../specifications/2-2_anciens-terminaux/)).

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

- le [critère 3.7](../3-7_environnements-developpement-test/) (environnements de développement et de test) : la même adaptation, pour les environnements hors production ;
- le [critère 7.1](../../backend/7-1_cache-serveur/) (cache serveur) : un cache absorbe les pics sans ajouter de serveur ;
- le [critère 8.9](../../hebergement/8-9_duplication-donnees/) (duplication des données) : le niveau de disponibilité visé fixe la capacité de secours ;
- le [critère 8.10](../../hebergement/8-10_decalage-asynchrone/) (traitements décalés) : décaler les calculs lisse la charge.

{{% /tab %}}
{{< /tabs >}}
