---
weight: 350
title: "Revue de conception du site"
description: "Revue de conception de sudo-less.dev : l'arbre des conséquences de chaque fonctionnalité, selon le niveau 1 de la méthode Empreinte Projet de l'ADEME (critère RGESN 2.6), la comparaison de son architecture avec les autres options possibles (critère 3.1) et le protocole des tests utilisateurs de ses parcours (critère 4.3)."
icon: "rate_review"
date: "2026-10-31T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
draft: false
toc: true
---

Cette page est la revue de conception de **sudo-less.dev**, demandée par le critère [2.6](../../rgesn/specifications/2-6_revue-conception-code/) du RGESN. Pour chaque fonctionnalité, elle décrit les conséquences environnementales du site par rapport à un scénario sans le site, puis la décision prise. Elle suit le niveau 1, qualitatif, de la méthode [Empreinte Projet](https://base-empreinte.ademe.fr/empreinte-projet) de l'ADEME. Elle compare ensuite l'architecture et les composants du site aux autres options possibles, comme le demande le critère [3.1](../../rgesn/architecture/3-1_architecture-composants/), et décrit enfin comment ses parcours sont testés avec des utilisateurs (critère [4.3](../../rgesn/ux-ui/4-3_parcours-navigation/)).

| | |
|---|---|
| **Date** | 31 octobre 2026 ; comparaison d'architecture et protocole des tests utilisateurs le 1er novembre 2026 ; page d'accueil et mode sombre revus, version Markdown des fiches ajoutée le 31 décembre 2026 |
| **Réalisée par** | Le mainteneur du site |
| **Prochaine revue** | À chaque nouvelle fonctionnalité, et au plus tard en octobre 2027 |

L'arbre est présenté en listes plutôt qu'en diagramme : un diagramme demanderait une bibliothèque JavaScript de plus.

---

## Scénario de référence

Sans sudo-less, une équipe qui applique le RGESN part du PDF du référentiel (131 pages, 4,18 Mo) ou de ses pages critère par critère. Elle cherche ensuite elle-même, site par site, les référentiels complémentaires (GR491, RWEB, W3C…), les outils et des exemples réels.

---

## Arbre des conséquences

### 1. Fiches RGESN

- **Conséquences directes**
  - Chaque fiche transfère environ 100 Ko (HTML, CSS, JavaScript et police d'icônes), servis par un CDN, sans calcul sur un serveur.
  - Chaque publication reconstruit le site sur GitHub Actions.
- **Conséquences indirectes**
  - (+) Les équipes appliquent le RGESN avec des mises en œuvre testées et des exemples réels, ce qui peut réduire l'empreinte de leurs propres services. C'est la raison d'être du site, mais ce gain n'est pas mesuré.
  - (+) Pour chaque critère, une fiche réunit ce que disent plusieurs référentiels : le lecteur n'a pas à les chercher un par un.
  - (−) Les mesures publiées obligent à charger plusieurs fois les sites étudiés dans des navigateurs automatisés, au moment de la rédaction.
  - (−) Effet rebond possible : une fiche peut pousser à multiplier les audits et les outils de mesure, qui consomment eux aussi.
- **Décision** : garder. Chaque fiche se lit en 10 minutes au plus, et chaque mesure est faite une fois, datée, puis citée plutôt que refaite.

### 2. Recherche

- **Conséquences directes**
  - La première saisie télécharge la bibliothèque de recherche, FlexSearch, et l'index : 425 Ko compressés ; tout se passe ensuite dans le navigateur, sans requête au serveur.
  - Ouvrir la recherche ne télécharge rien : son poids est annoncé avant la première saisie.
- **Conséquences indirectes**
  - (+) Trouver directement la bonne fiche évite d'en ouvrir plusieurs.
  - (−) Pour une seule recherche, l'index pèse plus de quatre fois le poids d'une page.
- **Décision** : garder, avec la bibliothèque et l'index chargés seulement à la première saisie, et leur poids annoncé dès l'ouverture de la recherche, ce qui est fait depuis le 31 octobre 2026.

### 3. Pages de synthèse : Bien débuter, Outils, Retours d'expérience, Autres référentiels

- **Conséquences directes**
  - Environ 100 Ko par page, comme une fiche.
- **Conséquences indirectes**
  - (+) Elles orientent vers les fiches utiles selon le métier ou la phase du projet.
  - (−) La page Outils présente des outils de mesure, dont l'usage répété a lui aussi un coût.
- **Décision** : garder.

### 4. « Rédiger ma déclaration » et la déclaration du site

- **Conséquences directes**
  - Deux pages de texte.
- **Conséquences indirectes**
  - (+) Elles incitent à publier une déclaration, critères non validés compris.
  - (−) Une déclaration peut servir d'affichage plus que de démarche. Le site limite ce risque en citant des déclarations réelles, avec leurs critères non validés.
- **Décision** : garder.

### 5. Page d'accueil

- **Conséquences directes**
  - L'illustration pesait 45 Ko, en 1 600 pixels de large pour 522 affichés sur un ordinateur.
  - Le badge Ecoindex se chargeait depuis un service tiers sans IPv6, à qui il transmettait l'adresse IP de chaque visiteur.
  - Les neuf cartes de présentation décrivaient le site sans mener à la rubrique Bien débuter.
- **Conséquence indirecte**
  - (+) Une page qui oriente dès l'arrivée peut éviter de charger des pages intermédiaires. Ce gain n'est pas mesuré.
- **Décision** : alléger, en deux fois.
  - Le 31 octobre 2026, le badge est remplacé par un simple lien vers le résultat, et l'illustration est proposée en quatre largeurs.
  - Le 31 décembre 2026, l'illustration est retirée. Des liens directs vers les métiers, les phases de projet et les thématiques remplacent les cartes. La page passe de 47 à 30 Ko. Deux bleus nuit remplacent le haut noir et le corps blanc, trop contrastés. Un exemple de fiche, sans image, occupe la place de l'illustration. La tâche 1 des [tests utilisateurs](#tests-utilisateurs) dira si elle oriente mieux.

### 6. Mode sombre

- **Conséquences directes**
  - Un petit script dans chaque page de la documentation. Le mode choisi avec le bouton de l'en-tête est enregistré dans le navigateur du visiteur, et n'est pas transmis.
- **Conséquences indirectes**
  - (+) Sur un écran OLED, un fond sombre consomme moins d'énergie. Sur un écran LCD, dont le rétroéclairage reste allumé, le gain est presque nul.
  - (−) Un texte clair sur un fond sombre peut fatiguer certains lecteurs, surtout pour un texte long.
- **Décision** : garder, et l'afficher par défaut depuis le 31 décembre 2026.
  - Ce choix est graphique : l'accueil est sombre, et l'ouverture d'une fiche en clair créait un fort contraste d'une page à l'autre. Aucune économie d'énergie n'est comptée.
  - Le bouton de l'en-tête affiche la documentation en clair. L'impression se fait toujours en clair, pour économiser l'encre et garder un texte lisible.

### 7. Hébergement et publication

- **Conséquences directes**
  - Site statique hébergé par OVHcloud depuis le 1er janvier 2027, sur une offre mutualisée, après GitHub Pages ; construction sur GitHub Actions à chaque publication.
- **Conséquences indirectes**
  - (+) Contrairement à un CMS, aucun serveur d'application ni aucune base de données ne tourne en permanence.
  - (+) L'hébergeur publie des indicateurs environnementaux par centre de données, et la durée de cache se règle : 1 an pour les styles et les scripts, 1 heure pour les pages.
  - (−) Le centre de données qui accueille le site n'est pas encore connu.
- **Décision** : garder OVHcloud, et réévaluer les critères d'hébergement quand ce centre de données sera connu (action 4 du [plan d'avancement](../declaration-ecoconception/#plan-davancement)).

### 8. Version Markdown des fiches et index pour les agents IA

- **Conséquences directes**
  - 312 fichiers Markdown et 4 index JSON, soit 4,9 Mo ajoutés à un site construit de 45 Mo. Les pages ne s'alourdissent que d'une ligne d'en-tête.
  - Une fiche en Markdown pèse environ 6 Ko compressés et l'index 7 Ko, contre 73 Ko pour la page d'une fiche à la première visite.
- **Conséquences indirectes**
  - (+) Un agent IA qui part de l'index ne lit que les fiches utiles, et s'appuie sur un texte daté dont les sources sont citées.
  - (−) Effet rebond possible : poser la question à une IA peut remplacer la lecture d'une fiche, avec des calculs en plus. Cet effet n'est pas mesuré.
  - (−) Une IA peut déformer une fiche. La page [Contribuer](../contribuer/#agents-ia) demande de garder l'adresse de la fiche dans ses réponses.
- **Décision** : ajouter le 31 décembre 2026, sous forme de fichiers statiques.
  - Un serveur MCP, qui relie un agent IA à des données, ou une recherche hébergée ferait tourner un serveur en permanence. Les entreprises peuvent brancher ces fichiers sur leurs propres outils.
  - À la prochaine revue, l'export sera retiré si personne ne dit l'utiliser.

---

## Comparaison d'architecture

Écrite le 1er novembre 2026, après la mise en ligne du site en juillet 2026 : elle confronte les choix en place aux autres options possibles. Chaque option est jugée sur ce qui s'exécute à chaque consultation, sur le serveur et dans le navigateur, puis sur ce que demandent la publication et la maintenance.

### Type de site

| Option | À chaque consultation | Publication et maintenance | Décision |
|---|---|---|---|
| **Site statique généré par Hugo** | Le serveur renvoie des fichiers déjà construits, sans calcul. Le navigateur n'exécute que 24 Ko de JavaScript : onglets, menu et mode sombre. | Une construction par publication : 0,8 s pour Hugo sur le poste du mainteneur. Hugo est un seul exécutable ; Go sert à récupérer le thème. | Retenu. |
| Autre générateur statique sans framework côté client : Jekyll, Eleventy, MkDocs | Identique. | Seule la construction diffère, et elle prend déjà moins d'une seconde avec Hugo. | Équivalent : aucun gain à changer. |
| Générateur statique qui hydrate un framework JavaScript : Docusaurus (React), VitePress (Vue) | Les pages sont construites à l'avance, mais le navigateur télécharge et exécute le framework pour les rendre interactives. | Node.js et des paquets npm à installer à chaque construction. | Écarté : le framework alourdirait chaque page, sans rien apporter à une documentation. |
| CMS dynamique : WordPress, Drupal | Le serveur exécute PHP et interroge la base de données pour chaque page absente du cache. | Un serveur d'application et une base de données tournent en permanence ; mises à jour de sécurité du CMS et de ses extensions. | Écarté. |
| Plateforme hébergée : GitBook, Notion, wiki | Une application JavaScript de l'éditeur, dont le poids et les scripts tiers ne se règlent pas (critères 1.6, 2.10 et 6.1). | Aucune construction, mais le contenu et sa présentation dépendent de l'éditeur. | Écarté. |

### Composants

| Composant | Options comparées | Choix et raison |
|---|---|---|
| Thème Lotus Docs 0.3.0, avec Bootstrap 5.3 : mise en page, menu, onglets | Thème écrit sur mesure ; autre thème Hugo de documentation | Gardé, et allégé à la construction (critère [2.9](../../rgesn/specifications/2-9_composants-interface/)) : CSS réduit aux règles utilisées, 15 Ko compressés sur une fiche ; 19 Ko de JavaScript Bootstrap pour cinq composants. Un thème sur mesure serait plus léger, mais le mainteneur devrait l'entretenir seul. Sa dernière version date d'avril 2026 : voir [Maintenance et fin de vie](../declaration-ecoconception/#maintenance-et-fin-de-vie). |
| Recherche FlexSearch, fournie par le thème | Service tiers, comme Algolia DocSearch ; [Pagefind](https://pagefind.app/) ; pas de recherche | Gardée, chargée à la première saisie : 425 Ko avec l'index. Un service tiers recevrait chaque requête (critère 1.6). Pagefind découpe son index et ne télécharge que les morceaux utiles à la requête ; son site annonce environ 100 Ko pour la plupart des sites. Il pourrait donc réduire ce poids : à mesurer à la prochaine revue. |
| Police d'icônes Material Symbols | Icônes SVG intégrées dans chaque page | Gardée, réduite aux icônes utilisées : 12,7 Ko, mis en cache par le navigateur. Des SVG intégrés ajouteraient des éléments au DOM de chaque page, le point du site le plus proche de son budget. |
| Polices du texte | Police web | Polices du système : aucune police de texte n'est téléchargée. |
| Hébergement mutualisé d'OVHcloud ; construction sur GitHub Actions | GitHub Pages, avec le CDN Fastly, utilisé jusqu'au 1er janvier 2027 ; serveur hébergé par le mainteneur | OVHcloud est retenu pour ses indicateurs publiés par centre de données et sa durée de cache réglable. Le choix des fournisseurs reste à justifier (critères [2.8](../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) et [2.10](../../rgesn/specifications/2-10_services-tiers/) non validés, action 4 du [plan d'avancement](../declaration-ecoconception/#plan-davancement)). |
| Contrôles à la construction : Dart Sass, scripts Python, Chromium pour vérifier le budget de chaque page | Ne pas vérifier le budget | Gardés. La vérification du budget est l'étape la plus longue de la publication, 143 s sur 193 en moyenne : la réduire est l'objectif fixé par publication dans la page [Empreinte environnementale](../empreinte-environnementale/#objectifs). Depuis le 26 décembre 2026, plusieurs Chrome se partagent les pages, et chaque page n'est plus mesurée qu'à une taille d'écran. |

Le site ne repose sur aucune brique particulièrement énergivore : ni apprentissage automatique, ni chaîne de blocs, ni réalité virtuelle ou augmentée.

**Limite.** Seul le site lui-même a été mesuré. Les autres options sont comparées d'après leur fonctionnement : elles n'ont pas été construites pour être mesurées.

---

## Tests utilisateurs

Les [statistiques de visite](../declaration-ecoconception/#statistiques-de-visite) montrent les pages vues, pas les parcours. Ceux-ci sont donc testés avec des participants aux formations du mainteneur, qui font partie des publics visés : ces tests fournissent les statistiques d'usage. Les indicateurs techniques des parcours sont ceux du [budget par page](../empreinte-environnementale/#budget-par-page), vérifié à chaque publication.

### Protocole

- **Quand** : pendant une formation, en 15 minutes environ. Une campagne réunit au moins cinq participants, de métiers différents si possible. Elle a lieu au moins une fois par an, avant la revue d'octobre.
- **Conditions** : sur le poste du participant, en partant de la page d'accueil, sans aide. Le participant dit à voix haute ce qu'il cherche.
- **Relevé**, pour chaque tâche : réussite (seul, avec aide ou échec), temps, chemin suivi (menu, recherche, lien) et point de blocage. Seul le métier du participant est noté, pas son nom.
- **Seuil d'action** : une tâche échouée, ou réussie avec aide, par au moins deux participants sur cinq est corrigée avant la campagne suivante, qui vérifie la correction.

| Tâche | Besoin testé | Parcours attendu |
|---|---|---|
| 1. « Vous êtes développeur front et débutez en écoconception : par où commencer ? » | Savoir par où commencer | [Bien débuter](../../getting-started/), par métier |
| 2. « Trouvez comment activer HTTP/2 sur un serveur Nginx. » | Savoir mettre en œuvre | Fiche [3.3](../../rgesn/architecture/3-3_evolution-protocoles/), onglet « Activer HTTP/2 et HTTP/3 », par la recherche ou le menu |
| 3. « Trouvez comment bloquer, dans l'intégration continue, une version dont les pages dépassent un poids donné. » | Automatiser la mesure | Fiche [6.1](../../rgesn/frontend/6-1_poids-requetes-ecran/#complement-mise-en-oeuvre) ou [1.4](../../rgesn/strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre), onglet « Mise en œuvre » |
| 4. « Pour évaluer l'utilité d'un service, trouvez ce que le GR491 ajoute au RGESN. » | Vue d'ensemble des référentiels | Fiche [1.1](../../rgesn/strategie/1-1_evaluation-utilite/), onglet « INR - GR491 » |

**Évaluation de fin de formation.** L'évaluation faite pour la certification Qualiopi pose deux questions sur le site : « Avez-vous trouvé ce que vous cherchiez sur sudo-less ? (oui, en partie, non) » et « Qu'est-ce qui vous a manqué ? ». Quand la formation prévoit une évaluation à froid, elle demande aussi : « Avez-vous utilisé sudo-less sur un projet depuis la formation ? Quelle fiche ? »

### Résultats

La première campagne aura lieu lors de la prochaine formation. Ses résultats et les corrections décidées seront publiés ici.
