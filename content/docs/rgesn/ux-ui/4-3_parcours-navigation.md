---
weight: 300
title: "4.3 - Optimisation du parcours de navigation"
description: "Critère 4.3 du RGESN : pourquoi et comment optimiser le parcours de navigation de chaque fonctionnalité principale, en s'appuyant sur des statistiques d'usage respectueuses de la vie privée."
icon: "route"
date: "2026-07-16T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique optimise-t-il le parcours de navigation pour chaque fonctionnalité principale ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.3 |
| **Phase** | Conception |
| **Priorité** | Recommandé |
| **Difficulté** | Moyen |
| **Applicabilité** | N/A si le service ne repose pas sur un parcours de navigation |
| **Métiers concernés** | Développeur, Concepteur UX / UI, Responsable Qualité |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.3/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Minimiser le temps passé par l'utilisateur sur le service numérique et maîtriser les impacts environnementaux des fonctionnalités principales du service, tout en améliorant l'expérience utilisateur.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Durant la phase de conception, éliminer les fonctionnalités non essentielles et optimiser le ou les parcours de navigation pour chaque unité fonctionnelle principale du service numérique. Observer ensuite les statistiques de fréquentation et d'usage, couplées aux moyens d'observation UX (expérience utilisateur), afin d'améliorer cette optimisation de parcours. Il s'agira de veiller à l'utilité et l'utilisation de chaque fonctionnalité par l'utilisateur. Par exemple, une unité fonctionnelle principale du service peut être « réserver un billet », « rechercher un terme », « trouver une adresse », « contacter le support », « discuter », etc.

Il s'agit d'abord d'une analyse qualitative à mettre en place et pouvant être complétée par une analyse quantitative :

- Bien définir les unités fonctionnelles principales du service (au sens de l'analyse de cycle de vie).
- Exploiter toutes les ressources et tous les outils disponibles en UX afin de comprendre au mieux les usages des utilisateurs, notamment en ce qui concerne leurs parcours de navigation de chaque unité fonctionnelle principale.
- Mettre en place un système d'analyse non intrusif et respectueux de la vie privée afin d'identifier les parcours-type sur le service numérique. Analyser de temps en temps ces statistiques pour pouvoir améliorer l'expérience utilisateur et les impacts environnementaux de ces « chemins critiques ».
- Mesurer également les indicateurs techniques des parcours identifiés : nombre de requêtes, poids des ressources téléchargées.

À partir de l'analyse de ces éléments, concevoir et maintenir un parcours de navigation optimisé et des fonctionnalités véritablement utilisées par les utilisateurs.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Vérifier la mise en place d'outils UX de conception, d'optimisation et de contrôle continu : tri de carte, sondage, interviews, enquêtes utilisateurs, tests-U, etc.

Contrôler la mise en place de marqueurs destinés à collecter des informations pour alimenter des statistiques d'usage et à suivre les parcours de navigation des utilisateurs : en s'appuyant par exemple sur des outils d'analyse d'audience qui fournissent des informations sur les pages visitées, le temps passé sur chaque page, les actions effectuées, etc.

Il est important de définir des indicateurs techniques pour les parcours identifiés et de vérifier l'optimisation du parcours de navigation ainsi que des fonctionnalités vis-à-vis des besoins et usages des utilisateurs.

Le critère est validé si (conditions cumulatives) :

- Les parcours de navigation sont optimisés et recentrés autour des fonctionnalités essentielles d'après les outils UX et les statistiques d'usages effectuées ;
- Des indicateurs techniques pour les parcours identifiés ont été ou sont en cours de mise en place pour assurer l'optimisation dans le temps du parcours de navigation, à la lumière des retours récoltés.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

**1. Définir les unités fonctionnelles principales et leur point d'arrivée** : « réserver un billet » s'achève sur la confirmation de réservation, « contacter le support » sur l'envoi du message. Ce point d'arrivée sert d'objectif dans l'outil d'audience et de fin de parcours dans les mesures techniques.

**2. Mesurer chaque parcours de bout en bout**, depuis son entrée habituelle (page d'accueil, résultat d'un moteur de recherche). Dans l'onglet **Réseau** des outils de développement, cocher **Conserver le journal** pour cumuler les requêtes de toutes les pages et **Désactiver le cache** pour simuler une première visite, puis relever le nombre de pages, d'actions (clics, saisies), de requêtes et le poids transféré. Par exemple, pour un service fictif :

| Parcours « prendre rendez-vous » | Pages | Actions | Requêtes | Poids transféré |
|---|---:|---:|---:|---:|
| Avant | 7 | 14 | 182 | 4,1 Mo |
| Après | 4 | 8 | 96 | 1,9 Mo |

**3. Observer les parcours réels.** Déclarer le point d'arrivée comme objectif dans l'outil d'audience ([« Outils d'analyse respectueux de la vie privée »](#complement-outils-danalyse-respectueux-de-la-vie-privee)) : le taux de conversion et le nombre de pages vues avant l'objectif montrent où les utilisateurs se perdent. Le rapport **Transitions** de Matomo indique, pour une page, d'où viennent les visiteurs et où ils vont ensuite. Compléter par des tests utilisateurs : selon le [Nielsen Norman Group](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/), cinq participants suffisent à révéler la plupart des problèmes d'un parcours.

**4. Raccourcir** : retirer les étapes et les fonctionnalités inutilisées, regrouper les écrans, préremplir ce qui est déjà connu, mener directement aux tâches fréquentes depuis la page d'accueil. Puis refaire la mesure de l'étape 2.

**5. Fixer un budget par parcours** dans l'intégration continue, pour qu'il ne s'allonge pas à nouveau (voir [« Détection technique d'un allongement de parcours »](#complement-detection-technique-dun-allongement-de-parcours)).

**6. Documenter dans la déclaration** les unités fonctionnelles, les outils UX utilisés, les indicateurs techniques de chaque parcours avant et après optimisation, et la fréquence de leur revue.

{{% /tab %}}

{{% tab tabName="Outils d'analyse respectueux de la vie privée" %}}

Profil(s) métier concerné(s) : Développeur, Responsable Qualité

Pour la partie « système d'analyse non intrusif et respectueux de la vie privée » explicitement demandée par la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du critère, deux alternatives à Google Analytics sont couramment citées :

- [**Matomo**](https://matomo.org/) : solution open source, auto-hébergeable, offrant un contrôle complet sur les données collectées. Il peut être configuré pour respecter les [conditions d'exemption de consentement de la CNIL](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience) : finalité limitée à la mesure d'audience, statistiques anonymes, aucun recoupement avec d'autres traitements ni suivi d'un site à l'autre. L'exemption dépend de cette configuration, pas de l'outil lui-même.
- [**Plausible Analytics**](https://plausible.io/) : ne dépose aucun cookie et ne génère aucun identifiant persistant. Un visiteur est reconnu pendant une journée par un hash de son adresse IP, de son user-agent, du domaine du site et d'un sel renouvelé et supprimé toutes les 24 heures ; l'adresse IP et le user-agent eux-mêmes ne sont jamais stockés. Les données sont hébergées et traitées dans l'Union européenne.

Ces deux outils fournissent les statistiques de parcours demandées par le critère (pages visitées, temps passé, actions effectuées) sans cookie tiers ni empreinte persistante.

{{% /tab %}}

{{% tab tabName="Détection technique d'un allongement de parcours" %}}

Profil(s) métier concerné(s) : Développeur, Responsable Qualité

En complément des [outils d'analyse d'audience](#complement-outils-danalyse-respectueux-de-la-vie-privee), le critère demande aussi de mesurer des « indicateurs techniques des parcours identifiés » et de les suivre dans le temps. Trois outils permettent de répondre spécifiquement à ce volet, à des étapes différentes du cycle de vie :

- [**Lighthouse CI**](https://github.com/GoogleChrome/lighthouse-ci) (Google, open source) s'intègre au pipeline d'intégration continue et fait échouer le build si le LCP, le TBT ou le poids des ressources dépassent un budget défini. Il mesure des pages isolées : pour un parcours de plusieurs pages, les [« {{< lang en >}}user flows{{< /lang >}} »](https://github.com/GoogleChrome/lighthouse/blob/main/docs/user-flows.md) de Lighthouse enchaînent les étapes d'un parcours scripté, dans un script Node que le pipeline peut exécuter. Un allongement est ainsi détecté **avant** la mise en production.
- [**WebPageTest**](https://www.webpagetest.org/) rejoue un parcours scripté depuis plusieurs localisations. La programmation de tests récurrents et les alertes relèvent des offres payantes de Catchpoint, son éditeur.
- [**PostHog**](https://posthog.com/) (open source, auto-hébergeable) analyse les chemins réels des utilisateurs (« Paths »). Son enregistrement de session capture en revanche le comportement de chaque visiteur et demande son consentement : il ne répond pas à l'exigence d'un système « non intrusif et respectueux de la vie privée ».

Les deux premiers testent un parcours avant la mise en production, le troisième observe les parcours réels.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

Le critère 4.3 rejoint la [recommandation n°7 de la famille UX/UI](https://gr491.isit-europe.org/?famille=uxui&num_reco=7) du [GR491](https://gr491.isit-europe.org/) (INR), « "{{< lang en >}}Barebone Iteration{{< /lang >}}" : Itérer votre solution jusqu'au minimalisme "acceptable" par vos utilisateurs », dont quatre questions s'appliquent directement au parcours :

- « La solution a-t-elle été prototypée en amont, incluant le parcours utilisateur et les interactions ? »
- « Les comportements et retours des utilisateurs ont-ils été étudiés pour mieux répondre à leurs besoins ? »
- « Le chemin d'accès au service est-il le plus rapide et le plus simple possible ? »
- « Un processus d'amélioration continue a-t-il été mis en place ? »

On y retrouve la démarche itérative (prototypage, observation des usages, amélioration continue) de la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du RGESN.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) couvre ce critère avec la fiche [**RWEB 0005 — « Optimiser le parcours utilisateur »**](https://rweb.greenit.fr/fr/fiches/RWEB_0005-optimiser-le-parcours-utilisateur), notée **5/5** en impact environnemental comme en degré de priorité. La fiche indique que le temps passé par l'utilisateur sur son terminal est le deuxième poste d'impact environnemental d'un service web.

Sa méthode : cibler les parcours les plus fréquents, réduire le nombre d'étapes, éliminer les éléments superflus, identifier les points de friction et fournir des messages d'erreur clairs. Principe de validation : le nombre de points de friction identifiés doit être ramené à zéro.

Elle cite quatre exemples : faciliter les commandes répétées à partir de l'historique, permettre un achat sans création de compte obligatoire, autoriser une saisie directe plutôt qu'un import de fichier, et mettre en avant les filtres et champs les plus utilisés.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI

Le [Guide d'écoconception de services numériques](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/) des Designers Éthiques cite **explicitement le critère 4.3** dans sa section [**4. Simplifier le parcours et fluidifier l'expérience**](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/4-simplifier-le-parcours-et-fluidifier-l-experience) : « Optimiser le parcours de navigation pour chaque fonctionnalité principale permet de valider le critère 4.3 » du RGESN.

Le guide résume la démarche en quatre questions :

- Quelle est l'unité fonctionnelle ?
- Combien d'étapes sont nécessaires ?
- Le parcours est-il accessible ?
- Comment améliorer le taux de conversion tout en raccourcissant le chemin ?

Le guide cite un exemple : le site du gouvernement britannique ([GOV.UK](https://www.gov.uk/)) permet de trouver une information fiscale en seulement **4 pages**, chacune notée A ou B sur [EcoIndex](https://www.ecoindex.fr/).

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

Dans une [interview donnée aux Designers Éthiques](https://livre-ethique-numerique.designersethiques.org/content/interviews/interview-gauthier_roussilhe.html) en 2019, [Gauthier Roussilhe](https://gauthierroussilhe.com/) raconte : « Quand je participe à des ateliers avec des UX Designers, j'aime leur demander de concevoir un site web pour 3 Watts heure pour 1000 visites. Ils ne savent pas faire. » Contraindre un parcours par un budget énergétique suppose des repères chiffrés qui ne font pas partie de la formation des designers. C'est l'esprit du critère 4.3, qui demande de suivre des « indicateurs techniques » (requêtes, poids) en plus des indicateurs UX.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) couvrent ce critère à travers deux recommandations complémentaires :

- [**« {{< lang en >}}Design efficient and streamlined user journeys{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#design-efficient-and-streamlined-user-journeys) : « {{< lang en >}}Design user journeys that are clear and efficient. Use established design patterns that people already understand.{{< /lang >}} » La même fiche recommande de fournir un plan de site lisible par un humain pour les services complexes, et une navigation claire permettant de trouver rapidement le contenu recherché.
- [**« {{< lang en >}}Audit and test for bugs or issues requiring resolution{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#audit-and-test-for-bugs-or-issues-requiring-resolution), critère de succès « {{< lang en >}}Performance testing{{< /lang >}} » : « {{< lang en >}}Identify and resolve bottlenecks or issues in the underlying code or infrastructure which could impact sustainability and performance to encourage a smooth, frictionless user journey. Account for both simulated and real-world metrics. Monitor performance across every release cycle using appropriate tooling or through research and auditing.{{< /lang >}} » Ce suivi à chaque publication correspond au suivi dans la durée demandé par le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle).

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non validé »** : « Aucune analyse UX du produit en production n'a été identifiée à ce jour. » Le critère ne se vérifie pas par une inspection du service : il demande une démarche suivie dans la durée (études UX, statistiques, indicateurs techniques), et c'est elle qui manque.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) le marque **« Validé »**. Le parcours principal, créer et publier un arrêté de circulation, s'appuie sur un affichage progressif : par exemple, les champs d'exception « ne sont visibles que lorsqu'on clique sur "Définir une exception" ». Les indicateurs techniques sont mesurés avec GreenIT-Analysis. En revanche, Matomo vient seulement d'être installé : le suivi statistique dans la durée, demandé par le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle), n'a pas encore commencé.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le valide aussi : la billetterie et les horaires sont « mis en évidence en haut de chaque page », et l'optimisation des parcours est « vérifiée via des mesures ». Ces mesures ne sont pas publiées, ce qui empêche un tiers de les vérifier.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) le valident avec « peu de fonctionnalité principale », dont « le fonctionnement est clairement indiqué » (évaluation du 28 mai 2024), sans mesure ni statistique.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

- le [critère 1.2](../../strategie/1-2_cibles-utilisatrices/) (cibles utilisatrices) : les parcours essentiels se déduisent des besoins des cibles ;
- le [critère 4.2](../4-2_defilement-infini/) (défilement infini) : une pagination ou un bouton « voir plus » plutôt qu'une liste sans fin ;
- le [critère 6.1](../../frontend/6-1_poids-requetes-ecran/) (poids et requêtes par écran) : chaque écran du parcours a son budget ;
- le [critère 4.14](../4-14_dark-patterns/) (procédés manipulatoires) : un parcours allongé à dessein en est un.

{{% /tab %}}
{{< /tabs >}}
