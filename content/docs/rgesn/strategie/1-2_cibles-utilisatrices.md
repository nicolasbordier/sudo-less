---
weight: 200
title: "1.2 - Cibles utilisatrices"
description: "Critère 1.2 du RGESN : comment définir les cibles utilisatrices, les besoins métiers et les attentes réelles des utilisateurs d'un service numérique."
icon: "article"
date: "2025-12-21T13:29:09+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---
## Le service numérique a-t-il défini ses cibles utilisatrices, les besoins métiers et les attentes réelles des utilisateurs-cibles ?

{{< table "table-borderless" >}}
|  |
| ---: |
| Version 2. Dernière mise à jour le 24 septembre 2024 |
{{< /table >}}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type**  | `Stratégie` |
| **Critère**  | `1.2` |
| **Phase** | `Exploration` |
| **Priorité** | `Prioritaire` |
| **Difficulté** | `Faible` |
| **Applicabilité** | `Applicable à tous les services` |
| **Métiers concernés** | `Porteur de projet` `Chef de produit marketing` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.2/ |
{{< /table >}}

---

### 
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Pour répondre au plus juste aux utilisateurs du service numérique, il est indispensable de **connaître ses cibles : leurs usages, leurs besoins et leurs comportements**, afin de ne pas surcharger les services numériques en fonctionnalités et contenus, ni les appauvrir au point qu’ils ne répondent pas aux attentes. Sans l’identification des catégories d’utilisateurs primaires et secondaires, il est difficile de dimensionner correctement le service numérique.

Les incertitudes poussent à extrapoler les besoins souvent au-delà des attentes réelles. On peut également ne pas répondre aux « bons besoins » parce que l’on connaît mal ses utilisateurs ou l’on répond juste à ce que demande le commanditaire. Tout cela finit par être un mauvais investissement de ressources, de temps passé et des impacts environnementaux générés. Il faut **éviter toute fonctionnalité non essentielle**. D’autre part, il est important de **vérifier qu’un ou plusieurs services existants répondent déjà au besoin**, pour ne pas les dupliquer.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Pour la **définition des cibles utilisatrices**, il faut mobiliser les outils et composants de la phase de recherche UX (UX research) : étude concurrentielle, analyse de l’existant, définition des personas, réalisation d’entretiens ou de sondages avec les utilisateurs, observation, etc.

Concernant l’identification des besoins métiers et des attentes réelles des utilisateurs-cibles, les étapes suivantes pourront être suivies :

- **Entretiens** avec les différentes parties prenantes et les métiers concernés ;
- **Recherche UX** auprès des utilisateurs ciblés ;
- **Définir les utilisateurs** primaires et secondaires ;
- Pratique alliée : les approches agiles ;
- **Observation des statistiques d’usages** dans le cas d’un service déjà existant.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Donner accès à ces documents de référence de la phase de recherche : entretiens utilisateurs, étude UX, benchmark, personas, étude marketing, etc., permettant de définir précisément les utilisateurs-cibles. Sur la base de ces éléments, des recherches, observations, sondages ou autres devraient également être accessibles, permettant de définir précisément l’expression de besoins métiers ou les attentes réelles des utilisateurs ciblés.

Pour valider ce critère, le **profil des cibles utilisatrices ainsi que l’analyse des besoins métiers et des attentes des utilisateurs devraient être clairement renseignés dans la déclaration d’écoconception** du service numérique ainsi que les choix effectués en ce sens.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation ?

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Chef de produit marketing`, `UX Designer`

**1. Chercher d'abord un service existant**, comme le demande l'objectif du critère. Dans le secteur public, consulter le catalogue des [startups d'État](https://beta.gouv.fr/startups/) et les logiciels publiés sur [code.gouv.fr](https://code.gouv.fr/) ; ailleurs, l'étude concurrentielle et la cartographie applicative de l'organisation. Noter, pour chaque service trouvé, les besoins qu'il couvre et ce qui lui manque. Ce relevé sert aussi au [critère 1.1](../1-1_evaluation-utilite/).

**2. Écrire les hypothèses de cibles** avant d'enquêter : utilisateurs primaires, qui se servent du service, et secondaires, qui en reçoivent le résultat ou l'administrent. Les proto-personas de l'[atelier DesignGouv](#sources-designgouv) servent à cette étape. Chaque hypothèse devient une question à vérifier sur le terrain.

**3. Interroger les cibles sur ce qu'elles font, pas sur ce qu'elles voudraient.** Faire raconter la dernière fois où le besoin s'est présenté (outil utilisé, temps passé, difficulté rencontrée) plutôt que demander si une fonctionnalité les intéresserait : à cette question, la réponse est presque toujours oui, et c'est ainsi que s'accumulent les fonctionnalités jamais utilisées que décrit le [RWEB](#sources-rweb-greenit). Noter au passage les terminaux et les connexions utilisés : ils alimentent le [critère 2.1](../../specifications/2-1_profils-materiels/).

**4. Relier chaque fonctionnalité à un besoin observé.** Une matrice suffit. Ce qui n'est relié à aucun besoin documenté sort du périmètre, ou attend une preuve. Par exemple, pour un service fictif :

| Fonctionnalité | Besoin observé | Cible | Preuve | Décision |
|---|---|---|---|---|
| Recherche par commune | trouver une information locale | primaire | 9 entretiens sur 12 | retenue |
| Export PDF | transmettre à sa hiérarchie | secondaire | 2 entretiens sur 12 | remplacée par un lien de partage |
| Fil d'actualités | aucun | — | demande du commanditaire | écartée |

**5. Pour un service existant, mesurer l'usage de chaque fonctionnalité** avec l'outil de mesure d'audience déjà en place, dans les limites du [critère 1.6](../1-6_collecte-donnees/#complement-mise-en-oeuvre), puis retirer ce qui ne sert pas (fiche RWEB 0003 de l'onglet [« RWEB (GreenIT) »](#sources-rweb-greenit)).

**6. Documenter** dans la déclaration d'écoconception : les cibles primaires et secondaires, la méthode (nombre d'entretiens, période, autres sources), les besoins retenus et les fonctionnalités écartées, avec leur raison. Le moyen de test demande aussi de « donner accès » aux documents de la phase de recherche : les conserver, anonymisés, à la disposition d'un auditeur.

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `UX Designer`

Le guide d'écoconception des Designers Éthiques consacre une étape entière à la définition du besoin, en amont de toute conception : [Définir le besoin et éliminer ce qui n'est pas essentiel](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/2-definir-le-besoin).

Il rappelle qu'une large part des fonctionnalités demandées ne sert jamais (voir les chiffres de la fiche RWEB 0001 dans l'onglet [« RWEB (GreenIT) »](#sources-rweb-greenit)), ce qui souligne l'importance de bien connaître les usages, les besoins et les comportements des utilisateurs-cibles avant de concevoir un service.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `UX Designer`

Trois fiches du [référentiel RWEB du Collectif GreenIT](https://rweb.greenit.fr/) portent sur ce critère :

- [RWEB 0001 — « Éliminer les fonctionnalités non essentielles »](https://rweb.greenit.fr/fr/fiches/RWEB_0001-eliminer-les-fonctionnalites-non-essentielles) : jusqu'à 45 % des fonctionnalités demandées ne sont jamais utilisées et 70 % peuvent être considérées comme non essentielles ; réduire le périmètre fonctionnel dès la conception limite l'impact environnemental et améliore l'utilisabilité.
- [RWEB 0002 — « Quantifier précisément le besoin »](https://rweb.greenit.fr/fr/fiches/RWEB_0002-quantifier-precisement-le-besoin) : chiffrer précisément chaque dimension fonctionnelle (taux de compression d'image, temps de réponse maximal, nombre d'éléments affichés…) au regard du besoin métier réel plutôt que de s'en tenir à des valeurs par défaut, pour ne pas surdimensionner le service.
- [RWEB 0003 — « Supprimer les fonctionnalités non utilisées »](https://rweb.greenit.fr/fr/fiches/RWEB_0003-eliminer-les-fonctionnalites-non-utilisees) : mesurer l'usage réel des fonctionnalités en production et désactiver ou supprimer celles qui ne sont pas ou peu utilisées, pour alléger l'application et son empreinte (calcul, stockage, réseau, maintenance).

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable RSE/Numérique soutenable`

Le critère 1.2 du RGESN reprend directement l'une des questions de la [recommandation n°1](https://gr491.isit-europe.org/?famille=strategie&num_reco=1) du [GR491](https://gr491.isit-europe.org/) (INR) : « Définir et valider les besoins et les enjeux du projet afin d'anticiper les impacts ».

Cette recommandation propose une grille de questionnement plus large que le seul critère 1.2, notamment :

- La cible des utilisateurs (principale et secondaire) est-elle définie, pour préciser le besoin métier ?
- Les matériels utilisateurs sont-ils identifiés ? *(utile notamment pour anticiper les contraintes d'obsolescence et d'accessibilité des terminaux)*
- Le besoin métier est-il exprimé ?
- Est-il possible de couvrir le besoin autrement, en évitant le numérique ?

{{% /tab %}}

{{% tab tabName="DesignGouv" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Chef de produit marketing`, `UX Designer`

[DesignGouv](https://design.numerique.gouv.fr/), le pôle interministériel dédié au design des services publics numériques, propose des formations gratuites pour outiller la définition des cibles utilisatrices :

- [Introduction à la recherche utilisateur](https://design.numerique.gouv.fr/formations/recherche-utilisateur/introduction-recherche-utilisateur/) : les fondamentaux (pourquoi, quand, comment mener une recherche utilisateur) ;
- [Cadrer la recherche utilisateur](https://design.numerique.gouv.fr/formations/recherche-utilisateur/atelier-cadrer-recherche-utilisateur/) : atelier pratique pour définir des objectifs de recherche précis, construire des proto-personas et prioriser les segments d'utilisateurs à étudier.

Les équipes peuvent également solliciter gratuitement l'accompagnement d'experts en recherche utilisateur via le dispositif [Commando UX](https://design.numerique.gouv.fr/commando-ux/).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `UX Designer`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C demandent, dans [**« Understand user requirements or constraints »**](https://www.w3.org/TR/web-sustainability-guidelines/#understand-user-requirements-or-constraints), d'identifier « the primary and secondary users, and affected communities », puis de s'appuyer sur la recherche, les tests, la mesure d'audience et les avis pour comprendre leurs besoins. Elles ajoutent d'impliquer les utilisateurs tout au long du projet (« Involve users throughout the project »).

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin :

{{< tabs tabTotal="3" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

Exemple illustrant l'impact d'une définition claire (ou floue) des besoins sur la sobriété d'une interface :

- Le guide d'écoconception des Designers Éthiques oppose la page d'accueil épurée de Google (un logo, un champ de recherche) à celle, historique, de Yahoo! (météo, bourse, actualités, horoscope, publicités…), pour illustrer comment une bonne connaissance des besoins réels des utilisateurs permet d'éviter la surcharge fonctionnelle. (source : [Designers Éthiques](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/2-definir-le-besoin))

Exemples de services numériques ayant documenté leurs cibles utilisatrices dans une démarche d'écoconception :

- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr) : la déclaration d'écoconception distingue explicitement les utilisateurs primaires (agents publics diffusant la réglementation de circulation, services tiers l'intégrant) des bénéficiaires finaux (usagers de la route consultant l'information via leur outil de navigation).
- [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (Pôle ministériel Écologie) : « L'identification des personnes utilisant ce service numérique a fait l'objet de recherche UX dès sa première conception, les besoins métiers et les attentes réelles sont étudiés », avec une cible resserrée sur les agents en situation professionnelle.
- [Retours d'expérience RGESN - Numérique écoresponsable (MiNumEco)](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/retour-experience/) : recueil de retours d'expérience d'organisations ayant appliqué le RGESN, dont la démarche d'identification des cibles utilisatrices.

{{% /tab %}}

{{% tab tabName="Normes internationales" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable RSE/Numérique soutenable`

La spécification technique [ISO/IEC TS 20125-1](https://www.iso.org/fr/standard/86105.html) (février 2026) consacre sa première étape, « Requirements gathering, definition and prioritisation », à l'identification des utilisateurs et de leurs besoins : voir l'onglet [« Normes internationales »](../1-1_evaluation-utilite/#plus-loin-normes-internationales) du critère 1.1.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Chef de produit marketing`

- le [critère 1.1](../1-1_evaluation-utilite/) (évaluation de l'utilité) : les besoins des cibles fondent l'évaluation de l'utilité ;
- le [critère 2.1](../../specifications/2-1_profils-materiels/) (profils de matériels) : les cibles déterminent les terminaux et les connexions à prendre en charge ;
- le [critère 4.3](../../ux-ui/4-3_parcours-navigation/) (parcours de navigation) : les parcours se conçoivent à partir des besoins des cibles ;
- le [critère 9.1](../../algorithmie/9-1_necessite-entrainement/) (nécessité d'un entraînement) : un apprentissage ne se justifie que par un besoin documenté de ces cibles.

{{% /tab %}}
{{< /tabs >}}
