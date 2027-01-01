---
weight: 900
title: "2.9 - Composants d'interface prêts à l'emploi"
description: "Critère 2.9 du RGESN : pourquoi et comment comparer les impacts environnementaux des composants d'interface et des design systems prêts à l'emploi."
icon: "widgets"
date: "2026-07-14T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique a-t-il pris en compte les impacts environnementaux des composants d'interface prêts à l'emploi utilisés ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Spécifications |
| **Critère** | 2.9 |
| **Phase** | Conception |
| **Priorité** | Modéré |
| **Difficulté** | Fort |
| **Applicabilité** | N/A si le service numérique ne repose pas sur des composants d'interface prêts à l'emploi |
| **Métiers concernés** | Designer, Développeur, Responsable IT |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.9/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Connaître les impacts environnementaux des composants d'interface (boutons, formulaires…), des systèmes de design qui sont des surcouches aux interfaces du système d'exploitation, utilisés dans le service numérique.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Comparer les impacts environnementaux des composants d'interface prêts à l'emploi utilisés dans le service numérique afin d'être en mesure d'utiliser les solutions les plus sobres. Par exemple, mesurer et comparer leur poids en termes d'utilisation de ressources (taille des fichiers, quantité de données transférées).

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Vérifier si les composants d'interface utilisés sont conçus de manière à réduire leurs impacts environnementaux.

Pour cela, prendre en compte ou effectuer, le cas échéant, des mesures comparatives entre les différents composants similaires et choisir ceux qui présentent les meilleures performances environnementales. Les éléments suivants peuvent être considérés : l'utilisation de méthodes de compression efficaces, l'optimisation des ressources, la minimisation des transferts de données, l'utilisation de techniques de conception légère, etc.

Le critère est validé si la majorité des composants d'interfaces utilisés par le service sont estimés performants écologiquement, en prenant notamment en compte les critères susmentionnés lorsque applicables à la fonctionnalité visée. Les choix effectués et la minimisation de l'empreinte environnementale des composants devrait également être documentée dans la déclaration d'écoconception.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Designer

**1. Mesurer la part de chaque composant réellement utilisée.** Le panneau **Coverage** des outils de développement de Chrome indique, pour chaque fichier CSS et JavaScript, la part qui sert à la page. Mesures du 12 décembre 2026, au chargement de trois pages publiques construites avec le Système de design de l'État (DSFR), à 1 366 × 768 px. Les fichiers de code.gouv.fr et de service-public.gouv.fr sont ceux de la version 1.14 du DSFR :

| Page | Fichier | Poids brut | Part utilisée au chargement |
|---|---|---|---|
| code.gouv.fr | `dsfr.min.css` | 715 Ko | 14,9 % |
| code.gouv.fr | `utility.min.css` (icônes et classes utilitaires) | 345 Ko | 0,3 % |
| service-public.gouv.fr | `dsfr.min.css` | 715 Ko | 15,7 % |
| service-public.gouv.fr | `utility.min.css` (icônes et classes utilitaires) | 345 Ko | 0,3 % |
| DiaLog | feuille de style principale | 457 Ko | 21,4 % |

La mesure ne compte que les règles appliquées au chargement, sans survol, menu ouvert ni autre largeur d'écran : elle sous-estime l'usage réel, mais l'ordre de grandeur est net.

**2. Comparer avec les alternatives**, comme le demande le moyen de test. Poids des fichiers complets distribués par jsDelivr, transférés en gzip, mesurés le même jour :

| Système de design | CSS | JavaScript |
|---|---|---|
| [Pico CSS](https://picocss.com/) 2.1.1 | 11,7 Ko | aucun |
| [Bootstrap](https://getbootstrap.com/) 5.3.8 | 30,7 Ko | 23,8 Ko |
| [Bulma](https://bulma.io/) 1.0.4 | 65,0 Ko | aucun |
| [DSFR](https://www.systeme-de-design.gouv.fr/) 1.15.4 | 93,7 Ko | 29,9 Ko |

Ces systèmes ne rendent pas les mêmes services : le DSFR, obligatoire pour les sites de l'État (voir les [« Retours d'expérience »](#plus-loin-retours-dexperience)), intègre l'accessibilité et l'identité de l'État. La comparaison sert alors à choisir ce qu'on importe, plus qu'à changer de système.

**3. N'importer que ce qui sert.** Le DSFR publie ses icônes par catégorie : dans sa version 1.15.4, `icons-system.min.css` pèse 42 Ko brut, contre 356 Ko pour `icons.min.css`, qui les regroupe toutes. Bootstrap permet d'importer ses modules Sass un par un plutôt que sa feuille complète. Après la construction, un outil comme [PurgeCSS](https://purgecss.com/) retire les règles qu'aucune page n'utilise. Avant d'ajouter un composant, vérifier ce que le navigateur propose déjà ([critère 4.5](../../ux-ui/4-5_composants-natifs/)) : `<dialog>`, `<details>`, `<input type="date">`.

**4. Fixer un plafond par fichier en intégration continue**, avec un outil comme [size-limit](https://github.com/ai/size-limit), qui fait échouer la construction quand un fichier dépasse le poids fixé, en plus du budget par écran du [critère 6.1](../../frontend/6-1_poids-requetes-ecran/).

**5. Documenter** dans la déclaration d'écoconception les composants utilisés, leur poids mesuré, les alternatives comparées et ce qui a été retiré ou allégé.

{{% /tab %}}

{{% tab tabName="Outils de mesure" %}}

Profil(s) métier concerné(s) : Développeur, Designer

Pour comparer objectivement le poids de composants d'interface avant de les intégrer, plutôt que de le découvrir une fois le service en production :

- [Bundlephobia](https://bundlephobia.com/) donne, pour n'importe quel package npm, sa taille minifiée et gzippée, son temps de téléchargement estimé, ses sous-dépendances et sa compatibilité avec le tree-shaking — utile pour comparer deux bibliothèques de composants avant de choisir (ex. une librairie de date-picker complète face à une alternative plus légère).
- [Import Cost](https://marketplace.visualstudio.com/items?itemName=wix.vscode-import-cost) (extension VS Code, basée sur le même principe que Bundlephobia) affiche directement dans l'éditeur, ligne par ligne, le poids réel de chaque import — en tenant compte du tree-shaking, donc du composant effectivement importé plutôt que de la bibliothèque entière.

Ces deux outils ne mesurent que les paquets npm. Pour Python, [python-package-size](https://pypi.org/project/python-package-size/) donne le poids sur disque d'un paquet avec ses dépendances (dernière version publiée en novembre 2023) ; pour Java et Android, le [Dependency Analysis Gradle Plugin](https://github.com/autonomousapps/dependency-analysis-gradle-plugin) repère les dépendances inutilisées ou mal déclarées. Ces outils répondent à la question que pose l'onglet [« INR - GR491 »](#sources-inr-gr491) : un système de design complet importé pour un seul composant signale une dépendance non optimisée.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur, Designer

Le critère 2.9 rejoint la [recommandation n°3 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=3) du [GR491](https://gr491.isit-europe.org/) (INR), « Utiliser les environnements et outils qui permettent de limiter les impacts », qui pose des questions directement transposables aux design systems et bibliothèques de composants : « Les bibliothèques utilisées permettent-elles de ne prendre que les composants effectivement utiles ? », « Les dépendances non utilisées sont-elles identifiées et retirées ? », « Est-ce que la fonctionnalité attendue ne pourrait pas être mise en place avec les capacités natives du navigateur ? ».

Cette dernière question est celle du [critère 4.5](../../ux-ui/4-5_composants-natifs/) (composants natifs).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) consacrent une recommandation dédiée aux design systems, [**« {{< lang en >}}Use a design system for interface consistency{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-a-design-system-for-interface-consistency) : utiliser un design system pour les projets importants ou à contributeurs multiples, en s'appuyant sur des composants réutilisables basés sur les standards du web, en ne chargeant que les composants effectivement nécessaires à chaque page ou fonctionnalité, et en maintenant le système via une gouvernance claire (propriété, versionnage, documentation à jour).

Une seconde recommandation, [**« {{< lang en >}}Use optimized web typography{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-optimized-web-typography), complète le critère sur un point précis et souvent oublié des design systems : limiter le nombre et la complexité des polices chargées, et restreindre les axes des polices variables aux seuls besoins réels du projet pour réduire la taille du fichier.

{{% /tab %}}

{{% tab tabName="RWP (GreenIT)" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Sous WordPress, le composant prêt à l'emploi le plus lourd est souvent le **constructeur de pages**. Le [RWP](https://rwp.greenit.fr/), déclinaison WordPress du référentiel RWEB par le Collectif GreenIT, lui consacre deux fiches :

- [**RWP 3.12 — « Utiliser le constructeur de pages Gutenberg »**](https://rwp.greenit.fr/fr/fiches/RWP_3.12-utiliser-le-constructeur-de-pages-gutenberg) : un constructeur ajouté, comme Elementor ou Divi, va « alourdir de manière très conséquente le poids des pages en surchargeant le CSS ». L'éditeur natif, Gutenberg, propose déjà les blocs courants (titres, images, colonnes, boutons) ;
- [**RWP 3.08 — « Choisir son thème »**](https://rwp.greenit.fr/fr/fiches/RWP_3.08-choisir-son-theme) : un thème compatible avec Gutenberg, qui « ne propose pas plus que ce dont vous avez besoin », sans constructeur ni extensions superflues.

Pour appliquer le moyen de test, mesurer une page type construite avec le constructeur, puis avec Gutenberg : c'est la comparaison que demande le critère.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non validé »** : « Le service numérique a recours à des composants prêts à l'emploi basés sur Bootstrap 4. Aucune information n'a été trouvée sur la minimisation de l'impact environnemental de cette technologie. »

Bootstrap, largement adopté, est ici utilisé par défaut, sans comparaison avec des alternatives plus légères ou avec les composants natifs du navigateur. Le critère ne demande pas d'abandonner Bootstrap, mais de montrer que ce choix a été examiné.

À l'inverse, le [DSFR (Système de Design de l'État)](https://www.systeme-de-design.gouv.fr/), obligatoire pour les sites de l'État depuis juillet 2023, illustre la démarche côté fournisseur du design system plutôt que côté service qui le consomme. Dans une [interview donnée à la mission Numérique écoresponsable](https://ecoresponsable.numerique.gouv.fr/actualites/parolesdexperts-episode7-DSFR/), Maxime Beaugrand (responsable du DSFR) explique : « on va travailler avec l'équipe en charge du RGESN pour pouvoir l'appliquer au design system composant par composant et critère par critère. » Il cite un chantier prévu pour une future version 2 (interview publiée le 7 janvier 2025, alors que la version actuelle est la 1.15) : l'intégration d'une **typographie variable**, pour que les utilisateurs du DSFR n'aient plus à charger 3 ou 4 fichiers de police différents mais un seul fichier gérant tous les niveaux de graisse et de taille — une optimisation que recommande aussi le W3C (onglet [« {{< lang en >}}W3C - Web Sustainability Guidelines{{< /lang >}} »](#sources-w3c-web-sustainability-guidelines)).

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (site porté par l'ADEME, audit Conserto) a développé son propre thème, avec des composants « open source et bien optimisés », mais l'audit relève qu'un composant tiers, le calculateur impactco2.fr, alourdit nettement une page (voir les [« Retours d'expérience »](../2-10_services-tiers/#plus-loin-retours-dexperience) du critère 2.10).

L'épisode 12 du talk-show [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) raconte un composant remis en question : le métier demandait, sur la page d'accueil d'un site public, une carte de France interactive prête à l'emploi de **3 Mo**, chargée par tous les visiteurs de la page la plus fréquentée du site. L'équipe a gardé la carte, le besoin étant réel, mais ne la charge plus qu'à la demande de l'utilisateur : seuls les visiteurs qui s'en servent téléchargent les 3 Mo.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Designer, Développeur

- le [critère 4.5](../../ux-ui/4-5_composants-natifs/) (composants natifs) : avant un composant prêt à l'emploi, vérifier ce que le navigateur propose déjà ;
- le [critère 3.1](../../architecture/3-1_architecture-composants/) (composants écoconçus) : la même évaluation, pour les briques d'architecture ;
- le [critère 6.5](../../frontend/6-5_chargement-ressources/) (chargement des seules ressources utiles) : ne charger que les composants de la bibliothèque qui servent ;
- le [critère 4.8](../../ux-ui/4-8_polices-caracteres/) (polices de caractères) : les polices qu'apporte un système de design.

{{% /tab %}}
{{< /tabs >}}
