---
weight: 200
title: "Déclaration d'accessibilité"
description: "Déclaration d'accessibilité de sudo-less.dev : totalement conforme au RGAA 4.1.2, avec 100 % des critères respectés dans les quatre langues du site lors de l'audit interne du 29 décembre 2026."
icon: "accessibility"
date: "2026-07-05T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
draft: false
toc: true
---

**sudo-less.dev** s'engage à rendre son site accessible. Le site n'est pas soumis à l'obligation légale d'accessibilité de l'article 47 de la loi n° 2005-102 du 11 février 2005, qui vise les organismes publics et les grandes entreprises. Il applique volontairement le Référentiel général d'amélioration de l'accessibilité (RGAA) et publie cette déclaration selon le modèle officiel.

Cette déclaration d'accessibilité s'applique au site sudo-less.dev, publié à l'adresse [https://sudo-less.dev](https://sudo-less.dev/). Elle porte sur les quatre langues du site : français, anglais, espagnol et allemand.

- **État de conformité** : totalement conforme
- **Taux de conformité** : 100 % des critères du RGAA respectés
- **Date de l'audit** : 29 décembre 2026
- **Référentiel appliqué** : RGAA, version 4.1.2

---

## État de conformité

sudo-less.dev est **totalement conforme** avec le référentiel général d'amélioration de l'accessibilité (RGAA), version 4.1.2.

## Résultats des tests

L'audit de conformité réalisé en interne le 29 décembre 2026 révèle que **100 % des [critères du RGAA](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/) sont respectés** : les 60 critères qui s'appliquent au site sont conformes. Toutes les pages de l'échantillon atteignent 100 %, dans les quatre langues, après correction des défauts trouvés pendant l'audit.

Sans ces corrections, le taux aurait été de 92 %, avec cinq critères non conformes :

- **5.6, en-têtes de tableau** : dans de nombreux tableaux, la première colonne n'était pas déclarée comme en-tête de ligne ;
- **8.7, changements de langue** : la langue de plusieurs titres en français, dans les pages traduites, et de quelques expressions en anglais n'était pas indiquée ;
- **9.3, listes** : les étapes numérotées des 78 fiches n'étaient pas balisées en liste ;
- **10.6, liens dans le texte** : seule leur couleur les distinguait des passages en gras. Ils sont maintenant soulignés ;
- **10.7, visibilité du focus** : au clavier, rien ne montrait quelle carte était sélectionnée dans les sommaires et dans les liens vers les pages précédente et suivante. Le contour des blocs de code était trop peu contrasté.

Ces défauts existaient déjà dans les pages en français lors de l'audit du 19 décembre 2026, qui ne les avait pas vus : le taux de 100 % annoncé alors était trop élevé. Le premier audit, le 16 décembre 2026, donnait 75 %. Ses 14 non-conformités ont été corrigées.

Ce résultat vient d'une auto-évaluation, sans test avec un lecteur d'écran : ses limites sont détaillées dans la section [« Établissement de cette déclaration »](#établissement-de-cette-déclaration).

Résultat par critère :

- **Conformes (60)** : 1.1, 1.2, 1.3, 1.8, 3.1, 3.2, 3.3, 5.3, 5.6, 5.7, 6.1, 6.2, 7.1, 7.3, 7.4, 7.5, 8.1, 8.2, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9, 9.1, 9.2, 9.3, 9.4, 10.1, 10.2, 10.3, 10.4, 10.5, 10.6, 10.7, 10.8, 10.9, 10.10, 10.11, 10.12, 11.1, 11.2, 11.3, 11.9, 12.1, 12.2, 12.3, 12.4, 12.5, 12.6, 12.7, 12.8, 12.9, 12.10, 12.11, 13.2, 13.5, 13.9, 13.11.
- **Non conformes** : aucun.
- **Non applicables (46)** : tous les autres critères. Le site ne contient ni cadre, ni vidéo, ni son, ni tableau de mise en forme, ni document bureautique produit par lui-même, et son seul formulaire est le moteur de recherche.

## Contenus non accessibles

### Non-conformités

Aucune non-conformité n'a été relevée sur les pages de l'échantillon.

### Dérogations pour charge disproportionnée

Aucune.

### Contenus non soumis à l'obligation d'accessibilité

- Les documents et sites de tiers vers lesquels renvoient les pages, comme les référentiels, les études et les modèles de déclaration en PDF, Word ou tableur publiés par l'Arcep, la DINUM ou d'autres organismes : sudo-less.dev ne les produit pas et ne les contrôle pas.
- Le dépôt GitHub du site, utilisé pour les contributions et les signalements : son accessibilité relève de GitHub.

## Établissement de cette déclaration

Cette déclaration a été établie le 16 décembre 2026. Elle a été mise à jour le 19 décembre, puis le 29 décembre 2026, après un audit étendu aux pages en anglais, en espagnol et en allemand. La page d'accueil, refondue le 31 décembre 2026, et le mode sombre, affiché par défaut depuis ce jour-là, ont été vérifiés de nouveau dans les quatre langues : contrastes sur toutes les pages, navigation au clavier sur un échantillon. Un défaut a été corrigé : à environ 1 000 pixels de large, la liste des phases de projet débordait de l'accueil quand le texte était agrandi à 200 %. Le 1er janvier 2027, un autre défaut a été corrigé dans les pages en allemand (critère 10.11) : à 320 pixels de large, de longs mots étaient coupés au bord de l'écran. Lors de l'audit du 29 décembre, il touchait deux fiches, hors de l'échantillon ; le 1er janvier, il touchait dix pages, dont le plan du site, qui fait partie de l'échantillon. Les 552 pages ont ensuite été mesurées à cette largeur : aucun texte n'y est plus coupé. Comme le prévoit le RGAA, cette déclaration sera mise à jour à chaque refonte du site, et au plus tard 18 mois après la publication de la prochaine version du référentiel. Le RGAA 5, annoncé pour la fin de 2026, n'était pas publié à la date de l'audit.

### Technologies utilisées pour la réalisation du site

- HTML5, CSS, JavaScript et WAI-ARIA ;
- le générateur de site statique Hugo, avec le thème Lotus Docs, fondé sur Bootstrap 5 ;
- la bibliothèque FlexSearch pour le moteur de recherche.

### Environnement de test

Les vérifications ont été faites avec le navigateur Chromium 159 sous Fedora Linux 45, sans interface graphique et piloté à distance. Dans chaque langue, elles ont porté sur l'arbre d'accessibilité calculé par le navigateur, sur la navigation au clavier, sur la recherche, le menu des langues et les onglets. Elles ont couvert des largeurs d'écran de 1 366, 390 et 320 pixels, ainsi que les modes clair et sombre.

**Limite** : les tests de restitution avec un lecteur d'écran n'ont pas été réalisés. Le RGAA les prévoit sur ses combinaisons de référence, comme NVDA avec Firefox ou VoiceOver avec Safari. Les critères qui en dépendent, notamment ceux de la thématique Scripts, ont été évalués sur le code et sur l'arbre d'accessibilité.

### Outils pour évaluer l'accessibilité

- L'inspecteur de code et l'arbre d'accessibilité de Chromium ;
- des scripts d'analyse automatisée : contrastes selon la formule des WCAG, ordre et visibilité du focus, redisposition à 320 pixels de large, espacement du texte, texte agrandi à 200 %, validité du code HTML avec l'analyseur html5lib ;
- la comparaison d'images de chaque type d'élément interactif, avec et sans le focus ;
- les dictionnaires orthographiques Hunspell des quatre langues, pour repérer les passages dont la langue n'est pas indiquée. Les passages repérés ont ensuite été vérifiés un par un.

### Pages du site ayant fait l'objet de la vérification de conformité

L'échantillon compte 72 pages : les 18 pages ci-dessous, dans chacune des quatre langues. Le code HTML des 552 pages du site a aussi été analysé automatiquement. Les fiches 1.3 et 4.3 ont été tirées au hasard lors du premier audit et conservées pour celui-ci.

1. Page d’accueil
2. [Sommaire de la documentation](../../../docs/), avec le moteur de recherche
3. [Bien débuter](../../getting-started/)
4. [Dev Front : critères RGESN](../../getting-started/par-metier/dev-front/)
5. [Critères RGESN](../../rgesn/)
6. [Sommaire de la thématique Algorithmie](../../rgesn/algorithmie/)
7. [Fiche 9.7, Stratégie d'inférence sobre](../../rgesn/algorithmie/9-7_strategie-inference/)
8. [Data Scientist : outils](../../outils/par-metier/data-scientist/)
9. [Retours d'expérience](../../retours-experience/)
10. [Autres référentiels](../../autres-referentiels/)
11. [Rédiger ma déclaration](../../declaration/)
12. [Contribuer](../contribuer/), qui tient lieu de page de contact
13. [Déclaration d'écoconception](../declaration-ecoconception/)
14. Déclaration d'accessibilité, cette page
15. Page d'erreur 404
16. [Fiche 1.3, Référent écoconception](../../rgesn/strategie/1-3_referent-ecoconception/)
17. [Fiche 4.3, Optimisation du parcours de navigation](../../rgesn/ux-ui/4-3_parcours-navigation/)
18. [Plan du site](../plan-du-site/)

Le site n'a ni page de mentions légales, ni page d'aide, ni page d'authentification.

---

## Retour d'information et contact

Si vous n'arrivez pas à accéder à un contenu ou à un service de ce site, vous pouvez contacter le responsable du site pour être orienté vers une alternative accessible ou obtenir le contenu sous une autre forme.

- **Signaler un problème** : ouvrez une [issue sur le dépôt GitHub du site](https://github.com/nicolasbordier/sudo-less/issues). La page [Signaler un problème](../signaler-un-probleme/) détaille la démarche et les informations utiles.

Ce canal demande de créer un compte GitHub. Le RGAA attend une adresse électronique ou un formulaire accessible : c'est une limite de cette déclaration.

## Voies de recours

Cette procédure est à utiliser dans le cas suivant : vous avez signalé au responsable du site un défaut d'accessibilité qui vous empêche d'accéder à un contenu ou à un des services du site et vous n'avez pas obtenu de réponse satisfaisante.

Vous pouvez :

- Écrire un message au [Défenseur des droits](https://www.defenseurdesdroits.fr/)
- Contacter le [délégué du Défenseur des droits dans votre région](https://www.defenseurdesdroits.fr/carte-des-delegues)
- Envoyer un courrier par la poste *(gratuit, ne pas mettre de timbre)* : Défenseur des droits, Libre réponse 71120, 75342 Paris CEDEX 07
