---
weight: 200
title: "Déclaration d'accessibilité"
description: "Déclaration d'accessibilité de sudo-less.dev : partiellement conforme au RGAA 4.1.2, avec 75 % des critères respectés lors de l'audit interne du 16 décembre 2026."
icon: "accessibility"
date: "2026-07-05T00:00:00+01:00"
lastmod: "2026-12-16T00:00:00+01:00"
draft: false
toc: true
---

**sudo-less.dev** s'engage à rendre son site accessible. Le site n'est pas soumis à l'obligation légale d'accessibilité de l'article 47 de la loi n° 2005-102 du 11 février 2005, qui vise les organismes publics et les grandes entreprises. Il applique volontairement le Référentiel général d'amélioration de l'accessibilité (RGAA) et publie cette déclaration selon le modèle officiel.

Cette déclaration d'accessibilité s'applique au site sudo-less.dev, publié à l'adresse [nicolasbordier.github.io/sudo-less](https://nicolasbordier.github.io/sudo-less/).

- **État de conformité** : partiellement conforme
- **Taux de conformité** : 75 % des critères du RGAA respectés
- **Date de l'audit** : 16 décembre 2026
- **Référentiel appliqué** : RGAA, version 4.1.2

---

## État de conformité

sudo-less.dev est **partiellement conforme** avec le référentiel général d'amélioration de l'accessibilité (RGAA), version 4.1.2, en raison des non-conformités énumérées ci-dessous.

## Résultats des tests

L'audit de conformité réalisé en interne le 16 décembre 2026 révèle que **75 % des [critères du RGAA](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/) sont respectés** : 43 critères conformes sur les 57 qui s'appliquent au site. Le taux moyen de conformité des pages vérifiées s'élève à 88 %. Ces résultats tiennent compte des corrections faites et vérifiées le même jour, à la suite d'un premier passage qui donnait 60 %.

Ce résultat vient d'une auto-évaluation, sans test avec un lecteur d'écran : ses limites sont détaillées dans la section [« Établissement de cette déclaration »](#établissement-de-cette-déclaration).

Résultat par critère :

- **Non conformes (14)** : 1.1, 1.2, 3.2, 6.1, 8.2, 8.6, 8.7, 9.1, 9.2, 9.3, 9.4, 12.1, 12.6, 13.5.
- **Conformes (43)** : 1.3, 1.8, 3.1, 3.3, 5.3, 5.6, 5.7, 6.2, 7.1, 7.3, 7.4, 7.5, 8.1, 8.3, 8.4, 8.5, 8.9, 10.1, 10.2, 10.3, 10.4, 10.5, 10.6, 10.7, 10.8, 10.9, 10.10, 10.11, 10.12, 11.1, 11.2, 11.3, 11.9, 12.2, 12.5, 12.7, 12.8, 12.9, 12.10, 12.11, 13.2, 13.9, 13.11.
- **Non applicables (49)** : tous les autres critères. Le site ne contient ni cadre, ni vidéo, ni son, ni tableau de mise en forme, ni document bureautique produit par lui-même, et son seul formulaire est le moteur de recherche.

## Contenus non accessibles

### Non-conformités

#### Navigation

- Dans les pages de documentation, l'en-tête, le pied de page et le moteur de recherche ne sont pas déclarés comme des zones de la page, ce qui empêche de les atteindre ou de les éviter avec un lecteur d'écran (critère 12.6). Le lien « Aller au contenu », proposé au début de chaque page, permet d'atteindre directement le contenu principal.
- La page d'accueil et la page d'erreur 404 ne proposent ni menu ni moteur de recherche (critère 12.1). Pour naviguer, utilisez les liens de la page d'accueil, puis le menu latéral et la recherche des autres pages.

#### Langue, titres et structure

- Quelques textes sont en anglais sans que leur langue soit indiquée : le lien vers l'accueil du fil d'Ariane (« Home ») et le nom de ce fil d'Ariane, la page d'erreur 404 et l'expression « Walk the talk » de la page d'accueil. Il en va de même pour environ 200 citations anglaises dans les fiches : un lecteur d'écran les prononce avec une voix française (critère 8.7).
- La page d'erreur 404 a pour titre le seul nom du site et ne signale pas l'erreur (critère 8.6).
- La page d'accueil n'a que des titres de même niveau, sans hiérarchie. Les titres des cartes des pages de sommaire ne sont pas balisés comme des titres (critère 9.1).
- La page d'accueil et la page 404 n'ont pas de zone de contenu principal. Dans les autres pages, l'en-tête et le pied de page sont placés à l'intérieur de cette zone (critère 9.2).
- Les cartes de la page d'accueil et des pages de sommaire ne sont pas balisées comme des listes (critère 9.3).
- Les citations courtes, entre guillemets, ne sont pas balisées comme des citations (critère 9.4).
- Sur les pages de sommaire, plusieurs éléments portent le même identifiant, ce qui rend le code HTML invalide (critère 8.2).

#### Images, couleurs et liens

- Les icônes qui signalent les liens externes, ouverts dans un nouvel onglet, n'ont pas d'alternative textuelle : un lecteur d'écran n'annonce pas l'ouverture d'un nouvel onglet (critère 1.1).
- Des icônes décoratives sont lues par les lecteurs d'écran sous la forme de leur nom technique, en anglais : « eco » et « code » dans les deux boutons du haut de la page d'accueil, « navigate_before » et « navigate_next » dans les liens vers la page précédente et la page suivante, les icônes des cartes des pages de sommaire (« rocket_launch », « folder »…) et « home » sur la page 404 (critère 1.2).
- Dans les blocs de code, la couleur des commentaires et des mots-clés n'est pas assez contrastée : de 2,6:1 à 3,4:1 en mode clair, pour 4,5:1 attendu. Sur la page d'accueil, le bouton « Contribuer » atteint 4,3:1 (critère 3.2).
- Sur la page d'accueil, les liens « eco » et « a11y » ne disent pas qu'ils mènent aux déclarations d'écoconception et d'accessibilité, et l'abréviation « a11y » n'est pas expliquée. Ces deux déclarations sont aussi accessibles par les liens explicites du pied de page (critères 6.1 et 13.5).
- La page d'erreur 404 utilise une émoticône triste, composée d'un deux-points et d'une parenthèse, sans alternative (critère 13.5).

### Dérogations pour charge disproportionnée

Aucune.

### Contenus non soumis à l'obligation d'accessibilité

- Les documents et sites de tiers vers lesquels renvoient les pages, comme les référentiels, les études et les modèles de déclaration en PDF, Word ou tableur publiés par l'Arcep, la DINUM ou d'autres organismes : sudo-less.dev ne les produit pas et ne les contrôle pas.
- Le dépôt GitHub du site, utilisé pour les contributions et les signalements : son accessibilité relève de GitHub.

## Établissement de cette déclaration

Cette déclaration a été établie le 16 décembre 2026. Comme le prévoit le RGAA, elle sera mise à jour à chaque refonte du site, et au plus tard 18 mois après la publication de la prochaine version du référentiel. Le RGAA 5, annoncé pour la fin de 2026, n'était pas publié à la date de l'audit.

### Technologies utilisées pour la réalisation du site

- HTML5, CSS, JavaScript et WAI-ARIA ;
- le générateur de site statique Hugo, avec le thème Lotus Docs, fondé sur Bootstrap 5 ;
- la bibliothèque FlexSearch pour le moteur de recherche.

### Environnement de test

Les vérifications ont été faites avec le navigateur Chromium 158 sous Fedora Linux 45, sans interface graphique et piloté à distance. Elles ont porté sur l'arbre d'accessibilité calculé par le navigateur et sur la navigation au clavier. Elles ont couvert des largeurs d'écran de 1 366, 390 et 320 pixels, ainsi que les modes clair et sombre.

**Limite** : les tests de restitution avec un lecteur d'écran n'ont pas été réalisés. Le RGAA les prévoit sur ses combinaisons de référence, comme NVDA avec Firefox ou VoiceOver avec Safari. Les critères qui en dépendent, notamment ceux de la thématique Scripts, ont été évalués sur le code et sur l'arbre d'accessibilité.

### Outils pour évaluer l'accessibilité

- L'inspecteur de code et l'arbre d'accessibilité de Chromium ;
- des scripts d'analyse automatisée : contrastes selon la formule des WCAG, ordre et visibilité du focus, redisposition à 320 pixels de large, espacement du texte, validité du code HTML.

### Pages du site ayant fait l'objet de la vérification de conformité

L'échantillon compte 17 pages. Les deux dernières ont été tirées au hasard parmi les fiches. Le taux de conformité de chaque page est indiqué entre parenthèses.

1. Page d’accueil (79 %)
2. [Sommaire de la documentation](../../../docs/) (85 %), avec le moteur de recherche
3. [Getting Started](../../getting-started/) (85 %)
4. [Getting Started, profil Dev Front](../../getting-started/par-metier/dev-front/) (91 %)
5. [RGESN](../../rgesn/) (85 %)
6. [Sommaire de la thématique Algorithmie](../../rgesn/algorithmie/) (85 %)
7. [Fiche 9.7, Stratégie d'inférence sobre](../../rgesn/algorithmie/9-7_strategie-inference/) (88 %)
8. [Outils, profil Data Scientist](../../outils/par-metier/data-scientist/) (91 %)
9. [Retours d'expérience](../../retours-experience/) (89 %)
10. [Autres référentiels](../../autres-referentiels/) (91 %)
11. [Rédiger ma déclaration](../../declaration/) (91 %)
12. [Contribuer](../contribuer/), qui tient lieu de page de contact (91 %)
13. [Déclaration d'écoconception](../declaration-ecoconception/) (89 %)
14. Déclaration d'accessibilité, cette page (91 %)
15. Page d'erreur 404 (86 %)
16. [Fiche 1.3, Référent écoconception](../../rgesn/strategie/1-3_referent-ecoconception/) (88 %)
17. [Fiche 4.3, Optimisation du parcours de navigation](../../rgesn/ux-ui/4-3_parcours-navigation/) (89 %)

Le site n'a ni page de mentions légales, ni plan du site, ni page d'aide, ni page d'authentification.

---

## Retour d'information et contact

Si vous n'arrivez pas à accéder à un contenu ou à un service de ce site, vous pouvez contacter le responsable du site pour être orienté vers une alternative accessible ou obtenir le contenu sous une autre forme.

- **Signaler un problème** : ouvrez une [issue sur le dépôt GitHub du site](https://github.com/nicolasbordier/sudo-less/issues).

Ce canal demande de créer un compte GitHub. Le RGAA attend une adresse électronique ou un formulaire accessible : c'est une limite de cette déclaration.

## Voies de recours

Cette procédure est à utiliser dans le cas suivant : vous avez signalé au responsable du site un défaut d'accessibilité qui vous empêche d'accéder à un contenu ou à un des services du site et vous n'avez pas obtenu de réponse satisfaisante.

Vous pouvez :

- Écrire un message au [Défenseur des droits](https://www.defenseurdesdroits.fr/)
- Contacter le [délégué du Défenseur des droits dans votre région](https://www.defenseurdesdroits.fr/carte-des-delegues)
- Envoyer un courrier par la poste *(gratuit, ne pas mettre de timbre)* : Défenseur des droits, Libre réponse 71120, 75342 Paris CEDEX 07
