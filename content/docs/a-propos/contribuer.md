---
weight: 100
title: "Contribuer"
description: "Comment contribuer à sudo-less.dev : signaler une erreur, proposer un retour d'expérience ou un outil, améliorer une fiche."
icon: "handshake"
date: "2026-07-05T00:00:00+01:00"
lastmod: "2027-01-01T00:00:00+01:00"
draft: false
toc: true
---

**sudo-less.dev** est un projet open source — les contributions sont les bienvenues. Vous pouvez :

- **Signaler une erreur, un lien cassé ou un problème d'accessibilité** via une issue : la page [Signaler un problème](../signaler-un-probleme/) explique comment faire.
- **Proposer un retour d'expérience ou un outil manquant** via une [pull request](https://github.com/nicolasbordier/sudo-less/pulls).
- **Améliorer une fiche existante** : préciser une mise en œuvre, corriger une source, ajouter un exemple réel.

---

## Relecture des contributions

Chaque contribution est relue par le mainteneur du projet avant d'être intégrée, comme chacun de ses propres commits. La relecture vérifie notamment :

- **le contenu** : les sources sont citées et datées ; chaque mesure indique sa date, son outil et ses conditions ; les exemples mesurés portent sur des services externes, pas sur ce site ; une fiche se lit en 10 minutes au plus ;
- **le code** : pas de nouveau service tiers, de nouvelle police ni de nouvelle bibliothèque sans justification ; le poids et le nombre de requêtes des pages concernées sont comparés avant et après la modification ; une ressource ne se charge que si elle sert.
- **l'accessibilité** : les citations sont écrites entre guillemets français, que la publication balise en citations HTML ; les passages en anglais, citations comprises, sont entourés du shortcode `{{</* lang en */>}}…{{</* /lang */>}}`, pour qu'un lecteur d'écran les prononce en anglais ; les noms propres, comme ceux des outils, n'en ont pas besoin. Dans une page traduite, les titres laissés en français sont entourés de `{{</* lang fr */>}}…{{</* /lang */>}}`. Les étapes numérotées d'une fiche commencent par `**1. …**`, `**2. …**` : la publication en fait une liste. La première colonne d'un tableau nomme ce que décrit chaque ligne, car elle sert d'en-tête de ligne.

Une nouvelle fonctionnalité passe aussi par la [revue de conception](../revue-conception/), qui en décrit les conséquences environnementales avant son développement.

---

## Ajouter ou corriger un outil

Les tableaux de la rubrique [Outils](../../outils/) ne sont pas écrits dans les pages : ils sont construits à partir de fichiers de données.

- `data/outils/catalogue.yaml` décrit chaque outil une seule fois : nom, adresse, éditeur, catégorie, gratuité et, s'il y a lieu, son état (projet archivé, à l'arrêt).
- `data/outils/par-metier/` et `data/outils/par-phase-projet/` contiennent un fichier par page. Chaque fichier liste les outils prioritaires puis complémentaires de la page, en renvoyant aux identifiants du catalogue, avec ce que chaque outil apporte et le critère RGESN qu'il sert.

Pour ajouter un outil, on l'inscrit au catalogue, puis on ajoute une ligne dans chaque page concernée. Une correction faite au catalogue, comme une nouvelle adresse, s'applique à toutes les pages qui citent l'outil. La page [Tous les outils](../../outils/tous-les-outils/) se met à jour seule. Un identifiant absent du catalogue arrête la construction du site : un outil mal référencé ne peut pas être publié. De préférence, l'outil est aussi présenté dans la fiche du critère qu'il sert.

---

## Traduire une page

Les pages en français sont dans `content/`, leur traduction anglaise dans `content-en/`, leur traduction espagnole dans `content-es/` et leur traduction allemande dans `content-de/`. Une page pas encore traduite reste accessible : les liens des pages traduites mènent alors à la version française, avec la mention « {{< lang en >}}in French{{< /lang >}} », « {{< lang es >}}en francés{{< /lang >}} » ou « {{< lang de >}}auf Französisch{{< /lang >}} ».

- **Emplacement** : la traduction garde le chemin et le nom de fichier de la page française. L'adresse est donc la même, précédée de `/en/`, `/es/` ou `/de/`.
- **Date** : l'en-tête reprend dans `source_lastmod` la date `lastmod` de la version française traduite, par exemple `source_lastmod: "2026-12-26"`. À chaque publication, la construction du site liste les traductions dont la page française a changé depuis.
- **Onglets** : chaque onglet traduit reçoit dans `id` le nom de l'onglet français, par exemple `{{%/* tab tabName="Implementation" id="Mise en œuvre" */%}}`. Un lien vers un onglet vaut ainsi dans toutes les langues.
- **Texte officiel** : les onglets « Fiche RGESN » reprennent mot pour mot la [traduction anglaise de l'Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf). Quand son sens s'écarte du texte français, une note commençant par « {{< lang en >}}Editor's note{{< /lang >}} » le signale. Il n'existe pas de version officielle en espagnol ni en allemand : ces onglets sont traduits du français, et chaque fiche indique que cette traduction n'est pas officielle.
- **Citations** : elles sont écrites entre guillemets anglais (“ ”) en anglais, entre guillemets sans espace («») en espagnol et entre guillemets allemands („ “) en allemand ; les passages laissés en français sont entourés du shortcode `{{</* lang fr */>}}…{{</* /lang */>}}`.

Les textes de l'interface sont dans `i18n/`, ceux de la page d'accueil dans `data/accueil/` et ceux des tableaux d'outils dans `data/outils-en/`, `data/outils-es/` et `data/outils-de/`. Ces derniers suivent les fichiers français : le catalogue ne contient que les champs traduits, et chaque page garde les mêmes lignes, dans le même ordre. À chaque publication, la construction du site signale les tableaux dont les lignes ont changé en français.

---

## Durée de vie des contenus

Un contenu dépassé induit en erreur, et il alourdit le site : chaque page s'ajoute à l'index de recherche et au menu de toutes les autres. Chaque fiche affiche la version et la date du texte officiel qu'elle traite, ainsi que la date de sa propre mise à jour. Entre deux relectures, les pages s'enrichissent au fil des nouveautés : outils, retours d'expérience, sources.

| Contenu | Conservé tant que… | Ensuite |
|---|---|---|
| Fiche RGESN | le critère existe dans la version en vigueur du RGESN | Quand le RGESN évolue, la fiche est mise à jour dans les 3 mois. Si le critère est supprimé, la fiche est retirée et redirige vers le critère le plus proche ; si des critères sont fusionnés, leurs fiches le sont aussi. |
| Toute page | sa dernière mise à jour date de moins de 12 mois | La page est relue : texte du critère, liens, outils et retours d'expérience. Elle est alors mise à jour, fusionnée avec une autre ou retirée. |
| Outil cité | son site répond et l'outil est maintenu | L'outil est retiré à la relecture si son site a disparu. S'il est archivé ou n'a publié aucune version depuis 2 ans, il est retiré, sauf s'il n'a pas d'équivalent maintenu : il reste alors parmi les outils complémentaires, avec son état écrit devant sa description. |
| Retour d'expérience | sa source est en ligne | La source est remplacée par sa copie sur le [Web Archive](https://web.archive.org/) si elle existe ; sinon, le retour est retiré. Il l'est aussi quand un retour plus récent de la même organisation le remplace. |
| Mesure datée | elle a moins de 2 ans | La mesure est refaite, ou retirée. |

- **Date de mise à jour** : la date `lastmod` de l'en-tête ne change que si le contenu change : texte, source, mesure, outil ou exemple. Une faute de frappe corrigée, une mise en forme ou une modification du menu ne la change pas. En haut d'une fiche, cette date est suivie d'un lien vers l'historique de son fichier, qui permet de retrouver le texte publié à une date donnée.
- **Signalement automatique** : à chaque publication, la construction du site liste les pages dont la dernière mise à jour date de plus de 12 mois. Le mainteneur décide pour chacune : mise à jour, fusion ou retrait.
- **Archivage** : le site ne publie que la version en vigueur de chaque page. Les versions précédentes et les pages retirées restent dans l'[historique du dépôt](https://github.com/nicolasbordier/sudo-less/commits/main/), sans autre copie en ligne.
- **Données techniques** : le site ne stocke aucune donnée de visiteur. Chez GitHub, l'archive de chaque déploiement expire après 1 jour, le cache de construction est supprimé après 7 jours sans usage, et les journaux de construction après 30 jours.
- **Suivi** : à chaque mise à jour de la [déclaration d'écoconception](../declaration-ecoconception/), le poids du site construit et celui de l'index de recherche y sont relevés.

---

## Réutiliser les fiches avec un agent IA {#agents-ia}

Les 78 fiches RGESN existent aussi dans des formats faits pour les programmes : agent IA, assistant interne, base documentaire. Ces fichiers sont produits à chaque publication, à partir des mêmes textes que les pages, dans les quatre langues.

| Fichier | Adresse | Contenu |
|---|---|---|
| **Index des critères** | <a href="../../rgesn/index.json">docs/rgesn/index.json</a> | Pour chaque critère : question, thématique, phase, priorité, difficulté, métiers, date de mise à jour et adresse de la version Markdown de la fiche. Un critère par ligne, pour le lire par morceaux |
| **Fiche en Markdown** | Celle de la fiche, suivie de `index.md`, par exemple pour la <a href="../../rgesn/ux-ui/4-1_lecture-automatique/index.md">fiche 4.1</a> | Le texte complet, onglets compris, précédé des mêmes données, de l'adresse de la fiche et de la licence |

- **Avec un agent IA** : donnez-lui l'adresse de l'index. Il y choisit les critères utiles, puis ne lit que les fiches concernées. Par exemple : « Lis l'index des critères RGESN [adresse de l'index]. Choisis ceux qui servent à relire un formulaire, dix au plus, et lis la version Markdown de leurs fiches. Relis ensuite le code de mon formulaire. Pour chaque remarque, donne le numéro du critère et l'adresse de la fiche. »
- **Dans une base documentaire** : copiez les fichiers une fois, puis ne reprenez que ceux dont la date `updated` a changé, plutôt que de les télécharger à chaque question.
- **Dans tous les cas** : une IA peut déformer ce qu'elle lit. Gardez l'adresse de la fiche dans ses réponses, pour vérifier le texte et ses sources.

---

## Licences

Ce projet utilise une double licence :

| Périmètre | Licence | Fichier |
|---|---|---|
| **Code** (templates, configuration, assets techniques, et exemples de code écrits pour les fiches) | [MIT](https://opensource.org/licenses/MIT) | [LICENSE](https://github.com/nicolasbordier/sudo-less/blob/main/LICENSE) |
| **Contenu éditorial** (fiches, textes, analyses dans `content/`, `content-en/`, `content-es/` et `content-de/`, hors exemples de code) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr) | [LICENSE-CONTENT](https://github.com/nicolasbordier/sudo-less/blob/main/LICENSE-CONTENT) |

En résumé : vous pouvez librement réutiliser, modifier et redistribuer le code et le contenu, y compris à des fins commerciales, à condition de créditer sudo-less.dev et de partager vos modifications du contenu éditorial sous la même licence CC BY-SA 4.0. Vous pouvez copier un exemple de code dans un logiciel, même propriétaire, sans avoir à en publier le code.

**Textes cités.** Les extraits d'autres sources, code compris, gardent leur licence d'origine, dans les pages comme dans les versions Markdown. Licences relevées le 31 décembre 2026 :

| Source | Licence |
|---|---|
| RGESN, texte français | [Licence Ouverte 2.0](https://github.com/etalab/licence-ouverte/blob/master/LO.md) |
| RGESN, traduction anglaise de l'Arcep | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr) |
| GR491 (INR) | [Licence Ouverte 2.0](https://gr491.isit-europe.org/mentions-legales) |
| Guide d'écoconception des Designers Éthiques | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) |
| {{< lang en >}}Web Sustainability Guidelines{{< /lang >}} (W3C) | [Licence du W3C pour les logiciels et les documents](https://www.w3.org/copyright/software-license-2023/) |
| RWEB et RIA (GreenIT) | [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.fr) : ni modification, ni usage commercial |

Pour une autre source, la licence est à vérifier sur son site.
