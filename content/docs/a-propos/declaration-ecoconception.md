---
weight: 300
title: "Déclaration d'écoconception"
description: "Déclaration d'écoconception de sudo-less.dev selon le RGESN 2024 : score d'avancement, résultat de chaque critère et plan d'avancement."
icon: "fact_check"
date: "2026-07-05T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
draft: false
toc: true
---

Cette page est la déclaration d'écoconception propre à **sudo-less.dev**, rédigée selon le [RGESN](../../rgesn/). Vous cherchez plutôt à rédiger la vôtre ? Voir le [guide complet](../../declaration/) (contenu obligatoire, modèles officiels, formule de calcul du score).

| | |
|---|---|
| **Service évalué** | sudo-less.dev, publié à l'adresse [https://sudo-less.dev](https://sudo-less.dev/) |
| **Date de rédaction** | 31 octobre 2026 |
| **Dernière mise à jour** | 1er janvier 2027 |
| **Référentiel appliqué** | RGESN, version 2024 |
| **Méthode** | Auto-évaluation par le mainteneur du site, avec des mesures dans Chromium 155 et 159 et une évaluation d'empreinte avec l'API Boavizta |
| **Contact écoconception** | Le mainteneur du site, par les [issues du dépôt GitHub](https://github.com/nicolasbordier/sudo-less/issues) |

---

## Score d'avancement

| Score actuel | Score précédent | Score visé (octobre 2028) |
|---|---|---|
| **76 %** | Aucun, première déclaration | 80 % |

**42 critères validés sur 54 applicables** ; 24 critères ne s'appliquent pas au site. Le score pondère chaque critère par sa priorité :

| Priorité | Pondération | Critères applicables | Critères validés |
|---|---:|---:|---:|
| Prioritaire | 1,5 | 20 | 14 |
| Recommandé | 1,25 | 24 | 18 |
| Modéré | 1 | 10 | 10 |

Score = (14 × 1,5 + 18 × 1,25 + 10 × 1) / (20 × 1,5 + 24 × 1,25 + 10 × 1) = 53,5 / 70 = **76 %**.

Il était de 77 % jusqu'au 31 décembre 2026. Depuis le retrait de l'illustration de la page d'accueil, le site n'affiche plus d'image matricielle : les critères 5.1 et 5.2, qui étaient validés, ne s'appliquent plus et ne comptent donc plus dans le score.

Le 1er janvier 2027, le site est passé de GitHub Pages à OVHcloud. Le score n'en tient pas encore compte : les critères 2.8 et 8.1 à 8.7 seront réévalués quand le centre de données qui accueille le site sera connu.

Ce score mesure l'avancement dans le référentiel, pas l'impact environnemental du site. Le score visé suppose que les actions 1 à 3 du plan d'avancement soient réalisées ; il ne compte pas les critères d'hébergement, qui restent à réévaluer.

---

## Utilité du service

Les équipes qui débutent en écoconception ne savent pas par où commencer. Les référentiels (RGESN, GR491, RWEB, W3C…) se recoupent, chacun avec sa structure et son vocabulaire, et décrivent le résultat attendu plus souvent que la manière de l'obtenir. sudo-less part du RGESN et réunit, pour chaque critère, ce qu'en disent les autres référentiels, avec des exemples de mise en œuvre à copier et à adapter. Ce besoin a été recueilli auprès des publics visés (voir [Publics visés et besoins](#publics-visés-et-besoins)).

**Objectifs de développement durable.** Le site transmet les connaissances nécessaires au développement durable, ce que visent trois cibles des [ODD](https://sdgs.un.org/fr/goals) :

- **4.7** : faire acquérir à tous les apprenants les connaissances et compétences nécessaires pour promouvoir le développement durable ;
- **12.8** : donner à tous les informations et connaissances nécessaires au développement durable ;
- **13.3** : améliorer l'éducation, la sensibilisation et les capacités individuelles et institutionnelles en matière d'atténuation du changement climatique.

**Solutions existantes**, recensées dans la page [Autres référentiels](../../autres-referentiels/) :

| Solution | Limite pour ce besoin |
|---|---|
| Le RGESN seul, en ligne ou en PDF (131 pages) | Il décrit le résultat attendu et le moyen de le contrôler, rarement la configuration qui l'obtient. |
| Les autres référentiels, un par un : GR491, RWEB, Web Sustainability Guidelines, guide des Designers Éthiques… | Certains indiquent leur correspondance avec le RGESN (RWEB, RIA, REIPRO), mais aucun de ceux recensés ne réunit, critère par critère, ce que disent les autres. |
| Les formations et l'accompagnement | Ils répondent aux questions en direct, mais ne touchent que leurs participants, le temps de la session. Les questions de mise en œuvre se posent souvent ensuite, sur le projet. |
| Les livres et guides imprimés | Figés à leur date d'édition, alors que les référentiels, les outils et les versions des serveurs évoluent. |

**Réponses aux questions du moyen de test du critère 1.1 :**

1. **L'utilisation du numérique est-elle nécessaire ?** Oui. Les publics visés conçoivent des services numériques, et ce qu'ils cherchent se copie : configurations, commandes, liens vers les sources et les outils. Une page web se corrige à chaque nouvelle version d'un référentiel ou d'un outil, et reste gratuite pour tous.
2. **Existe-t-il d'autres solutions non numériques ?** La formation et les livres (tableau ci-dessus). Le site ne remplace pas la formation : il la prolonge, quand les questions de mise en œuvre se posent sur le projet.
3. **Quels sont les réels besoins justifiant la création du service ?** Trouver les bonnes pratiques pertinentes parmi des référentiels qui se recoupent, savoir les mettre en œuvre, et automatiser la mesure. Voir [Publics visés et besoins](#publics-visés-et-besoins).
4. **La valeur ajoutée du service justifie-t-elle les ressources mobilisées ?** Les ressources sont connues : 1,6 à 1,8 g CO2e par lecture d'une fiche, 16 à 18 kg CO2e par an pour une hypothèse de 10 000 lectures, et le temps du mainteneur. La valeur ajoutée n'est pas mesurée : elle s'apprécie à chaque revue annuelle, d'après les [statistiques de visite](#statistiques-de-visite), les retours des participants aux formations, les issues et les retours d'expérience proposés. Si le site cesse d'être utilisé, sa [fin de vie](#maintenance-et-fin-de-vie) est prévue.
5. **Est-ce qu'on crée plus de valeur qu'on en détruit ?** Probablement, sans pouvoir le démontrer : le gain dépend de ce que les équipes appliquent ensuite sur leurs propres services, ce qui n'est pas suivi. Les conséquences négatives, effets rebond compris, sont décrites dans l'[arbre des conséquences](../revue-conception/#arbre-des-conséquences).
6. **Pour chaque fonctionnalité, est-elle vraiment nécessaire ?** La [revue de conception](../revue-conception/) examine huit fonctionnalités. Toutes sont gardées ; la page d'accueil a été allégée, et la recherche ne se charge qu'à la première saisie.
7. **Que se passerait-il si on ne l'avait pas ?** Les équipes partiraient du PDF du RGESN, chercheraient elles-mêmes les référentiels complémentaires, site par site, et trouveraient seules la configuration, souvent par essais et erreurs. C'est le [scénario de référence](../revue-conception/#scénario-de-référence) de la revue de conception.

---

## Publics visés et besoins

**Recueil.** Le mainteneur du site forme et accompagne des équipes à l'écoconception de services numériques depuis 2020 : environ 1 000 participants, dans des organisations de toutes tailles, du groupe multinational à la PME, et de secteurs variés : assurance, banque, énergie, transport, luxe, télévision, aérospatiale, ESN, agences web. Ces formations sont certifiées Qualiopi : chacune commence par le recueil des attentes de chaque participant, et les échanges pendant la session font remonter les questions restées sans réponse.

**Publics visés :**

- **primaires** : les équipes qui débutent en écoconception, soit les porteurs de projet, designers UX, développeurs front, back et mobile, ops et architectes. Ce sont l'essentiel des participants aux formations. La rubrique [Bien débuter](../../getting-started/) les oriente par métier ;
- **secondaires** : les responsables RSE ou numérique soutenable, qui pilotent la démarche, les formateurs et accompagnateurs, qui peuvent réutiliser le contenu sous licence CC BY-SA, et les équipes qui mettent au point un agent IA d'écoconception, à partir de la [version Markdown des fiches](../contribuer/#agents-ia). Ce dernier public est une hypothèse du mainteneur, à vérifier pendant les formations.

**Besoins exprimés et choix du site :**

| Question récurrente en formation | Réponse du site |
|---|---|
| Où trouver les bonnes pratiques les plus pertinentes, alors que de nombreux référentiels se recoupent ? | Le RGESN sert de fil conducteur : chaque fiche réunit ce que disent les autres référentiels du même critère, et la page [Autres référentiels](../../autres-referentiels/) les présente par domaine. La rubrique Bien débuter indique par où commencer, par métier et par phase de projet. |
| Comment les mettre en œuvre ? Les référentiels décrivent le résultat attendu, par exemple des requêtes en HTTP/2 au minimum, rarement la configuration qui l'obtient. | Des onglets de mise en œuvre technique, à copier et à adapter : par exemple « Activer HTTP/2 et HTTP/3 » pour Nginx et Apache, dans la fiche [3.3](../../rgesn/architecture/3-3_evolution-protocoles/). Les [retours d'expérience](../../retours-experience/) montrent ce que des services réels ont fait. |
| Comment automatiser la mesure de l'empreinte et bloquer une version qui dépasse un seuil ? | Les fiches [1.4](../../rgesn/strategie/1-4_revue-ecoconception/) et [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/) automatisent les audits et bloquent une version hors budget, avec Lighthouse CI dans GitHub Actions. La fiche [1.5](../../rgesn/strategie/1-5_objectifs-environnementaux/) évalue l'empreinte, et la page [Outils](../../outils/) recense les outils par métier et par phase. |

**Limites.** Les besoins ont été recueillis pendant les formations, par le mainteneur, et non lors d'entretiens dédiés. Les participants sont des personnes que leur organisation a déjà engagées dans la démarche : celles qui n'ont jamais été formées sont moins représentées. Les besoins sont réexaminés à chaque revue annuelle, en octobre, d'après les questions posées en formation, les issues du dépôt et les [statistiques de visite](#statistiques-de-visite).

---

## Statistiques de visite

Depuis le 1er janvier 2027, le mainteneur suit la fréquentation du site avec les statistiques incluses dans l'hébergement, OVHcloud Web Statistics. Elles sont tirées des journaux du serveur : aucun script, aucun cookie et aucune requête ne s'ajoutent aux pages. OVHcloud [anonymise et agrège ces données](https://docs.ovhcloud.com/fr/guides/web-cloud/web-hosting/hosting-technical-specificities), et ne localise pas les visites plus précisément que la région.

Seuls quatre indicateurs sont relevés, parce que chacun peut changer une décision :

| Question | Indicateur | Décision qui en dépend |
|---|---|---|
| Le site est-il utilisé ? | Nombre de pages vues | Poursuivre le site ou préparer sa [fin de vie](#maintenance-et-fin-de-vie) ; remplacer l'hypothèse de 10 000 lectures par an |
| Dans quelles langues est-il lu ? | Pages vues par langue, d'après leur adresse (`/en/`, `/es/`, `/de/`) | Garder, améliorer ou retirer une traduction |
| Quels contenus servent ? | Pages les plus vues, pages introuvables | Relire d'abord les fiches les plus lues ; corriger les liens cassés |
| D'où viennent les visites ? | Pays et régions | Vérifier que les langues proposées correspondent aux lecteurs |

**Règles d'usage.** Les indicateurs sont relevés une fois par trimestre, puis examinés à la revue annuelle d'octobre. Seuls des totaux sont notés, sans suivi individuel. Les journaux bruts, qui contiennent les adresses IP, ne servent qu'à la sécurité et au diagnostic des pannes. Un indicateur qui n'a éclairé aucune décision en un an n'est plus relevé.

**Limites.** Une page vue n'est pas forcément lue. Une page revue depuis le cache du navigateur n'est pas comptée, alors que des robots peuvent l'être.

---

## Chemins critiques et unités fonctionnelles évalués

Quatre parcours ont été testés le 29 décembre 2026 dans Chromium 159, en français, en anglais, en espagnol et en allemand, sur trois écrans : 1 366 × 768, 1 200 × 720 et 390 × 844 pixels. Tous fonctionnent. Le premier a été testé de nouveau le 31 décembre 2026, avec la nouvelle page d'accueil.

1. Arriver sur la page d'accueil.
2. Ouvrir une fiche RGESN depuis le menu, et passer d'un onglet à l'autre.
3. Rechercher un terme, ici « cache », et ouvrir un résultat.
4. Consulter les pages de synthèse « Retours d'expérience » et « Autres référentiels ».

Poids des pages en français, cache désactivé et page entièrement défilée, arrondi au Ko supérieur. Le site construit était servi en local, compressé en gzip ; les fichiers envoyés par OVHcloud ont le même poids, à 2 % près. Les pages correspondantes en anglais, en espagnol et en allemand pèsent le même poids, à 1 Ko près.

| Page | Requêtes | Poids transféré |
|---|---:|---:|
| Accueil | 6 | 30 Ko |
| Sommaire de la documentation | 7 | 62 Ko |
| Fiche [6.5](../../rgesn/frontend/6-5_chargement-ressources/) | 7 | 74 Ko |
| Retours d'expérience | 7 | 72 Ko |
| Autres référentiels | 7 | 73 Ko |

Sur une fiche, ce poids se répartit en 21 Ko de HTML, 15 Ko de CSS, 24 Ko de JavaScript (Bootstrap 19 Ko, thème 5 Ko) et 12,7 Ko pour la police d'icônes. La première saisie dans la recherche télécharge en plus la bibliothèque FlexSearch et l'index de recherche : 425 Ko compressés, environ 1,3 Mo une fois décompressés (394 Ko et 1,2 Mo en anglais, 420 Ko et 1,3 Mo en espagnol, 434 Ko et 1,3 Mo en allemand).

---

## Empreinte environnementale et budget par page

Détaillés dans la page [Empreinte environnementale du site](../empreinte-environnementale/), évaluée le 1er novembre 2026 et mise à jour le 29 décembre 2026 :

- **Empreinte** : lire une fiche émet 1,6 à 1,8 g CO2e, à plus de 95 % pour la fabrication du terminal du lecteur ; 16 à 18 kg CO2e par an pour une hypothèse de 10 000 lectures.
- **Objectifs** : 1,8 g CO2e au plus par lecture jusqu'en 2030 ; −50 % par publication d'ici octobre 2027. Le premier a été relevé de 13 % le 26 décembre 2026, car les fiches se sont allongées. L'empreinte d'une publication n'a presque pas baissé ([détail](../empreinte-environnementale/#objectifs)).
- **Budget par page**, vérifié à chaque publication : 100 Ko transférés, 10 requêtes et 1 500 éléments du DOM au plus.

---

## Maintenance et fin de vie

Inventaire au 31 octobre 2026 des fonctionnalités, composants et environnements du site ; contenus et scripts mis à jour le 31 décembre 2026, outils de construction et hébergement le 1er janvier 2027. Il est revu chaque année en octobre, avec cette déclaration ; la construction du site signale cette page si elle n'a pas été mise à jour depuis 12 mois.

| Élément | État d'utilisation | Maintenance |
|---|---|---|
| Fonctionnalités de la [revue de conception](../revue-conception/) : fiches, recherche, pages de synthèse, déclaration, page d'accueil, mode sombre, version Markdown des fiches | Utilisées, sauf la version Markdown, trop récente pour le savoir. Leur usage est estimé à chaque revue d'après les [statistiques de visite](#statistiques-de-visite), les tests utilisateurs menés en formation, les issues et les retours reçus. | Une fonctionnalité retirée passe par la revue de conception ; son code et ses fichiers sont supprimés. |
| Contenus | 136 pages dans chacune des quatre langues, 50 Mo une fois le site construit | Durée de vie décrite dans la page [Contribuer](../contribuer/#durée-de-vie-des-contenus). |
| Production : OVHcloud, hébergement web gratuit de 100 Mo | Utilisé depuis le 1er janvier 2027. GitHub Pages ne sert plus qu'à rediriger l'ancienne adresse. | Voir la famille 8. Hébergement. |
| Construction : GitHub Actions | Utilisé à chaque publication | L'archive de déploiement expire après 1 jour, le cache après 7 jours sans usage, les journaux après 30 jours. |
| Développement : `hugo server` sur le poste du mainteneur | Utilisé | Pas d'environnement de préproduction. |
| Outils de construction : Hugo 0.171, Go, Dart Sass 1.108, Python et 9 scripts | Utilisés | Versions fixées dans la construction, mises à jour à chaque revue. |
| Thème Lotus Docs 0.3.0 et Bootstrap 5.3 | Utilisés. La dernière version du thème date d'avril 2026 ; il emploie des fonctions que Hugo a dépréciées, et Bootstrap 5 des règles Sass que Dart Sass 3 supprimera. | À chaque revue, vérifier leur compatibilité avec Hugo et Dart Sass. Si le thème n'est plus maintenu, le figer dans le dépôt ou le remplacer. |

Retirés le 31 octobre 2026, car inutilisés : l'analyse de sécurité GitLab (le dépôt n'est que sur GitHub), l'installation de Node.js dans la construction (aucune dépendance JavaScript), LibSass, remplacé par Dart Sass qui était installé sans servir, les cartes de source du CSS publiées sans utilité (1,7 Mo) et le JavaScript de Bootstrap sur la page d'accueil, qui n'a pas d'onglets. L'illustration de la page d'accueil a été retirée le 31 décembre 2026.

**Fin de vie du service.** Si le site ne reçoit aucune publication pendant 12 mois, si son mainteneur l'arrête ou si le RGESN est remplacé :

1. un bandeau indique sur chaque page que le site n'est plus maintenu, et depuis quand ;
2. le dépôt GitHub est archivé en lecture seule, et une copie déposée sur [Software Heritage](https://www.softwareheritage.org/) ;
3. le site est dépublié 12 mois plus tard.

Le code (MIT) et le contenu (CC BY-SA 4.0) restent ainsi réutilisables, y compris pour reprendre le projet. Le site ne détient aucune donnée personnelle, et aucun équipement ne lui est dédié : il n'y a rien à reconditionner.

---

## Résultats par critère

{{< tabs tabTotal="9">}}

{{% tab tabName="1. Stratégie" %}}

| Critère | Statut | Justification |
|---|---|---|
| [1.1](../../rgesn/strategie/1-1_evaluation-utilite/) Évaluation de l'utilité | Validé | Étude d'utilité dans la section [Utilité du service](#utilité-du-service) : ODD 4.7, 12.8 et 13.3, solutions existantes, réponses aux questions du moyen de test. L'arbre des conséquences est dans la [revue de conception](../revue-conception/). Le bénéfice du site pour les services de ses lecteurs n'est pas mesuré. |
| [1.2](../../rgesn/strategie/1-2_cibles-utilisatrices/) Cibles utilisatrices | Validé | Publics primaires et secondaires, besoins recueillis auprès d'environ 1 000 participants aux formations du mainteneur depuis 2020, et choix du site qui y répondent : section [Publics visés et besoins](#publics-visés-et-besoins). Les besoins n'ont pas été recueillis lors d'entretiens dédiés. |
| [1.3](../../rgesn/strategie/1-3_referent-ecoconception/) Référent écoconception | Validé | Contact : le mainteneur du site, par les issues du dépôt GitHub. |
| [1.4](../../rgesn/strategie/1-4_revue-ecoconception/) Revue d'écoconception | Non validé | Cette déclaration est la première auto-évaluation. La suivante sera réalisée à chaque évolution importante du site, et au plus tard en octobre 2027. Il manque encore des audits de performance réguliers ; des tests de charge n'auraient pas de sens pour un site statique servi par un hébergement mutualisé. |
| [1.5](../../rgesn/strategie/1-5_objectifs-environnementaux/) Objectifs environnementaux | Validé | Empreinte évaluée sur les quatre indicateurs prioritaires, par lecture de fiche, par publication et par an (16 à 18 kg CO2e pour 10 000 lectures, une hypothèse), selon le référentiel de l'ADEME et avec l'API Boavizta. Objectifs : 1,8 g CO2e au plus par lecture jusqu'en 2030 (plafond relevé en décembre 2026), −50 % par publication d'ici octobre 2027. Réévaluation chaque année en octobre. Voir la page [Empreinte environnementale du site](../empreinte-environnementale/). L'eau ne couvre que l'électricité, faute de données ouvertes sur la fabrication des terminaux. |
| [1.6](../../rgesn/strategie/1-6_collecte-donnees/) Collecte de données | Validé | Le site ne pose aucun cookie, ne charge aucun script de mesure d'audience et n'a ni formulaire, ni compte. Comme tout serveur web, celui d'OVHcloud journalise les visites : [adresse IP, page demandée, navigateur](https://docs.ovhcloud.com/fr/guides/web-cloud/web-hosting/hosting-technical-specificities). Le mainteneur n'utilise que les statistiques anonymisées qu'OVHcloud en tire : quatre indicateurs, relevés une fois par trimestre, dont l'usage est décrit dans la section [Statistiques de visite](#statistiques-de-visite). |
| [1.7](../../rgesn/strategie/1-7_niveau-chiffrement/) Niveau de chiffrement | Non applicable | Aucun chiffrement au-delà du HTTPS. |
| [1.8](../../rgesn/strategie/1-8_efforts-open-source/) Efforts d'open source | Validé | Code sous licence MIT et contenu sous CC BY-SA 4.0, dans un [dépôt public](https://github.com/nicolasbordier/sudo-less). Le site repose lui-même sur des logiciels libres : Hugo, le thème Lotus Docs, Bootstrap et FlexSearch. |
| [1.9](../../rgesn/strategie/1-9_technologies-standard/) Technologies standard | Validé | Site web statique en HTML, CSS et JavaScript standard, avec la même interface sur tous les terminaux. |
| [1.10](../../rgesn/strategie/1-10_api-materiel/) API ouvertes pour le matériel | Non applicable | Aucun objet connecté. |

{{% /tab %}}

{{% tab tabName="2. Spécifications" %}}

| Critère | Statut | Justification |
|---|---|---|
| [2.1](../../rgesn/specifications/2-1_profils-materiels/) Profils de matériels | Validé | Profil minimal établi par l'analyse du code servi : tout terminal équipé de Chrome ou Edge 88 (janvier 2021), Firefox 89 (juin 2021) ou Safari 15.4 (mars 2022), versions imposées par la propriété CSS `aspect-ratio` et, pour Safari, par `:focus-visible`, qui montre l'élément sélectionné au clavier. La recherche fonctionne dès Chrome 85, Firefox 79 et Safari 14 (2020), à cause de l'opérateur `??=`. Sur iPhone, Safari 15.4 est disponible dès l'iPhone 6s (2015). Aucune évolution n'est prévue. |
| [2.2](../../rgesn/specifications/2-2_anciens-terminaux/) Anciens modèles de terminaux | Validé | Testé le 31 octobre 2026 sur un ordinateur de bureau équipé d'un processeur Intel Core i5 760 (2010), sous Linux Mint 22.3 avec Firefox 158 : les parcours essentiels fonctionnent. |
| [2.3](../../rgesn/specifications/2-3_connexion-bas-debit/) Connexion bas débit | Validé | Mesuré le 29 décembre 2026 sur le site en ligne, alors hébergé par GitHub Pages, en français, avec un débit limité dans Chromium. À 512 kbit/s (latence 100 ms), une fiche s'affiche en 0,8 s, et la recherche donne ses résultats 7,3 s après son ouverture. À 400 kbit/s (latence 400 ms), 1,3 s et 9,5 s. Débit minimum testé : 400 kbit/s. |
| [2.4](../../rgesn/specifications/2-4_anciennes-versions-os/) Anciennes versions d'OS et de navigateurs | Validé | Testé le 31 octobre 2026 sur Chrome 120 (décembre 2023) et Firefox 115 ESR (juillet 2023), dans des versions sans mise à jour automatique : les parcours essentiels fonctionnent. Safari n'a pas encore été testé. Les versions minimales du critère 2.1 restent estimées par l'analyse du code. |
| [2.5](../../rgesn/specifications/2-5_terminaux-affichage/) Terminaux d'affichage | Validé | Testé le 29 décembre 2026 sur les 552 pages du site, en français, en anglais, en espagnol et en allemand, à 1 200, 768 et 390 pixels de large : aucune page ne déborde, les tableaux larges défilant dans leur propre cadre. Le menu latéral s'ouvre par un bouton et ses rubriques sont des liens : il s'utilise au clavier comme à la souris ou au doigt. |
| [2.6](../../rgesn/specifications/2-6_revue-conception-code/) Revue de conception et de code | Validé | Revue de conception : l'[arbre des conséquences](../revue-conception/) de chaque fonctionnalité, selon le niveau 1 de la méthode Empreinte Projet de l'ADEME (31 octobre 2026). Revue de code : le mainteneur relit chaque commit, code ou contenu, et chaque contribution externe avant de l'intégrer, selon les points décrits dans la page [Contribuer](../contribuer/). |
| [2.7](../../rgesn/specifications/2-7_maintenance-decommissionnement/) Maintenance et décommissionnement | Validé | Inventaire et stratégie dans la section [Maintenance et fin de vie](#maintenance-et-fin-de-vie) : revue chaque année en octobre, avec un rappel automatique ; cinq éléments inutilisés retirés le 31 octobre 2026 ; en fin de vie, dépôt archivé et site dépublié 12 mois plus tard. |
| [2.8](../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) Fournisseurs | Non validé | Deux fournisseurs. OVHcloud (hébergement et nom de domaine) a été choisi le 1er janvier 2027, après une comparaison de plusieurs hébergeurs sur les critères de la famille 8, à confirmer une fois le centre de données connu. GitHub (dépôt et construction du site) a été choisi sans critère environnemental documenté. |
| [2.9](../../rgesn/specifications/2-9_composants-interface/) Composants d'interface prêts à l'emploi | Validé | Le thème Lotus Docs apporte Bootstrap 5, allégé à la construction du site. Depuis le 31 octobre 2026, le CSS est réduit aux règles qui s'appliquent aux pages : 15 Ko compressés sur une fiche, au lieu de 43 Ko. Le JavaScript de Bootstrap (19 Ko) se limite à cinq composants, dont un seul ne sert sur aucune page : l'infobulle. La police d'icônes est réduite aux icônes utilisées (12,7 Ko), et l'index de recherche n'est téléchargé qu'à la demande. |
| [2.10](../../rgesn/specifications/2-10_services-tiers/) Services tiers | Non validé | Deux services tiers : OVHcloud (hébergement) et GitHub Actions (construction du site). Leur avancement sur les critères 1.4 et 1.5 n'a pas été vérifié. |

{{% /tab %}}

{{% tab tabName="3. Architecture" %}}

| Critère | Statut | Justification |
|---|---|---|
| [3.1](../../rgesn/architecture/3-1_architecture-composants/) Architecture et composants | Validé | Site statique généré par Hugo : rien ne s'exécute sur un serveur à la consultation, et le navigateur n'exécute que 24 Ko de JavaScript. Ce choix est comparé à un autre générateur statique, à un générateur qui hydrate un framework JavaScript, à un CMS et à une plateforme hébergée, et chaque composant (thème, recherche, icônes, hébergement) à ses alternatives, dans la [revue de conception](../revue-conception/#comparaison-darchitecture). Aucune brique énergivore. Le critère 2.9 est validé ; le 2.10 ne l'est pas, car l'avancement des services tiers n'a pas été vérifié. |
| [3.2](../../rgesn/architecture/3-2_architecture-elastique/) Architecture élastique | Validé | Aucune ressource serveur n'est réservée au site : ses fichiers statiques sont servis par l'hébergement web mutualisé d'OVHcloud. |
| [3.3](../../rgesn/architecture/3-3_evolution-protocoles/) Évolution des protocoles | Validé | Le site répond en HTTPS (HTTP redirigé), avec TLS 1.3, HTTP/2 et IPv6, des protocoles adaptés à des fichiers statiques. Depuis le 31 octobre 2026, la page d'accueil ne charge plus le badge Ecoindex, qui venait d'un serveur sans IPv6 : aucune ressource ne vient plus d'un service tiers. |
| [3.4](../../rgesn/architecture/3-4_mises-a-jour-correctives/) Mises à jour correctives des équipements | Non applicable | Aucun terminal vendu avec le service. |
| [3.5](../../rgesn/architecture/3-5_dissociation-mises-a-jour/) Dissociation des mises à jour | Non applicable | Site web, sans mise à jour à installer. |
| [3.6](../../rgesn/architecture/3-6_mises-a-jour-incrementielles/) Mises à jour incrémentielles | Non applicable | Site web, sans mise à jour à installer. |
| [3.7](../../rgesn/architecture/3-7_environnements-developpement-test/) Environnements de développement | Validé | Développement en local avec `hugo server`, sans environnement de préproduction. GitHub Actions construit le site seulement à chaque publication, sur une machine éphémère. |

{{% /tab %}}

{{% tab tabName="4. UX/UI" %}}

| Critère | Statut | Justification |
|---|---|---|
| [4.1](../../rgesn/ux-ui/4-1_lecture-automatique/) Lecture automatique | Validé | Aucune lecture automatique, aucune animation de plus de 4 secondes. |
| [4.2](../../rgesn/ux-ui/4-2_defilement-infini/) Défilement infini | Validé | Chaque page s'affiche en entier ; la recherche limite ses résultats à 10. |
| [4.3](../../rgesn/ux-ui/4-3_parcours-navigation/) Parcours de navigation | Non validé | Les statistiques de visite (critère 1.6) montrent les pages vues, pas les parcours. Ceux-ci seront testés avec des participants aux formations animées par le mainteneur, selon le [protocole](../revue-conception/#tests-utilisateurs) de la revue de conception, et ces tests fourniront les statistiques d'usage. Les indicateurs techniques des parcours sont en place : budget vérifié à chaque publication, temps d'affichage en bas débit (critère 2.3). Le critère sera validé après la première campagne de tests. |
| [4.4](../../rgesn/ux-ui/4-4_activation-service-tiers/) Activation d'un service tiers | Validé | Aucun service tiers ne se charge sans action de l'utilisateur : depuis le 31 octobre 2026, le badge Ecoindex de la page d'accueil est remplacé par un simple lien vers le résultat. |
| [4.5](../../rgesn/ux-ui/4-5_composants-natifs/) Composants natifs | Validé | Liens, boutons, listes, tableaux et titres sont en HTML natif. Reposent sur JavaScript : la recherche (FlexSearch) et, avec Bootstrap, les onglets des fiches, le panneau de recherche, le menu des langues et le sommaire de la page sur petit écran. L'attribut natif `popover` pourrait remplacer ces deux menus, mais les navigateurs du profil minimal (critère 2.1) ne le connaissent pas. |
| [4.6](../../rgesn/ux-ui/4-6_contenu-porteur-information/) Contenu porteur d'information | Validé | Ni vidéo, ni son, ni animation décorative. |
| [4.7](../../rgesn/ux-ui/4-7_choix-sobre-format/) Format le plus sobre | Validé | Contenu textuel, sans vidéo, son ni animation. |
| [4.8](../../rgesn/ux-ui/4-8_polices-caracteres/) Polices de caractères | Validé | Une seule police téléchargée, celle des icônes (12,7 Ko). Le texte utilise les polices du système. |
| [4.9](../../rgesn/ux-ui/4-9_requetes-saisie-utilisateur/) Requêtes lors de la saisie | Validé | La recherche s'exécute dans le navigateur : aucune requête au serveur pendant la saisie, et un seul téléchargement de l'index par page. |
| [4.10](../../rgesn/ux-ui/4-10_format-saisie/) Format de saisie | Non applicable | Aucun formulaire envoyé au serveur ; le champ de recherche reste local. |
| [4.11](../../rgesn/ux-ui/4-11_poids-formats-fichiers/) Poids et formats de fichier | Non applicable | Aucun envoi ni téléchargement de fichier. |
| [4.12](../../rgesn/ux-ui/4-12_impacts-fonctionnalites/) Fonctionnalités à fort impact | Validé | La fonctionnalité la plus lourde, la recherche, annonce son poids dès son ouverture : « La recherche télécharge l'index du site, soit 425 Ko, à la première saisie. » (394 Ko en anglais, 420 Ko en espagnol, 434 Ko en allemand). Rien n'est téléchargé avant cette saisie. Ce poids, environ six fois celui d'une page, est recalculé à chaque publication. |
| [4.13](../../rgesn/ux-ui/4-13_notifications/) Notifications | Validé | Aucune notification. |
| [4.14](../../rgesn/ux-ui/4-14_dark-patterns/) Dark patterns | Validé | Interface relue au regard des exemples de l'article 25 du DSA : ni compte à rebours, ni case précochée, ni bandeau de consentement, ni incitation à s'inscrire. |
| [4.15](../../rgesn/ux-ui/4-15_controle-usages/) Contrôle des usages et mode sobre | Validé | **Information** : depuis le 1er novembre 2026, chaque fiche affiche sous son titre l'empreinte de sa lecture, à 0,23 g CO2e par minute selon la méthode de la page [Empreinte environnementale du site](../empreinte-environnementale/) ; chaque page affiche en pied de page son poids et son nombre de requêtes. **Mode sobre par défaut** : le site n'a pas de mode distinct, car il est sobre pour tous ses lecteurs. Ses paramètres : un budget de 100 Ko et 10 requêtes par page, vérifié à chaque publication ; aucune vidéo ; une recherche téléchargée seulement à la première saisie, avec son poids annoncé dès son ouverture. **Gains** : une page consultée sans recherche évite 425 Ko, soit au plus 0,005 g CO2e, 0,3 % d'une lecture sur réseau mobile. Aucun mode ne réduirait sensiblement l'empreinte d'une lecture : plus de 95 % vient de la fabrication du terminal, au prorata du temps de lecture, que la page [Contribuer](../contribuer/) limite à 10 minutes par fiche. Le mode sombre n'est pas compté comme mode sobre : il ne réduit pas le poids des pages, et n'économise l'énergie de l'écran que sur un smartphone OLED, de 39 à 47 % à pleine luminosité et de 3 à 9 % entre 30 et 50 %, selon une [étude de l'université Purdue](https://www.purdue.edu/research/features/stories/dark-mode-may-not-save-your-phones-battery-life-as-much-as-you-think-but-there-are-a-few-silver-linings) (2021). |

{{% /tab %}}

{{% tab tabName="5. Contenus" %}}

| Critère | Statut | Justification |
|---|---|---|
| [5.1](../../rgesn/contenus/5-1_format-images/) Format des images | Non applicable | Depuis le 31 décembre 2026, les pages n'affichent plus aucune image matricielle : les logos et les drapeaux sont dessinés en SVG ou en CSS, et les icônes viennent d'une police. Il reste deux usages hors des pages : l'icône de l'onglet, en SVG avec des versions PNG et ICO pour les anciens navigateurs, et une image PNG pour les aperçus de lien sur les réseaux sociaux. |
| [5.2](../../rgesn/contenus/5-2_compression-images/) Compression des images | Non applicable | Aucune image matricielle dans les pages (critère 5.1). |
| [5.3](../../rgesn/contenus/5-3_definition-videos/) Définition vidéo | Non applicable | Aucune vidéo. |
| [5.4](../../rgesn/contenus/5-4_compression-videos/) Compression des vidéos | Non applicable | Aucune vidéo. |
| [5.5](../../rgesn/contenus/5-5_ecoute-seule/) Mode « écoute seule » | Non applicable | Aucune vidéo. |
| [5.6](../../rgesn/contenus/5-6_compression-audio/) Compression audio | Non applicable | Aucun contenu audio. |
| [5.7](../../rgesn/contenus/5-7_format-documents/) Format des documents | Non applicable | Aucun document à télécharger. |
| [5.8](../../rgesn/contenus/5-8_archivage-suppression/) Archivage et suppression | Validé | Stratégie décrite dans la page [Contribuer](../contribuer/#durée-de-vie-des-contenus) : chaque page est relue au plus tard 12 mois après sa dernière mise à jour, puis mise à jour, fusionnée ou retirée, et chaque fiche suit la version en vigueur du RGESN. La construction du site signale automatiquement les pages à relire. Les pages retirées restent dans l'historique du dépôt. |

{{% /tab %}}

{{% tab tabName="6. Frontend" %}}

| Critère | Statut | Justification |
|---|---|---|
| [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/) Poids et requêtes par écran | Validé | Budget par page, détaillé dans la page [Empreinte environnementale du site](../empreinte-environnementale/#budget-par-page) : 100 Ko transférés, 10 requêtes et 1 500 éléments au plus, au chargement de la page, recherche non comprise. Toutes les pages le respectent : 79 Ko, 7 requêtes et 1 179 éléments au plus. Il est vérifié à chaque publication : si une page le dépasse, le site n'est pas mis en ligne. |
| [6.2](../../rgesn/frontend/6-2_cache-navigateur/) Cache côté utilisateur | Validé | La durée de cache est réglée selon le fichier : 1 an pour les CSS, les JavaScript et l'index de recherche, dont le nom change avec le contenu ; 1 jour pour la police d'icônes et les icônes du site ; 1 heure pour les pages. Dans l'heure, une fiche revue ne demande aucun téléchargement. Au-delà, seule la page est téléchargée de nouveau, soit 24 Ko au plus : l'hébergement n'envoie pas sa date de modification, qui permettrait de la revalider. Les autres fichiers sont revalidés sans être téléchargés (réponse 304). |
| [6.3](../../rgesn/frontend/6-3_compression-ressources/) Compression des ressources | Validé | Tous les fichiers texte arrivent compressés en gzip. Le serveur d'OVHcloud ne propose pas Brotli. |
| [6.4](../../rgesn/frontend/6-4_dimensions-images/) Dimensions des images | Validé | Toutes les images des pages sont vectorielles : la première des trois catégories admises par le moyen de test. Aucune image ne peut être ajoutée par un contributeur depuis le site. |
| [6.5](../../rgesn/frontend/6-5_chargement-ressources/) Ressources utiles | Validé | Depuis le 31 octobre 2026, chaque ressource chargée sert sur la page : la bibliothèque de recherche et son index ne se téléchargent qu'à la première saisie, la page d'accueil ne charge plus le JavaScript de Bootstrap, le CSS est réduit aux règles utilisées et la police d'icônes aux icônes utilisées. Seul le module d'infobulle de Bootstrap reste inutilisé, dans un fichier qui sert par ailleurs (critère 2.9). |
| [6.6](../../rgesn/frontend/6-6_capteurs-terminaux/) Capteurs | Non applicable | Aucun capteur. |
| [6.7](../../rgesn/frontend/6-7_domaine-unique/) Ressources statiques sur un même domaine | Validé | Toutes les ressources du site viennent de son propre domaine, en HTTP/2. |

{{% /tab %}}

{{% tab tabName="7. Backend" %}}

| Critère | Statut | Justification |
|---|---|---|
| [7.1](../../rgesn/backend/7-1_cache-serveur/) Cache serveur | Validé | Site statique : chaque page est calculée une seule fois, à la construction, puis servie telle quelle. Le serveur n'a donc rien à recalculer, et chaque publication remplace les fichiers modifiés. |
| [7.2](../../rgesn/backend/7-2_durees-conservation/) Durées de conservation | Validé | Le site lui-même ne stocke aucune donnée de visiteur. OVHcloud conserve les journaux d'accès (critère 1.6) pour une durée que la documentation consultée n'indique pas. Les contenus sont relus au plus tard 12 mois après leur dernière mise à jour (critère 5.8). Chez GitHub, l'archive de chaque déploiement expire après 1 jour, le cache de construction après 7 jours sans usage, et les journaux de construction après 30 jours. Le 31 décembre 2026, le site construit pèse 50 Mo, dont 5,0 Mo pour les index de recherche des quatre langues et 4,9 Mo pour la version Markdown des fiches et son index ; ce poids est relevé à chaque mise à jour de cette déclaration. |
| [7.3](../../rgesn/backend/7-3_traitement-arriere-plan/) Information sur un traitement en cours | Validé | Seul traitement long : le chargement de l'index de recherche. Le message « Chargement de l'index de recherche… » s'affiche, et une saisie pendant le chargement ne relance pas le téléchargement. |
| [7.4](../../rgesn/backend/7-4_mecanisme-consensus/) Mécanisme de consensus | Non applicable | Aucune blockchain. |

{{% /tab %}}

{{% tab tabName="8. Hébergement" %}}

Depuis le 1er janvier 2027, le site est hébergé par OVHcloud, sur une offre web mutualisée gratuite de 100 Mo, sans CDN. OVHcloud publie des [indicateurs par centre de données](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf), mais la documentation de cette offre ne dit pas lequel accueille le site. Les critères 8.1 à 8.7 restent donc non validés, en attendant cette information.

| Critère | Statut | Justification |
|---|---|---|
| [8.1](../../rgesn/hebergement/8-1_demarche-hebergeur/) Démarche de l'hébergeur | Non validé | OVHcloud publie ses indicateurs environnementaux et [participe au Code de conduite européen](https://corporate.ovhcloud.com/fr/sustainability/environment/) sur les centres de données. À vérifier pour le centre de données du site. |
| [8.2](../../rgesn/hebergement/8-2_gestion-equipements/) Gestion des équipements | Non validé | OVHcloud [annonce](https://corporate.ovhcloud.com/fr/sustainability/environment/) réutiliser des composants reconditionnés, et une durée de vie moyenne de ses serveurs de 4,5 ans, 9 ans au plus. À réévaluer. |
| [8.3](../../rgesn/hebergement/8-3_pue/) PUE | Non validé | PUE publié pour l'exercice 2025 : 1,30 à Roubaix, 1,21 à Gravelines, 1,19 à Strasbourg. Centre de données du site à confirmer. |
| [8.4](../../rgesn/hebergement/8-4_wue/) WUE | Non validé | WUE publié pour l'exercice 2025 : 0,29 L/kWh à Roubaix, 0,20 à Gravelines, 0,39 à Strasbourg. Centre de données du site à confirmer. |
| [8.5](../../rgesn/hebergement/8-5_electricite-renouvelable/) Électricité renouvelable | Non validé | OVHcloud publie un taux de 100 % d'énergie renouvelable pour tous les centres de données de sa liste (exercice 2025). L'origine de cette électricité, contrats de long terme ou garanties d'origine, n'a pas été trouvée. |
| [8.6](../../rgesn/hebergement/8-6_localisation/) Localisation | Non validé | L'adresse IP du site est l'[adresse française](https://docs.ovhcloud.com/fr/guides/web-cloud/web-hosting/clusters-and-shared-hosting-ip) de son serveur mutualisé. OVHcloud la propose pour la géolocalisation : elle ne prouve pas l'emplacement du serveur, qui reste à confirmer. |
| [8.7](../../rgesn/hebergement/8-7_chaleur-fatale/) Chaleur fatale | Non validé | À réévaluer avec le centre de données du site : sans récupération de chaleur, le critère demande un PUE inférieur à 1,3. |
| [8.8](../../rgesn/hebergement/8-8_donnees-chaudes-froides/) Données chaudes et froides | Non applicable | Le site construit pèse 50 Mo, loin du seuil de 10 To. |
| [8.9](../../rgesn/hebergement/8-9_duplication-donnees/) Duplication des données | Non validé | Aucun niveau de service défini : la redondance est celle d'OVHcloud. Le site peut être reconstruit à tout moment depuis son dépôt. |
| [8.10](../../rgesn/hebergement/8-10_decalage-asynchrone/) Calculs asynchrones | Non applicable | Aucun calcul ni transfert asynchrone. La construction du site se lance à chaque publication. |

{{% /tab %}}

{{% tab tabName="9. Algorithmie" %}}

| Critère | Statut | Justification |
|---|---|---|
| [9.1](../../rgesn/algorithmie/9-1_necessite-entrainement/) Nécessité d'un entraînement | Validé | Aucun apprentissage automatique : la recherche utilise un index plein texte. |
| [9.2](../../rgesn/algorithmie/9-2_methode-apprentissage/) à [9.7](../../rgesn/algorithmie/9-7_strategie-inference/) | Non applicable | Ni entraînement ni inférence de modèle. |

{{% /tab %}}

{{< /tabs >}}

---

## Plan d'avancement

Les actions sont classées de la plus simple à la plus longue.

| Action | Critères |
|---|---|
| 1. Tester les parcours sur un Safari de plus de deux ans, pour compléter le critère 2.4 | 2.4 |
| 2. Tester les parcours avec au moins cinq participants à une formation, selon le protocole de la revue de conception | 4.3 |
| 3. Refaire cette évaluation à chaque évolution importante, et au plus tard en octobre 2027 | 1.4 |
| 4. Demander à OVHcloud quel centre de données accueille le site et comment il achète son électricité renouvelable, puis réévaluer les critères concernés ; définir le niveau de service du site | 2.8, 2.10, 8.1 à 8.9 |
