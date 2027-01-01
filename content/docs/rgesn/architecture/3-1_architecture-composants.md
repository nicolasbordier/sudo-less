---
weight: 100
title: "3.1 - Architecture, ressources et composants écoconçus"
description: "Critère 3.1 du RGESN : pourquoi et comment vérifier que l'architecture, les frameworks et les composants utilisés sont eux-mêmes conçus pour réduire leurs impacts environnementaux."
icon: "extension"
date: "2026-07-14T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique repose-t-il sur une architecture, des ressources ou des composants conçus pour réduire leurs propres impacts environnementaux ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Architecture |
| **Critère** | 3.1 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Fort |
| **Applicabilité** | N/A si le service ne repose pas sur des composants |
| **Métiers concernés** | Architecte Système, Développeur, Responsable RSE/Numérique soutenable |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.1/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Le service numérique peut dépendre d'une architecture, de composants qui ne sont pas développés par la même équipe ou qui sont fournis par des frameworks de production. Il s'agit alors de s'assurer que ces dépendances sont également conçues de manière à réduire leurs propres impacts environnementaux.

Certains composants sont particulièrement intensifs en termes de consommation énergétique et en ressources, et devraient être évités (par exemple : minage, réalité virtuelle/augmentée requérant l'acquisition d'un terminal dédié, certains algorithmes d'apprentissage…).

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

S'assurer que l'architecture, les ressources et les composants utilisés dans le service numérique, notamment les frameworks pour le frontend et backend, sont délibérément conçus pour minimiser leurs impacts environnementaux. Ceux-ci respectent-ils les critères du référentiel ? Plus spécifiquement :

- **Évaluation des frameworks** : examiner les frameworks utilisés pour le développement du frontend et du backend en termes d'écoconception. L'analyse pourra notamment prendre en compte : l'utilisation efficace des ressources matérielles et énergétiques, l'utilisation de technique de compression efficace, l'optimisation des requêtes client-serveur.
- **Évaluation des composants** : vérifier si les composants, qu'ils soient internes ou externes, suivent des principes d'écoconception. L'analyse pourra notamment prendre en compte : l'utilisation efficace des ressources matérielles et énergétiques, l'utilisation de technique de compression efficace, l'optimisation des requêtes client-serveur.

Voir aussi les critères 2.9 et 2.10 pour la prise en compte des impacts des composants d'interface et des services tiers.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Vérification de la mise en œuvre en analysant et optimisant l'empreinte environnementale pour évaluer la performance énergétique des composants et des frameworks. S'assurer notamment que le service ne s'appuie pas sur des briques technologiques particulièrement énergivores et consommatrices en ressources (apprentissage automatique, minage, métavers en particulier). En cas de recours à ce type de technologie, la solution la plus sobre en termes de consommation en ressources doit être utilisée par défaut, et le choix doit être documenté dans la déclaration d'écoconception du service numérique.

Le choix d'architecture et de composants est à documenter dans la déclaration d'écoconception au regard de l'impact environnemental (en vérifiant notamment la validation par ces éléments des critères 2.9 et 2.10 de ce référentiel), en intégrant un comparatif avec les autres options possibles.

Le critère est validé si le choix de frameworks et composants de l'architecture a été fait en prenant en compte leur empreinte environnementale et l'écoconception, et qu'il est documenté dans la déclaration d'écoconception du service.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

**1. Inventorier les briques de l'architecture**, avec leur version : frameworks front et back, environnement d'exécution, base de données, intergiciels, composants d'interface ([critère 2.9](../../specifications/2-9_composants-interface/#complement-mise-en-oeuvre)) et services tiers ([critère 2.10](../../specifications/2-10_services-tiers/#complement-mise-en-oeuvre)). Signaler d'emblée celles que vise le moyen de test : apprentissage automatique ([famille Algorithmie](../../algorithmie/)), minage et mécanismes de consensus ([critère 7.4](../../backend/7-4_mecanisme-consensus/)), réalité virtuelle ou augmentée. Leur présence impose la solution la plus sobre par défaut et une justification écrite.

**2. Comparer au moins deux options pour chaque choix structurant**, puisque le moyen de test demande « un comparatif avec les autres options possibles ». Les classements génériques (onglets [« Étude énergie par langage »](#sources-etude-energie-par-langage) et [« Benchmarks frameworks API »](#complement-benchmarks-frameworks-api)) orientent le choix ; une mesure sur un prototype de la fonctionnalité la plus fréquente le tranche :

| Mesure | Front | Back |
|---|---|---|
| Ressources | poids transféré et requêtes du premier écran ([critère 6.1](../../frontend/6-1_poids-requetes-ecran/)) | processeur et mémoire sous une charge fixe, avec le scénario k6 du [critère 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) et `docker stats` |
| Calcul | temps d'exécution JavaScript (onglet **Performance** des outils de développement) | énergie estimée par CodeCarbon pour un traitement Python (onglet [« Outils de mesure »](#complement-outils-de-mesure)) |
| Échanges | compression des ressources ([critère 6.3](../../frontend/6-3_compression-ressources/)) | format et nombre des appels ([critère 3.3](../3-3_evolution-protocoles/#complement-protocoles-dechange-de-donnees)) |

Ajouter à la comparaison la durée de maintenance de chaque option : une version sans support à long terme oblige à migrer plus souvent ([critère 3.5](../3-5_dissociation-mises-a-jour/#complement-support-a-long-terme-lts)).

**3. Régler l'option retenue avant d'en changer** : construction en mode production, dernière version stable du langage et du framework (fiche RWEB 0029, onglet [« RWEB (GreenIT) »](#sources-rweb-greenit)), cache serveur ([critère 7.1](../../backend/7-1_cache-serveur/)), pages statiques ou rendues côté serveur quand l'interactivité ne justifie pas une application monopage.

**4. Documenter** dans la déclaration d'écoconception : les briques retenues, le comparatif avec les options écartées et leurs mesures, l'état des critères 2.9 et 2.10, et la justification de toute brique énergivore, comme le demande le moyen de test.

{{% /tab %}}

{{% tab tabName="Outils de mesure" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Système

Pour mesurer la consommation d'un composant ou d'un algorithme plutôt que de se fier à un classement générique :

- [CodeCarbon](https://github.com/mlco2/codecarbon), développé à l'origine par des bénévoles de l'institut Mila et de Data For Good, est un paquet Python qui s'installe avec `pip install codecarbon` et s'utilise avec le décorateur `@track_emissions` sur la fonction à mesurer. Sous Linux, il lit les compteurs d'énergie du processeur (RAPL) quand ils sont accessibles, et l'estime sinon d'après la charge. Il convertit le résultat en CO2 équivalent selon l'intensité carbone de l'électricité locale. Il convient aux « algorithmes d'apprentissage » que cite l'objectif du critère.
- [Scaphandre](https://github.com/hubblo-org/scaphandre) mesure la consommation de chaque processus, quel que soit son langage : il sert à comparer deux frameworks back-end sous la même charge (voir les pages [Outils > Dev Back](../../../outils/par-metier/dev-back/) et [Outils > Run](../../../outils/par-phase-projet/run/)).

{{% /tab %}}

{{% tab tabName="Benchmarks frameworks API" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Système

Une fois le langage choisi, l'écart entre deux frameworks du **même** écosystème peut lui aussi être significatif. [TechEmpower Framework Benchmarks](https://github.com/TechEmpower/FrameworkBenchmarks) reste la référence la plus large pour comparer des frameworks API entre eux (plaintext, sérialisation JSON, requêtes base de données) : elle couvre notamment [Actix](https://actix.rs/), [Axum](https://github.com/tokio-rs/axum) et [Rocket](https://rocket.rs/) côté Rust, Quarkus côté Java, [FastAPI](https://fastapi.tiangolo.com/) côté Python, ainsi que plusieurs frameworks Go. À noter : le projet a été **archivé en mars 2026** — les derniers résultats publiés restent utilisables pour comparer l'ordre de grandeur entre frameworks d'un même écosystème, mais ne sont plus mis à jour.

Côté Java spécifiquement, [Quarkus](https://quarkus.io/) compilé en natif avec [GraalVM](https://www.graalvm.org/) change la donne par rapport à un déploiement JVM classique : la documentation officielle de Quarkus donne l'exemple d'une application `getting-started` démarrant en **0,012 s** en mode natif (contre plusieurs secondes en JVM traditionnelle), la JVM embarquée étant réduite et les métadonnées de classes résolues à la compilation plutôt qu'à l'exécution. Quarkus natif se comporte ainsi davantage comme un binaire compilé, proche de Go ou Rust en démarrage et en empreinte mémoire, que comme une JVM traditionnelle.

Un débit de requêtes plus élevé n'est pas strictement équivalent à une consommation énergétique plus faible (cela dépend aussi du profil de charge et du matériel), mais traiter plus de requêtes avec le même CPU va structurellement dans le même sens que l'[étude Pereira et al.](#sources-etude-energie-par-langage) : moins de temps CPU par requête, c'est moins d'énergie consommée pour un même service rendu.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Système

Le critère 3.1 rejoint la [recommandation n°2 de la famille Back-end](https://gr491.isit-europe.org/?famille=backend&num_reco=2) du [GR491](https://gr491.isit-europe.org/) (INR), « Utiliser les composants techniques qui améliorent les aspects NR, sécurité et performance », qui décline la question « évaluation des frameworks » en critères directement actionnables : « Existe-t-il un framework/library plus léger répondant au besoin fonctionnel ? », « Est-ce qu'une solution Open Source est disponible pour le besoin fonctionnel ? », « Peut-on réduire les dépendances avec un composant alternatif ? », « A-t-on évalué l'arbre de dépendance des composants intégrés ? »

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Système

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) est la source la plus riche en correspondances sur ce critère (13 fiches au total). En voici trois particulièrement représentatives du critère 3.1 :

- [**RWEB 0029 — « Utiliser la version la plus récente du langage et de la plate-forme »**](https://rweb.greenit.fr/fr/fiches/RWEB_0029-utiliser-la-version-la-plus-recente-du-langage) : chaque nouvelle version d'un langage serveur apporte des gains de performance et de gestion mémoire — exemple donné : PHP 8.0 et son compilateur JIT (Just in Time), qui compile et met en cache certaines parties du code, améliorant à la fois la performance et la gestion mémoire.
- [**RWEB 0068 — « Utiliser certains forks applicatifs orientés "performance" »**](https://rweb.greenit.fr/fr/fiches/RWEB_0068-utiliser-certains-forks-applicatifs-orientes-performance) : un fork optimisé d'un logiciel open source offre généralement le même périmètre fonctionnel pour une consommation de ressources réduite — exemple donné : préférer [KeyDB](https://docs.keydb.dev/) (fork multi-thread de Redis) à Redis lui-même. KeyDB n'a toutefois publié aucune version depuis octobre 2023 ; le fork de Redis activement maintenu est aujourd'hui [Valkey](https://valkey.io/), sous l'égide de la Linux Foundation.
- [**RWEB 0086 — « Utiliser un serveur asynchrone »**](https://rweb.greenit.fr/fr/fiches/RWEB_0086-utiliser-un-serveur-asynchrone) : les serveurs asynchrones ([Nginx](https://nginx.org/), Node.js…) évitent de créer un processus ou un thread par requête. Chiffre donné : Nginx sert 2 fois plus de requêtes par seconde qu'[Apache](https://httpd.apache.org/).

{{% /tab %}}

{{% tab tabName="Étude énergie par langage" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Système

Pour objectiver le choix d'un langage ou d'un framework backend, l'étude de référence [« {{< lang en >}}Ranking Programming Languages by Energy Efficiency{{< /lang >}} »](https://haslab.github.io/SAFER/scp21.pdf) (Pereira et al., Science of Computer Programming, Elsevier, 2021) mesure la consommation énergétique de 27 langages sur des benchmarks identiques. Résultats normalisés par rapport au langage le plus efficace (C = 1,00) : Rust 1,03, Java 1,98, JavaScript 4,45, Python 75,88, et Perl 79,58, qui ferme le classement.

Ce classement est discuté. L'étude [« {{< lang en >}}It's Not Easy Being Green: On the Energy Efficiency of Programming Languages{{< /lang >}} »](https://arxiv.org/abs/2410.05460) (van Kempen, Kwon, Nguyen et Berger, université du Massachusetts, présentée à la conférence ASE 2025) montre qu'à utilisation du processeur égale, l'énergie consommée est proportionnelle au temps d'exécution, quel que soit le langage. Ce qui compte est donc le temps de calcul et le nombre de cœurs occupés par le programme réel, plus que le nom du langage : c'est ce que mesure la comparaison sur prototype de l'étape 2 de la [« Mise en œuvre »](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Architecte Système, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) ont trois recommandations qui recoupent directement le critère 3.1 :

- [**« {{< lang en >}}Use the latest stable language version{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-latest-stable-language-version) : utiliser la dernière version stable du langage et du framework choisis, comme la fiche [RWEB 0029](#sources-rweb-greenit).
- [**« {{< lang en >}}Use dependencies sparingly and maintain them{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-dependencies-sparingly-and-maintain-them) : revoir régulièrement les dépendances pour retirer les bibliothèques inutilisées, limiter les dépendances externes au strict nécessaire, et ne pas remplacer des bibliothèques de sécurité éprouvées par des implémentations maison au nom de la sobriété.
- [**« {{< lang en >}}Use the most efficient solution for your service{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-most-efficient-solution-for-your-service) : privilégier l'approche la plus performante pour le besoin réel, en pesant effort de développement contre performance et impact environnemental — un code sur-mesure bien maîtrisé n'est pas toujours le choix le plus sobre face à une solution existante déjà optimisée.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non validé »**, en nommant précisément sa stack technique : « Le développement du backend et frontend s'appuient sur Spring Boot (Java 8) et Angular 17. Aucune étude n'est disponible démontrant un engagement de ces frameworks dans une démarche d'écoconception. »

Le critère ne juge pas le langage, mais demande un choix comparé et documenté : c'est ce qui manque à FACE, comme pour les critères [2.6](../../specifications/2-6_revue-conception-code/) et [2.7](../../specifications/2-7_maintenance-decommissionnement/) de la même déclaration. Les versions citées posent un autre problème. Angular 17 n'est plus maintenu depuis mai 2025, et Spring Boot ne fonctionne avec Java 8 que dans sa branche 2.x, dont la maintenance open source a pris fin en 2023. C'est ce que visent la fiche [RWEB 0029](#sources-rweb-greenit) et la recommandation du W3C sur la dernière version stable, et la durée de support entre dans le comparatif de l'étape 2 de la [« Mise en œuvre »](#complement-mise-en-oeuvre).

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) valide ce critère en justifiant son choix : Symfony et le moteur de gabarits Twig produisent les pages côté serveur, et les bibliothèques Hotwire (Turbo, Stimulus) n'ajoutent l'interactivité que là où elle sert, « en réduisant considérablement la quantité de JavaScript envoyée, compilée et exécutée sur les terminaux ». C'est l'option inverse de l'application monopage Angular de FACE. Il manque toutefois ce que demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) : un comparatif mesuré avec les options écartées.

Le cabinet [Davidson](https://www.davidson.fr/blog/on-a-reussi-a-mesurer-une-pratique-deco-conception) a mené ce type de comparaison : une même application, en monolithe PHP/MySQL puis en microservices Rust, mesurée sur 20 exécutions (énergie, transfert réseau, stockage). Rust consomme nettement moins d'énergie que PHP, mais les microservices augmentent le trafic réseau, les échanges internes au monolithe devenant des appels entre services. Davidson pose aussi la question du **retour sur investissement carbone** : une réécriture qui mobilise une équipe pendant un an pour gagner quelques watts doit fonctionner longtemps avant d'amortir son propre coût.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Architecte Système, Responsable RSE/Numérique soutenable

- le [critère 2.9](../../specifications/2-9_composants-interface/) (composants d'interface) : les composants prêts à l'emploi de l'interface, dont le moyen de test demande l'état ;
- le [critère 2.10](../../specifications/2-10_services-tiers/) (services tiers) : les services externes intégrés, également cités par le moyen de test ;
- le [critère 3.5](../3-5_dissociation-mises-a-jour/) (dissociation des mises à jour) : la durée de support des versions retenues ;
- le [critère 7.4](../../backend/7-4_mecanisme-consensus/) (mécanisme de consensus) : une des briques énergivores que vise le moyen de test.

{{% /tab %}}
{{< /tabs >}}
